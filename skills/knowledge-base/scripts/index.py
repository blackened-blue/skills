#!/usr/bin/env python3
"""Builds and queries a metadata index over .knowledge/raw/ and .knowledge/wiki/.

No third-party dependencies (no PyYAML) so this runs anywhere Python 3 runs.
The frontmatter parser only supports the flat scalar/list/dict-list shapes
used by this skill's schema -- it is not a general YAML parser.

Connections between entries are expressed as [[wiki links]] in note bodies,
not as a YAML `links:` field. This script extracts those links for connectivity
metrics and orphan detection.
"""
import argparse
import fnmatch
import hashlib
import json
import os
import re
import sys
from collections import Counter, defaultdict
from datetime import date, datetime
from pathlib import Path

# Entry titles may contain non-ASCII characters; Windows consoles often default
# to a legacy codepage (cp1252) that can't print them, crashing every command.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

LAYER_DIRS = {"raw": ".knowledge/raw", "knowledge": ".knowledge/wiki"}

# Directories that never contain capturable source material; skipped by `freshness`.
FRESHNESS_SKIP_DIRS = {
    ".git", ".knowledge", ".claude", "node_modules", ".next", "bin", "obj",
    "dist", "build", "__pycache__", ".venv", "venv", ".turbo", "coverage",
}
WIKILINK_RE = re.compile(r'\[\[([^\|\]]+)')

# Files whose *content* is a version marker for the workspace; content-hashed in the
# manifest so a copy that preserves mtimes still registers as drift (ADR-0001).
SENTINEL_PATTERNS = ["package.json", "*.sln", "appsettings.json", "*.csproj"]


def walk_workspace(root: Path):
    """Yield workspace source files, honoring FRESHNESS_SKIP_DIRS and dot-dirs."""
    stack = [root]
    while stack:
        d = stack.pop()
        try:
            for child in d.iterdir():
                if child.is_dir():
                    if child.name not in FRESHNESS_SKIP_DIRS and not child.name.startswith("."):
                        stack.append(child)
                elif child.is_file():
                    yield child
        except OSError:
            continue


def build_manifest(root: Path) -> dict:
    """Snapshot of the source scope: per-file size/mtime, top-level dirs, sentinel hashes."""
    files, sentinels = {}, {}
    for f in walk_workspace(root):
        rel = str(f.relative_to(root))
        try:
            st = f.stat()
        except OSError:
            continue
        files[rel] = [st.st_size, int(st.st_mtime)]
        if any(fnmatch.fnmatch(f.name, p) for p in SENTINEL_PATTERNS):
            try:
                sentinels[rel] = hashlib.sha256(f.read_bytes()).hexdigest()
            except OSError:
                pass
    dirs = sorted(c.name for c in root.iterdir()
                  if c.is_dir() and c.name not in FRESHNESS_SKIP_DIRS and not c.name.startswith("."))
    return {
        "generated": datetime.now().astimezone().isoformat(timespec="seconds"),
        "dirs": dirs,
        "files": files,
        "sentinels": sentinels,
    }


def parse_frontmatter(text):
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", text, re.DOTALL)
    if not m:
        return None, text
    raw, body = m.group(1), m.group(2)
    meta = {}
    current_list_key = None
    for line in raw.split("\n"):
        if not line.strip():
            continue
        list_item = re.match(r"^\s+-\s+(.*)$", line)
        if list_item and current_list_key:
            item = list_item.group(1).strip()
            dict_item = re.match(r"^\{(.*)\}$", item)
            if dict_item:
                d = {}
                for pair in dict_item.group(1).split(","):
                    if ":" in pair:
                        k, v = pair.split(":", 1)
                        d[k.strip()] = v.strip().strip('"\'')
                meta[current_list_key].append(d)
            else:
                meta[current_list_key].append(item.strip('"\''))
            continue
        kv = re.match(r"^([A-Za-z_][A-Za-z0-9_-]*):\s*(.*)$", line)
        if not kv:
            continue
        key, val = kv.group(1), kv.group(2).strip()
        if val == "":
            meta[key] = []
            current_list_key = key
            continue
        current_list_key = None
        if val.startswith("[") and val.endswith("]"):
            inner = val[1:-1].strip()
            meta[key] = [v.strip().strip('"\'') for v in inner.split(",")] if inner else []
        else:
            meta[key] = val.strip('"\'')
    return meta, body


def extract_wikilinks(body: str) -> list:
    """Extract [[wikilink]] targets, skipping fenced code blocks and inline code spans."""
    body = re.sub(r'```[\s\S]*?```', '', body)   # strip fenced blocks
    body = re.sub(r'`[^`\n]+`', '', body)         # strip inline code spans
    return [m.strip() for m in WIKILINK_RE.findall(body)]


def _tags_list(e) -> list:
    """Normalize an entry's `tags` field to a list. The frontmatter parser turns an
    unbracketed scalar (a common typo -- `tags: foo` instead of `tags: [foo]`) into a
    plain string, and Python's `in`/`join` silently treat a string as a sequence of
    characters rather than a sequence of one tag -- exact-match filters degrade into
    substring matches and display output shows one character per column."""
    tags = e.get("tags") or []
    if isinstance(tags, str):
        return [tags]
    return tags


def _scalarize(value):
    """Normalize a value that's meant to be a single scalar (id/type/access/consistency-group)
    but the frontmatter parser will happily return as a list if the author forgot brackets are
    for multi-value fields only. Returns (value, was_malformed). This exists because these scalar
    fields get used as dict/set keys and in `==`/`in` comparisons throughout this file -- a raw
    list is unhashable (crashes any dict/set/Counter use) and never `==` a string (silently fails
    every comparison instead). Every call site should surface `was_malformed`, not just coerce
    silently -- a wrong-type scalar is itself a fact worth telling the human about."""
    if value is None or isinstance(value, str):
        return value, False
    if isinstance(value, list):
        return (value[0] if value else None), True
    return str(value), True


def _access_value(e):
    """Normalize `access` (public|internal|restricted|confidential). `access` gates a compliance
    check (restricted/confidential entries must have an owner) via `in (...)`, and a malformed
    value silently never matches -- worse for a governance field than a cosmetic one like tags."""
    return _scalarize(e.get("access"))


def _type_value(e):
    """Normalize `type`. Used as a dict/set key in several places (SINGLETON_TYPES membership,
    class_type_groups, type_counts) -- a list value crashes all of them (unhashable), and in the
    plain `==` comparisons elsewhere (gaps/handovers/chunking-strategy detection) it silently
    never matches, making that entry invisible to the exact feature its type is supposed to grant
    it access to."""
    return _scalarize(e.get("type"))


def _id_value(e):
    """Normalize `id`. Used as a dict/set key (all_ids for broken-link detection, ids_to_entries
    for duplicate-id detection) -- same unhashable-list crash risk as type, even though `id` has
    never been documented as a list-shaped field the way classification/domain/tags are."""
    return _scalarize(e.get("id"))


