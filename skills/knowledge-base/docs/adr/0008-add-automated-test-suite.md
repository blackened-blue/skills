# Add a stdlib-only automated regression suite for index.py

Every bug found in this script across the session (8 confirmed bugs, plus the two
`/scrutinize` findings fixed after) was caught by hand: write a malformed frontmatter
file into a disposable temp directory, run a command, read the output, delete the
directory. That worked, but a `/scrutinize` pass flagged it as a structural gap
(Finding 3): nothing stops a future edit from silently reintroducing bug #4 (duplicate
ids), #6 (access-as-list bypassing the owner check), or any of the others — the only
guard was the memory of whoever fixed it last.

We added `scripts/test_index.py`, a `unittest`-based suite (stdlib only, matching
`index.py`'s own no-third-party-dependency constraint from its module docstring) that
recreates each of those scenarios as an assertion: malformed `id`/`type`/`access`/
`consistency-group`/`status`/`tags`, duplicate ids, ghost entries, the tag exact-match
filter, and — specifically for the two `/scrutinize` findings — both the
ingestion-boundary normalization in `collect()` (ADR-0007) and the "second line of
defense" read-site helpers against a simulated stale (pre-0007) `_index.json`. Tests
call the `cmd_*` functions directly (not via subprocess), passing a `SimpleNamespace`
standing in for `argparse`'s `Namespace` and capturing stdout with
`contextlib.redirect_stdout` — no process-spawning, no output-string fragility beyond
what the commands already print for humans.

## Considered Options

- **Keep manual disposable-directory testing** — rejected: this is what let Finding 3
  exist in the first place; it verifies the fix at the moment it's written and proves
  nothing about tomorrow's edit.
- **Adopt pytest** — rejected: `index.py` deliberately has zero third-party
  dependencies so it "runs anywhere Python 3 runs" (its own module docstring); adding a
  test-only dependency for a single script is a disproportionate ask, and stdlib
  `unittest` covers everything these tests need (fixtures via `setUp`/`tearDown`,
  subtests, assertion messages).
- **Test via subprocess (invoke `index.py` as a CLI and assert on captured output)** —
  rejected: slower, and failures point at a stdout string diff instead of a Python
  traceback at the exact failing line; direct function calls give the same coverage
  with better failure locality.

## Consequences

The suite is intentionally not exhaustive — it covers the bug classes this session
already found and fixed, not a speculative "test everything" pass. A verified example
of it catching a real regression: reverting the Finding-2 fix in the duplicate-id
check (`eid = _id_value(e)[0]` back to `eid = e.get("id")`) makes
`test_audit_duplicate_id_check_does_not_crash_on_stale_list_id` fail with the exact
`TypeError: unhashable type: 'list'` it exists to prevent. No CI wiring exists yet —
running the suite is a manual `python scripts/test_index.py` step; that's a reasonable
gap for a single-maintainer skill script, not a gap this ADR tries to close.
