# ADR-0014 — Retire Project Copies; User-Level Install Is the Only Copy

**Date:** 2026-07-15
**Status:** Accepted (supersedes ADR-0013 decisions 2 and 3)

## Context

ADR-0013 made the user-level install canonical but kept per-project copies as mirror-only deploy artifacts, on the premise that "the project copy cannot simply be deleted: `references/tooling.md`'s command path is project-relative, and the scripts must be runnable from the project root."

The 2026-07-15 scrutiny refuted that premise empirically: `index.py` takes `--root` (default: the current directory), so running the **user-level** script with the shell cwd at the project root operates on that project's `.knowledge/` correctly — verified live against `digital-onboarding-platform-2.1.0`'s KB. The exit condition ADR-0013 itself named ("if the harness ever supports referencing user-level scripts directly from project context, project copies can be retired entirely") was therefore already satisfied on the day it was written.

Meanwhile the copies carry real costs:

- **Duplicate skill registration** — the session skill list registers `knowledge-base` once per resolvable copy, so the router may select a stale copy after any canonical edit that hasn't been re-mirrored yet.
- **A manual sync ritual** (`robocopy /MIR`) with no automated drift check — the exact silent-regression class the 2026-07-12 audit called the largest 10-year risk.
- **Mirror bloat** — `/MIR` replicates `docs/audit/`, `evals/`, ADRs, and `__pycache__` into every project.

The same scrutiny also located the twelve hash-suffixed ghost registrations ADR-0013 attributed to sibling project copies: they are stale command files in `~/.claude/commands/knowledge-base-skill-*.md` (old single-file generation), which file mirroring could never have removed. ADR-0013's "follow-up closed" note is corrected accordingly.

## Decision

1. **Project copies of the skill are retired.** The user-level install (`~/.claude/skills/knowledge-base/`) is the only copy; no project carries `.claude/skills/knowledge-base/`.
2. **`references/tooling.md` documents the user-level invocation as primary** — `python "$USERPROFILE/.claude/skills/knowledge-base/scripts/index.py"` run from the project root; `--root` covers any other cwd. A surviving project-local copy is a deprecated artifact to flag for retirement, not a first-choice path.
3. **The stale `~/.claude/commands/knowledge-base-skill-*.md` files are deleted** (backed up first) — they are the source of the ghost registrations, not the project copies.

## Rationale

- Removing the copies removes the whole risk class (drift, duplicate registration, sync ritual) rather than managing it; ADR-0013's own rationale — "every future fix lands exactly once" — is fully realized only with exactly one copy.
- No capability is lost: script execution, skill triggering, and per-project `.knowledge/` data are all unaffected by the removal.

## Consequences

- Deletion of the four project copies and the twelve command files is a user-confirmed operation (Safety Invariant 6); this ADR records the decision, the deletions happen on the user's explicit go-ahead, with backups taken first.
- `.knowledge/` data in every project is untouched.
- If a future environment cannot reach the user-level install (e.g. a sandboxed checkout), the fallback is a fresh mirror from canonical — recreating a deploy artifact deliberately, not maintaining one permanently.