def _status_value(e):
    """Normalize `status`'s TYPE only (list -> scalar) -- deliberately does not validate against
    the known status enum (draft/reviewed/validated/trusted/deprecated, or unprocessed/reviewed/
    processed for raw). A type mismatch (`status: [validated]`) has one unambiguous fix, so it's
    coerced here like the other fields. A typo (`status: validatd`) is already a valid string with
    no ambiguity-free auto-fix -- that stays a job for cmd_audit's enum-membership check, not this
    ingestion-boundary normalizer."""
    return _scalarize(e.get("status"))


def _maturity_stage_value(e):
    """Normalize `maturity-stage`'s TYPE only (list -> scalar), like _status_value. This field
    gates the entire WIP machinery -- audit's TTL promotion check, the epistemic-label check,
    and freshness's WIP-promotion nudge all compare it with `in ("in-progress", "experimental")`
    -- so a bracket typo (`maturity-stage: [in-progress]`) silently exempted an entry from every
    one of them at once. Enum typos (`inprogres`) stay cmd_audit's job, mirroring status."""
    return _scalarize(e.get("maturity-stage"))


def _consistency_group_value(e):
    """Normalize `consistency-group`. Unlike the other scalar fields, a malformed list is joined
    with commas rather than truncated to its first element -- `[per-service, architecture]` was
    presumably meant as one compound group name, not a signal to silently drop everything after
    the first word."""
    cg = e.get("consistency-group")
    if cg is None or cg == "":
        return None, False
    if isinstance(cg, str):
        return cg, False
    if isinstance(cg, list):
        return (",".join(str(x) for x in cg) if cg else None), True
    return str(cg), True


def _normalize_entry(meta):
    """Coerce id/type/access/status/consistency-group/tags to their intended scalar/list
    shape (ADR-0007/0009). A malformed value -- a list where a single string was meant, a
    common mistake given neighboring fields like classification/tags are genuinely
    list-typed -- can't crash or silently defeat a dict-key lookup or `==`/`in` comparison
    anywhere downstream, including future call sites that don't yet exist. `_malformed_fields`
    records which ones needed coercion so `audit` can still surface them -- normalizing here
    must not make those entries invisible to that check. Called from both `collect()` (fresh
    parse) and `load_entries()` (cached `_index.json`, possibly written before this function
    existed) so every entry any command sees has been through the same coercion exactly once."""
    malformed_fields = []
    malformed_raw = {}
    for field, normalizer in (
        ("id", _id_value), ("type", _type_value), ("access", _access_value),
        ("status", _status_value), ("consistency-group", _consistency_group_value),
        ("maturity-stage", _maturity_stage_value),
    ):
        if field not in meta:
            continue
        value, was_malformed = normalizer(meta)
        if was_malformed:
            malformed_fields.append(field)
            malformed_raw[field] = meta[field]  # keep the original for diagnostics
        meta[field] = value
    tags_before = meta.get("tags")
    meta["tags"] = _tags_list(meta)
    if isinstance(tags_before, str):
        malformed_fields.append("tags")
        malformed_raw["tags"] = tags_before
    if malformed_fields:
        meta["_malformed_fields"] = malformed_fields
        meta["_malformed_raw"] = malformed_raw
    return meta


def collect(root: Path):
    entries = []
    for layer, dirname in LAYER_DIRS.items():
        d = root / dirname
        if not d.exists():
            continue
        for f in sorted(d.glob("*.md")):
            try:
                text = f.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                # One mis-encoded file (e.g. Thai text saved as cp874) must not take down
                # build/search/audit for the whole KB -- and the raw UnicodeDecodeError
                # names a byte offset, not the file. Same warning-entry pattern as
                # missing frontmatter: build completes, audit names the file.
                entries.append({
                    "path": str(f.relative_to(root)),
                    "layer": layer,
                    "id": None,
                    "warning": "not valid UTF-8 (re-save the file as UTF-8)",
                })
                continue
            meta, body = parse_frontmatter(text)
            if meta is None:
                entries.append({
                    "path": str(f.relative_to(root)),
                    "layer": layer,
                    "id": None,
                    "warning": "missing frontmatter",
                })
                continue
            meta["path"] = str(f.relative_to(root))
            meta.setdefault("layer", layer)
            meta["_body_excerpt"] = body.strip()[:800]
            meta["_wikilinks"] = extract_wikilinks(body)
            _normalize_entry(meta)
            # Derive provenance from sources field (overrides any hand-written value)
            if layer == "knowledge":
                sources = meta.get("sources") or []
                if not sources or sources == "external" or sources == ["external"]:
                    meta["provenance"] = "external"
                elif isinstance(sources, list) and any(
                    s != "external" for s in sources
                ) and any(s == "external" for s in sources):
                    meta["provenance"] = "mixed"
                else:
                    meta["provenance"] = "workspace"
            entries.append(meta)
    return entries


def load_entries(root: Path):
    """The single read boundary every command uses instead of its own
    `json.loads(index_path.read_text()) if index_path.exists() else collect(root)` (ADR-0009).
    Re-runs `_normalize_entry()` over whatever the cache contains -- a `_index.json` written
    before this normalization existed still gets coerced and its malformed fields still get
    flagged, so no command has to reason about which build version wrote the file it's reading."""
    index_path = root / ".knowledge" / "_index.json"
    if not index_path.exists():
        return collect(root)
    try:
        entries = json.loads(index_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        entries = None
    if not isinstance(entries, list) or not all(isinstance(e, dict) for e in entries):
        # The cache is derived state; the .md files are the truth. A truncated index
        # (build killed mid-write, full disk) or one that parses but isn't the expected
        # shape -- wrong top-level type, or a list holding non-dict elements (hand-edited,
        # overwritten by another tool) -- must not take down, or silently empty out, every
        # read command: fall back to the same path used when no index exists. Anything
        # deeper (wrong field types inside a dict) is _normalize_entry's job. Ghost
        # detection is skipped for this run, correctly: a corrupt index can't be trusted.
        print("NOTE: .knowledge/_index.json is corrupt -- reading source files directly "
              "this run; run `index.py build` to rewrite the cache.")
        return collect(root)
    for e in entries:
        if not e.get("warning"):
            _normalize_entry(e)
    return entries


def _write_atomic(path: Path, text: str):
    """Write via a sibling temp file + os.replace (atomic on Windows and POSIX). A build
    killed mid-write then leaves the previous cache intact instead of a truncated one --
    the corrupt-index scenario load_entries() now survives, but better never to create it."""
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, path)


