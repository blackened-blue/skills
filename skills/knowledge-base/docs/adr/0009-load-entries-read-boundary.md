# Normalize once at a read boundary (`load_entries()`), not per call site

ADR-0007 normalized scalar fields once in `collect()` at the *write* boundary, but kept
the per-call-site helpers (`_type_value`, `_status_value`, etc.) as a documented "second
line of defense" for entries read back from a `_index.json` written before that fix
existed. In practice that defense was never applied systematically: four consecutive
`/scrutinize` rounds on this file each found more raw `e.get(field)` reads that skipped
the helpers — a crash in `cmd_audit`'s duplicate-id check, then its unknown-status check,
then its consistency-group `Counter`, a silent false-negative in `search --status`, and
silent undercounting in `audit`'s and `maturity`'s unprocessed-raw checks. Each round's
fix closed the specific instances that round happened to test, and the next round found
more. The bug is structural — the read path never normalizes — not enumerable as a list
of call sites, so patching call sites individually cannot converge.

We extracted `collect()`'s normalization block into `_normalize_entry(meta)` and added
`load_entries(root)`: the one function every read-side command (`search`, `audit`,
`gaps`, `handovers`, `maturity`) now calls instead of its own copy of
`json.loads(index_path.read_text()) if index_path.exists() else collect(root)` (that
exact line was duplicated five times). `load_entries()` re-runs `_normalize_entry()`
over whatever the cache contains, so a `_index.json` written by any version of `build` —
including one from before this normalization existed — behaves identically to a fresh
one. Re-normalizing an already-normalized entry is a no-op (verified by
`test_already_normalized_cached_entry_is_unchanged`): the scalar-coercion helpers pass
already-correct values through unchanged, and `_malformed_fields`/`_malformed_raw` are
only set when coercion actually fired this call, so a genuinely clean entry's cached
state is untouched.

## Considered Options

- **Keep finding and fixing call sites as `/scrutinize` surfaces them** — rejected: this
  is the status quo that produced four rounds of the same bug class; each fix is real
  and each review is worth running, but the pattern doesn't end on its own.
- **Remove the read-side helpers now that `load_entries()` guarantees normalized input**
  — rejected for this change: every `_type_value(e)[0]`/`_status_value(e)[0]` call at
  every existing call site is now formally redundant (idempotent on already-normalized
  data), but ripping them out is a large, purely-cosmetic diff across every command with
  no behavior change and real risk of introducing a fresh bug while "cleaning up" a
  working state. Same judgment ADR-0007 made about its own downstream helpers:
  premature right after shipping the thing that makes them redundant.
- **Cache normalization results back to disk on every read** — rejected: `load_entries()`
  is read-only by design (matches every other read-side command); writing back would
  turn a `search`/`audit`/`gaps` call into a hidden mutation of `_index.json`, which is
  `build`'s job alone.

## Consequences

Any future command that reads `_index.json` gets correct-by-construction normalization
by calling `load_entries()` — there is no longer a way to add a sixth copy-pasted
`json.loads(...)` site that skips it. The read-side helpers remain in every existing call
site as belt-and-suspenders (harmless, since idempotent) rather than being stripped;
`test_index.py`'s `LoadEntriesTests` class tests the boundary directly instead of relying
on each command's own tests to exercise it indirectly.
