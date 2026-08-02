# ADR-0012 — Six-Layer Skill Architecture with Single-Authority Rule

**Date:** 2026-07-14
**Status:** Accepted

## Context

Between 2026-07-12 and 2026-07-14, six audit/design passes were run over the skill (all in `docs/audit/`): an architecture classification (Principle/Methodology/AI Behavior/Implementation Detail), a reasoning-pattern catalogue (P1–P14), a decision-rule catalogue (D1–D16), a capability model (C1–C15), a behavioral contract (B1–B17), and a workflow catalog (W1–W12). Their convergent findings:

1. **Systematic duplication** was the skill's dominant defect — KVW, Post-KVW, proactive triggers, query rewriting, and the reference manifest were each stated in 2–3 places, and the restatements had already drifted (differing step counts, differing effort-estimation claims).
2. **~10% implementation sediment** sat inside SKILL.md prose — `index.py` command syntax, JSONL schemas, ranking internals, cache reasoning — content that must change whenever the script changes, guaranteeing staleness.
3. **Safety-critical content was the least discoverable** — the trust boundaries lived as unheaded floating paragraphs, with no stated precedence over ordinary rules.
4. **The skill had no self-description** — nothing stated which file owns which kind of content, so every leak was undiagnosable against a contract.

## Decision

Restructure the skill around the six-layer model, with three binding rules:

1. **Single-authority rule.** Every rule has exactly one canonical home; every other occurrence is a condensed pointer that cites it. When a resident summary in SKILL.md and its canonical file disagree, the canonical file wins and the drift gets fixed.
2. **Layer homes.** SKILL.md = triggers + Safety Invariants + resident behavioral essentials + routing (always loaded). `references/behavioral-contract.md`, `reasoning-patterns.md`, `decision-rules.md`, `capabilities.md`, `workflow-catalog.md` = the six-layer specification (Principles remain distributed as before: identity line + Operating principles in SKILL.md). Existing nine references = methodology (unchanged role). New `references/tooling.md` = the *only* home for `index.py` mechanics, citation formats, model tiers, and degradation behavior. `scripts/` = mechanism; `docs/adr/` = rationale; `CONTEXT.md` = glossary.
3. **Safety Invariants are first-class.** A named SKILL.md section holds the seven invariants (Behavioral Contract Tier 1 — B7, B8, B14, B16 — plus deletion confirmation and the CLAUDE.md source ban), with explicit precedence over methodology and all other behavior.

The operational layer files were converted from the audit documents by stripping analysis content (review sections, 10-year projections, method notes); the audit documents remain in `docs/audit/` as history.

Additions were limited to items ≥2 audits independently flagged: the layering contract itself, the Safety Invariants section with precedence, degradation behavior (in `tooling.md`), and self-correction disclosure (alongside B11).

## Rationale

- A correction applied to one of three restatements regresses via the other two; single-authority makes drift structurally impossible rather than vigilance-dependent.
- Implementation detail co-located with the tool it describes (or in one tooling note) rots visibly and locally instead of silently and remotely.
- Safety invariants that must override other rules need to be *findable* and *ranked*, or they get tuned away as ordinary interaction rules during routine edits.
- A stated layering contract makes future leaks self-diagnosable: any new content can be checked against "which layer owns this?" in one sentence.

## Considered options

- **Pointer-only SKILL.md** (everything in references): rejected — safety invariants and core behavior must be resident, not load-dependent.
- **Full behavioral contract resident in SKILL.md**: rejected — restores the length/duplication problem; the 9-field specifications don't earn always-loaded residency.
- **Reorganizing the nine methodology references into the layer taxonomy**: rejected this round — high blast radius on existing cross-references for little classification gain.

## Consequences

- SKILL.md shrank (~413 → ~230 lines) while gaining the layering contract, Safety Invariants, and behavioral essentials.
- `references/opus-subagent.md` renamed to `references/strongest-tier-subagent.md` (completing the ADR-0010-adjacent rename).
- Editors must now maintain the pointer discipline: adding a rule means choosing its one home first.
- **Deferred, deliberately:** the project-copy divergence and hash-suffixed ghost skill registrations (the 07-12 audit's top risk — needs its own decision); items flagged by only one audit (demand-estimation pattern, proportional verification, Knowledge Retirement / Scope Renegotiation / Incident Retrospective workflows, capacity-honesty and audience-calibration behaviors); behavioral eval fixtures; a versioning/compatibility policy toward KBs written under older revisions.
- **Addendum (2026-07-14, later the same day):** the copy/ghost problem was resolved by ADR-0013. Three deferred items were then re-examined and found to meet the ≥2-audit bar after all (each flagged independently by two audit documents): **demand estimation** — now Reasoning Pattern P15; **proportional verification** — now the Proportionality sub-judgment inside P3; **schema versioning/compatibility** — now a section in `references/metadata-schema.md`. The remaining deferrals (single-audit workflows and behaviors, behavioral eval fixtures) stand.
- **Second addendum (2026-07-14, same session):** the single-audit items were then picked up by explicit user direction (a deliberate scope expansion, not the ≥2-audit bar): **Knowledge Retirement** → W13, **Scope Renegotiation** → W14, **Incident Retrospective** (with its blast-radius trace) → W15, **capacity disclosure** → B18, **audience calibration** → B19, each with a routing row or resident essential in SKILL.md. **Behavioral eval fixtures remain the sole open deferral** — they are a different work class (a test-harness design for behavior regression, not a documentation addition) and deserve their own session.
- **Third addendum (2026-07-14, same session):** the eval-fixture deferral is closed — `evals/behavioral-fixtures.md` now carries 12 fixtures (E1–E12) covering all four Tier 1 invariants (release-blocking) and the main Tier 2 duties, with a fresh-session/sandbox-KB run protocol, LLM-judge grading rules, a coverage map, and a standing rule that a new or re-tiered behavior owes a fixture (or an uncovered-by-design note) in the same edit. All deferrals from this ADR are now resolved.
