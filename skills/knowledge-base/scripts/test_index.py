"""Regression tests for index.py.

Every scenario here was a real bug found by hand (disposable temp-directory testing,
one bug at a time) before this file existed -- see docs/adr/0008-add-automated-test-suite.md.
stdlib-only (unittest + tempfile), matching index.py's own no-third-party-deps constraint.

Run with:  python scripts/test_index.py
"""
import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).parent))
import index as ix


def write_entry(root: Path, layer: str, filename: str, frontmatter: str, body: str = "Body text.\n"):
    dirname = ix.LAYER_DIRS[layer]
    d = root / dirname
    d.mkdir(parents=True, exist_ok=True)
    (d / filename).write_text(f"---\n{frontmatter}\n---\n{body}", encoding="utf-8")


def run_capturing(func, args_ns):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        func(args_ns)
    return buf.getvalue()


def audit_args(root, **overrides):
    defaults = dict(root=str(root), unprocessed_days=30, stale_days=90, wip_days=30, scale_warn_at=500)
    defaults.update(overrides)
    return SimpleNamespace(**defaults)


def search_args(root, **overrides):
    defaults = dict(root=str(root), layer=None, type=None, status=None, tag=None, text=None)
    defaults.update(overrides)
    return SimpleNamespace(**defaults)


class TempWorkspaceTestCase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()


class ScalarizeTests(unittest.TestCase):
    def test_none_and_str_pass_through_unflagged(self):
        self.assertEqual(ix._scalarize(None), (None, False))
        self.assertEqual(ix._scalarize("foo"), ("foo", False))

    def test_list_takes_first_element_and_flags(self):
        self.assertEqual(ix._scalarize(["a", "b"]), ("a", True))

    def test_empty_list_becomes_none_and_flags(self):
        self.assertEqual(ix._scalarize([]), (None, True))

    def test_other_type_stringified_and_flags(self):
        self.assertEqual(ix._scalarize(42), ("42", True))


class TagsListTests(unittest.TestCase):
    def test_string_tag_becomes_single_item_list(self):
        # Bug: `tags: foo` (no brackets) parses as a bare string; `in`/`join` on a raw
        # string silently iterate characters instead of the one tag.
        self.assertEqual(ix._tags_list({"tags": "foo"}), ["foo"])

    def test_missing_tags_is_empty_list(self):
        self.assertEqual(ix._tags_list({}), [])

    def test_list_tags_pass_through(self):
        self.assertEqual(ix._tags_list({"tags": ["a", "b"]}), ["a", "b"])


class ConsistencyGroupValueTests(unittest.TestCase):
    def test_malformed_list_joined_with_commas_not_truncated(self):
        # Unlike id/type/access, a list here is presumed a compound name split by the
        # parser's bracket rule, not a "pick the first" mistake.
        value, was_malformed = ix._consistency_group_value({"consistency-group": ["per-service", "architecture"]})
        self.assertEqual(value, "per-service,architecture")
        self.assertTrue(was_malformed)

    def test_absent_or_empty_is_none_unflagged(self):
        self.assertEqual(ix._consistency_group_value({}), (None, False))
        self.assertEqual(ix._consistency_group_value({"consistency-group": ""}), (None, False))


class StatusValueTests(unittest.TestCase):
    def test_type_mismatch_coerced_and_flagged(self):
        self.assertEqual(ix._status_value({"status": ["validated"]}), ("validated", True))

    def test_typo_passes_through_unflagged(self):
        # A typo is a valid string with no unambiguous auto-fix -- cmd_audit's enum
        # check must still be able to see it, so this helper must not swallow it.
        self.assertEqual(ix._status_value({"status": "validatd"}), ("validatd", False))


class CollectIngestionBoundaryTests(TempWorkspaceTestCase):
    """ADR-0007: collect() normalizes scalar fields once, at ingestion, not at each read site."""

    def test_malformed_fields_coerced_and_recorded_with_raw_value_preserved(self):
        write_entry(self.root, "knowledge", "e1.md", (
            "id: [e1]\n"
            "type: [architecture]\n"
            "status: [validated]\n"
            "tags: solo-tag\n"
            "title: E1\n"
        ))
        entries = ix.collect(self.root)
        e = entries[0]
        self.assertEqual(e["id"], "e1")
        self.assertEqual(e["type"], "architecture")
        self.assertEqual(e["status"], "validated")
        self.assertEqual(e["tags"], ["solo-tag"])
        self.assertEqual(set(e["_malformed_fields"]), {"id", "type", "status", "tags"})
        self.assertEqual(e["_malformed_raw"]["id"], ["e1"])
        self.assertEqual(e["_malformed_raw"]["type"], ["architecture"])

    def test_clean_entry_has_no_malformed_field_markers(self):
        write_entry(self.root, "knowledge", "e1.md", (
            "id: e1\ntype: architecture\nstatus: validated\ntags: [x]\ntitle: E1\n"
        ))
        e = ix.collect(self.root)[0]
        self.assertNotIn("_malformed_fields", e)
        self.assertNotIn("_malformed_raw", e)

    def test_index_json_on_disk_stores_normalized_not_raw_value(self):
        # This is the exact defect scrutinize's Finding 1 flagged: build() must persist
        # the coerced value, not the parser's raw list, so every downstream reader
        # (fresh or from cache) sees a plain string without re-deriving anything.
        write_entry(self.root, "knowledge", "e1.md", "id: [e1]\ntype: [architecture]\ntitle: E1\n")
        run_capturing(ix.cmd_build, SimpleNamespace(root=str(self.root)))
        on_disk = json.loads((self.root / ".knowledge" / "_index.json").read_text(encoding="utf-8"))
        self.assertEqual(on_disk[0]["id"], "e1")
        self.assertEqual(on_disk[0]["type"], "architecture")