def cmd_build(args):
    root = Path(args.root).resolve()
    # Same friendly guard as cmd_freshness/cmd_log -- `build` is usually the first command
    # anyone runs, and a raw FileNotFoundError from writing _index.json into a missing
    # directory is a poor first impression. Not auto-created: the bootstrap protocol has
    # the human approve source scope before anything writes into .knowledge/.
    if not (root / ".knowledge").exists():
        print("No .knowledge/ directory here — nothing to index. Create the KB first "
              "(the skill's initial-KB protocol), then run `build`.")
        return
    entries = collect(root)
    out_path = root / ".knowledge" / "_index.json"
    _write_atomic(out_path, json.dumps(entries, indent=2, ensure_ascii=False))
    missing = [e for e in entries if e.get("warning")]
    print(f"Indexed {len(entries)} files -> {out_path}")
    # Manifest write is part of capture completion (ADR-0001): a build after capture
    # re-baselines freshness so the next diff reports only genuinely new drift.
    manifest = build_manifest(root)
    manifest_path = root / ".knowledge" / "_manifest.json"
    _write_atomic(manifest_path, json.dumps(manifest, ensure_ascii=False))
    print(f"Manifest: {len(manifest['files'])} files, {len(manifest['sentinels'])} sentinels -> {manifest_path}")
    if missing:
        print(f"WARNING: {len(missing)} file(s) could not be fully indexed:")
        for e in missing:
            print(f"  - {e['path']}: {e.get('warning', '?')}")


def cmd_search(args):
    root = Path(args.root).resolve()
    entries = load_entries(root)

    def field_filters_pass(e):
        if args.layer and e.get("layer") != args.layer:
            return False
        if args.type and _type_value(e)[0] != args.type:
            return False
        if args.status and _status_value(e)[0] != args.status:
            return False
        if args.tag:
            if args.tag not in _tags_list(e):
                return False
        return True

    # Full-text ranking (ADR-0002): title/id > tags/description > body. The body is
    # read from disk at query time — at this KB scale a full scan is sub-second, and
    # there is no stored text index to go stale. Switch to an inverted index only
    # when the KB grows to thousands of entries.
    def rank_and_snippet(e):
        if not args.text:
            return 0, None
        needle = args.text.lower()
        if needle in str(e.get("title", "")).lower() or needle in str(e.get("id", "")).lower():
            return 0, None
        meta_hay = " ".join([" ".join(_tags_list(e)), str(e.get("description", ""))]).lower()
        if needle in meta_hay:
            return 1, None
        path = root / e.get("path", "")
        try:
            body = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            body = str(e.get("_body_excerpt", ""))
        for line in body.splitlines():
            if needle in line.lower():
                return 2, line.strip()[:160]
        return -1, None

    results = []
    for e in entries:
        if not field_filters_pass(e):
            continue
        rank, snippet = rank_and_snippet(e)
        if rank < 0:
            continue
        results.append((rank, snippet, e))
    if not results:
        print("No matches.")
        return
    results.sort(key=lambda r: (r[0], str(r[2].get("id") or "")))
    for rank, snippet, e in results:
        wikilinks = e.get("_wikilinks") or []
        eid = _id_value(e)[0] or "(no id)"
        etype = _type_value(e)[0] or ""
        estatus = _status_value(e)[0] or ""
        # Ghost marker: audit is not the only place ghosts matter -- a search hit whose file
        # is gone is answering from the cached 800-char excerpt, and tooling.md tells the
        # reader to treat such results as unreliable. Without this marker, only someone who
        # happened to run `audit` first would know (title/tag-rank hits never read the file,
        # so the body-scan fallback alone can't surface it).
        ghost = "  [GHOST -- file missing on disk, cached metadata only; see audit]" \
            if e.get("path") and not (root / e["path"]).exists() else ""
        print(f"[{e.get('layer','?')}] {eid}  {etype}  status={estatus}{ghost}")
        print(f"    {e.get('title','')}")
        print(f"    {e.get('path','')}")
        if e.get("tags"):
            print(f"    tags: {', '.join(_tags_list(e))}")
        if wikilinks:
            print(f"    links: {', '.join(wikilinks[:5])}{'...' if len(wikilinks) > 5 else ''}")
        if snippet:
            print(f"    match: {snippet}")
        print()
    print(f"{len(results)} match(es).")


def _parse_date(val):
    try:
        return datetime.strptime(val, "%Y-%m-%d").date()
    except (TypeError, ValueError):
        return None


