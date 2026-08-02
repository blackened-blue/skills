# Tooling Reference — index.py mechanics

Load this file when actually invoking `index.py` — search syntax, logging syntax, citation formats, and what to do when the tooling itself is broken. This is the *only* home for command mechanics; SKILL.md states the duties, this file states the invocations. When `index.py`'s behavior changes, this file changes with it.

**Script path resolution (ADR-0014):** run the user-level canonical install with the current directory at the project root. The script operates on `--root` (default: the current directory), so it works against any project's `.knowledge/` without a project-local copy. If a legacy project-local copy exists (`.claude/skills/knowledge-base/scripts/index.py`), it is a deprecated deploy artifact — it still works, but prefer the user-level path and flag the copy for retirement. All command examples below use the canonical user-level path in Bash syntax (`~` = home; works in Git Bash on Windows) — copy them verbatim; in PowerShell substitute `"$env:USERPROFILE/..."` for `~/...`. If nothing resolves, apply the Degradation behavior at the end of this file.

---

## Search

Rewrite the question into 2–3 queries before searching (full technique: `references/ai-readiness-playbook.md` → Query Rewriting):

```bash
python ~/.claude/skills/knowledge-base/scripts/index.py search --text "<exact-term>"
python ~/.claude/skills/knowledge-base/scripts/index.py search --text "<synonym>"
python ~/.claude/skills/knowledge-base/scripts/index.py search --text "<term>" --type <type>
```

`search` scans entry **bodies** at query time, ranked title > tags/description > body (body hits show a matched-line snippet). A "No matches" on titles is not the end — the body scan is automatically part of the search; no manual grep fallback is needed. Do not escalate to "no answer found" until at least one synonym and one narrowed query have been tried.

**Body matching is per-line substring:** a multi-word `--text` phrase only matches where the whole phrase sits on one line — a phrase split across a line wrap ranks as a miss. Prefer one- or two-word queries and lean on the 2–3 query variants rather than long phrases.

Search results whose file is missing on disk are marked `[GHOST ...]` inline — treat them per the Ghost entries section below before citing anything from them.

Other read commands: `audit`, `gaps`, `handovers`, `maturity`, `freshness`, `usage`. Write commands: `build`, `log`.

## Retrieval logging

Log via the `log` subcommand — it stamps the real timestamp and project slug itself. Never hand-write JSONL lines (hand-written lines have produced placeholder timestamps and shell-escaping bugs):

```bash
python ~/.claude/skills/knowledge-base/scripts/index.py log retrieval --q "<short English paraphrase>" --result hit|partial|miss [--entries kb-a,kb-b] [--gap <gap-id>]
python ~/.claude/skills/knowledge-base/scripts/index.py log update-request --q "<what was asked>"
```

Stored JSONL format (for aggregation consumers): `{"ts", "project", "type", "q", "result", "entries", "gap"}`. The `project` field exists so logs from multiple projects can be concatenated and aggregated later; keep it stable. `index.py usage` computes the rates.

**`result` semantics:** **hit** — answered fully from the KB; **partial** — KB answered part but source reading was still required (log it, and treat the shortfall as a `gap-depth` signal against the named entries); **miss** — no usable KB coverage. Hit rate is strict: `hit / total` — partials never count as hits (see B13/P14: an inflated number defeats the metric's purpose).

**`update-request` exclusion rule:** log an update-request only when a human explicitly asks for a KB update *because project facts may have drifted* — the metric counts missed freshness triggers. Update commands issued while developing or testing the skill itself (repeated invocations exercising the machinery, converge re-checks with no intervening workspace change) are **not** logged; they would accuse the proactive-trigger process of failures that never happened. Name any historical dev-noise in the log when reporting, rather than silently blending it in.

## Citation formats

End every substantive answer with one of:

- `Source: kb-<slug> (verified against raw-<slug>)`
- `Source: kb-<slug> (.knowledge/wiki/kb-<slug>.md)`
- `Source: raw-<slug> — KB gap filed`
- `Source: raw-<slug> — KB entry kb-<slug> is outdated, update recommended`
- `Source: general knowledge — not covered in workspace KB`

## Session-start freshness check

On the first substantive KB interaction of a session:

```bash
python ~/.claude/skills/knowledge-base/scripts/index.py freshness
```

One command, fast. If it reports workspace files modified since the last capture, say so and fold the stale areas into the current task (Behavior B12).

## Ghost entries

A **ghost entry** is one `audit` flags as indexed but whose file is gone from disk. Never silently remove it from the index or re-create it from the cached excerpt. Ask the human whether the deletion was intentional:

- Intentional → stale-index cleanup; `build` drops it on the next run.
- Not intentional → the file needs restoring before anything else touches that entry.

Do not treat the cached `_body_excerpt` as sufficient to keep answering questions about a ghost — the body-text search may already be missing content past the cached excerpt window. Treat search results as unreliable for any ghost-flagged entry until it is resolved.

## Model capability tiers

There is no automatic model switching; the skill runs on whatever model is active. Think in capability tiers, not model names (names rot):

| Task type | Examples | Capability tier |
|---|---|---|
| Script / metadata ops | `build/search/audit/maturity`, batch status updates, tag dedup | Smallest/fastest available |
| Standard KM work | Wiki entry creation, validation passes, gap analysis, routing, retrieval | Mid-tier general model |
| Deep reasoning | Multi-source synthesis with tensions, tacit elicitation, conflict resolution, taxonomy design | Strongest available reasoning model |

Speak up only on a clear mismatch, with a one-line note; never block execution waiting for a switch (the behavioral rule lives in SKILL.md).

## Degradation behavior — when the tooling itself is broken

When `index.py` fails to run (missing script, missing Python runtime, crash), or `.knowledge/` is structurally malformed (missing directories, unparseable index):

1. **Announce the degradation immediately** — name what is broken and what capability is lost ("index search is unavailable; falling back to reading entry files directly"). Never silently pretend full capability.
2. **Proceed at reduced capability for read work** — direct file reading of `.knowledge/wiki/` and `.knowledge/raw/` substitutes for search; results are slower and recall is weaker, and answers must say so (B6).
3. **Stop before writes that depend on the broken faculty** — do not create/update entries when the dedup check cannot run, and do not rebuild or hand-edit the index to route around a crash. A write made blind to existing content is how duplicates and silent conflicts happen; this is a B16-class stop.
4. **Flag the breakage as its own issue** — the broken tooling is a task for the user (or a separate fix), not something to quietly work around indefinitely.