class AtomicWriteTests(TempWorkspaceTestCase):
    def test_build_replaces_index_atomically_and_leaves_no_tmp_files(self):
        # /scrutinize round 13, Finding 2: build wrote _index.json/_manifest.json in
        # place, so a kill mid-write truncated the cache (the exact corruption Finding 1
        # falls back from). Writes now go through a temp file + os.replace.
        write_entry(self.root, "knowledge", "e1.md", "id: e1\ntype: architecture\ntitle: E1\n")
        run_capturing(ix.cmd_build, SimpleNamespace(root=str(self.root)))
        run_capturing(ix.cmd_build, SimpleNamespace(root=str(self.root)))  # replace existing
        kb = self.root / ".knowledge"
        self.assertEqual(len(json.loads((kb / "_index.json").read_text(encoding="utf-8"))), 1)
        self.assertTrue((kb / "_manifest.json").exists())
        self.assertEqual(list(kb.glob("*.tmp")), [])

    def test_write_atomic_preserves_old_content_if_tmp_write_fails(self):
        target = self.root / "out.json"
        target.write_text("old content", encoding="utf-8")
        # Simulate the temp write failing (e.g. full disk) -- the original must survive.
        blocker = target.with_suffix(target.suffix + ".tmp")
        blocker.mkdir()  # a directory at the tmp path makes write_text raise
        with self.assertRaises(OSError):
            ix._write_atomic(target, "new content")
        self.assertEqual(target.read_text(encoding="utf-8"), "old content")


class BuildGuardTests(TempWorkspaceTestCase):
    def test_build_without_knowledge_dir_prints_message_instead_of_traceback(self):
        # /scrutinize round 12, Finding 2: build on a fresh project raised a raw
        # FileNotFoundError writing _index.json into the missing directory, while
        # sibling commands (freshness, log) guard with a friendly message.
        out = run_capturing(ix.cmd_build, SimpleNamespace(root=str(self.root)))
        self.assertIn("No .knowledge/ directory here", out)
        self.assertFalse((self.root / ".knowledge").exists())  # guard must not auto-create


class NonUtf8FileTests(TempWorkspaceTestCase):
    def test_one_misencoded_file_does_not_take_down_the_kb(self):
        # /scrutinize round 12, Finding 1: a single cp874-saved file (Thai text) raised
        # UnicodeDecodeError through collect(), killing build/search/audit for the whole
        # KB -- with a byte offset but no filename in the error. Now it becomes a warning
        # entry (same pattern as missing frontmatter): build completes, audit names it,
        # every other entry stays usable.
        write_entry(self.root, "knowledge", "good.md",
                    "id: good\ntype: architecture\nstatus: validated\ntitle: Good\n")
        bad = self.root / ix.LAYER_DIRS["knowledge"] / "thai-cp874.md"
        bad.write_text("---\nid: thai\ntitle: ไทย\n---\nเนื้อหาภาษาไทย\n", encoding="cp874")

        build_out = run_capturing(ix.cmd_build, SimpleNamespace(root=str(self.root)))
        self.assertIn("could not be fully indexed", build_out)
        self.assertIn("thai-cp874.md", build_out)
        self.assertIn("not valid UTF-8", build_out)

        search_out = run_capturing(ix.cmd_search, search_args(self.root, text="Good"))
        self.assertIn("1 match(es).", search_out)

        audit_out = run_capturing(ix.cmd_audit, audit_args(self.root))
        section = audit_out.split("could not be indexed")[1].split("\n\n")[0]
        self.assertIn("thai-cp874.md", section)
        self.assertIn("not valid UTF-8", section)