def cmd_audit(args):
    """Lifecycle health check: surfaces candidates for review/pruning, not auto-deletion."""
    root = Path(args.root).resolve()
    index_path = root / ".knowledge" / "_index.json"
    entries = load_entries(root)
    today = date.today()

    # Ghost entries: the cached index still lists a path whose file is gone -- e.g. someone
    # deleted a .md directly (rm, a git operation) without running `build` afterward. Only
    # meaningful when reading the cache; a fresh collect(root) can't contain ghosts by definition.
    ghosts = []
    if index_path.exists():
        for e in entries:
            p = e.get("path")
            if p and not (root / p).exists():
                ghosts.append(e)

    # Unknown status values (references/metadata-schema.md): every `==`/`!=` comparison against
    # `status` elsewhere in this file (validated/trusted/draft/deprecated/unprocessed/etc.) is an
    # exact string match. A value outside the known enum -- a typo (`validatd`) or a wrong type
    # (`status: [validated]`) -- silently fails every comparison at once: the entry falls out of
    # every status bucket while still counting toward the total, so the printed breakdown quietly
    # stops summing to the total. No crash, no error -- just numbers that don't add up.
    RAW_STATUSES = {"unprocessed", "reviewed", "processed"}
    KNOWLEDGE_STATUSES = {"draft", "reviewed", "validated", "trusted", "deprecated"}
    unknown_status = []
    for e in entries:
        if e.get("warning"):
            continue
        valid = RAW_STATUSES if e.get("layer") == "raw" else KNOWLEDGE_STATUSES
        if _status_value(e)[0] not in valid:
            unknown_status.append(e)

    # Unknown maturity-stage values: same failure shape as status typos, but the blast radius is
    # the WIP machinery -- a typo (`inprogres`) silently exempts the entry from the TTL promotion
    # check, the epistemic-label check, and freshness's WIP nudge, i.e. exactly the entries that
    # most need watching. Only entries that carry the field are checked; absent is legitimate.
    MATURITY_STAGES = {"production", "staging", "in-progress", "experimental",
                       "deprecated", "historical", "unknown"}
    unknown_maturity = []
    for e in entries:
        if e.get("warning") or "maturity-stage" not in e:
            continue
        if _maturity_stage_value(e)[0] not in MATURITY_STAGES:
            unknown_maturity.append(e)

    # Duplicate ids: two files accidentally claiming the same `id` (typo, copy-paste of an
    # existing entry's frontmatter). Silent and severe -- [[wikilinks]] resolve by id alone, so a
    # collision makes every link to that id ambiguous with no error anywhere in the pipeline.
    # Normalization now happens once at ingestion (collect()); a malformed field's *type* is
    # already coerced by the time entries reach this command, whether freshly collected or read
    # back from a _index.json this fixed version of `build` wrote. Detection here reads the
    # `_malformed_fields` flag collect() left behind rather than re-deriving it, since the value
    # itself no longer carries the evidence (an entry read from a stale pre-fix _index.json simply
    # won't have this flag -- rerun `build` to pick it up).
    def _was_malformed(e, field):
        return field in (e.get("_malformed_fields") or [])

    ids_to_entries = defaultdict(list)
    malformed_ids = []
    for e in entries:
        if e.get("warning"):
            continue
        if _was_malformed(e, "id"):
            malformed_ids.append(e)
        eid = _id_value(e)[0]
        if eid:
            ids_to_entries[eid].append(e)
    duplicate_ids = {eid: es for eid, es in ids_to_entries.items() if len(es) > 1}

    missing_fm = [e for e in entries if e.get("warning")]
    stale_unprocessed = []
    stale_wip = []
    unlabeled_wip = []
    stale_knowledge = []
    orphans = []
    deprecated = []
    no_owner_internal_plus = []
    malformed_access = []
    malformed_type = []

    # Raw WIP quality standard (references/metadata-schema.md): a WIP raw entry may be the only
    # record of in-development work, and no KVW pass runs at the raw layer -- audit is the only
    # backstop for the mandatory epistemic labels. Coarse by design: it only catches a body with
    # no **Fact/Assumption/Interpretation/Recommendation** marker at all (the "forgot the whole
    # discipline" failure mode), not individual unlabeled claims.
    EPISTEMIC_MARKER_RE = re.compile(r"\*\*(Fact|Assumption|Interpretation|Recommendation)\b")

    for e in entries:
        if e.get("warning") or e in ghosts:
            continue
        if _was_malformed(e, "type"):
            malformed_type.append(e)
        if e.get("layer") == "raw" and _status_value(e)[0] == "unprocessed":
            created = _parse_date(e.get("created"))
            if created and (today - created).days >= args.unprocessed_days:
                stale_unprocessed.append(e)
        # TTL fallback for WIP promotion (references/knowledge-lifecycle.md, gardening item 8):
        # freshness-triggered checks catch WIP entries when a sentinel file moves, but some
        # releases ship a feature without touching any tracked sentinel -- this catches those.
        if e.get("layer") == "raw" and _maturity_stage_value(e)[0] in ("in-progress", "experimental"):
            created = _parse_date(e.get("created"))
            if created and (today - created).days >= args.wip_days:
                stale_wip.append(e)
            # Labels can sit past the cached 800-char excerpt, so read the real file
            # (same pattern as search's body scan); fall back to the excerpt if unreadable.
            try:
                body = (root / e.get("path", "")).read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError):
                body = str(e.get("_body_excerpt", ""))
            if not EPISTEMIC_MARKER_RE.search(body):
                unlabeled_wip.append(e)
        if e.get("layer") == "knowledge":
            estatus = _status_value(e)[0]
            if estatus == "deprecated":
                deprecated.append(e)
            updated = _parse_date(e.get("updated")) or _parse_date(e.get("created"))
            if updated and (today - updated).days >= args.stale_days and estatus != "deprecated":
                stale_knowledge.append(e)
            # Orphan = no wiki links in body AND nothing in sources (beyond "external")
            wikilinks = e.get("_wikilinks") or []
            sources = e.get("sources") or []
            has_connections = bool(wikilinks) or (sources and sources != ["external"] and sources != "external")
            if not has_connections and estatus != "deprecated":
                orphans.append(e)
            if _was_malformed(e, "access"):
                malformed_access.append(e)
            access = _access_value(e)[0]
            if access in ("restricted", "confidential") and not e.get("owner"):
                no_owner_internal_plus.append(e)

    def report(title, items, detail=lambda e: e.get("title", "")):
        print(f"\n{title} ({len(items)})")
        for e in items:
            print(f"  - {_id_value(e)[0] or e.get('path')}: {detail(e)}")

    # Broken link detection: wikilinks pointing to ids that don't exist in the index
    all_ids = {_id_value(e)[0] for e in entries if e.get("id")}
    broken_links = []
    for e in entries:
        if e.get("warning") or e in ghosts:
            continue
        for target in (e.get("_wikilinks") or []):
            if target not in all_ids:
                broken_links.append((_id_value(e)[0] or e.get("path"), target))

    # Consistency candidates: entries of the same type AND overlapping classification
    # that might be covering the same fact differently. Excludes multi-instance types.
    SINGLETON_TYPES = {"business-rule", "decision", "policy", "architecture",
                       "concept", "process", "reference", "business-process"}
    class_type_groups = defaultdict(list)
    for e in entries:
        if e.get("warning") or _status_value(e)[0] == "deprecated" or e in ghosts:
            continue
        if e.get("layer") != "knowledge":
            continue
        etype = _type_value(e)[0] or ""
        if etype not in SINGLETON_TYPES:
            continue
        clsf = e.get("classification") or []
        if isinstance(clsf, str):
            clsf = [clsf]
        for cls in clsf:
            class_type_groups[(cls, etype)].append(e)
    # `consistency-group` frontmatter (ADR-0004): entries sharing a declared group are an
    # intentional series — suppressed. Undeclared entries in a colliding (cls, type) set and
    # collisions across *different* declared groups are still flagged.
    #
    # collect() already normalized the field's type (comma-joining a malformed list) -- this just
    # reads the result and separately surfaces which entries needed that coercion.
    malformed_consistency_group = [e for e in entries if _was_malformed(e, "consistency-group")]
    malformed_maturity = [e for e in entries if _was_malformed(e, "maturity-stage")]

    def _cg_key(e):
        return _consistency_group_value(e)[0]

    consistency_candidates = []
    for (cls, etype), group in class_type_groups.items():
        if len(group) < 2:
            continue
        cg_keys = {id(e): _cg_key(e) for e in group}  # computed once per entry -- avoids
        group_counts = Counter(k for k in cg_keys.values() if k)  # double-counting malformed entries
        for e in group:
            cg = cg_keys[id(e)]
            if cg and group_counts[cg] >= 2:
                continue  # declared series with company — intentional
            if e not in consistency_candidates:
                consistency_candidates.append(e)

    # Dedup by id -- an entry with multiple classification tags gets visited once per (cls, etype)
    # group, so _cg_key may have flagged it more than once above.
    seen_malformed_ids = set()
    malformed_consistency_group = [
        e for e in malformed_consistency_group
        if id(e) not in seen_malformed_ids and not seen_malformed_ids.add(id(e))
    ]

    report("Files that could not be indexed (missing frontmatter or bad encoding)", missing_fm,
           lambda e: e.get("warning", "?"))
    report("Unknown status value (typo or wrong type -- this entry is invisible to every status "
           "count below, so the breakdown numbers will quietly stop summing to the total)", unknown_status,
           lambda e: f"status={e.get('status')!r} (layer={e.get('layer')})")
    def _unknown_maturity_desc(e):
        # An empty `maturity-stage:` parses as [] and coerces to None -- "maturity-stage=None"
        # alone doesn't tell the author the field was left blank, so say it directly.
        ms = _maturity_stage_value(e)[0]
        if ms is None:
            return "maturity-stage is empty -- set a stage or remove the field entirely"
        return f"maturity-stage={ms!r}"

    report("Unknown maturity-stage value (typo -- this entry is invisible to the WIP promotion "
           "check, the epistemic-label check, and freshness's WIP nudge, exactly the machinery "
           "a WIP entry most needs)", unknown_maturity, _unknown_maturity_desc)
    if duplicate_ids:
        print(f"\nDuplicate ids ({len(duplicate_ids)}) -- CRITICAL: [[wikilinks]] to these ids are "
              "ambiguous, and every check below that groups by id may double-count them:")
        for eid, es in duplicate_ids.items():
            paths = ", ".join(e.get("path", "?") for e in es)
            print(f"  - {eid!r} claimed by {len(es)} files: {paths}")
        print("  Fix by renaming all but one to a unique id, then run `build` to re-index.")
    report("Ghost entries (indexed but file missing on disk -- run `build` to refresh)", ghosts,
           lambda e: e.get("path", ""))
    def _raw_desc(field):
        # collect() coerces the field in-place, so by the time we get here e.get(field) is
        # already fixed -- show the original value (preserved in _malformed_raw) instead,
        # falling back to the current value only for entries read from a pre-fix _index.json
        # that never had a chance to record it.
        def _describe(e):
            raw = (e.get("_malformed_raw") or {}).get(field, e.get(field))
            return f"got {type(raw).__name__}: {raw!r} -- fix the frontmatter to a single string"
        return _describe

    report("consistency-group field has the wrong type (expected a plain string)",
           malformed_consistency_group, _raw_desc("consistency-group"))
    report("maturity-stage field has the wrong type (expected a plain string) -- before coercion "
           "this silently exempted the entry from every WIP check", malformed_maturity,
           _raw_desc("maturity-stage"))
    report("access field has the wrong type (expected a plain string) -- CRITICAL: this silently "
           "bypasses the restricted/confidential-needs-owner compliance check", malformed_access,
           _raw_desc("access"))
    report("type field has the wrong type (expected a plain string) -- CRITICAL: this entry is "
           "invisible to gap/handover/chunking-strategy detection and would crash a stricter build",
           malformed_type, _raw_desc("type"))
    report("id field has the wrong type (expected a plain string) -- CRITICAL: this entry is "
           "invisible to duplicate-id and broken-link detection", malformed_ids, _raw_desc("id"))
    report(f"Raw entries unprocessed for {args.unprocessed_days}+ days", stale_unprocessed,
           lambda e: f"created {e.get('created')}")
    report(f"WIP entries (in-progress/experimental) unchecked for {args.wip_days}+ days -- "
           "confirm with the human whether this has shipped before touching maturity-stage",
           stale_wip, lambda e: f"maturity-stage={e.get('maturity-stage')}, created {e.get('created')}")
    report("Raw WIP entries with no epistemic labels at all -- the Raw WIP quality standard "
           "(references/metadata-schema.md) requires every claim marked **Fact/Assumption/"
           "Interpretation/Recommendation**, and no KVW pass runs at this layer to catch a "
           "Fact/plan blur", unlabeled_wip, lambda e: f"maturity-stage={e.get('maturity-stage')}")
    report(f"Knowledge entries not updated in {args.stale_days}+ days (still active)", stale_knowledge,
           lambda e: f"last touched {e.get('updated') or e.get('created')}")
    report("Knowledge entries with no links and no sources (orphans)", orphans)
    report("Deprecated entries (confirm successors are linked)", deprecated)
    report("Restricted/confidential entries with no owner set", no_owner_internal_plus)
    if broken_links:
        print(f"\nBroken wiki links ({len(broken_links)}) — target id not found in index:")
        for src, tgt in broken_links:
            print(f"  - [[{tgt}]] in {src}")
    if consistency_candidates:
        print(f"\nConsistency candidates ({len(consistency_candidates)}) — same type+classification, "
              "may cover the same fact differently (run pre-synthesis consistency check before adding more):")
        for e in consistency_candidates:
            cls = e.get("classification") or []
            eid = _id_value(e)[0] or e.get("path")
            etype = _type_value(e)[0] or ""
            print(f"  - {eid}: type={etype} classification={cls}")

    # Scale check (ADR-0002): search stays a full body scan until the KB reaches thousands of
    # entries, at which point an inverted index becomes worth the added state. Warn early (500)
    # so this is noticed as a heads-up, not discovered mid-scale-crisis.
    total_entries = len([e for e in entries if not e.get("warning")])
    if total_entries >= args.scale_warn_at:
        print(f"\nScale note: {total_entries} entries on file (raw+wiki), at or above the "
              f"{args.scale_warn_at}-entry heads-up threshold. `search` still does a full body "
              "scan per query (ADR-0002) -- still fine here, but worth planning the switch to an "
              "inverted index before it becomes a real slowdown, not after.")

    print("\nThis is a worklist for review, not an automatic prune. Decide per item: "
          "update, merge, deprecate, or flag to the user for deletion.")


