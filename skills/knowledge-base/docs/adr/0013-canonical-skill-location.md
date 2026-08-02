# ADR-0013 — Canonical Skill Location: User-Level; Project Copies Are Deploy Artifacts

**Date:** 2026-07-14
**Status:** Partially superseded by ADR-0014 (2026-07-15) — decision 1 (user-level is canonical) stands; decisions 2–3 (project copies as mirror-only deploy artifacts, dual path resolution) are superseded: project copies are retired entirely. ADR-0014 also corrects the "follow-up closed" note below: the hash-suffixed ghost registrations came from stale `~/.claude/commands/knowledge-base-skill-*.md` files, which re-mirroring project copies could not remove.

## Context

The skill exists in multiple places: the user-level install (`~/.claude/skills/knowledge-base/`) and per-project copies (`<project>/.claude/skills/knowledge-base/`) in at least four sibling projects (`digital-onboarding-platform-1.0.0`, `-1.0.0-1st`, `-2.0.0`, `-2.1.0`). The 2026-07-12 architecture audit named this the single largest 10-year risk: whichever copy the harness resolves first governs behavior, so a fix applied to one copy can regress silently via another. The 2026-07-14 post-restructure scrutiny confirmed the consequence live: the ADR-0012 restructure landed in the user-level copy while the active project carried its own copy, and the session's skill list registered `knowledge-base` twice plus twelve hash-suffixed ghost variants whose descriptions match the older-generation project copies in sibling projects.

The project copy cannot simply be deleted: `references/tooling.md`'s command path is project-relative, and the scripts must be runnable from the project root.

## Decision

1. **The user-level copy (`~/.claude/skills/knowledge-base/`) is canonical.** All edits, ADRs, and reference changes happen there and only there.
2. **Project copies are deploy artifacts.** A project copy exists only to make `scripts/index.py` resolvable project-locally; it is refreshed by mirroring from the canonical copy (e.g. `robocopy /MIR`), never edited in place. Any content difference between a project copy and canonical is by definition staleness, not divergence to preserve.
3. **`references/tooling.md` documents dual path resolution** — project-local first, user-level fallback — so the skill functions in projects that carry no copy at all.

## Rationale

- One canonical location makes every future fix land exactly once; the audit's "correction applied to one copy regresses via the other" failure mode becomes a sync problem (visible, mechanical) instead of a content problem (silent, semantic).
- Mirror-only project copies mean a diff between copies is always actionable (re-mirror) with no judgment required.

## Consequences

- The `-2.1.0` project copy was re-mirrored from canonical as part of this decision.
- **Follow-up closed (2026-07-14, same day):** sibling projects (`-1.0.0`, `-1.0.0-1st`, `-2.0.0`) carried old-generation copies — `-1.0.0-1st`'s description matched the hash-suffixed ghost registrations verbatim, confirming them as the source. All three were re-mirrored from canonical after backing up the old copies; `.knowledge/` data in each project was untouched (schema and data format unchanged across generations). All four known project copies are now byte-identical to canonical.
- If the harness ever supports referencing user-level scripts directly from project context, project copies can be retired entirely; until then they remain necessary for the project-relative script path.
