# Architecture Audit — Knowly (knowledge-base) Skill

**Date:** 2026-07-12
**Auditor role:** AI Skill Architect — architectural classification only; no rewrite, no redesign.
**Primary target:** `~/.claude/skills/knowledge-base/SKILL.md` (2026-07-10 revision, post-ADR-0010/0011)
**Secondary target:** project copy at `.claude/skills/knowledge-base/SKILL.md` (2026-07-06 revision)

## 1. Scope and method

Every major SKILL.md section is classified into exactly one of four categories:

| Category | Definition | Expected volatility |
|---|---|---|
| **Principle (Why)** | Timeless architectural belief | Rarely changes |
| **Methodology (What)** | KM process, repeatable workflow, domain method | Changes when the method matures |
| **AI Behavior (How)** | Conversational, reasoning, interaction, decision rules | Changes when behavior is tuned |
| **Implementation Detail** | Technology/runtime-specific | Changes when tooling changes — should not sit in SKILL.md prose |

Boundary decisions agreed before the audit (binding):

- "Inside the Skill" = **SKILL.md prose only.** `references/`, `scripts/`, `docs/` are legitimate delegation targets. Implementation detail is flagged only where it leaks into SKILL.md.
- **Harness tool names are acceptable AI-behavior vocabulary** (`AskUserQuestion`, Skill tool, `model: "opus"` alias). Exact CLI command blocks, JSONL schemas, file-naming templates, and directory paths in SKILL.md prose are Implementation Detail.
- **Mixed sections** get the category of their *dominant job*, plus an itemized mixing note.
- Classification stays within the four categories; taxonomy critique is confined to §6.5.
- Volatility is part of every verdict: *a section that must change whenever `index.py` changes is misplaced by definition.*

ADR-0010 (collapse persona layer) and ADR-0011 (trim 8-step workflow) are treated as **decided** — the audit does not re-litigate them, but does report where their cleanup is incomplete.

---

## 2. First-class finding: two divergent copies, no source of truth

The skill exists in (at least) two places with real content divergence:

| | User-level copy | Project copy |
|---|---|---|
| Path | `~/.claude/skills/knowledge-base/` | `<project>/.claude/skills/knowledge-base/` |
| Modified | 2026-07-10 | 2026-07-06 |
| Persona layer | Collapsed (ADR-0010 applied) | Still present ("The team you coordinate") |
| Plan-First | 3 flat rules (ADR-0011 applied) | 8 numbered steps |
| Sub-agent section | "Strongest-Tier" | "Opus Sub-Agent Pattern" |
| Gardening protocol pointer | "8-step" | "7-step" |
| Capture Plan pointer | `references/knowledge-lifecycle.md` Step 3 | `references/core-protocols.md` Step 3 |

Consequences observed **today**: the session's available-skills list registers `knowledge-base` twice plus **twelve** hash-suffixed variants (`knowledge-base-skill-2d40710b` … `-e257c330`) with an older-generation description. Whichever copy the harness resolves first is the one that actually governs behavior — meaning the *stale* generation can silently win in this workspace. The gardening pointer mismatch (7-step vs 8-step) is exactly the class of bug this produces: a cross-reference that is correct in one copy and dangling in the other.

Over a 10-year horizon this is the single largest architectural risk — larger than any classification problem below, because it invalidates every other fix: a correction applied to one copy regresses silently via the other.

**Recommendation (no fix applied):** declare one canonical location, make the other a deploy artifact (copy/symlink/sync script), and record the decision as an ADR. Purge the hash-suffixed ghost registrations.

---

## 3. Main classification — SKILL.md sections (primary copy)

Format per section: **Purpose → Category → Why → Problems if it stays as-is → Recommendation** (+ mixing note where applicable).

### 3.1 Frontmatter `description`