def cmd_gaps(args):
    """List open knowledge-gap entries (not yet closed), optionally filtered by gap-category tag."""
    root = Path(args.root).resolve()
    entries = load_entries(root)

    gaps = [e for e in entries
            if e.get("layer") == "knowledge" and _type_value(e)[0] == "knowledge-gap" and _status_value(e)[0] != "deprecated"]
    if args.category:
        gaps = [e for e in gaps if args.category in _tags_list(e)]

    if not gaps:
        print("No open knowledge gaps.")
        return
    for e in sorted(gaps, key=lambda e: e.get("created") or ""):
        cats = [t for t in _tags_list(e) if t.startswith("gap-")]
        print(f"{_id_value(e)[0]}  status={_status_value(e)[0]}  category={','.join(cats) or '(unset)'}")
        print(f"    {e.get('title','')}")
    print(f"\n{len(gaps)} open gap(s). Close one by linking its resolution with [[gap-id|addresses this gap]] "
          "in body prose and setting this entry's status to deprecated.")


def cmd_handovers(args):
    """List open handover entries (status != deprecated), most recent first -- the resume queue."""
    root = Path(args.root).resolve()
    entries = load_entries(root)

    handovers = [e for e in entries
                 if e.get("layer") == "knowledge" and _type_value(e)[0] == "handover" and _status_value(e)[0] != "deprecated"]
    if not handovers:
        print("No open handovers. Either nothing was interrupted, or everything's been resumed/closed.")
        return
    for e in sorted(handovers, key=lambda e: e.get("created") or "", reverse=True):
        print(f"{_id_value(e)[0]}  status={_status_value(e)[0]}  created={e.get('created')}")
        print(f"    {e.get('title','')}")
        print(f"    {e.get('path','')}")
    print(f"\n{len(handovers)} open handover(s). Read the most recent one for a topic before starting "
          "related work; when you pick one up, set its status to validated, and when the work is fully "
          "resolved, mark it deprecated (linking the closing work with [[handover-id|continues]] in body).")


META_TYPES = {"knowledge-gap", "lifecycle-review", "handover", "maturity-assessment",
              "chunking-strategy", "dissemination-channel", "feedback-signal"}