class LoadEntriesTests(TempWorkspaceTestCase):
    """ADR-0009: load_entries() is the one read boundary every command uses instead of its
    own `json.loads(...) if index_path.exists() else collect(root)` -- it re-normalizes
    whatever the cache contains so a _index.json written before this normalization existed
    behaves identically to a fresh build, without anyone needing to rerun `build` first."""

    def test_falls_back_to_collect_when_no_index_exists(self):
        write_entry(self.root, "knowledge", "e1.md", "id: e1\ntype: architecture\ntitle: E1\n")
        entries = ix.load_entries(self.root)
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0]["id"], "e1")

    def test_stale_cached_entry_gets_re_normalized_and_re_flagged(self):
        write_entry(self.root, "knowledge", "e1.md", "id: e1\ntype: architecture\ntitle: E1\n")
        run_capturing(ix.cmd_build, SimpleNamespace(root=str(self.root)))
        idx_path = self.root / ".knowledge" / "_index.json"
        entries = json.loads(idx_path.read_text(encoding="utf-8"))
        entries[0]["id"] = ["e1"]
        entries[0].pop("_malformed_fields", None)
        entries[0].pop("_malformed_raw", None)
        idx_path.write_text(json.dumps(entries, ensure_ascii=False), encoding="utf-8")

        loaded = ix.load_entries(self.root)[0]
        self.assertEqual(loaded["id"], "e1")
        self.assertIn("id", loaded["_malformed_fields"])
        self.assertEqual(loaded["_malformed_raw"]["id"], ["e1"])

    def test_already_normalized_cached_entry_is_unchanged(self):
        write_entry(self.root, "knowledge", "e1.md", "id: e1\ntype: architecture\ntitle: E1\n")
        run_capturing(ix.cmd_build, SimpleNamespace(root=str(self.root)))
        on_disk = json.loads((self.root / ".knowledge" / "_index.json").read_text(encoding="utf-8"))
        loaded = ix.load_entries(self.root)
        self.assertEqual(loaded, on_disk)

    def test_corrupt_index_falls_back_to_collect_with_a_notice(self):
        # /scrutinize round 13, Finding 1: a truncated _index.json (build killed
        # mid-write, full disk) crashed every read command with a raw JSONDecodeError,
        # even though the source .md files -- the actual truth -- were intact.
        write_entry(self.root, "knowledge", "e1.md", "id: e1\ntype: architecture\ntitle: E1\n")
        run_capturing(ix.cmd_build, SimpleNamespace(root=str(self.root)))
        idx_path = self.root / ".knowledge" / "_index.json"
        data = idx_path.read_text(encoding="utf-8")
        idx_path.write_text(data[: len(data) // 2], encoding="utf-8")

        out = run_capturing(ix.cmd_search, search_args(self.root, text="E1"))
        self.assertIn("_index.json is corrupt", out)
        self.assertIn("1 match(es).", out)

    def test_valid_json_but_wrong_shape_index_also_falls_back(self):
        # /scrutinize round 14, Finding 1: a top-level `{}` parses fine but iterates
        # zero entries -- search silently answered "No matches." while the entry sat
        # on disk; a non-empty dict crashed with AttributeError instead. Both shapes
        # now take the same corrupt-index fallback as a JSONDecodeError.
        write_entry(self.root, "knowledge", "e1.md", "id: e1\ntype: architecture\ntitle: E1\n")
        idx_path = self.root / ".knowledge" / "_index.json"
        # Round 15 added the last rung: a real list holding a non-dict element.
        for wrong_shape in ('{}', '{"a": {"x": 1}}', '"hello"',
                            '[{"id": "ok", "layer": "knowledge"}, "stray string"]'):
            idx_path.write_text(wrong_shape, encoding="utf-8")
            out = run_capturing(ix.cmd_search, search_args(self.root, text="E1"))
            self.assertIn("_index.json is corrupt", out, wrong_shape)
            self.assertIn("1 match(es).", out, wrong_shape)

    def test_warning_entries_are_not_normalized(self):
        write_entry(self.root, "knowledge", "bad.md", "not: frontmatter without closing marker\n")
        (self.root / ".knowledge" / "wiki" / "bad.md").write_text("no frontmatter here\n", encoding="utf-8")
        run_capturing(ix.cmd_build, SimpleNamespace(root=str(self.root)))
        loaded = ix.load_entries(self.root)
        e = next(e for e in loaded if e.get("warning"))
        self.assertNotIn("tags", e)

    def test_already_malformed_entry_round_trips_without_losing_its_flags(self):
        # /scrutinize: an entry collect() already found malformed (and persisted
        # _malformed_fields/_malformed_raw for) must keep those markers on a second
        # normalization pass, even though the *stored* value is by now already the
        # coerced scalar and so no longer looks malformed to _id_value on its own.
        write_entry(self.root, "knowledge", "e1.md", "id: [e1]\ntype: architecture\ntitle: E1\n")
        run_capturing(ix.cmd_build, SimpleNamespace(root=str(self.root)))
        on_disk = json.loads((self.root / ".knowledge" / "_index.json").read_text(encoding="utf-8"))
        self.assertEqual(on_disk[0]["_malformed_fields"], ["id"])  # sanity: build did flag it

        loaded = ix.load_entries(self.root)[0]
        self.assertEqual(loaded["id"], "e1")
        self.assertEqual(loaded["_malformed_fields"], ["id"])
        self.assertEqual(loaded["_malformed_raw"], {"id": ["e1"]})


class AuditMalformedFieldTests(TempWorkspaceTestCase):
    def test_type_as_list_does_not_crash_and_is_flagged_critical(self):
        write_entry(self.root, "knowledge", "e1.md", "id: e1\ntype: [knowledge-gap]\ntitle: Gap 1\n")
        out = run_capturing(ix.cmd_audit, audit_args(self.root))
        self.assertIn("type field has the wrong type", out)
        self.assertIn("['knowledge-gap']", out)  # original raw value shown for diagnosis

    def test_id_as_list_does_not_crash_duplicate_check(self):
        # Historical crash: TypeError: unhashable type: 'list' when id was used as a dict key.
        write_entry(self.root, "knowledge", "e1.md", "id: [e1]\ntype: architecture\ntitle: E1\n")
        out = run_capturing(ix.cmd_audit, audit_args(self.root))
        self.assertIn("id field has the wrong type", out)

    def test_access_as_list_still_triggers_no_owner_compliance_check(self):
        # Historical bug: access=[restricted] silently bypassed the owner-required check
        # because `list in ("restricted", "confidential")` is always False.
        write_entry(self.root, "knowledge", "e1.md",
                    "id: e1\ntype: architecture\naccess: [restricted]\ntitle: E1\n")
        out = run_capturing(ix.cmd_audit, audit_args(self.root))
        self.assertIn("access field has the wrong type", out)
        self.assertIn("Restricted/confidential entries with no owner set (1)", out)

    def test_consistency_group_as_list_does_not_crash_counter(self):
        write_entry(self.root, "knowledge", "e1.md",
                    "id: e1\ntype: architecture\nclassification: platform\n"
                    "consistency-group: [svc, arch]\ntitle: E1\n")
        write_entry(self.root, "knowledge", "e2.md",
                    "id: e2\ntype: architecture\nclassification: platform\ntitle: E2\n")
        out = run_capturing(ix.cmd_audit, audit_args(self.root))
        self.assertIn("consistency-group field has the wrong type", out)

    def test_status_typo_flagged_unknown_but_list_status_silently_fixed(self):
        write_entry(self.root, "knowledge", "typo.md", "id: typo\ntype: architecture\nstatus: validatd\ntitle: T\n")
        write_entry(self.root, "knowledge", "listy.md", "id: listy\ntype: architecture\nstatus: [validated]\ntitle: L\n")
        out = run_capturing(ix.cmd_audit, audit_args(self.root))
        self.assertIn("Unknown status value", out)
        self.assertIn("typo", out)
        self.assertNotIn("listy", out.split("Unknown status value")[1].split("\n\n")[0])

    def test_duplicate_ids_detected(self):
        write_entry(self.root, "knowledge", "a.md", "id: dup\ntype: architecture\ntitle: A\n")
        write_entry(self.root, "knowledge", "b.md", "id: dup\ntype: architecture\ntitle: B\n")
        out = run_capturing(ix.cmd_audit, audit_args(self.root))
        self.assertIn("Duplicate ids (1)", out)
        self.assertIn("'dup' claimed by 2 files", out)

    def test_unlabeled_wip_raw_entry_flagged_but_labeled_and_production_ones_are_not(self):
        # Raw WIP quality standard (references/metadata-schema.md): epistemic labels are
        # mandatory on in-progress/experimental raw entries, and audit is the only backstop
        # since KVW never runs at the raw layer. Production raw entries are out of scope.
        write_entry(self.root, "raw", "wip-bad.md",
                    "id: wip-bad\nmaturity-stage: in-progress\nstatus: reviewed\ntitle: WIP no labels\n",
                    body="The new batch flow will use a queue. It is implemented already.\n")
        write_entry(self.root, "raw", "wip-good.md",
                    "id: wip-good\nmaturity-stage: experimental\nstatus: reviewed\ntitle: WIP labeled\n",
                    body="**Fact [JobManager.cs]:** the handler dispatches one request per run.\n")
        write_entry(self.root, "raw", "prod-plain.md",
                    "id: prod-plain\nmaturity-stage: production\nstatus: processed\ntitle: Prod scan\n",
                    body="Plain scan notes without any labels.\n")
        out = run_capturing(ix.cmd_audit, audit_args(self.root))
        section = out.split("Raw WIP entries with no epistemic labels")[1].split("\n\n")[0]
        self.assertIn("(1)", section.splitlines()[0])
        self.assertIn("wip-bad", section)
        self.assertNotIn("wip-good", section)
        self.assertNotIn("prod-plain", section)

    def test_bracketed_maturity_stage_no_longer_exempts_entry_from_wip_checks(self):
        # /scrutinize round 7, Finding 1: maturity-stage was the seventh scalar-enum field
        # never added to _normalize_entry(); `[in-progress]` made the `in (...)` gate False,
        # silently exempting the entry from the WIP TTL check AND the epistemic-label check.
        write_entry(self.root, "raw", "wip.md",
                    "id: wip\nmaturity-stage: [in-progress]\nstatus: reviewed\n"
                    "created: 2020-01-01\ntitle: WIP bracket typo\n",
                    body="Unlabeled claim about unreleased work.\n")
        out = run_capturing(ix.cmd_audit, audit_args(self.root))
        self.assertIn("maturity-stage field has the wrong type", out)
        ttl_section = out.split("WIP entries (in-progress/experimental) unchecked")[1].split("\n\n")[0]
        self.assertIn("wip", ttl_section)
        label_section = out.split("Raw WIP entries with no epistemic labels")[1].split("\n\n")[0]
        self.assertIn("wip", label_section)

    def test_empty_maturity_stage_says_so_instead_of_none_repr(self):
        # `maturity-stage:` with no value parses as [] and coerces to None; the unknown-value
        # report must tell the author the field is blank, not print "maturity-stage=None".
        write_entry(self.root, "raw", "wip.md",
                    "id: wip\nmaturity-stage:\nstatus: reviewed\ntitle: Empty stage\n")
        out = run_capturing(ix.cmd_audit, audit_args(self.root))
        section = out.split("Unknown maturity-stage value")[1].split("\n\n")[0]
        self.assertIn("maturity-stage is empty", section)
        self.assertNotIn("maturity-stage=None", section)

    def test_maturity_stage_enum_typo_flagged_unknown(self):
        write_entry(self.root, "raw", "wip.md",
                    "id: wip\nmaturity-stage: inprogres\nstatus: reviewed\n"
                    "created: 2020-01-01\ntitle: WIP enum typo\n")
        out = run_capturing(ix.cmd_audit, audit_args(self.root))
        section = out.split("Unknown maturity-stage value")[1].split("\n\n")[0]
        self.assertIn("wip", section)
        self.assertIn("'inprogres'", section)

    def test_ghost_entry_detected_when_indexed_file_deleted(self):
        write_entry(self.root, "knowledge", "gone.md", "id: gone\ntype: architecture\ntitle: Gone\n")
        run_capturing(ix.cmd_build, SimpleNamespace(root=str(self.root)))
        (self.root / ".knowledge" / "wiki" / "gone.md").unlink()
        out = run_capturing(ix.cmd_audit, audit_args(self.root))
        self.assertIn("Ghost entries", out)
        self.assertIn("gone", out)

    def test_search_marks_ghost_results_but_not_live_ones(self):
        # /scrutinize 2026-07-15, Finding 3: tooling.md tells the reader to treat search
        # results for ghost entries as unreliable, but only `audit` flagged ghosts -- a
        # title-rank search hit on a deleted file looked identical to a live one.
        write_entry(self.root, "knowledge", "gone.md", "id: gone\ntype: architecture\ntitle: Queue design\n")
        write_entry(self.root, "knowledge", "alive.md", "id: alive\ntype: architecture\ntitle: Queue retry policy\n")
        run_capturing(ix.cmd_build, SimpleNamespace(root=str(self.root)))
        (self.root / ".knowledge" / "wiki" / "gone.md").unlink()
        out = run_capturing(ix.cmd_search, SimpleNamespace(
            root=str(self.root), layer=None, type=None, status=None, tag=None, text="queue"))
        gone_line = next(l for l in out.splitlines() if " gone " in l)
        alive_line = next(l for l in out.splitlines() if " alive " in l)
        self.assertIn("GHOST", gone_line)
        self.assertNotIn("GHOST", alive_line)


class StaleIndexSecondLineOfDefenseTests(TempWorkspaceTestCase):
    """Simulates a _index.json written before ADR-0007 (raw malformed values, no
    _malformed_fields marker) -- exercises the read-site helpers as the documented
    second line of defense, per docs/adr/0007-*.md's Consequences section."""

    def _build_and_corrupt(self, mutate):
        write_entry(self.root, "knowledge", "e1.md", "id: e1\ntype: architecture\ntitle: E1\n")
        run_capturing(ix.cmd_build, SimpleNamespace(root=str(self.root)))
        idx_path = self.root / ".knowledge" / "_index.json"
        entries = json.loads(idx_path.read_text(encoding="utf-8"))
        mutate(entries[0])
        entries[0].pop("_malformed_fields", None)
        entries[0].pop("_malformed_raw", None)
        idx_path.write_text(json.dumps(entries, ensure_ascii=False), encoding="utf-8")

    def test_search_result_line_shows_scalar_not_list_repr(self):
        self._build_and_corrupt(lambda e: e.update(id=["e1"], type=["architecture"]))
        out = run_capturing(ix.cmd_search, search_args(self.root, text="e1"))
        self.assertIn("e1  architecture  status=", out)
        self.assertNotIn("['e1']", out)
        self.assertNotIn("['architecture']", out)

    def test_audit_duplicate_id_check_does_not_crash_on_stale_list_id(self):
        self._build_and_corrupt(lambda e: e.update(id=["e1"]))
        # Must not raise TypeError: unhashable type: 'list'
        run_capturing(ix.cmd_audit, audit_args(self.root))

    def test_audit_owner_check_still_fires_on_stale_list_access(self):
        self._build_and_corrupt(lambda e: e.update(access=["restricted"]))
        out = run_capturing(ix.cmd_audit, audit_args(self.root))
        self.assertIn("Restricted/confidential entries with no owner set (1)", out)

    def test_audit_unknown_status_check_does_not_crash_on_stale_list_status(self):
        # `not in valid` where valid is a set requires eid to be hashable -- a stale
        # list-typed status crashed the whole audit command (/scrutinize Finding 1),
        # taking every other check down with it, not just this one.
        self._build_and_corrupt(lambda e: e.update(status=["validated"]))
        run_capturing(ix.cmd_audit, audit_args(self.root))

    def test_deprecated_gap_with_stale_list_status_is_not_reported_as_open(self):
        # /scrutinize Finding 2: `e.get("status") != "deprecated"` is always True for a
        # list-typed status, so a genuinely closed gap resurfaced as "open" in both
        # cmd_gaps and cmd_maturity when reading a stale (pre-ADR-0007) index.
        write_entry(self.root, "knowledge", "gap1.md",
                    "id: gap1\ntype: knowledge-gap\nstatus: deprecated\ntitle: Closed gap\n")
        run_capturing(ix.cmd_build, SimpleNamespace(root=str(self.root)))
        idx_path = self.root / ".knowledge" / "_index.json"
        entries = json.loads(idx_path.read_text(encoding="utf-8"))
        entries[0]["status"] = ["deprecated"]
        entries[0].pop("_malformed_fields", None)
        entries[0].pop("_malformed_raw", None)
        idx_path.write_text(json.dumps(entries, ensure_ascii=False), encoding="utf-8")

        gaps_out = run_capturing(ix.cmd_gaps, SimpleNamespace(root=str(self.root), category=None))
        self.assertIn("No open knowledge gaps.", gaps_out)

        maturity_out = run_capturing(ix.cmd_maturity, SimpleNamespace(root=str(self.root)))
        self.assertIn("Open knowledge gaps: 0", maturity_out)

    def test_audit_consistency_group_counter_does_not_crash_on_stale_list_value(self):
        # /scrutinize round 4, Finding 1: _cg_key read raw e.get("consistency-group"); a
        # stale list value made Counter(k for k in cg_keys.values() if k) try to hash a
        # list, crashing cmd_audit entirely.
        write_entry(self.root, "knowledge", "e1.md",
                    "id: e1\ntype: architecture\nclassification: platform\n"
                    "consistency-group: svc-family\nstatus: validated\ntitle: E1\n")
        write_entry(self.root, "knowledge", "e2.md",
                    "id: e2\ntype: architecture\nclassification: platform\nstatus: validated\ntitle: E2\n")
        run_capturing(ix.cmd_build, SimpleNamespace(root=str(self.root)))
        idx_path = self.root / ".knowledge" / "_index.json"
        entries = json.loads(idx_path.read_text(encoding="utf-8"))
        for e in entries:
            if e.get("id") == "e1":
                e["consistency-group"] = ["svc-family", "extra"]
            e.pop("_malformed_fields", None)
            e.pop("_malformed_raw", None)
        idx_path.write_text(json.dumps(entries, ensure_ascii=False), encoding="utf-8")
        # Must not raise TypeError: unhashable type: 'list'
        run_capturing(ix.cmd_audit, audit_args(self.root))

    def test_search_status_filter_matches_despite_stale_list_status(self):
        # /scrutinize round 4, Finding 2: `e.get("status") != args.status` was always
        # true for a stale list-typed status, so `search --status validated` silently
        # returned "No matches." even though a validated entry existed.
        self._build_and_corrupt(lambda e: e.update(status=["validated"]))
        out = run_capturing(ix.cmd_search, search_args(self.root, status="validated"))
        self.assertIn("1 match(es).", out)

    def test_unprocessed_raw_entry_not_undercounted_with_stale_list_status(self):
        # /scrutinize round 4, Finding 3: `e.get("status") == "unprocessed"` was always
        # false for a stale list-typed status, silently undercounting audit's stale-raw
        # check and maturity's backlog ratio.
        write_entry(self.root, "raw", "r1.md",
                    "id: r1\nstatus: unprocessed\ncreated: 2020-01-01\ntitle: R1\n")
        run_capturing(ix.cmd_build, SimpleNamespace(root=str(self.root)))
        idx_path = self.root / ".knowledge" / "_index.json"
        entries = json.loads(idx_path.read_text(encoding="utf-8"))
        entries[0]["status"] = ["unprocessed"]
        entries[0].pop("_malformed_fields", None)
        entries[0].pop("_malformed_raw", None)
        idx_path.write_text(json.dumps(entries, ensure_ascii=False), encoding="utf-8")

        audit_out = run_capturing(ix.cmd_audit, audit_args(self.root))
        self.assertIn("Raw entries unprocessed for 30+ days (1)", audit_out)

        maturity_out = run_capturing(ix.cmd_maturity, SimpleNamespace(root=str(self.root)))
        self.assertIn("backlog 100.0%", maturity_out)

    def test_wip_checks_still_fire_with_stale_list_maturity_stage(self):
        # Stale-index variant of round 7's Finding 1: a pre-fix cache holding a raw list
        # maturity-stage must still be caught via load_entries() re-normalization -- by
        # BOTH consumers of the gate: the WIP TTL check and the epistemic-label check.
        write_entry(self.root, "raw", "wip.md",
                    "id: wip\nmaturity-stage: in-progress\nstatus: reviewed\n"
                    "created: 2020-01-01\ntitle: WIP\n",
                    body="Unlabeled claim.\n")
        run_capturing(ix.cmd_build, SimpleNamespace(root=str(self.root)))
        idx_path = self.root / ".knowledge" / "_index.json"
        entries = json.loads(idx_path.read_text(encoding="utf-8"))
        entries[0]["maturity-stage"] = ["in-progress"]
        entries[0].pop("_malformed_fields", None)
        entries[0].pop("_malformed_raw", None)
        idx_path.write_text(json.dumps(entries, ensure_ascii=False), encoding="utf-8")

        out = run_capturing(ix.cmd_audit, audit_args(self.root))
        ttl_section = out.split("WIP entries (in-progress/experimental) unchecked")[1].split("\n\n")[0]
        self.assertIn("wip", ttl_section)
        label_section = out.split("Raw WIP entries with no epistemic labels")[1].split("\n\n")[0]
        self.assertIn("wip", label_section)

    def test_broken_link_report_shows_scalar_source_id_not_list_repr(self):
        # /scrutinize Finding 3: broken_links stored raw e.get("id", e.get("path")) --
        # a stale list-typed id printed as "[['e1']] in ['e1']" instead of "[[target]] in e1".
        write_entry(self.root, "knowledge", "e1.md", "id: e1\ntype: architecture\ntitle: E1\n",
                    body="See [[nonexistent-target]] for details.\n")
        run_capturing(ix.cmd_build, SimpleNamespace(root=str(self.root)))
        idx_path = self.root / ".knowledge" / "_index.json"
        entries = json.loads(idx_path.read_text(encoding="utf-8"))
        entries[0]["id"] = ["e1"]
        entries[0].pop("_malformed_fields", None)
        entries[0].pop("_malformed_raw", None)
        idx_path.write_text(json.dumps(entries, ensure_ascii=False), encoding="utf-8")

        out = run_capturing(ix.cmd_audit, audit_args(self.root))
        self.assertIn("[[nonexistent-target]] in e1", out)
        # Since load_entries() (ADR-0009) re-normalizes cached entries, this stale list-typed
        # id is now also correctly re-flagged as malformed -- that report intentionally shows
        # the raw value for diagnosis, so only the broken-links line itself must stay scalar.
        broken_links_section = out.split("Broken wiki links")[1]
        self.assertNotIn("['e1']", broken_links_section)

    def test_gaps_and_handovers_display_show_scalar_not_list_repr(self):
        write_entry(self.root, "knowledge", "gap1.md",
                    "id: gap1\ntype: knowledge-gap\nstatus: draft\ntitle: Open gap\n")
        write_entry(self.root, "knowledge", "ho1.md",
                    "id: ho1\ntype: handover\nstatus: draft\ntitle: Open handover\n")
        run_capturing(ix.cmd_build, SimpleNamespace(root=str(self.root)))
        idx_path = self.root / ".knowledge" / "_index.json"
        entries = json.loads(idx_path.read_text(encoding="utf-8"))
        for e in entries:
            e["id"] = [e["id"]]
            e["status"] = [e["status"]]
            e.pop("_malformed_fields", None)
            e.pop("_malformed_raw", None)
        idx_path.write_text(json.dumps(entries, ensure_ascii=False), encoding="utf-8")

        gaps_out = run_capturing(ix.cmd_gaps, SimpleNamespace(root=str(self.root), category=None))
        self.assertIn("gap1  status=draft", gaps_out)
        self.assertNotIn("['gap1']", gaps_out)

        handovers_out = run_capturing(ix.cmd_handovers, SimpleNamespace(root=str(self.root)))
        self.assertIn("ho1  status=draft", handovers_out)
        self.assertNotIn("['ho1']", handovers_out)


class FreshnessWipNudgeTests(TempWorkspaceTestCase):
    """_report_wip_entries is the second consumer of the maturity-stage gate (shared by both
    freshness paths); until now it was only ever verified by hand, so a future edit that
    bypasses the normalization helpers would regress silently."""

    def test_nudge_lists_wip_entries_including_bracket_typo(self):
        write_entry(self.root, "raw", "wip.md",
                    "id: wip\nmaturity-stage: [in-progress]\nstatus: reviewed\ntitle: WIP entry\n")
        write_entry(self.root, "raw", "prod.md",
                    "id: prod\nmaturity-stage: production\nstatus: processed\ntitle: Shipped entry\n")
        out = run_capturing(ix._report_wip_entries, self.root)
        self.assertIn("1 WIP entry(ies) on file", out)
        self.assertIn("wip", out)
        self.assertNotIn("prod:", out)
        self.assertIn("Do not auto-promote", out)

    def test_nudge_is_silent_when_no_wip_entries_exist(self):
        write_entry(self.root, "raw", "prod.md",
                    "id: prod\nmaturity-stage: production\nstatus: processed\ntitle: Shipped entry\n")
        out = run_capturing(ix._report_wip_entries, self.root)
        self.assertEqual(out, "")


class SearchFilterTests(TempWorkspaceTestCase):
    def test_tag_filter_is_exact_match_not_substring(self):
        # Historical bug: tags: foo (string, not list) matched --tag o via substring
        # containment instead of failing as a non-match.
        write_entry(self.root, "knowledge", "e1.md", "id: e1\ntype: architecture\ntags: foo\ntitle: E1\n")
        out = run_capturing(ix.cmd_search, search_args(self.root, tag="o"))
        self.assertIn("No matches.", out)
        out = run_capturing(ix.cmd_search, search_args(self.root, tag="foo"))
        self.assertIn("1 match(es).", out)

    def test_type_filter_matches_despite_malformed_type_list(self):
        write_entry(self.root, "knowledge", "e1.md", "id: e1\ntype: [knowledge-gap]\ntitle: E1\n")
        out = run_capturing(ix.cmd_search, search_args(self.root, type="knowledge-gap"))
        self.assertIn("1 match(es).", out)


class GapsAndMaturityTests(TempWorkspaceTestCase):
    def test_gap_with_malformed_type_is_not_invisible(self):
        write_entry(self.root, "knowledge", "gap1.md", "id: gap1\ntype: [knowledge-gap]\ntitle: Gap\n")
        out = run_capturing(ix.cmd_gaps, SimpleNamespace(root=str(self.root), category=None))
        self.assertIn("gap1", out)
        self.assertNotIn("No open knowledge gaps.", out)

    def test_maturity_does_not_crash_on_malformed_status_and_self_check_warns(self):
        write_entry(self.root, "knowledge", "e1.md", "id: e1\ntype: architecture\nstatus: validatd\ntitle: E1\n")
        out = run_capturing(ix.cmd_maturity, SimpleNamespace(root=str(self.root)))
        self.assertIn("WARNING: the breakdown above only accounts for", out)

    def test_maturity_counts_sum_cleanly_when_all_statuses_known(self):
        write_entry(self.root, "knowledge", "e1.md", "id: e1\ntype: architecture\nstatus: validated\ntitle: E1\n")
        out = run_capturing(ix.cmd_maturity, SimpleNamespace(root=str(self.root)))
        self.assertNotIn("WARNING: the breakdown", out)

    def _ratio_line(self, out):
        return next(l for l in out.splitlines() if "Validated-or-trusted" in l)

    def test_ratio_excludes_born_validated_bookkeeping_types(self):
        # Pipeline-generated bookkeeping entries are born `validated` without a KVW pass
        # (schema-documented exception); before the meta exclusion this KB scored 50%
        # despite zero content entries having passed the gate.
        write_entry(self.root, "knowledge", "e1.md", "id: e1\ntype: architecture\nstatus: draft\ntitle: E1\n")
        write_entry(self.root, "knowledge", "cs.md", "id: cs\ntype: chunking-strategy\nstatus: validated\ntitle: CS\n")
        line = self._ratio_line(run_capturing(ix.cmd_maturity, SimpleNamespace(root=str(self.root))))
        self.assertIn("0.0%", line)
        # Absolute content count is Step B's trigger input (>=10% growth) -- must be printed.
        self.assertIn("0 of 1 content entries", line)
        self.assertIn("1 meta/bookkeeping excluded", line)

    def test_ratio_excludes_classification_meta_self_documentation(self):
        # kb-knowly-* self-documentation entries carry a content type (process/reference)
        # but classification includes `meta` -- excluded by classification, not type.
        write_entry(self.root, "knowledge", "e1.md", "id: e1\ntype: architecture\nstatus: draft\ntitle: E1\n")
        write_entry(self.root, "knowledge", "kn.md",
                    "id: kb-knowly\ntype: reference\nstatus: validated\nclassification: [km, meta]\ntitle: Knowly\n")
        line = self._ratio_line(run_capturing(ix.cmd_maturity, SimpleNamespace(root=str(self.root))))
        self.assertIn("0.0%", line)

    def test_level_3_gate_matches_maturity_model_table(self):
        # The snapshot cites synthesis-playbook's KM Maturity Model table as its level
        # definitions; the gates previously used softer, undocumented thresholds (L3 was
        # ratio>=30 with no chunking-strategy requirement -- this KB would have scored 3).
        for i in range(5):
            write_entry(self.root, "knowledge", f"e{i}.md",
                        f"id: e{i}\ntype: architecture\nstatus: validated\ntitle: E{i}\nsources: [raw-x]\n")
        out = run_capturing(ix.cmd_maturity, SimpleNamespace(root=str(self.root)))
        self.assertIn("level: 2/5", out)  # ratio/connectivity pass, chunking-strategy missing
        write_entry(self.root, "knowledge", "cs.md",
                    "id: cs\ntype: chunking-strategy\nstatus: validated\ntitle: CS\n")
        out = run_capturing(ix.cmd_maturity, SimpleNamespace(root=str(self.root)))
        self.assertIn("level: 3/5", out)

    def test_connectivity_uses_content_population_not_whole_kb(self):
        # Old denominator was all knowledge entries: the unlinked deprecated entry and the
        # unlinked bookkeeping entry here dragged connectivity to 66.7%, failing the L3
        # >=75% gate while every active content entry was fully linked.
        for i in range(4):
            write_entry(self.root, "knowledge", f"e{i}.md",
                        f"id: e{i}\ntype: architecture\nstatus: validated\ntitle: E{i}\nsources: [raw-x]\n")
        write_entry(self.root, "knowledge", "old.md",
                    "id: old\ntype: architecture\nstatus: deprecated\ntitle: Old\n")
        write_entry(self.root, "knowledge", "cs.md",
                    "id: cs\ntype: chunking-strategy\nstatus: validated\ntitle: CS\n")
        out = run_capturing(ix.cmd_maturity, SimpleNamespace(root=str(self.root)))
        line = next(l for l in out.splitlines() if "Connectivity" in l)
        self.assertIn("100.0%", line)
        self.assertIn("level: 3/5", out)

    def test_level_5_trusted_gate_counts_content_entries_only(self):
        # A KB whose only trusted entry is pipeline bookkeeping has not demonstrated the
        # human trusted-promotion practice Level 5 certifies -- it must stall at 4.
        for i in range(5):
            write_entry(self.root, "knowledge", f"e{i}.md",
                        f"id: e{i}\ntype: architecture\nstatus: validated\ntitle: E{i}\nsources: [raw-x]\n")
        write_entry(self.root, "knowledge", "cs.md",
                    "id: cs\ntype: chunking-strategy\nstatus: validated\ntitle: CS\n")
        write_entry(self.root, "knowledge", "ma.md",
                    "id: ma\ntype: maturity-assessment\nstatus: validated\ntitle: MA\n")
        write_entry(self.root, "knowledge", "fs.md",
                    "id: fs\ntype: feedback-signal\nstatus: validated\ntitle: FS\n")
        write_entry(self.root, "knowledge", "dc.md",
                    "id: dc\ntype: dissemination-channel\nstatus: trusted\ntitle: DC\n")
        for i in range(3):
            write_entry(self.root, "knowledge", f"g{i}.md",
                        f"id: g{i}\ntype: knowledge-gap\nstatus: deprecated\ntitle: G{i}\n")
        out = run_capturing(ix.cmd_maturity, SimpleNamespace(root=str(self.root)))
        self.assertIn("level: 4/5", out)
        write_entry(self.root, "knowledge", "e0.md",
                    "id: e0\ntype: architecture\nstatus: trusted\ntitle: E0\nsources: [raw-x]\n")
        out = run_capturing(ix.cmd_maturity, SimpleNamespace(root=str(self.root)))
        self.assertIn("level: 5/5", out)

    def test_open_gap_at_draft_does_not_deflate_content_ratio(self):
        # knowledge-gap overloads `draft` to mean "open"; an open gap must not count
        # against content quality (1 validated content entry -> 100%, not 50%).
        write_entry(self.root, "knowledge", "e1.md", "id: e1\ntype: architecture\nstatus: validated\ntitle: E1\n")
        write_entry(self.root, "knowledge", "gap1.md", "id: gap1\ntype: knowledge-gap\nstatus: draft\ntitle: Gap\n")
        line = self._ratio_line(run_capturing(ix.cmd_maturity, SimpleNamespace(root=str(self.root))))
        self.assertIn("100.0%", line)


def log_args(root, event, q, **overrides):
    defaults = dict(root=str(root), event=event, q=q, result=None, entries=None, gap=None)
    defaults.update(overrides)
    return SimpleNamespace(**defaults)


class UsagePipelineTests(TempWorkspaceTestCase):
    """cmd_log writes the usage events; cmd_usage computes the four usage signals SKILL.md
    mandates in every maturity assessment -- until round 11 this was the only subsystem in
    index.py with zero test coverage, and it held two live defects (a crash on "ts": null
    and silently unbucketed retrievals)."""

    def setUp(self):
        super().setUp()
        (self.root / ".knowledge").mkdir()

    def _log_path(self):
        return self.root / ".knowledge" / "usage-log.jsonl"

    def test_strict_hit_rate_never_counts_partials_as_hits(self):
        run_capturing(ix.cmd_log, log_args(self.root, "retrieval", "q1", result="hit", entries="kb-a"))
        run_capturing(ix.cmd_log, log_args(self.root, "retrieval", "q2", result="partial", entries="kb-a,kb-b"))
        run_capturing(ix.cmd_log, log_args(self.root, "retrieval", "q3", result="miss", gap="kb-gap-x"))
        out = run_capturing(ix.cmd_usage, SimpleNamespace(root=str(self.root)))
        self.assertIn("Hit rate (strict, partials excluded): 1/3 = 33%", out)
        self.assertIn("Partial: 1  Miss: 1", out)
        self.assertNotIn("WARNING: only", out)  # all three bucketed -- self-check silent

    def test_log_retrieval_without_result_refuses_and_writes_nothing(self):
        with self.assertRaises(SystemExit):
            run_capturing(ix.cmd_log, log_args(self.root, "retrieval", "no result given"))
        self.assertFalse(self._log_path().exists())

    def test_log_update_request_carries_no_result_and_is_counted_separately(self):
        run_capturing(ix.cmd_log, log_args(self.root, "update-request", "please update"))
        ev = json.loads(self._log_path().read_text(encoding="utf-8").strip())
        self.assertEqual(ev["type"], "update-request")
        self.assertNotIn("result", ev)
        out = run_capturing(ix.cmd_usage, SimpleNamespace(root=str(self.root)))
        self.assertIn("Retrieval events: 0", out)
        self.assertIn("Manual update-request events: 1", out)

    def test_usage_warns_when_results_are_missing_or_outside_enum(self):
        # /scrutinize round 11, Finding 2: hand-written lines with no `result` (or a typo
        # like "partail") counted toward the hit-rate denominator while appearing in no
        # bucket, with nothing signalling the breakdown didn't sum.
        self._log_path().write_text(
            '{"ts": "2026-07-01T10:00:00+07:00", "type": "retrieval", "q": "ok", "result": "hit"}\n'
            '{"ts": "2026-07-01T11:00:00+07:00", "type": "retrieval", "q": "forgot result"}\n'
            '{"ts": "2026-07-01T12:00:00+07:00", "type": "retrieval", "q": "typo", "result": "partail"}\n',
            encoding="utf-8")
        out = run_capturing(ix.cmd_usage, SimpleNamespace(root=str(self.root)))
        self.assertIn("WARNING: only 1 of 3 retrieval events have a valid result", out)

    def test_usage_survives_null_timestamp_on_a_miss(self):
        # /scrutinize round 11, Finding 1: "ts": null crashed the whole command with
        # TypeError (key present, so .get's default never applied) halfway through output.
        self._log_path().write_text(
            '{"ts": null, "type": "retrieval", "q": "null ts miss", "result": "miss"}\n',
            encoding="utf-8")
        out = run_capturing(ix.cmd_usage, SimpleNamespace(root=str(self.root)))
        self.assertIn("?  null ts miss", out)

    def test_usage_skips_malformed_json_lines_with_a_warning(self):
        self._log_path().write_text(
            '{"ts": "2026-07-01T10:00:00+07:00", "type": "retrieval", "q": "ok", "result": "hit"}\n'
            "this is not json\n",
            encoding="utf-8")
        out = run_capturing(ix.cmd_usage, SimpleNamespace(root=str(self.root)))
        self.assertIn("Retrieval events: 1", out)
        self.assertIn("1 malformed line(s) skipped", out)


if __name__ == "__main__":
    unittest.main()