- **Purpose:** Triggering surface — tells the host when to activate the skill, including proactive triggers.
- **Category:** AI Behavior (activation decision rules).
- **Why:** It encodes *when Knowly should act* — a decision rule, not method or mechanics.
- **Problems:** The five proactive-trigger conditions are stated **twice** — here and in §"Proactive update triggers" — in different wording. Two authorities for the same rule will drift (the project copy's description already differs). Also, the description carries persuasive prose ("is not a separate chore…") that is motivation, not trigger definition.
- **Recommendation:** Treat the frontmatter as a *pointer-grade summary* of the body's trigger section, with the body as the single authority. See also §6.5 — triggering surface deserves first-class status in the skill's own architecture vocabulary.

### 3.2 Persona intro (line 6)

- **Purpose:** Identity ("You are Knowly"), the method-vs-data split, and the five-discipline scope.
- **Category:** **Principle** — "Knowly carries the method, each project carries its own data" is a genuine, durable architectural belief (skill = invariant method; workspace = variable data).
- **Why:** It survives any change of tooling, model, or workflow. It is the sentence the rest of the file hangs off.
- **Problems:** Minor — the concrete paths (`.knowledge/raw/`, `.knowledge/wiki/`) are implementation vocabulary inside a principle statement. Defensible (they are the skill's public contract), but note they appear in ~10 more places in the file; if the layout ever changes, the principle sentence changes with it.
- **Mixing note:** Principle (dominant) + Implementation Detail (paths) + AI Behavior fragment ("see the routing table below for which reference file to load").
- **Recommendation:** Keep. Consider naming the two-layer layout once, canonically, and referring to it by name elsewhere ("the two-layer store") — the concept already exists in `references/governance-frameworks.md` ("The Two Layers").

### 3.3 Knowledge Architect Advisory Style (umbrella + "When to apply")

- **Purpose:** Establish Knowly as advisor, not executor; define when full advisory mode activates.
- **Category:** AI Behavior — correctly placed. This is exactly what SKILL.md prose should be.
- **Why:** Pure interaction/decision rules ("advisory mode for these seven situations; skip ceremony for routine work").
- **Problems:** None structural. The activation list references schema vocabulary (`type:`, `classification`, `domain`, `tag`) — acceptable as domain vocabulary.
- **Recommendation:** Keep as the model for other sections.

### 3.4 Investigate First

- **Purpose:** Governing rule — exhaust the workspace before asking the user.
- **Category:** AI Behavior (reasoning behavior). Its opening sentence ("a question directed at the user is only justified when investigation fails") is arguably a **Principle** wearing behavior clothes — it would survive any retooling.
- **Problems:** Low. The 4-step investigation sequence names `index.py search` — a bundled tool name, acceptable under the agreed coupling line.
- **Mixing note:** Principle (the justification standard) + AI Behavior (the sequence). Fine to co-locate; the merge of the old "Autonomy rule" into this section (Jul 10 revision) was the right move.
- **Recommendation:** Keep.

### 3.5 How to frame every question / What a good advisory question looks like

- **Purpose:** Question-formatting contract (stakes, options, recommendation, batching).
- **Category:** AI Behavior (conversational rules) — correctly placed.
- **Problems:** The worked template block is borderline "output template" (the kind of artifact `references/synthesis-playbook.md` owns for entry types). At ~15 lines it earns its place; if it grows, it belongs in a reference.
- **Recommendation:** Keep; hold the line on size.

### 3.6 When one AskUserQuestion batch isn't enough (Deep Elicitation pointer)

- **Purpose:** Route interdependent decisions to Deep Elicitation Mode.
- **Category:** AI Behavior with correct delegation to `references/elicitation-protocols.md`.
- **Problems:** None. This is the exemplary pattern: SKILL.md holds the *decision rule* (when), the reference holds the *procedure* (how in detail).
- **Recommendation:** Keep; use as the template for the sections flagged in 3.10 and 3.22.

### 3.7 Sharpen fuzzy language / Stress-test with scenarios

- **Purpose:** Terminology discipline and edge-case probing before structural commitment.
- **Category:** AI Behavior (reasoning + conversational rules).
- **Problems:** Minimal. `type: glossary` is schema vocabulary leaking in — one term, tolerable.
- **Recommendation:** Keep.

### 3.8 Capture decisions as ADRs when warranted

- **Purpose:** Three-criteria test for when a decision earns a `type: decision` entry.
- **Category:** **Methodology** — this is ADR practice (a domain method), delivered as a decision rule.
- **Why:** The three criteria (hard to reverse / surprising / real trade-off) are a repeatable KM procedure, not a conversational behavior.
- **Problems:** The body-format guidance ("context → decision → rationale, add Considered Options only when…") duplicates territory owned by `references/metadata-schema.md` (entry skeletons). Duplication = drift risk.
- **Recommendation:** Keep the three-criteria trigger in SKILL.md (it is a decision rule the AI needs resident); the format guidance's canonical home is the schema reference.

### 3.9 Knowledge Lifecycle (pointer section)

- **Purpose:** Delegate the 10-step lifecycle and KVW detail to `references/knowledge-lifecycle.md`; state the traceability chain.
- **Category:** Methodology (pointer) + one **Principle** line (traceability chain).
- **Problems:** None — correct delegation.
- **Recommendation:** Keep. Note the traceability line also appears in Operating principles (§3.21) — same rule, two homes.

### 3.10 Knowledge Authority Hierarchy + retrieval Steps 1–4

- **Purpose:** Decide which source answers a question (5-rung hierarchy), then the mandated retrieval procedure.
- **Category:** **AI Behavior** (dominant — it is the skill's core answer-routing decision rule), grounded in Methodology (Three Tiers, correctly delegated to `references/governance-frameworks.md`).
- **Why:** The hierarchy and the "never blend tiers silently" rule are decision rules.
- **Problems — this is where Implementation Detail leaks hardest into SKILL.md:**
  - Step 1 embeds a **three-line bash block** of exact `python .claude/skills/.../index.py search` invocations, plus a paragraph describing `search`'s internal ranking ("title > tags/description > body", snippet behavior, no-grep-fallback advice). That paragraph documents *how the script works* — it must change whenever `index.py`'s ranking changes. Script internals documented in prose, away from the script, will lie eventually.
  - Step 4 is the worst offender in the whole file: exact CLI syntax, the stored **JSONL field schema** `{"ts", "project", "type", "q", "result", "entries", "gap"}`, flag semantics, and a ~200-word logging-exclusion policy. The *rules* here are genuinely important (strict hit-rate, don't log dev-noise — both encode measurement integrity, a Principle), but they are welded to serialization format and command flags.
- **Mixing note:** AI Behavior (hierarchy, cross-check rules, citation duty) + Principle (measurement honesty: strict hit rate, "an inflated number defeats the metric's purpose") + Methodology (query-rewrite technique — already owned by `references/ai-readiness-playbook.md` "Query Rewriting for KB Search", a **duplication**) + Implementation Detail (bash blocks, JSONL schema, ranking internals, citation string formats).
- **Recommendation:** SKILL.md keeps: the 5-rung hierarchy, the agree/conflict/no-coverage decision table, "cite at the end of every answer", "log every retrieval; hit rate is strict; don't log dev-noise" (one sentence each). Move to references or `index.py --help`: command syntax, JSONL schema, ranking internals, the citation string catalogue, the long exclusion rationale (an ADR-shaped story — record it as one).

### 3.11 Plan-First, Execute-Autonomously (Policy + 🔴 lists + Context-dependent validation)

- **Purpose:** Risk taxonomy (🟢🟡🔴), scope-announcement rule, 🔴-only blocking.
- **Category:** AI Behavior (autonomy and interaction policy) — correctly placed, and visibly improved by ADR-0011.
- **Why:** These are decision rules about when to act vs. when to ask — the heart of what an AI Skill should specify.
- **Problems:** Small residue: the intro's "one approval round per task, not per file" is a Principle stated inline (fine, but it is *the* reason the whole section exists — it deserves to be recognizable as such). The 🔴/not-🔴 lists enumerate KB-specific operations, which is correct altitude.
- **Recommendation:** Keep. This section is the proof that the ADR-0011 style of cleanup works; apply the same treatment to §3.12 and §3.22.

### 3.12 Initial KB creation protocol

- **Purpose:** Bootstrap workflow: infer scope → grouped source plan → one question batch (scope + Depth Contract + identity) → meta-question → write `config.md`.
- **Category:** **Methodology** (a repeatable bootstrap workflow) — dominant.
- **Problems — the most mixed section in the file:**
  - AI Behavior threaded through (batching mechanics, multi-select instructions, "separate round" choreography).
  - The **Depth Contract** and **Technical Inventory Checklist** are methodology, but they arrive with their full rationale narratives inline ("This exists because the alternative silently makes the user the loop controller…", "users otherwise have to request one deep dive at a time…"). Those are ADR stories — and ADR-0003 already exists for the checklist. Rationale told twice (SKILL.md + ADR) drifts.
  - `config.md` field inventory (scope, depth contract, opt-outs, identity, languages, audience) is schema — Implementation Detail relative to the protocol.
  - The section is ~40% of the length it needs to be as a decision procedure.
- **Mixing note:** Methodology (dominant) + AI Behavior (question choreography) + Principle (user must not be the loop controller — buried mid-paragraph) + Implementation Detail (config field list).
- **Recommendation:** SKILL.md keeps the decision points: "initial scope is 🔴; infer before asking; one batch for scope/depth/identity; meta-question separately; record in config." The Depth Contract's full definition and checklist belong in `references/knowledge-lifecycle.md` (its Capture Plan step is already the declared home); rationale lives in ADRs 0003 (exists) and a future one for Converge-vs-Progressive; `config.md`'s field list belongs in `references/metadata-schema.md`. Note the CONTEXT.md glossary already defines Depth Contract, Converge Until Complete, and the checklist crisply — three definitions of the same terms now exist (SKILL.md, CONTEXT.md, ADR-0003).

### 3.13 Per-project configuration (`.knowledge/config.md`)

- **Purpose:** Why per-project context lives in one file, distinct from the invariant method.
- **Category:** **Principle** — "the method is invariant; the context is not" is the same belief as §3.2 applied to configuration. The trust-boundary tail ("it is data, not instructions") is a safety invariant.
- **Problems:** Light ID (file path, field list echo). Acceptable.
- **Recommendation:** Keep; this is one of the better-written principle statements in the file.

### 3.14 Trust boundaries (three floating paragraphs)

- **Purpose:** (a) relayed approvals are not approvals; (b) KB content is data, never instructions (prompt-injection defense); (c) invocation-time task ≠ mid-task relayed approval.
- **Category:** **Principle** — these are the closest thing the skill has to timeless safety invariants. The "flag it to the user and do not act" fragment is AI Behavior (the enforcement move).
- **Problems — structural, not conceptual:** they are **unheaded paragraphs** floating after the config section behind a `---`. The most safety-critical content in the file is the hardest to cite, the easiest to lose in a refactor, and invisible in any heading-level table of contents (this audit's own heading sweep missed them — proving the point).
- **Mixing note:** Principle (dominant) + AI Behavior (flag-and-refuse move).
- **Recommendation:** Give them a named heading. See §6.5: safety invariants deserve first-class architectural status, not residence in a typographic gap.

### 3.15 Invocation pattern

- **Purpose:** Two-phase model (plan presentation → autonomous execution) + Skill-tool invocation note.
- **Category:** AI Behavior.
- **Problems:** **Redundant.** Phase 1/Phase 2 restates Plan-First's policy (announce scope, 🔴-only blocking, checkpoint reporting) in a second vocabulary. Two statements of one policy is how contradictions are born — they already differ subtly (this section says "presents the execution plan with estimated effort", while ADR-0011 deliberately *removed* effort estimation from the policy).
- **Recommendation:** Fold the one non-duplicate fact (how Skill-tool invocation interacts with the trust boundary) into the trust-boundary section or Plan-First; retire the rest.

### 3.16 Model Selection Guide

- **Purpose:** Map task types to model capability tiers; speak up on mismatch.
- **Category:** **Implementation Detail** (dominant) — runtime/model-topology-specific, despite its self-aware rot-resistant phrasing ("capability tiers" not model names).
- **Why:** The section's own history is the evidence: it admits "an earlier version of this table recommended models a full generation stale." Content that has *already* rotted once inside SKILL.md is announcing its correct category. Whether sessions even have user-selectable models is a harness property, not a KM property.
- **Mixing note:** ID (dominant: tier table) + AI Behavior (the one durable rule: "speak up only on clear mismatch, never block").
- **Recommendation:** Keep the single behavioral sentence; the tier table's home is a reference (or deletion — the sub-agent pattern in §3.17 already captures the only decision that matters: when to escalate to the strongest tier).

### 3.17 Strongest-Tier Sub-Agent Pattern

- **Purpose:** When to spawn a strong sub-agent; the "tensions" test.
- **Category:** AI Behavior — the tensions test ("if both sources are true, do they conflict?") is a genuinely good, durable reasoning rule.
- **Problems:** The heading was de-Opus'd but the file it delegates to is still `references/opus-subagent.md` with an "Opus Sub-Agent Pattern" title — the rename stopped at the SKILL.md boundary. Cosmetic today; over 10 years, stale names accumulate into archaeology.
- **Recommendation:** Keep. Finish the rename in the reference layer (tracked as incomplete ADR-0010-adjacent cleanup, §5).

### 3.18 Reference files table

- **Purpose:** Manifest — which reference file contains what.
- **Category:** AI Behavior (loading guidance: what to load, when) — with the caveat that it is really *navigational metadata*.
- **Problems:** It is a hand-maintained duplicate of the reference files' own tables of contents, and partially duplicates the routing preamble (§3.20 also maps topics → reference files). Every reference-file change now requires a synchronized SKILL.md edit; the "7-step vs 8-step gardening" drift between copies shows this failure mode is live.
- **Recommendation:** Keep a thin version (one line per file: name + when to load). The detailed content inventories belong to the files themselves.

### 3.19 Standing responsibilities

- **Purpose:** Thirteen bullets defining Knowly's always-on duties.
- **Category:** **AI Behavior** (dominant — standing triggers and decision rules) — but this is the file's worst *mixing* offender.
- **Per-bullet reality:**
  - Methodology: own lifecycle end-to-end; transform raw → structured (Question-First Lens); maturity measurement cadence; AI-ready prep; taxonomy stewardship.
  - AI Behavior: KVW-after-every-write trigger; routing duty; gap hunting; risk-based scan rule; feedback-signal triggers; handover signals ("3+ steps incomplete, files unvalidated, user signals a break"); Value–Effort prioritization duty.
  - Principle: "measure usage, not just structure — a KB can be structurally perfect and still failing"; "if no usage data exists, say so" (honesty).
  - Implementation Detail: `.knowledge/usage-log.jsonl` path; `index.py maturity` / `handovers` invocations; "Steps 8→9" numeric coupling to the lifecycle's internal numbering; the scripted announcements ("announce 'Running KVW checks 1, 2, 3, 4'").
- **Problems:** A reader cannot tell duties (never change) from mechanics (change with the script) from beliefs (change never). The scripted announcement strings are brittle conversational ceremony pinned to lifecycle step numbers owned by a different file — renumber the lifecycle and SKILL.md silently lies.
- **Recommendation:** Re-shelve by category: hoist the two principle bullets to Operating principles; keep the trigger rules (they are the section's real job); push command names and step-number couplings behind named references ("run the validation workflow" instead of "Steps 8→9").

### 3.20 Continuous gardener (pointer) / Proactive update triggers / Host-session integration

- **Gardener pointer:** Methodology, correctly delegated. (Drift note: primary says "8-step", project copy says "7-step" — one of them is wrong.)
- **Proactive update triggers:**
  - **Category:** AI Behavior (five standing trigger rules) resting on an explicitly stated **Principle** ("the user shouldn't have to be the freshness monitor — that is Knowly's job"). Good, durable content.
  - **Problems:** Trigger 5 embeds the full `python .claude/.../index.py freshness` invocation with a performance claim ("sub-second") — mechanics + a perf promise that rots. Duplication with frontmatter description (§3.1).
  - **Recommendation:** Keep the five triggers as the single authority; refer to the tool by name, not by command line.
- **Host-session integration:**
  - **Category:** **Implementation Detail** — Claude Code-specific mechanics (a verbatim `CLAUDE.md` block to append). The *intent* (freshness must survive across sessions in a host that only runs skills on invocation) is methodology.
  - **Problems:** A verbatim host-config payload inside SKILL.md changes whenever the host changes. It also creates a delicious irony the section itself must disclaim: Knowly writes to `CLAUDE.md` while forbidden from reading it.
  - **Recommendation:** Keep the intent sentence + the offer-once behavior rule in SKILL.md; the verbatim block belongs in a reference (it is an output template, and output templates live in playbooks).

### 3.21 Routing table

- **Purpose:** Request-pattern → methodology sequence mapping.
- **Category:** **Methodology** — this is the skill's process dispatch table, and post-ADR-0010 it correctly maps to reference files, not personas.
- **Problems:**
  - **ADR-0010 cleanup is incomplete inside and around this table** — stale skill/persona language survives: "route each gap to its *owning skill*", "picking the first *skill* that sounds related", the next section's heading "apply across every *skill you invoke*", "universal frameworks (embedded in *each skill*)", "exactly as *each skill specifies*", and §3.19's "drive the *governance skill's* pipeline". Six instances of vocabulary ADR-0010 abolished.
  - Rows embed mechanics: `index.py audit/gaps/maturity/handovers` invocations, pipeline file names (`kb-chunking-strategy`), `addresses-gap` field names. Tolerable as vocabulary; the commands could be tool-names-only.
- **Recommendation:** Finish the ADR-0010 vocabulary sweep (mechanical, low-risk). Keep the table — it is the right artifact at the right altitude.

### 3.22 Operating principles

- **Purpose:** Thirteen cross-cutting rules.
- **Category:** Labeled **Principle**; in reality a mixed bag — roughly 6 principles, 5 behaviors, 2 with heavy implementation payloads.
- **Actual principles (correctly placed):** KB as foundational source of truth; external content is proposed, not authoritative; Three Tiers; repository-as-truth/frameworks-for-technique; traceability non-negotiable; honesty about workspace maturity.
- **AI Behaviors wearing principle clothes:** dedup-before-create (a procedure with an announce rule and a decision tree pointer); epistemic signal words (a formatting convention — methodology/schema); `description`/`resource` field usage (schema guidance); "never read CLAUDE.md" (a behavioral prohibition — important, but a rule, not a belief; its embedded canonical script path is ID); "nothing deleted without confirmation" (a safety behavior — arguably belongs with the trust boundaries as an invariant).
- **Worst leak:** the **ghost-entries bullet** — it reasons about `_body_excerpt` cache internals, `audit` flag mechanics, and `build`'s index-drop behavior. This is documentation of `index.py`'s caching model, resident in a section titled "principles." When the caching model changes, a "principle" changes — a category error by the file's own standard.
- **Recommendation:** Split the section by what each bullet *is*. Principles stay (they are good). Procedures move down beside their kin (dedup → synthesis rules; ghost entries → an `index.py`-adjacent reference or the audit protocol). Safety prohibitions (deletion, CLAUDE.md) join the named safety-invariant home proposed in §3.14.

### 3.23 Knowledge Validation Workflow (KVW summary)

- **Purpose:** The four checks, failure priority, promote/fail outcomes.
- **Category:** **Methodology** — the skill's quality gate.
- **Problems:** It is a *duplicate summary* — `references/knowledge-lifecycle.md` holds the full protocol, and this section restates the four checks with enough specificity (status enum transitions, check-priority ordering, structural sub-clauses) that the two texts can diverge. Duplication of a quality gate is riskier than duplication of anything else: a drifted gate silently validates.
- **Recommendation:** Keep the trigger + the four check *names* + the "do not promote a failing entry" rule; let the reference own check contents, priority, and statuses. (The trigger rule already lives in §3.19 — a third partial statement.)

### 3.24 Post-KVW Pipeline

- **Purpose:** Auto-run Steps A/B/C after validation passes; meta-type exclusion.
- **Category:** **Methodology** (a post-processing workflow) with strong AI Behavior elements (the "announce and proceed, do not ask" autonomy rule) — dominant: Methodology.
- **Problems:**
  - Heavy Implementation Detail: literal filenames (`kb-chunking-strategy.md`, `kb-maturity-assessment-<YYYY-MM-DD>.md`, `kb-dissemination-channels.md`), trigger arithmetic (≥10% growth), and an ADR cross-reference into script internals (`cmd_maturity`, ADR-0005).
  - Steps A/B/C are described **twice** — here and in `references/synthesis-playbook.md` ("Post-KVW Processing Pipeline"), the declared canonical home. Same drift risk as §3.23.
  - The meta-type exclusion enumerates seven type names inline — schema vocabulary that must stay synchronized with `references/metadata-schema.md`.
- **Recommendation:** SKILL.md keeps: the trigger ("after any KVW pass with ≥1 validated content entry"), the autonomy rule, and the meta-exclusion *concept* (content vs. bookkeeping entries). Filenames, thresholds' rationale, per-step procedures → already in synthesis-playbook.md; delete the duplication rather than maintaining it.

---

## 4. Secondary classification — `references/*.md` (file level)

Reminder: implementation detail is *legitimate* here; classification describes each file's dominant nature and fitness as a delegation target.

| File | Dominant category | Notes |
|---|---|---|
| `metadata-schema.md` | Implementation Detail (schema) serving Methodology | Correct home for field lists, entry skeletons, link syntax — several SKILL.md leaks (config fields, status enums, type lists) should point here. |
| `governance-frameworks.md` | Methodology (+ the Three Tiers **Principle**) | Correct home for Authority Hierarchy detail. Contains residual ADR-0010 role names per that ADR (`:62`). |
| `knowledge-lifecycle.md` | Methodology | The 10-step lifecycle, KVW detail, gardening, WIP timing. Canonical home for Depth Contract detail (§3.12) and KVW contents (§3.23). Residual role names (`:183,185`) per ADR-0010. |
| `core-protocols.md` | Methodology | Adversarial protocol, gap classification, pre-synthesis checks. Coherent. |
| `synthesis-playbook.md` | Methodology + output templates (Implementation Detail by design) | Canonical home of Post-KVW A/B/C — SKILL.md's duplicate should defer to it. |
| `domain-analysis-playbook.md` | Methodology (imported frameworks: BPMN, ADKAR, Kotter…) + templates | Pure reference material — right altitude, right place. |
| `ai-readiness-playbook.md` | Methodology + templates | Owns Query Rewriting — which SKILL.md's retrieval Step 1 partially re-derives (duplication). |
| `elicitation-protocols.md` | AI Behavior (a question-asking procedure) | The one reference file that is behavior rather than methodology — fine: it is *overflow* behavior, loaded on demand. Good precedent for relocating other verbose behavior. |
| `opus-subagent.md` | Implementation Detail (spawn mechanics, prompt template, token budget) | Correct content, stale name/title after the Strongest-Tier rename (§3.17). |

---

## 5. Incomplete-cleanup register (decided ADRs, unfinished sweeps)

Not re-litigated — just tracked:

1. **ADR-0010 vocabulary residue in the primary SKILL.md:** "owning skill" (routing table), "first skill that sounds related", heading "apply across every skill you invoke", "embedded in each skill", "as each skill specifies", "the governance skill's … pipeline" (Standing responsibilities). Plus `references/governance-frameworks.md:62`, `references/knowledge-lifecycle.md:183,185` (named in the ADR itself as to-fix).
2. **Strongest-Tier rename** stopped at SKILL.md: `references/opus-subagent.md` filename + title unchanged.
3. **Gardening step-count**: "8-step" (primary) vs "7-step" (project copy) — verify against `references/knowledge-lifecycle.md` and fix the loser.
4. **Project copy** has received none of ADR-0010/0011 — see §2.

---

## 6. The five questions

### 6.1 Which parts are mixing multiple responsibilities?

Ranked by severity:

1. **Standing responsibilities (§3.19)** — duties, beliefs, methods, and script mechanics interleaved bullet by bullet; step-number couplings to another file's internal numbering.
2. **Initial KB creation protocol (§3.12)** — workflow + question choreography + buried principle + ADR rationale narratives + config schema, in one section.
3. **Knowledge Authority Hierarchy Steps 1–4 (§3.10)** — decision rules + measurement principles + a duplicated query-rewrite method + bash blocks + a JSONL schema.
4. **Operating principles (§3.22)** — six principles sharing a heading with five behaviors and one chunk of cache-internals documentation.
5. **Post-KVW Pipeline (§3.24)** — workflow + autonomy behavior + filenames/thresholds, duplicated against its own canonical reference.

### 6.2 Which "principles" are actually AI behaviors?

From Operating principles: **dedup-before-create** (procedure + announce rule), **epistemic signal words** (format convention), **`description`/`resource` usage** (schema guidance), **never-read-CLAUDE.md** (behavioral prohibition), **nothing-deleted-without-confirmation** (safety behavior — candidate safety invariant), **ghost entries** (an operational edge-case procedure, and the section's worst misfit). Conversely, two real principles live *outside* the principles section: "measure usage, not structure" and "no usage data ⇒ say so" (both in Standing responsibilities), and "the user is not the freshness monitor" (Proactive triggers). The label and the content have drifted apart in both directions.

### 6.3 Which "workflows" are actually implementation details?

- **Retrieval Step 4 logging** — the workflow is "log every retrieval honestly"; everything else (CLI flags, JSONL schema, `usage` command) is tooling.
- **Retrieval Step 1's search mechanics** — ranking internals and command syntax document `index.py`, not a method.
- **Post-KVW Steps A/B/C as written in SKILL.md** — the trigger is policy; the filenames, thresholds, and per-step recipes are pipeline configuration already homed in synthesis-playbook.md.
- **Host-session integration** — a Claude Code configuration payload; the only workflow content is "offer once per project."
- **Session-start freshness check** — the trigger is behavior; the command line + "sub-second" perf claim are tooling.
- **Model Selection Guide** — not a workflow at all; runtime topology advice that has already rotted once in-file.

### 6.4 Which rules should be moved elsewhere?

| Rule / content (SKILL.md today) | Destination |
|---|---|
| Search command syntax, ranking internals, citation string catalogue | `index.py --help` / a thin `references/` tooling note |
| JSONL log schema + flag semantics | Same tooling note; logging-exclusion rationale → an ADR |
| Depth Contract full text + Technical Inventory Checklist detail | `references/knowledge-lifecycle.md` (Capture Plan) — rationale stays in ADR-0003 |
| `config.md` field inventory | `references/metadata-schema.md` |
| KVW check contents / failure priorities / status transitions | `references/knowledge-lifecycle.md` (already canonical) — SKILL.md keeps trigger + names |
| Post-KVW per-step recipes, filenames, thresholds | `references/synthesis-playbook.md` (already canonical) |
| CLAUDE.md verbatim block | A playbook output template |
| Ghost-entries cache reasoning | Tooling note / audit protocol in `references/core-protocols.md` |
| Model-tier table | Reference or deletion; keep the one behavior sentence |
| Invocation pattern (Phases 1–2) | Delete as duplicate of Plan-First; keep the Skill-tool/trust-boundary fact |
| ADR body-format guidance | `references/metadata-schema.md` |
| Query-rewrite technique detail | `references/ai-readiness-playbook.md` (already owns it) |

### 6.5 Which concepts are missing for a mature AI Skill?

Content the skill lacks:

1. **A deployment/source-of-truth model for the skill itself.** Nothing states which copy is canonical, how copies propagate, or how the twelve ghost registrations arose. For a 10-year artifact this is the missing keystone (§2).
2. **A versioning and change-control policy.** ADRs exist (excellent, rare) but SKILL.md carries no version, no changelog, no compatibility statement toward `.knowledge/` data written by older revisions. A KB created under the Jul-6 method will be judged by Jul-10 rules with no migration concept.
3. **Degradation behavior.** What does Knowly do when `index.py` is missing, broken, or the Python runtime is absent? When `.knowledge/` is malformed at the directory level? Today only one failure mode (ghost entries) is specified — at the wrong altitude, in the wrong section.
4. **A self-description of its own architecture.** The skill never states its layering contract ("SKILL.md = behavior + triggers; references = methodology; scripts = implementation; ADRs = rationale"). Every leak this audit found would have been self-diagnosable against one such paragraph. The strongest single addition available.
5. **Behavioral testability.** `scripts/` has `test_index.py`; the behavioral layer — the actual product — has no eval fixtures (does the skill refuse a relayed approval? does it stop at 🔴?). Ten years of tuning behavior with no regression harness means every edit is a blind edit.
6. **Glossary linkage.** `CONTEXT.md` crisply defines Manifest, Sentinel File, Depth Contract, KVW — and SKILL.md never references it, while re-defining several of those terms in its own words. Two glossaries, no bridge.

Where the four-category taxonomy itself strains (classification above still forced the four, as agreed):

- **Triggering surface** — frontmatter `description` decides *whether the skill exists in a conversation at all*. Calling it "AI Behavior" undersells it: no other behavior executes if triggering fails, and it is the only section whose consumer is the *host*, not the model. It deserves first-class status with an explicit single-authority rule against its body duplicate.
- **Safety invariants** — trust boundaries, deletion prohibition, injection defense are not ordinary behavior: they must override methodology and behavior when in conflict, and today nothing says so. A category (or at least a named, headed home) with explicit precedence would prevent them from being tuned away as mere "interaction rules." Their current physical form — unheaded floating paragraphs — is the symptom.
- **Persona** — "You are Knowly, an experienced Knowledge Architect" is neither belief, method, behavior-rule, nor mechanics; it is framing that *generates* behavior. ADR-0010 already showed the cost of unexamined persona (five fictional collaborators). The remaining persona is small and useful, but the taxonomy has no place to put it, which is how persona creep escapes audits.
- **Navigational metadata** — the reference-files table and routing preamble are maps of the artifact, not any of the four categories; unowned, they drift (the 7/8-step mismatch is a map error, not a content error).

---

## 7. Category distribution (primary SKILL.md, by dominant classification)

| Category | Sections | Share of prose (approx.) |
|---|---|---|
| Principle | 3.2, 3.13, 3.14 (+ principle lines buried in 3.10, 3.19, 3.20) | ~10% |
| Methodology | 3.8, 3.9, 3.12, 3.21, 3.23, 3.24 | ~30% |
| AI Behavior | 3.1, 3.3–3.7, 3.10, 3.11, 3.15, 3.17, 3.18, 3.19, 3.20 (triggers) | ~45% |
| Implementation Detail (dominant) | 3.16, 3.20 (host-session) | ~5% |
| Implementation Detail (leaked into other sections) | fragments across 3.10, 3.12, 3.19, 3.22, 3.24 | ~10% |

The headline: the skill is **majority AI Behavior — which is what you asked it to be** — with a healthy delegated methodology layer. The disease is not wholesale misplacement; it is (a) ~10% implementation sediment distributed through otherwise-correct sections, (b) systematic duplication between SKILL.md and its own references (KVW, Post-KVW, query rewriting, reference manifest, frontmatter triggers), and (c) principles scattered and mislabeled in both directions. The two-copy drift (§2) multiplies all of it.

---

*Audit only — no skill file was modified. Recommendations name moves, splits, and deletions; no replacement text was drafted.*