def _is_meta_entry(e):
    """SKILL.md's meta definition: Knowly's governance/pipeline-bookkeeping types, or a
    content-typed self-documentation entry whose classification includes `meta`."""
    if _type_value(e)[0] in META_TYPES:
        return True
    clsf = e.get("classification") or []
    if isinstance(clsf, str):
        clsf = [clsf]
    return "meta" in clsf


def cmd_maturity(args):
    """Score the knowledge base on completeness, validation, connectivity, and AI-readiness."""
    root = Path(args.root).resolve()
    entries = load_entries(root)

    raw = [e for e in entries if e.get("layer") == "raw" and not e.get("warning")]
    knowledge = [e for e in entries if e.get("layer") == "knowledge" and not e.get("warning")]

    total_k = len(knowledge)
    validated = [e for e in knowledge if _status_value(e)[0] == "validated"]
    trusted = [e for e in knowledge if _status_value(e)[0] == "trusted"]
    draft = [e for e in knowledge if _status_value(e)[0] == "draft"]
    deprecated = [e for e in knowledge if _status_value(e)[0] == "deprecated"]
    # Connectivity predicate: at least one [[wikilink]] in body OR traceable sources (not "external")
    def _is_linked(e):
        return bool(e.get("_wikilinks") or
                    (e.get("sources") and e.get("sources") not in (["external"], "external")))
    open_gaps = [e for e in knowledge if _type_value(e)[0] == "knowledge-gap" and _status_value(e)[0] != "deprecated"]
    closed_gaps = [e for e in knowledge if _type_value(e)[0] == "knowledge-gap" and _status_value(e)[0] == "deprecated"]
    open_handovers = [e for e in knowledge if _type_value(e)[0] == "handover" and _status_value(e)[0] != "deprecated"]
    unprocessed_raw = [e for e in raw if _status_value(e)[0] == "unprocessed"]
    chunking_strategies = [e for e in knowledge if _type_value(e)[0] == "chunking-strategy"]
    maturity_assessments = [e for e in knowledge if _type_value(e)[0] == "maturity-assessment"]
    dissemination_channels = [e for e in knowledge if _type_value(e)[0] == "dissemination-channel"]
    feedback_signals = [e for e in knowledge if _type_value(e)[0] == "feedback-signal"]
    no_owner = [e for e in knowledge if not e.get("owner") and _access_value(e)[0] in ("restricted", "confidential")]

    type_counts = {}
    for e in knowledge:
        t = _type_value(e)[0] or "other"
        type_counts[t] = type_counts.get(t, 0) + 1

    def pct(n, d):
        return round(100 * n / d, 1) if d else 0.0

    # Validated ratio excludes deprecated entries from denominator — deprecated entries are
    # intentionally retired and should not count against active-knowledge quality.
    # `trusted` is a stricter tier ABOVE `validated` on the status ladder (draft -> reviewed ->
    # validated -> trusted -> deprecated), so it counts toward the same ratio — otherwise
    # promoting an entry (the very action the schema encourages) makes this score look worse.
    # Meta/bookkeeping entries are excluded from the ratio entirely: pipeline-generated types
    # are born `validated` without a KVW pass (schema-documented exception), and
    # status-overloaded types (handover, knowledge-gap) use draft/validated as
    # open/in-progress markers -- both distort a metric meant to measure how much
    # *content* actually passed the quality gate.
    active_k = [e for e in knowledge if _status_value(e)[0] != "deprecated"]
    content_active = [e for e in active_k if not _is_meta_entry(e)]
    content_passed = [e for e in content_active if _status_value(e)[0] in ("validated", "trusted")]
    validated_ratio = pct(len(content_passed), len(content_active))
    # Connectivity uses the same population as the validated ratio -- retired entries and
    # meta bookkeeping (which rarely links outward) must not deflate a score that gates
    # Level 3 at >=75%, when every *active content* entry is fully linked.
    linked_content = [e for e in content_active if _is_linked(e)]
    connectivity_ratio = pct(len(linked_content), len(content_active))
    backlog_ratio = pct(len(unprocessed_raw), len(raw))

    print(f"=== Knowledge Base Maturity Snapshot ({date.today().isoformat()}) ===\n")
    print(f"Raw sources: {len(raw)} ({len(unprocessed_raw)} unprocessed, backlog {backlog_ratio}%)")
    print(f"Knowledge entries: {total_k} ({len(validated)} validated, {len(trusted)} trusted, {len(draft)} draft, "
          f"{len(deprecated)} deprecated)")
    accounted = len(validated) + len(trusted) + len(draft) + len(deprecated)
    if accounted != total_k:
        print(f"  WARNING: the breakdown above only accounts for {accounted} of {total_k} entries -- "
              f"{total_k - accounted} have a status outside the known enum (typo or wrong type). "
              "Run `index.py audit` for which entries and their exact status value.")
    # The absolute count is printed alongside the ratio because Post-KVW Step B triggers on
    # >=10% growth in this number since the last assessment (SKILL.md) -- without it here,
    # the only visible counts include meta entries and the trigger measures the wrong thing.
    meta_excluded = len(active_k) - len(content_active)
    print(f"  Validated-or-trusted ratio of active content entries (accuracy/trust signal): "
          f"{validated_ratio}% ({len(content_passed)} of {len(content_active)} content entries; "
          f"{meta_excluded} meta/bookkeeping excluded)")
    print(f"  Connectivity ratio (active content entries with wiki links or traceable sources): "
          f"{connectivity_ratio}%")
    print(f"  Distinct types covered: {len(type_counts)} -> {dict(sorted(type_counts.items()))}")
    total_gaps = len(open_gaps) + len(closed_gaps)
    gap_closure_rate = round(100 * len(closed_gaps) / total_gaps, 1) if total_gaps else 0.0
    print(f"  Open knowledge gaps: {len(open_gaps)} (closure rate: {gap_closure_rate}% of {total_gaps} total)")
    print(f"  Open handovers (unfinished work): {len(open_handovers)}")
    print(f"  Chunking-strategy entries (AI-readiness signal): {len(chunking_strategies)}")
    print(f"  Restricted/confidential entries missing owner: {len(no_owner)}")

    # 1-5 level implementing references/synthesis-playbook.md's KM Maturity Model table.
    # The table is the spec this output cites, so every numeric threshold below matches its
    # row exactly; each qualitative phrase is mapped to the nearest measurable proxy, named
    # inline. (Earlier gates used softer, undocumented thresholds -- a 65%-ratio KB scored
    # Level 4 here while the table said it hadn't reached Level 3.)
    level = 1                                                    # Initiating: raw layer only
    if total_k > 0:
        level = 2                                                # Developing: knowledge layer started
    if (validated_ratio >= 50 and connectivity_ratio >= 75
            and len(chunking_strategies) > 0):
        level = 3                                                # Standardising row, verbatim
    # "All types covered" (L4) has no closed type list to check against mechanically --
    # recording that judgment is what the maturity-assessment entry itself is for.
    # total_gaps >= 1 keeps a 0/0 closure rate from qualifying as "gap closure >= 50%".
    if (level == 3 and validated_ratio >= 80 and len(maturity_assessments) > 0
            and len(dissemination_channels) > 0 and total_gaps >= 1 and gap_closure_rate >= 50):
        level = 4                                                # Optimising row
    # Level 5 additionally requires at least one human trusted-promotion: SKILL.md names
    # trusted-promotion frequency as the strongest usage proxy, so a KB that never promoted
    # anything hasn't demonstrated the practice this level certifies, however clean its
    # structure. Counted over content entries only -- promoting a bookkeeping entry is not
    # the delivered-value evidence this gate is a proxy for.
    if (level == 4 and validated_ratio >= 100
            and len(closed_gaps) >= 3                            # "gaps closed on cadence"
            and len(feedback_signals) > 0                        # "feedback loop operational"
            and backlog_ratio < 20                               # "AI-readiness confirmed" (chunking-
                                                                 #  strategy already required at L3)
            and any(_status_value(e)[0] == "trusted" for e in content_active)):
        level = 5                                                # Innovating row
    print(f"\nEstimated maturity level: {level}/5 (see references/synthesis-playbook.md's KM Maturity Model "
          "table for level definitions -- this is a heuristic snapshot, not a certified score).")
    print("This is a measurement, not a judgment of effort -- low scores on a young or small workspace are "
          "expected, not a problem to panic over.")


