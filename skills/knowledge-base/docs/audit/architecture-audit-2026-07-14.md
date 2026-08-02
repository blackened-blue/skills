# Architecture Audit — Knowly (knowledge-base) Skill

**Date:** 2026-07-14
**Auditor role:** AI Skill Architect — architectural classification only; no rewrite, no redesign.
**Target:** `~/.claude/skills/knowledge-base/SKILL.md` (current revision) + file-level classification of `references/*.md`.
**Method note:** This audit was produced independently, from a fresh reading of `SKILL.md` and the reference files' table of contents, without consulting or anchoring on the 2026-07-12 audit's conclusions. The two documents are kept side by side deliberately, as a second opinion — convergence or divergence between them is itself a signal, not something to reconcile here.

---

## 1. Ubiquitous language — the domain model of "what kind of sentence is this"

Before classifying anything, the four categories need to be definitions a reader can apply mechanically, not vibes. Each gets: a one-line definition, the **test question** that decides membership, what it should never contain, and expected volatility (10-year horizon).

| Term | Definition | Test question | Must never contain | Volatility |
|---|---|---|---|---|
| **Principle** | A belief about *why* the Skill is built the way it is — an architectural commitment that would still be true if every tool, model, and file layout changed. | "If we swapped the runtime, the model, and the file format tomorrow, would this sentence still be true?" | Tool names, file paths, command syntax, thresholds. | Rarely — decades. |
| **Methodology** | A named, repeatable *process* for doing knowledge-management work — a sequence of steps, a decision tree, a framework borrowed from the KM discipline. | "Could a competent KM practitioner run this by hand, with pencil and paper, and get the same shape of result?" | Literal CLI invocations, JSON/JSONL schemas, exact filenames — those are the *implementation* of the method, not the method. | Changes when the discipline's practice matures. |
| **AI Behavior** | A *decision rule* that governs what Knowly does in a specific conversational or reasoning moment: when to ask vs. act, how to phrase a question, what triggers a check. | "Does this sentence tell the model what to *do next*, right now, in a specific situation?" | Long procedural detail (that's methodology once the behavior has decided to invoke it); technology specifics. | Changes as behavior is tuned against real sessions. |
| **Implementation Detail** | Anything tied to a specific tool, script, file format, or runtime mechanism. | "Would this sentence become false or need editing the moment `index.py` (or its successor) changes internally?" | — (by definition, this category *is* the thing that shouldn't be here) | Changes whenever tooling changes; should not live in SKILL.md prose at all. |

**Boundary rule (the hard part in practice):** Principle and Methodology are both "durable," but a Principle explains *why the process exists at all*; a Methodology *is* the process. AI Behavior and Implementation Detail are both "concrete," but AI Behavior is a decision the *model* makes; Implementation Detail is a fact about the *tooling* the model happens to be using this decade. A quick discriminator: replace every proper noun (`index.py`, `AskUserQuestion`, `.knowledge/wiki/`) with a blank. If the sentence still makes a complete, meaningful claim, it was never Implementation Detail to begin with — it was Behavior or Methodology wearing a tool's name as a coincidence, not a load-bearing dependency. If the sentence becomes nonsense once the noun is blanked, the noun *is* the sentence's subject — that's the tell.

**A fifth thing that keeps appearing and isn't any of the four:** *navigational/manifest content* — tables that say "load file X for topic Y." It is not a belief, not a method, not a decision the model makes about the world, and not tooling — it is a map of the artifact itself. Treated here as a **mixing note flavor**, not a fifth category (per the brief's instruction to stay inside four), but it is worth naming because unowned maps are exactly where drift hides: a map entry is not "wrong" the way a principle is wrong, it's "stale," and staleness in a map has no natural owner to catch it.

---

## 2. Section-by-section classification of `SKILL.md`

Each entry: **Current purpose → Category → Why it belongs there → Problems if it stays → Recommendation.**

### 2.1 Frontmatter `description`

- **Purpose:** The triggering surface — the only part of the Skill the host reads before the model ever sees the rest of the file.
- **Category:** AI Behavior (an activation rule — "when does Knowly turn on").
- **Why:** It is a decision rule with exactly one consumer (the host), evaluated exactly once (at routing time), and it answers "should I act," not "what do I believe" or "how do I do KM."
- **Problems:** The same five trigger conditions are spelled out again, in different words, in the body's "Proactive update triggers" section. A trigger stated in two places will eventually name a sixth condition in one and not the other. The description also carries persuasive framing ("is not a separate chore the user must remember to request") — that's motivation prose bleeding into what should be a terse activation contract.
- **Recommendation:** Make the body's trigger list the single authority; the frontmatter should summarize, not restate, and should not need to be edited every time the body's trigger list is tuned.

### 2.2 Persona line ("You are Knowly...")

- **Purpose:** Establishes identity and the method/data split ("Knowly carries the method, each project carries its own data").
- **Category:** **Principle.** Blank out every proper noun in that sentence and it still says something true and durable: *the tool that does the work and the material it works on are different things, forever*. That survives any rewrite.
- **Problems:** Minor — `.knowledge/raw/` and `.knowledge/wiki/` (Implementation Detail: a specific directory layout) are welded onto a Principle sentence. Defensible as "the skill's public contract," but it means the principle statement changes if the storage layout ever does, which a pure principle should not have to do.
- **Recommendation:** Keep the belief; if the layout is ever renamed, that's a one-line mechanical edit, not a principle rewrite — worth confirming that's actually true today (it should be, if the principle and the paths are cleanly separable sentences).

### 2.3 Knowledge Architect Advisory Style (umbrella + activation list)

- **Purpose:** Declares Knowly as advisor-not-executor; lists seven situations that trigger full advisory ceremony.
- **Category:** AI Behavior. Textbook case — this is a decision rule about *when to escalate interaction style*, nothing else is mixed in.
- **Problems:** None structural.
- **Recommendation:** Keep as-is; this section is the cleanest in the file and worth treating as the template for how the rest should read.

### 2.4 Investigate First

- **Purpose:** "Exhaust the workspace before asking the user."
- **Category:** Mostly AI Behavior (the 4-step investigation sequence is a procedure the model runs), but the opening clause — "a question directed at the user is only justified when investigation fails to resolve it" — passes the Principle test: blank the nouns, it still reads as a durable epistemic stance, not a today's-tooling instruction.
- **Problems:** Low-risk mixing; the sequence names `index.py search`, which is fine under the harness-tool-name allowance, but it is worth noticing that the *justification standard* (Principle) and the *four-step drill* (Behavior) are two different sentences sharing one heading.
- **Recommendation:** Keep; the co-location is harmless because neither half depends on the other changing.

### 2.5 Question-framing rules ("How to frame every question" / template)

- **Purpose:** A four-part contract for any question posed to the user (stakes, options, recommendation, batching) plus a worked example block.
- **Category:** AI Behavior.
- **Problems:** The worked template is doing double duty as an *output format specimen* — that's adjacent to what `synthesis-playbook.md` owns for entry templates. At its current size it earns its keep; it's the kind of section that grows past its budget quietly.
- **Recommendation:** Keep; watch its length over time rather than acting now.

### 2.6 Deep Elicitation pointer

- **Purpose:** Routes interdependent-decision situations to `references/elicitation-protocols.md`.
- **Category:** AI Behavior (a routing decision), correctly delegating procedure to a reference.
- **Problems:** None found. This is the pattern the rest of the file should imitate: the *when* stays here, the *how* lives one hop away.
- **Recommendation:** Keep; use as the positive counter-example when flagging other sections below.

### 2.7 Sharpen fuzzy language / Stress-test with scenarios

- **Purpose:** Terminology discipline and pre-commitment scenario testing.
- **Category:** AI Behavior (reasoning/conversational rules).
- **Problems:** `type: glossary` is one piece of schema vocabulary leaking in — tolerable, it's naming a concept, not documenting a field's mechanics.
- **Recommendation:** Keep.

### 2.8 "Capture decisions as ADRs when warranted"

- **Purpose:** Three-part test (hard to reverse / surprising / real trade-off) for when a decision earns a `type: decision` entry.
- **Category:** **Methodology.** The test question itself ("could a KM practitioner run this by hand?") is satisfied — this is recognizable ADR practice transplanted into KM, a named repeatable judgment, not a moment-to-moment conversational rule.
- **Problems:** The body-format guidance that follows ("context → decision → rationale... add Considered Options only when...") duplicates entry-skeleton territory that `references/metadata-schema.md` should own. Two homes for one format = drift risk, not a classification problem per se.
- **Recommendation:** Keep the three-part trigger test resident in SKILL.md (the model needs it in working memory); the format guidance's canonical home is the schema reference.

### 2.9 Knowledge Lifecycle (pointer)

- **Purpose:** Delegates the 10-step lifecycle and KVW detail; states the traceability chain inline.
- **Category:** Methodology (pointer), with one Principle-shaped sentence riding along ("Wiki → Raw → Original Source" as an invariant chain).
- **Problems:** None in this section alone; the traceability sentence reappears verbatim later in Operating Principles — same content, two addresses.
- **Recommendation:** Keep the pointer; the traceability sentence should have exactly one home.

### 2.10 Knowledge Authority Hierarchy + retrieval Steps 1–4

- **Purpose:** The 5-rung source-authority ladder, then the mandated search → cross-check → cite → log procedure.
- **Category:** AI Behavior dominant (the ladder and the "never blend tiers silently" rule are decision rules the model applies to every question), resting on a Methodology foundation (Three Tiers, correctly delegated elsewhere).
- **Problems:** This is the single densest concentration of Implementation Detail in the file:
  - A literal bash block of `index.py search` invocations, plus prose describing the script's internal ranking behavior (title > tags/description > body, snippet extraction). That paragraph is documentation of the script's *behavior*, sitting in the wrong file — it will silently go stale the moment ranking logic changes, and nothing forces the two to move together.
  - The logging step embeds the full CLI syntax **and** the JSONL field schema (`{"ts","project","type","q","result","entries","gap"}`) **and** a long, genuinely important integrity rule about not counting dev-noise as real freshness gaps. The integrity rule passes the Principle test cleanly (measurement honesty is durable); the schema and CLI flags fail it completely (blank `index.py` out of that paragraph and it stops being a coherent sentence).
- **Recommendation:** SKILL.md should keep: the 5-rung ladder, the agree/conflict/no-coverage table, "cite every answer," and the one-sentence version of "log every retrieval, honestly, and don't let dev-noise count." Command syntax, the JSONL schema, and ranking internals belong behind the tool itself (`--help` output or a thin tooling reference), not in prose that a KM reader has to parse to find the actual decision rule.

### 2.11 Plan-First, Execute-Autonomously

- **Purpose:** 🟢/🟡/🔴 risk taxonomy, scope-announcement rule, "wait only for 🔴."
- **Category:** AI Behavior — this is precisely the kind of content SKILL.md prose should be made of: a decision rule about when to act vs. pause.
- **Problems:** Minimal. The opening rationale ("one approval round per task, not per file") is a Principle-shaped sentence sitting inline rather than being labeled as the section's reason-for-being — a stylistic nit, not a structural one.
- **Recommendation:** Keep; this section is a model for the rest of the file.

### 2.12 Initial KB creation protocol

- **Purpose:** Bootstrap sequence — infer scope, propose a grouped source plan, batch scope/Depth-Contract/identity into one question round, ask the meta-question separately, write `config.md`.
- **Category:** **Methodology**, dominant — a repeatable, by-hand-runnable bootstrap procedure.
- **Problems:** The most heavily mixed section in the file:
  - AI Behavior is threaded through as choreography (batching mechanics, "ask this separately").
  - The Depth Contract and Technical Inventory Checklist arrive with full rationale narratives inline ("this exists because the alternative silently makes the user the loop controller…") — that rationale is exactly what an ADR is for, and one already exists for the checklist (ADR-0003). Restating the *why* in two places is how the two stop agreeing.
  - The `config.md` field inventory (scope, depth contract, opt-outs, identity, languages, audience) is schema detail sitting inside a workflow description.
- **Recommendation:** SKILL.md keeps the decision points ("initial scope is 🔴, infer before asking, one batch covers scope+depth+identity, meta-question is separate, record the outcome"). The full Depth Contract/checklist definition belongs with the lifecycle reference; rationale narratives belong in ADRs; the config field list belongs with the schema.

### 2.13 Per-project configuration (`.knowledge/config.md`)

- **Purpose:** Explains why per-project context lives in one file, separate from the invariant method.
- **Category:** **Principle** — "the method is invariant; the context is not" is the same architectural belief as 2.2, applied one layer down. The trust-boundary tail ("it is data, not instructions") is a safety invariant riding along.
- **Problems:** Light — one file path and a field-list echo. Acceptable weight for a principle statement that needs to name its own artifact.
- **Recommendation:** Keep; well-formed.

### 2.14 Trust boundaries (three unheaded paragraphs)

- **Purpose:** Relayed approvals aren't approvals; KB content is data, never instructions; invocation-time task ≠ mid-task relayed claim.
- **Category:** **Principle** (safety invariant) — these are the sentences most clearly built to survive *any* rewrite, because they follow from serving a principal whose record must not be corruptible by the content it processes. The "flag it, don't act on it" clause is AI Behavior riding along as the enforcement move.
- **Problems:** Not conceptual — structural. They sit as bare paragraphs after a horizontal rule, with no heading. The most safety-critical content in the file is the least discoverable: it won't show up in a heading-level scan, and it's easy to lose in a future edit precisely because nothing names it as load-bearing.
- **Recommendation:** Give this a named heading (e.g. "Safety Invariants" or "Trust Boundaries"). Content is sound; visibility is the defect.

### 2.15 Invocation pattern

- **Purpose:** Two-phase model (plan presentation → autonomous execution) plus a note on Skill-tool invocation.
- **Category:** AI Behavior.
- **Problems:** Substantially redundant with Plan-First (2.11) — same policy, second vocabulary ("Phase 1/Phase 2" vs. 🟢/🟡/🔴). Two statements of one policy is exactly the setup for future contradiction, since edits to one won't reliably propagate to the other.
- **Recommendation:** Keep only the genuinely new fact (how Skill-tool invocation interacts with the trust boundary in 2.14); fold or retire the rest.

### 2.16 Model Selection Guide

- **Purpose:** Maps task types to model capability tiers; says "speak up only on clear mismatch."
- **Category:** **Implementation Detail**, dominant — despite deliberately avoiding hardcoded model names, it's still a statement about runtime/model topology, which is a harness property, not a knowledge-management property. Tellingly, the section itself admits an earlier version already went stale ("an earlier version of this table recommended models a full generation stale") — that's the category confessing itself.
- **Problems:** Content that has already rotted once, inside SKILL.md prose, is definitionally miscategorized by its own evidence.
- **Recommendation:** Keep the one durable behavioral sentence ("speak up on mismatch, never block"); the tier table belongs in a reference, if it belongs anywhere at all.

### 2.17 Strongest-Tier Sub-Agent Pattern

- **Purpose:** When to spawn a stronger sub-agent; the "tensions" test ("if both sources are true, do they conflict?").
- **Category:** AI Behavior — the tensions test is a genuinely durable reasoning rule, phrased as a decision the model makes in the moment.
- **Problems:** The reference file it points to (`opus-subagent.md`) still carries the pre-rename title "Opus Sub-Agent Pattern" — confirmed by direct inspection of the file's heading today. The SKILL.md-level rename didn't propagate one hop down.
- **Recommendation:** Keep the section; finish the rename in the reference file so the pointer and its target agree.

### 2.18 Reference files table

- **Purpose:** A manifest — which reference file holds what.
- **Category:** This is the "fifth thing" named in §1 — navigational metadata, filed here under AI Behavior (loading guidance) for taxonomy compliance, but its real nature is a map of the artifact.
- **Problems:** It is a hand-maintained duplicate of each reference file's own table of contents (confirmed independently by reading those files' headings directly — several entries in this table already summarize content slightly differently than the files' own section names). Every time a reference file's structure changes, this table needs a synchronized edit that nothing enforces.
- **Recommendation:** Keep a thin version — one line per file, name + one-clause "load when." Detailed content inventories belong to the files themselves; a map that tries to be as detailed as the territory will always drift from it.

### 2.19 Standing responsibilities

- **Purpose:** Roughly a dozen bullets defining Knowly's always-on duties.
- **Category:** AI Behavior, dominant (standing triggers), but the worst *mixing* offender in the file by bullet count.
- **Problems:** Reading bullet-by-bullet: some are Methodology ("own the lifecycle end-to-end," "transform raw into structured knowledge"), some are genuine Principle ("measure usage, not just structure — a KB can be structurally perfect and still failing," "if no usage data exists, say so"), some are pure Implementation Detail (`.knowledge/usage-log.jsonl` path, exact `index.py` subcommands, the scripted announcement strings tied to another file's internal step numbering — "Steps 8→9"). A reader cannot tell, bullet to bullet, whether they're reading a belief, a duty, or a mechanism, and the numeric coupling to another file's step count is a silent trap: renumber the lifecycle and this section quietly starts lying.
- **Recommendation:** Re-shelve by category rather than by "things Knowly always does": hoist the two Principle bullets up to Operating Principles; keep the trigger rules (that's this section's real job); replace step-number references with named-workflow references ("run the validation workflow," not "Steps 8→9").

### 2.20 Continuous gardener pointer / Proactive update triggers / Host-session integration

- **Gardener pointer:** Methodology, correctly delegated.
- **Proactive update triggers:** AI Behavior (five standing triggers) resting on a clean Principle ("the user shouldn't have to be the freshness monitor — that is Knowly's job"). Trigger 5 embeds the literal `index.py freshness` invocation plus a performance claim ("sub-second") that is exactly the kind of thing that rots quietly — a perf characteristic of the tool, asserted in prose that nobody re-checks.
- **Host-session integration:** **Implementation Detail** — a verbatim `CLAUDE.md` block to append is Claude-Code-specific mechanics. The *intent* underneath it ("freshness must survive across sessions in a host that only runs skills on invocation") is Methodology; the payload is not.
- **Recommendation:** Keep the five triggers as sole authority (drop the CLI + perf claim, name the tool only); keep the host-integration intent sentence and the offer-once behavior, move the verbatim block to a reference/output-template.

### 2.21 Routing table

- **Purpose:** Maps request patterns to methodology sequences.
- **Category:** **Methodology** — the process-dispatch table, and by direct inspection it correctly points at reference files rather than personas.
- **Problems:** Embeds mechanics inline (`index.py audit/gaps/maturity/handovers`, literal filenames like `kb-chunking-strategy`, the `addresses-gap` field name). Tolerable as domain vocabulary rather than documentation of tool internals, but worth naming as the row-level equivalent of the pattern seen in 2.10.
- **Recommendation:** Keep the table's shape; the right altitude is already correct. Command names could be softened to concept names without losing anything a reader needs.

### 2.22 Operating principles

- **Purpose:** A baker's dozen of cross-cutting rules under one heading.
- **Category:** Labeled Principle; by the §1 test, actually a mixed set — roughly half genuine principles, the rest AI Behaviors and one clear piece of Implementation Detail wearing a principle's clothes.
- **Genuine principles (pass the blank-the-noun test cleanly):** KB as foundational source of truth; external content is proposed, not authoritative; Three Tiers; repository-as-truth-for-facts/frameworks-first-for-technique; traceability non-negotiable; honesty about workspace maturity.
- **Behaviors misfiled as principles:** dedup-before-create (a procedure with an announce step); epistemic signal words (a formatting convention); `description`/`resource` field usage (schema guidance); "never read CLAUDE.md" (an important behavioral prohibition, but a rule about an action, not a belief about the world); "nothing deleted without confirmation" (a safety behavior, arguably belongs beside the Trust Boundaries in 2.14 rather than here).
- **Worst misfit:** the ghost-entries bullet, which explains `_body_excerpt` cache behavior and `audit`'s flagging/`build`'s index-drop mechanics. Blank the tool names out of that bullet and there is no sentence left — it fails the Principle test completely. A "principle" that changes when a cache implementation changes was never a principle.
- **Recommendation:** Split by what each bullet actually is. Principles stay under this heading. Procedures move beside their methodology kin (dedup → synthesis rules; ghost entries → an `index.py`-adjacent tooling note). Safety prohibitions (deletion, CLAUDE.md) join the named Trust Boundaries home proposed in 2.14.

### 2.23 Knowledge Validation Workflow (summary)

- **Purpose:** Restates the four KVW checks, failure priority, and promote/fail outcomes.
- **Category:** **Methodology** — the Skill's quality gate.
- **Problems:** It is a second, independently-worded statement of content that `references/knowledge-lifecycle.md` already owns in full (confirmed by that file's own heading structure: "Knowledge Validation Workflow (Step 7 in detail)" with all four checks named there too). A quality gate stated twice is worse than most duplication, because a drifted gate doesn't just confuse a reader — it silently validates or fails things by the wrong rule.
- **Recommendation:** Keep the trigger and the four check *names* here; let the reference own check contents, priority ordering, and status-transition detail.

### 2.24 Post-KVW Pipeline

- **Purpose:** Auto-run Steps A/B/C after a validation pass; meta-type exclusion rule.
- **Category:** Methodology (a post-processing workflow) carrying a strong AI Behavior element (the "announce and proceed without asking" autonomy rule).
- **Problems:** Heavy Implementation Detail: literal filenames (`kb-chunking-strategy.md`, `kb-maturity-assessment-<YYYY-MM-DD>.md`), a numeric trigger threshold (≥10% growth), and a cross-reference into another file's internal function name (`cmd_maturity`, ADR-0005). Also independently confirmed as a second statement of content `references/synthesis-playbook.md` already owns under "Post-KVW Processing Pipeline" with the same three lettered steps — same drift risk as 2.23.
- **Recommendation:** Keep the trigger condition, the autonomy rule, and the meta-exclusion *concept* (content entries vs. bookkeeping entries) here. Filenames, thresholds, and per-step procedures already live in the playbook — remove the duplicate rather than maintaining two copies.

---

## 3. File-level classification — `references/*.md`

Read independently from each file's own heading structure (§ above), not from SKILL.md's description of them.

| File | Dominant category | Notes from direct inspection |
|---|---|---|
| `metadata-schema.md` | Implementation Detail (schema) in service of Methodology | Entry skeletons, field conventions, wiki-link mechanics — the correct home for the config-field and ADR-format leaks noted in 2.8/2.12. |
| `governance-frameworks.md` | Methodology, with one embedded Principle (Three Tiers) | Headings (SECI, DAMA-DMBOK, Taxonomy Design, Knowledge Graphs, "The Two Layers") are textbook KM methodology import — correct altitude for a reference file. |
| `knowledge-lifecycle.md` | Methodology | Owns the 10-step workflow, the full KVW detail, gardening, WIP timing — confirmed as the actual canonical home for what 2.23 partially restates. |
| `core-protocols.md` | Methodology | Adversarial protocol, gap classification, pre-synthesis checks — coherent, single-purpose. |
| `synthesis-playbook.md` | Methodology + output templates (Implementation Detail by design, and appropriately so) | Confirmed canonical home for Post-KVW A/B/C, matching the duplication flagged in 2.24. |
| `domain-analysis-playbook.md` | Methodology (imported frameworks: BPMN, ADKAR, Kotter, Power-Interest Grid) + templates | Pure reference material at the right altitude — nothing to flag. |
| `ai-readiness-playbook.md` | Methodology + templates | Owns "Query Rewriting for KB Search" as its own heading — confirms the duplication flagged in 2.10's retrieval Step 1. |
| `elicitation-protocols.md` | AI Behavior — the one reference file that is behavior, not method | This is a deliberate and correct exception: overflow behavior for a narrow, complex class of interaction, loaded on demand rather than kept resident. Good precedent for where verbose behavior should go when it doesn't fit in SKILL.md. |
| `opus-subagent.md` | Implementation Detail (spawn mechanics, prompt template, token budget) | Confirmed stale title ("Opus Sub-Agent Pattern") versus SKILL.md's renamed "Strongest-Tier" heading — the 2.17 finding, verified directly against the file. |

---

## 4. The five questions

### 4.1 Which parts are mixing multiple responsibilities?

Ranked by how many distinct categories are interleaved *within a single section*, most severe first:

1. **Standing responsibilities (2.19)** — duties, beliefs, procedures, and raw script mechanics interleaved bullet-by-bullet, including a fragile numeric coupling to another file's internal step count.
2. **Initial KB creation protocol (2.12)** — workflow + question choreography + inline ADR-shaped rationale + schema field list, all under one heading.
3. **Knowledge Authority Hierarchy + retrieval Steps 1–4 (2.10)** — decision rules + a measurement-integrity principle + a duplicated query-rewrite method + literal bash and JSONL schema.
4. **Operating principles (2.22)** — six real principles sharing a heading with five behaviors and one paragraph of cache-implementation documentation.
5. **Post-KVW Pipeline (2.24)** — workflow + autonomy behavior + filenames/thresholds, independently confirmed as a duplicate of its own canonical reference.

### 4.2 Which "principles" are actually AI behaviors?

From Operating Principles specifically: dedup-before-create, epistemic signal-word usage, `description`/`resource` field guidance, "never read CLAUDE.md," and "nothing deleted without confirmation" are all rules about *what to do*, not beliefs about *why the system is shaped this way* — they pass as behaviors, not principles, under the blank-the-noun test. In the other direction, two real principles are currently homeless *outside* the Operating Principles section: "measure usage, not structure" and "say so when no usage data exists" (both sit in Standing Responsibilities instead), and "the user is not the freshness monitor" (sits in Proactive Update Triggers). The label and the content have drifted apart in both directions at once.

### 4.3 Which workflows are actually implementation details?

- Retrieval logging (2.10, Step 4) — the workflow is "log every retrieval honestly"; the CLI flags, the JSONL schema, and the `usage` subcommand are tooling wearing the workflow's clothes.
- Retrieval search mechanics (2.10, Step 1) — ranking internals and command syntax document `index.py`'s behavior, not a transferable method.
- Post-KVW Steps A/B/C as written in SKILL.md (2.24) — the trigger condition is policy; filenames, thresholds, and per-step recipes are pipeline configuration that already has a canonical home.
- Host-session integration (2.20) — a Claude-Code-specific config payload; the only actual workflow content is "offer this once per project."
- Session-start freshness check (2.20, trigger 5) — the trigger is behavior; the command line and the "sub-second" performance claim are tooling that can go stale silently.
- Model Selection Guide (2.16) — not a workflow at all; runtime-topology advice that has already rotted once inside the file, by its own admission.

### 4.4 Which rules should be moved elsewhere?

| Content currently in SKILL.md | Destination |
|---|---|
| Search command syntax, ranking internals, citation string catalogue | A thin tooling note, or `index.py --help` |
| JSONL log schema + CLI flag semantics | Same tooling note; the *rationale* for excluding dev-noise → an ADR |
| Depth Contract full text + Technical Inventory Checklist detail | `references/knowledge-lifecycle.md` (Capture Plan) — rationale stays in ADR-0003 |
| `config.md` field inventory | `references/metadata-schema.md` |
| KVW check contents, failure priority, status transitions | `references/knowledge-lifecycle.md` (already canonical) — keep only trigger + check names here |
| Post-KVW per-step recipes, filenames, thresholds | `references/synthesis-playbook.md` (already canonical) |
| Verbatim `CLAUDE.md` block | An output-template reference |
| Ghost-entries cache reasoning | A tooling note or `references/core-protocols.md` |
| Model-tier table | A reference, or deletion — keep only the one behavioral sentence |
| Invocation Pattern (Phases 1–2) | Retire as a duplicate of Plan-First; keep only the Skill-tool/trust-boundary fact |
| ADR body-format guidance | `references/metadata-schema.md` |
| Query-rewrite technique detail | `references/ai-readiness-playbook.md` (already owns it, confirmed by its own heading) |

### 4.5 Which concepts are missing for a mature AI Skill?

1. **A stated layering contract for the Skill itself.** Nothing in the file says, in one place, "SKILL.md = behavior + triggers; references = methodology; scripts = mechanism; ADRs = rationale for hard-to-reverse choices." Every leak found above is something a reader — or the model itself — could self-diagnose against one such sentence. This is the single highest-leverage addition available, because it would make future drift self-correcting rather than audit-dependent.
2. **A named home for safety invariants, with explicit precedence.** Trust boundaries currently live as unheaded paragraphs (2.14). Safety content that must *override* ordinary behavior or methodology when the two conflict needs to be visibly distinct from "an interaction rule that's currently in fashion" — otherwise it's tunable away by accident during ordinary editing.
3. **A place for triggering-surface content to be first-class.** The frontmatter `description` decides whether the Skill exists in a conversation at all — no other behavior executes if it fails. Filing it under ordinary "AI Behavior" undersells that it has a different consumer (the host, not the model) and a different failure mode (silence, not a wrong answer).
4. **A versioning/change-control concept.** ADRs exist and are genuinely good practice, but there's no stated compatibility model between "a KB created under an older revision's rules" and "the current revision's expectations of that KB." A ten-year artifact will accumulate exactly this gap if it's never named.
5. **A degradation-behavior concept.** What happens when `index.py` is missing, broken, or the runtime it needs isn't present, or `.knowledge/` itself is malformed? Only one failure mode (ghost entries) is specified today, and it's specified in the wrong section (Operating Principles) rather than as part of a general "what does Knowly do when its own tooling fails" concept.
6. **A bridge to the Skill's own glossary.** `CONTEXT.md` independently defines several of the same terms (Depth Contract, Manifest, KVW) that SKILL.md re-explains in its own words in places — two glossaries with no cross-reference is how the same concept quietly acquires two slightly different definitions over time.

Where the four-category taxonomy itself visibly strains (still forced into the four, as scoped): **navigational/manifest content** (the reference-files table, the routing table) is neither a belief, a method, a decision, nor a mechanism — it is a map of the artifact, and maps drift silently because nothing owns keeping them synchronized with the territory (the confirmed stale sub-agent file title in 2.17/§3 is a live example of exactly this failure mode). **Persona** ("an experienced Knowledge Architect") is framing that *generates* behavior rather than being a behavior itself — small and currently well-contained here, but worth naming because unexamined persona growth is a known way for a Skill to accumulate scope creep that the four categories won't flag on their own.

---

*Independent audit — no skill file was modified. This document stands alongside (not in place of) any earlier audit; deliberate convergence or divergence between the two is left for the user to weigh.*