def cmd_freshness(args):
    """Diff the live workspace against the manifest written at last capture (ADR-0001).
    Catches added/removed files and content changes even when mtimes lie (folder
    copies, whole-workspace swaps) — the failure mode mtime-only freshness missed."""
    root = Path(args.root).resolve()
    kb_dir = root / ".knowledge"
    if not kb_dir.exists():
        print("No .knowledge/ directory here — nothing to compare against.")
        return

    manifest_path = kb_dir / "_manifest.json"
    if not manifest_path.exists():
        print("No manifest yet (.knowledge/_manifest.json) — run `index.py build` after the next "
              "capture to baseline freshness. Falling back to mtime-only comparison.")
        _freshness_mtime_fallback(root, kb_dir, args)
        return

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    old_files = manifest.get("files", {})
    old_dirs = set(manifest.get("dirs", []))
    old_sentinels = manifest.get("sentinels", {})

    current = {}
    for f in walk_workspace(root):
        try:
            st = f.stat()
        except OSError:
            continue
        current[str(f.relative_to(root))] = [st.st_size, int(st.st_mtime)]
    current_dirs = set(c.name for c in root.iterdir()
                       if c.is_dir() and c.name not in FRESHNESS_SKIP_DIRS and not c.name.startswith("."))

    added = sorted(set(current) - set(old_files))
    removed = sorted(set(old_files) - set(current))
    changed = sorted(p for p in set(current) & set(old_files) if current[p] != old_files[p])
    # Sentinel content check: size+mtime can survive a copy; hashes cannot.
    sentinel_drift = []
    for rel, old_hash in old_sentinels.items():
        p = root / rel
        if not p.exists() or rel in changed:
            continue  # already reported as removed/changed
        try:
            if hashlib.sha256(p.read_bytes()).hexdigest() != old_hash:
                sentinel_drift.append(rel)
        except OSError:
            continue
    new_dirs = sorted(current_dirs - old_dirs)
    gone_dirs = sorted(old_dirs - current_dirs)

    stamp = manifest.get("generated", "?")
    if not any([added, removed, changed, sentinel_drift, new_dirs, gone_dirs]):
        print(f"KB is current: workspace matches the manifest from the last capture ({stamp}).")
        return

    print(f"Workspace has drifted from the last capture ({stamp}):")
    if new_dirs:
        print(f"  NEW top-level dirs ({len(new_dirs)}): {', '.join(new_dirs)}")
    if gone_dirs:
        print(f"  REMOVED top-level dirs ({len(gone_dirs)}): {', '.join(gone_dirs)}")
    for label, items in (("ADDED", added), ("REMOVED", removed), ("CHANGED", changed),
                         ("SENTINEL CONTENT CHANGED (mtime preserved)", sentinel_drift)):
        if items:
            print(f"  {label} ({len(items)}):")
            for p in items[: args.limit]:
                print(f"    {p}")
            if len(items) > args.limit:
                print(f"    ... and {len(items) - args.limit} more (use --limit)")
    _report_wip_entries(root)

    print("Review whether these touch facts the KB documents; update affected entries or file gaps, "
          "then run `index.py build` to re-baseline the manifest.")


def _report_wip_entries(root: Path):
    """WIP-promotion check (references/knowledge-lifecycle.md, gardening item 8): drift is the
    signal that a feature may have shipped, but a version/sentinel bump is never proof of what
    runs in production -- surface open WIP entries here so a human confirms before anything
    touches maturity-stage. Shared by both freshness paths (manifest-based and mtime-fallback)
    so a project without a manifest yet still gets the same nudge, not a silent gap."""
    wip_entries = [e for e in collect(root)
                   if e.get("layer") == "raw" and _maturity_stage_value(e)[0] in ("in-progress", "experimental")]
    if wip_entries:
        print(f"\n{len(wip_entries)} WIP entry(ies) on file (maturity-stage in-progress/experimental) -- "
              "has any of these shipped to production since the drift above?")
        for e in wip_entries:
            print(f"  - {e.get('id', e.get('path'))}: {e.get('title', '')}")
        print("Do not auto-promote maturity-stage from this drift alone -- ask the human to confirm "
              "each one before changing status, confidence, or the Status note (WIP) callout.")


def _freshness_mtime_fallback(root: Path, kb_dir: Path, args):
    kb_files = list((kb_dir / "raw").glob("*.md")) + list((kb_dir / "wiki").glob("*.md"))
    if not kb_files:
        print("KB exists but has no entries yet — everything in the workspace is uncaptured.")
        return
    last_capture = max(f.stat().st_mtime for f in kb_files)
    changed = [f for f in walk_workspace(root) if f.stat().st_mtime > last_capture]
    stamp = datetime.fromtimestamp(last_capture).strftime("%Y-%m-%d %H:%M")
    if not changed:
        print(f"No workspace files modified since the last capture ({stamp}) — but mtime-only "
              "comparison cannot detect copies or removals; baseline the manifest to be sure.")
        return
    changed.sort(key=lambda f: f.stat().st_mtime, reverse=True)
    print(f"{len(changed)} workspace file(s) modified since the last KB capture ({stamp}):")
    for f in changed[: args.limit]:
        mt = datetime.fromtimestamp(f.stat().st_mtime).strftime("%Y-%m-%d %H:%M")
        print(f"  {mt}  {f.relative_to(root)}")
    if len(changed) > args.limit:
        print(f"  ... and {len(changed) - args.limit} more (use --limit to see them)")
    _report_wip_entries(root)


def cmd_usage(args):
    """Compute usage signals from .knowledge/usage-log.jsonl (see kb-decision-usage-instrumentation):
    strict hit rate (partials excluded), partial/miss counts, and manual update-request count."""
    root = Path(args.root).resolve()
    log_path = root / ".knowledge" / "usage-log.jsonl"
    if not log_path.exists():
        print("No usage log yet (.knowledge/usage-log.jsonl) — no retrieval events have been recorded.")
        return
    retrievals, update_requests, bad_lines = [], 0, 0
    for line in log_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            bad_lines += 1
            continue
        if ev.get("type") == "update-request":
            update_requests += 1
        else:
            retrievals.append(ev)
    total = len(retrievals)
    hits = sum(1 for e in retrievals if e.get("result") == "hit")
    partials = [e for e in retrievals if e.get("result") == "partial"]
    misses = [e for e in retrievals if e.get("result") == "miss"]
    print(f"Retrieval events: {total}")
    if total:
        print(f"  Hit rate (strict, partials excluded): {hits}/{total} = {hits / total:.0%}")
        print(f"  Partial: {len(partials)}  Miss: {len(misses)}")
        # Same self-check cmd_maturity runs on its status breakdown: a retrieval whose
        # `result` is missing or outside the enum (a hand-written line, a typo like
        # "partail") still counts toward `total` -- deflating the hit rate -- while
        # appearing in no bucket. Silent numbers that don't add up are worse than a warning.
        accounted = hits + len(partials) + len(misses)
        if accounted != total:
            print(f"  WARNING: only {accounted} of {total} retrieval events have a valid "
                  "result (hit|partial|miss) -- the rest count toward the total, deflating "
                  "the hit rate, but appear in no bucket. Fix or remove those lines in "
                  ".knowledge/usage-log.jsonl (log via `index.py log`, never by hand).")
    print(f"Manual update-request events: {update_requests} (healthy process trends toward 0)")
    if partials:
        print("Gap-depth signals (entries that answered only partially):")
        counts = {}
        for e in partials:
            for entry_id in e.get("entries", []):
                counts[entry_id] = counts.get(entry_id, 0) + 1
        for entry_id, n in sorted(counts.items(), key=lambda kv: -kv[1]):
            print(f"  {n}x  {entry_id}")
    if misses:
        print("Recent misses:")
        for e in misses[-5:]:
            gap = f" -> {e['gap']}" if e.get("gap") else " (no gap filed!)"
            # `or '?'` (not a .get default): hand-written lines can carry an explicit
            # "ts": null, where the key exists and .get's default never applies.
            print(f"  {str(e.get('ts') or '?')[:10]}  {e.get('q', '?')}{gap}")
    if bad_lines:
        print(f"WARNING: {bad_lines} malformed line(s) skipped.")


def _project_slug(root: Path) -> str:
    """Read the project slug from .knowledge/config.md; fall back to the folder name."""
    config = root / ".knowledge" / "config.md"
    if config.exists():
        m = re.search(r"\*\*Project slug:\*\*\s*`?([\w.\-]+)`?", config.read_text(encoding="utf-8"))
        if m:
            return m.group(1)
    return root.name


def cmd_log(args):
    """Append a usage event with a real timestamp and the project slug — replaces
    hand-written JSON lines (which produced placeholder timestamps and escaping bugs)."""
    root = Path(args.root).resolve()
    kb_dir = root / ".knowledge"
    if not kb_dir.exists():
        print("No .knowledge/ directory here — nothing to log against.")
        return
    ev = {
        "ts": datetime.now().astimezone().isoformat(timespec="seconds"),
        "project": _project_slug(root),
        "type": args.event,
        "q": args.q,
    }
    if args.event == "retrieval":
        if not args.result:
            print("ERROR: retrieval events require --result hit|partial|miss")
            sys.exit(1)
        ev["result"] = args.result
        ev["entries"] = [e.strip() for e in (args.entries or "").split(",") if e.strip()]
        if args.gap:
            ev["gap"] = args.gap
    with (kb_dir / "usage-log.jsonl").open("a", encoding="utf-8") as f:
        f.write(json.dumps(ev, ensure_ascii=False) + "\n")
    print(f"Logged {args.event}: {args.q!r}" + (f" -> {args.result}" if args.event == "retrieval" else ""))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".", help="Workspace root (default: current directory)")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_build = sub.add_parser("build", help="Scan .knowledge/raw/ and .knowledge/wiki/, write _index.json")
    p_build.set_defaults(func=cmd_build)

    p_search = sub.add_parser("search", help="Query the index by metadata")
    p_search.add_argument("--layer", choices=["raw", "knowledge"])
    p_search.add_argument("--type")
    p_search.add_argument("--status")
    p_search.add_argument("--tag")
    p_search.add_argument("--text", help="Ranked match: title/id > tags/description > full body (read live from disk)")
    p_search.set_defaults(func=cmd_search)

    p_audit = sub.add_parser("audit", help="Lifecycle health check: stale/orphaned/ungoverned entries")
    p_audit.add_argument("--unprocessed-days", type=int, default=30,
                          help="Flag raw entries unprocessed for at least this many days (default 30)")
    p_audit.add_argument("--stale-days", type=int, default=90,
                          help="Flag knowledge entries not updated for at least this many days (default 90)")
    p_audit.add_argument("--wip-days", type=int, default=30,
                          help="TTL fallback: flag in-progress/experimental raw entries unchecked for at least this many days (default 30)")
    p_audit.add_argument("--scale-warn-at", type=int, default=500,
                          help="Warn that ADR-0002's inverted-index switch is worth planning once total entries reach this count (default 500)")
    p_audit.set_defaults(func=cmd_audit)

    p_gaps = sub.add_parser("gaps", help="List open knowledge-gap entries (the expansion backlog)")
    p_gaps.add_argument("--category", choices=["gap-silo", "gap-coverage", "gap-depth", "gap-relationship", "gap-policy"])
    p_gaps.set_defaults(func=cmd_gaps)

    p_handovers = sub.add_parser("handovers", help="List open handover entries (the resume queue)")
    p_handovers.set_defaults(func=cmd_handovers)

    p_maturity = sub.add_parser("maturity", help="Score KB completeness, validation, connectivity, AI-readiness")
    p_maturity.set_defaults(func=cmd_maturity)

    p_usage = sub.add_parser("usage", help="Compute usage signals (hit rate, update-request count) from usage-log.jsonl")
    p_usage.set_defaults(func=cmd_usage)

    p_fresh = sub.add_parser("freshness", help="Diff the workspace against the last-capture manifest")
    p_fresh.add_argument("--limit", type=int, default=20, help="Max files to list per category (default 20)")
    p_fresh.set_defaults(func=cmd_freshness)

    p_log = sub.add_parser("log", help="Append a usage event to usage-log.jsonl (real timestamp, project slug)")
    p_log.add_argument("event", choices=["retrieval", "update-request"])
    p_log.add_argument("--q", required=True, help="Short English paraphrase of the question/request")
    p_log.add_argument("--result", choices=["hit", "partial", "miss"],
                       help="Required for retrieval events")
    p_log.add_argument("--entries", help="Comma-separated entry ids consulted (retrieval only)")
    p_log.add_argument("--gap", help="Gap/feedback-signal id filed, if any (retrieval only)")
    p_log.set_defaults(func=cmd_log)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
