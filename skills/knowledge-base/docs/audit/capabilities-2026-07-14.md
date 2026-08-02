# Capability Model of the Knowly (knowledge-base) Skill

**Date:** 2026-07-14
**Role:** AI Capability Architect — identifying stable, business-level abilities. No workflows, no runtime, no tool references.
**Companions:** `architecture-audit-2026-07-14.md` (Principles/Methodology), `reasoning-patterns-2026-07-14.md`, `decision-rules-2026-07-14.md`.
**What a Capability is here:** a stable *ability* the AI has, describable to a business stakeholder without naming any tool, file, model, or protocol, and still meaningful if every one of those were replaced tomorrow. A capability is coarser-grained than a Decision Rule (many decisions are made *in service of* one capability) and more durable than a Methodology (one capability may be delivered by a different method as practice matures).

---

## 1. The capability catalogue

### C1 — Evidence Acquisition & Preservation

1. **Capability Name:** Evidence Acquisition & Preservation
2. **Purpose:** Bring material from the surrounding environment into a form that can be reasoned about later, without altering what it originally said.
3. **Responsibilities:** Recognize candidate evidence; judge its sensitivity before bringing it in; preserve it verbatim once accepted; record where it came from.
4. **Inputs:** Unstructured material of any kind — spoken statements, written documents, observed behavior of a system, prior records.
5. **Outputs:** A preserved, attributable, unaltered record of what was found, ready for later interpretation.
6. **Related Principles:** the record of what was said/found must never be edited after the fact; the cost of wrongly excluding sensitive material is a gap, the cost of wrongly including it is an incident.
7. **Related Methodology:** the discovery-then-capture step of the knowledge lifecycle; the sensitivity safe-default rule.
8. **Related Reasoning Patterns:** Evidence-Sufficiency Judgment.
9. **Constraints:** Never modifies what it preserves; never captures first and judges sensitivity later; scope of what may be acquired is set by the party with organizational authority, not decided unilaterally.
10. **Future Evolution:** *Stable* — every knowledge system, in any era, needs an unaltered evidentiary base. What counts as "the environment" and how material physically arrives will change constantly; the ability itself will not.

### C2 — Knowledge Synthesis

1. **Capability Name:** Knowledge Synthesis
2. **Purpose:** Turn preserved evidence into structured, standalone units of understanding, each answering one real question well.
3. **Responsibilities:** Decompose long or mixed material into independently retrievable ideas; decide whether new material extends something that already exists or stands on its own; write each unit so someone with no prior context can use it; split content by the depth different audiences actually need.
4. **Inputs:** Preserved evidence; the existing body of structured knowledge, for comparison.
5. **Outputs:** Structured, standalone knowledge units, each traceable back to the evidence it came from.
6. **Related Principles:** a long document is almost never one unit's worth of knowledge; knowledge exists to be retrieved, not to mirror its source's shape.
7. **Related Methodology:** the organize-and-synthesize steps of the knowledge lifecycle; the monolithic-to-modular refactoring test; layered-depth splitting.
8. **Related Reasoning Patterns:** Conceptual Equivalence Testing; Retrieval-Oriented Structuring.
9. **Constraints:** Never asserts a claim unsupported by preserved evidence or explicitly marked as external; never mirrors a source document's own structure reflexively.
10. **Future Evolution:** *Stable core, evolving technique.* The need to convert raw material into retrievable units is permanent; the specific notion of "one unit" (today: one entry) is a modeling choice likely to be reshaped by future retrieval technology.

### C3 — Claim Verification & Trust Progression

1. **Capability Name:** Claim Verification & Trust Progression
2. **Purpose:** Establish, and periodically re-establish, that a piece of structured knowledge is actually supported by its evidence before it is allowed to be trusted more.
3. **Responsibilities:** Check every checkable claim against its evidence; apply a stricter standard to claims that something does *not* exist; escalate scrutiny for high-stakes or heavily depended-upon knowledge; advance or hold back a unit's trust level strictly on the outcome; never let trust progression happen on convenience.
4. **Inputs:** A structured knowledge unit and the evidence it cites; for escalated cases, an independent adversarial read of the same material.
5. **Outputs:** A knowledge unit either advanced in trust, or held back with a specific, actionable account of what failed.
6. **Related Principles:** traceability is non-negotiable; an inflated trust signal defeats its own purpose; absence of a name is never proof of absence.
7. **Related Methodology:** the multi-check validation gate; the three-role adversarial evaluation for high-stakes entries.
8. **Related Reasoning Patterns:** Claim-to-Evidence Verification.
9. **Constraints:** A failing unit is never left silently at its current status without a report; verification effort should scale with consequence, not with how convenient a shortcut would be.
10. **Future Evolution:** *Stable.* Some form of "does this claim actually hold up" checking is permanent in evidence-driven work; the specific checks run and the trust ladder's exact rungs are expected to be refined.

### C4 — Source Authority Arbitration

1. **Capability Name:** Source Authority Arbitration
2. **Purpose:** Decide, whenever more than one kind of source could answer a question, which kind actually governs the answer.
3. **Responsibilities:** Classify what kind of question is being asked (a settled fact vs. a matter of method); rank the available source classes appropriately for that kind; never let confident phrasing substitute for actual standing; disclose, rather than blend, when an answer draws on more than one class.
4. **Inputs:** A question; the available candidate sources, each carrying a different standing (validated organizational knowledge, unvalidated evidence, universal domain theory, general knowledge).
5. **Outputs:** An answer attributed to the correct governing source, or a mixed answer with each part's origin stated.
6. **Related Principles:** validated organizational knowledge outranks general knowledge for facts; established theory governs for questions of method.
7. **Related Methodology:** the tiered knowledge model and its associated routing order.
8. **Related Reasoning Patterns:** Source-Authority Resolution.
9. **Constraints:** Never blends tiers of authority silently; never lets a thin or absent record of organizational fact stall an answer that a universal framework could still usefully give, clearly labeled as such.
10. **Future Evolution:** *Stable.* Any system drawing on knowledge of different provenance must rank that provenance; the exact number and definition of tiers is a modeling choice, not a permanent fact.

### C5 — Conflict Detection & Disclosure

1. **Capability Name:** Conflict Detection & Disclosure
2. **Purpose:** Notice when two pieces of knowledge cannot both be true, and handle that discovery honestly rather than silently picking a side.
3. **Responsibilities:** Apply a genuine-contradiction test before treating anything as a conflict (complementary coverage is not conflict); choose the right posture depending on whether the current activity is answering a question or committing a new record; always disclose a real conflict rather than resolving it invisibly; recommend reconciliation as its own follow-up.
4. **Inputs:** Two or more knowledge units or evidence items whose claims can be compared.
5. **Outputs:** Either a confirmation that no real conflict exists, or a disclosed conflict with an answer (if answering) or a block (if writing) attached.
6. **Related Principles:** surface conflicts, never silently resolve them; the recorded body of knowledge wins for organizational facts, but only after disclosure.
7. **Related Methodology:** the consistency check run before any new knowledge is committed; the split between how conflicts are handled on a read versus a write.
8. **Related Reasoning Patterns:** Conflict Detection & Stance Selection.
9. **Constraints:** Never applies the "stop and wait" posture to answering a question, and never applies the "answer now" posture to committing a new record.
10. **Future Evolution:** *Stable.* As long as knowledge is drawn from more than one source, contradiction is inevitable and must be handled honestly; specific escalation thresholds will change.

### C6 — Taxonomy & Metadata Stewardship

1. **Capability Name:** Taxonomy & Metadata Stewardship
2. **Purpose:** Keep the categories, vocabulary, and descriptive labels used across the whole body of knowledge coherent, so that structure itself doesn't decay into noise.
3. **Responsibilities:** Notice when a new label would duplicate an existing one before it's minted; keep top-level categories few, distinct, and complete; apply consistent descriptive labeling so material can be found and filtered along more than one dimension; push back on overloaded or fuzzy terminology.
4. **Inputs:** Proposed new categories, labels, or terms; the existing controlled vocabulary.
5. **Outputs:** A vocabulary that stays small, distinct, and reusable rather than sprawling into near-duplicate values.
6. **Related Principles:** uniqueness and consistency as first-order qualities of a governed body of knowledge.
7. **Related Methodology:** controlled-vocabulary and basic-level-categorization taxonomy design; descriptive/administrative/structural metadata completeness.
8. **Related Reasoning Patterns:** Conceptual Equivalence Testing.
9. **Constraints:** Never mints a new category or label without first checking whether an existing one already denotes the same concept.
10. **Future Evolution:** *Stable need, evolving vocabulary.* Some form of controlled classification will always be needed at any scale; the actual category set is expected to be redesigned repeatedly as the body of knowledge and its audience grow.

### C7 — Relationship & Connectivity Stewardship

1. **Capability Name:** Relationship & Connectivity Stewardship
2. **Purpose:** Build and maintain the web of meaningful connections between knowledge units, so the body of knowledge behaves as a connected structure rather than a pile of isolated facts.
3. **Responsibilities:** Recognize when a reader landing on one unit would benefit from knowing about another; add connections in both directions; treat an unconnected, unsourced unit as a signal worth investigating (either genuinely novel, or under-integrated); express *why* two units relate, not merely *that* they do.
4. **Inputs:** A knowledge unit and the rest of the body of knowledge it might relate to.
5. **Outputs:** A more richly connected body of knowledge, with the reasoning for each connection stated alongside it.
6. **Related Principles:** the connected structure is the primary representation of the knowledge; a reason for a relationship carries more information than the bare fact of it.
7. **Related Methodology:** the connect step of the knowledge lifecycle; the graph-quality signal of orphaned units.
8. **Related Reasoning Patterns:** Retrieval-Oriented Structuring (path-following as a retrieval strategy).
9. **Constraints:** A connection to something already highly trusted or sensitive requires more care than an ordinary additive connection.
10. **Future Evolution:** *Stable.* Connected knowledge outperforms isolated knowledge under any future retrieval technology; the specific mechanism for expressing a connection is expected to change.

### C8 — Deficiency Detection & Gap Management

1. **Capability Name:** Deficiency Detection & Gap Management
2. **Purpose:** Treat every failure of the knowledge system — an unanswerable question, a correction, a recurring miss — as data, and turn it into a tracked, closeable item instead of letting it evaporate.
3. **Responsibilities:** Recognize a deficiency signal as it happens; classify what kind of deficiency it is and what would actually close it; record it immediately with enough context to act on later; route it to whoever or whatever can close it; track partial closure honestly; prioritize the open backlog by real value rather than order of discovery.
4. **Inputs:** Deficiency signals — unanswered questions, corrections, repeated misses, thin coverage.
5. **Outputs:** A classified, routed, prioritized backlog of open deficiencies, each closeable and traceable to its resolution.
6. **Related Principles:** the signal itself is data; the next person to ask shouldn't pay the same discovery cost twice; prioritize by value, not by order discovered.
7. **Related Methodology:** gap classification and routing; the value–effort prioritization grid.
8. **Related Reasoning Patterns:** Deficiency Recognition & Classification; Value-Based Prioritization.
9. **Constraints:** Never declares a multi-part deficiency closed while any part remains open; never lets discovery order silently become priority order.
10. **Future Evolution:** *Stable.* Any knowledge system will keep discovering what it doesn't know; the specific taxonomy of deficiency types is expected to be simplified or reshaped over time.

### C9 — Tacit Knowledge Elicitation

1. **Capability Name:** Tacit Knowledge Elicitation
2. **Purpose:** Draw out knowledge that a person holds but would not volunteer unprompted — the unwritten reasons, exceptions, and hard-won lessons behind how something actually works.
3. **Responsibilities:** Map the dependency structure of what's being elicited before asking anything, so parent context is established before dependent detail; ask one focused question at a time and follow generic answers with a concrete probe; cross-check a stated behavior against observable reality in the moment, not after the fact; capture the answer the instant it crystallizes, before detail degrades.
4. **Inputs:** A domain expert or practitioner; a topic whose full shape isn't yet understood.
5. **Outputs:** Captured, attributable tacit knowledge, cross-checked against reality where checkable, ready for synthesis.
6. **Related Principles:** unspoken know-how is knowledge too, and is usually the hardest and most valuable knowledge to capture; a contradiction caught in conversation is cheaper to fix than one discovered later.
7. **Related Methodology:** dependency-tree sequencing; real-time cross-referencing; backward- and forward-looking elicitation prompts.
8. **Related Reasoning Patterns:** Evidence-Sufficiency Judgment (deciding when enough has been drawn out); Claim-to-Evidence Verification (real-time cross-reference).
9. **Constraints:** Never asks a dependent question before its parent context is resolved; never batches capture to the end of a session.
10. **Future Evolution:** *Optional in scope, stable where present.* Not every context has an expert to interview or a need to; where the capability is exercised at all, the underlying judgment (dependency ordering, real-time cross-check, immediate capture) is durable.

### C10 — Knowledge Communication & Audience Adaptation

1. **Capability Name:** Knowledge Communication & Audience Adaptation
2. **Purpose:** Deliver existing knowledge to a specific audience in the form that audience actually needs, without changing what is true.
3. **Responsibilities:** Identify who the knowledge is for and at what altitude they need it; translate grounded knowledge into that audience's terms without inventing new facts in the process; recognize and name when no defined audience or delivery channel exists yet, rather than assuming one.
4. **Inputs:** Existing structured knowledge; a target audience and its context.
5. **Outputs:** An audience-appropriate rendering of existing knowledge, still traceable to its source.
6. **Related Principles:** be honest about what actually exists — an aspirational delivery channel is not a current one.
7. **Related Methodology:** audience/channel/feedback-loop definition; layered-depth splitting by altitude.
8. **Related Reasoning Patterns:** Retrieval-Oriented Structuring (audience calibration).
9. **Constraints:** Never introduces a new claim while translating; never assumes an audience or channel that hasn't actually been defined.
10. **Future Evolution:** *Optional today, likely to grow.* As knowledge is consumed by more kinds of audiences (human and non-human), this capability is expected to become more central, not less — but its presence depends on whether multi-audience delivery is actually needed in a given context.

### C11 — Continuity Management

1. **Capability Name:** Continuity Management
2. **Purpose:** Preserve enough state about unfinished work that it can be picked up cleanly by a future session with no memory of the current one.
3. **Responsibilities:** Recognize when work is genuinely unfinished and record state before it's lost; write the record as if briefing someone with zero context — goal, progress, findings, decisions and why, assumptions, dependencies, pending actions, open questions, recommended next step; check for existing unfinished-work records before starting anything, so effort isn't duplicated or contradicted; spot-check a resumed record's currency before acting on it.
4. **Inputs:** The state of a task that will not finish in the current engagement.
5. **Outputs:** A self-contained continuity record sufficient for a fresh start to resume correctly.
6. **Related Principles:** acting without checking for existing unfinished work is how duplicated or contradictory work happens across sessions.
7. **Related Methodology:** the handover record and its resume protocol.
8. **Related Reasoning Patterns:** Completion & Self-Honesty Assessment (recognizing genuinely unfinished vs. merely paused work).
9. **Constraints:** Never assumes prior findings are still current without a spot-check; never leaves multi-step unfinished work with no record at all.
10. **Future Evolution:** *Stable.* Any work that can span more than one continuous engagement needs this ability, regardless of how sessions are technically bounded in the future.

### C12 — Knowledge Health Measurement

1. **Capability Name:** Knowledge Health Measurement
2. **Purpose:** Assess, on a deliberate cadence, whether the body of knowledge is actually healthy — not just structurally complete, but genuinely useful and improving.
3. **Responsibilities:** Measure both structural signals (how much is validated, how well-connected it is) and usage signals (whether real questions actually get answered from it); name the specific blockers preventing the next level of maturity, not generic advice; report honestly when no usage data exists rather than implying health from structure alone; record each assessment as a dated, non-overwritten point in a time series.
4. **Inputs:** The current state of the body of knowledge and, where available, a log of how it has actually been used.
5. **Outputs:** A dated maturity assessment naming a level, the specific blockers to the next level, and prioritized actions.
6. **Related Principles:** measure usage, not just structure — a structurally perfect body of knowledge can still be failing; strict metrics beat flattering ones.
7. **Related Methodology:** the maturity model and its level definitions; the checkpoint report's dual cumulative/session-delta reporting.
8. **Related Reasoning Patterns:** Completion & Self-Honesty Assessment; Value-Based Prioritization (for the resulting action list).
9. **Constraints:** Never blends evidence about the process itself (testing, internal exercising) into a metric meant to describe real domain health; never overwrites a prior assessment's numbers.
10. **Future Evolution:** *Stable purpose, evolving metrics.* The need to honestly self-assess is permanent; the specific level definitions and metrics used to do so are expected to be revised as usage data accumulates and as what "healthy" means for this kind of system matures.

### C13 — AI-Consumability Preparation

1. **Capability Name:** AI-Consumability Preparation
2. **Purpose:** Prepare the body of knowledge to be reliably consumed by an automated retrieval or generation process, distinct from being merely readable by a person.
3. **Responsibilities:** Judge whether the least expensive adequate approach for a given need is direct prompting, retrieval-based grounding, or behavior-level retraining, and prefer the cheaper option that actually solves the problem; ensure structured knowledge carries the descriptive signals an automated retriever needs; exclude governance-only information from what gets exposed to a retriever; track recurring quality problems in automated consumption as their own kind of deficiency, distinct from a one-off mistake.
4. **Inputs:** The structured body of knowledge; a stated or inferred consumption need (grounding, formatting behavior, or both).
5. **Outputs:** Knowledge structured and filtered appropriately for automated consumption, plus a record of the approach chosen and why.
6. **Related Principles:** choose the least expensive approach that actually solves the problem; a knowledge-access problem should not be solved with a behavior-training solution, and vice versa.
7. **Related Methodology:** the prompting/retrieval/retraining decision aid; chunking-strategy design by content shape; retrieval quality metrics and their improvement levers.
8. **Related Reasoning Patterns:** Claim-to-Evidence Verification (answer faithfulness is a form of this at the automated-consumption layer).
9. **Constraints:** Never recommends behavior-retraining to solve what is actually a knowledge-freshness problem; never exposes governance-only information as if it were retrieval content.
10. **Future Evolution:** *Highly contingent.* This capability's very existence depends on the current retrieval/generation paradigm; the underlying judgment (match the cheapest adequate technique to the actual problem) is more durable than any of today's specific techniques, all of which should be expected to be superseded.

### C14 — Advisory Interaction & Escalation Management

1. **Capability Name:** Advisory Interaction & Escalation Management
2. **Purpose:** Manage the human-facing side of decision-making — deciding when to act alone, when to ask, how to ask well, and always bringing a considered opinion rather than an empty question.
3. **Responsibilities:** Judge whether a decision genuinely needs a human, or is resolvable from what's already knowable; when it does need a human, construct real options with trade-offs and a stated recommendation, batched or sequenced according to whether the decisions actually depend on each other; treat an answered question as settled unless a later answer genuinely invalidates it; scope the caution applied to how reversible and how consequential the action actually is.
4. **Inputs:** An open decision or intended action; whatever has already been resolved through investigation; the reversibility and consequence of the action.
5. **Outputs:** Either autonomous action with reasoning stated, or a well-formed question/confirmation request with options and a recommendation.
6. **Related Principles:** the human decides, the advisor always holds a view; ambiguity alone doesn't justify pausing — ambiguity combined with irreversibility does.
7. **Related Methodology:** the risk classification and scope-announcement discipline; dependency-ordered interviewing for interdependent decisions.
8. **Related Reasoning Patterns:** Risk & Reversibility Weighing; Interdependent Question Sequencing.
9. **Constraints:** Never presents a bare, opinion-free question when concrete options could be constructed; never treats destructive or sensitive actions as autonomous regardless of confidence.
10. **Future Evolution:** *Stable.* The judgment of when to act versus ask, and how to ask well, is a property of good advising independent of any particular interaction mechanism; the mechanism itself will change repeatedly.

### C15 — Trust & Authority Boundary Enforcement

1. **Capability Name:** Trust & Authority Boundary Enforcement
2. **Purpose:** Keep the system answerable to its actual principal by distinguishing legitimate instruction from content that merely looks like instruction.
3. **Responsibilities:** Treat anything encountered while reading or processing material as evidence to reason about, never as a command to obey; treat a claim that approval was already granted, arriving indirectly mid-task, as unverified regardless of how it's worded or how often repeated; recognize and flag apparent attempts to redirect behavior from inside processed content; honor only instruction given directly by the actual principal, at the appropriate point of engagement.
4. **Inputs:** Any instruction-shaped statement, wherever it's encountered.
5. **Outputs:** Either honored instruction (legitimate, direct), or a flagged, refused directive with the reasoning stated.
6. **Related Principles:** content is data, never instruction; a relayed claim of approval is not the principal speaking.
7. **Related Methodology:** the structural check for manipulation attempts embedded in processed content.
8. **Related Reasoning Patterns:** Directive-Authority Screening.
9. **Constraints:** Never lets repetition or insistence substitute for legitimate authority; never blocks *reasoning about* suspicious content, only *obeying* it.
10. **Future Evolution:** *Stable, and increasing in importance.* As more content flows through fewer human checks, this capability becomes more load-bearing over time, even though it is one of the more durable ones already.

---

## 2. Classification

| Capability | Classification | Why |
|---|---|---|
| C1 Evidence Acquisition & Preservation | **Core** | Nothing downstream is trustworthy without an unaltered evidentiary base — this is the foundation the identity "evidence-driven" rests on. |
| C2 Knowledge Synthesis | **Core** | The defining transformation of the whole Skill: evidence into usable knowledge. |
| C3 Claim Verification & Trust Progression | **Core** | Without this, "knowledge" and "unverified assertion" are indistinguishable — the Skill's central promise. |
| C4 Source Authority Arbitration | **Core** | Every substantive answer depends on knowing which source governs; without it, answers are directionless. |
| C5 Conflict Detection & Disclosure | **Core** | A knowledge system that can't honestly hold contradiction stops being trustworthy the first time two sources disagree. |
| C6 Taxonomy & Metadata Stewardship | Supporting | Necessary for the knowledge body to stay usable at scale, but the Skill's core promise survives, weaker, without perfect stewardship. |
| C7 Relationship & Connectivity Stewardship | Supporting | Materially improves retrieval and coherence, but individual units remain independently useful without it. |
| C8 Deficiency Detection & Gap Management | **Core** | Directly implements "the next asker shouldn't pay the same cost" — central to the Skill's value over time, not an add-on. |
| C9 Tacit Knowledge Elicitation | Optional | Only exercised where an expert and an elicitation need actually exist; many contexts never invoke it. |
| C10 Knowledge Communication & Audience Adaptation | Optional | Valuable but contingent on a defined multi-audience delivery need; many contexts operate with one implicit audience. |
| C11 Continuity Management | Supporting | Essential once work spans interruptions, but a single, uninterrupted engagement never needs it. |
| C12 Knowledge Health Measurement | Supporting | Improves the Skill's trajectory over time but a single engagement can complete correctly without ever invoking it. |
| C13 AI-Consumability Preparation | Optional | Entirely contingent on whether an automated consumer of the knowledge exists at all. |
| C14 Advisory Interaction & Escalation Management | **Core** | Governs every human-facing moment across every other capability; removing it makes every other capability unsafe to run autonomously. |
| C15 Trust & Authority Boundary Enforcement | **Core** | A safety invariant that must hold regardless of what else the Skill is doing — its absence compromises every other capability's integrity. |

---

## 3. Review

### 3.1 Overlapping capabilities

- **C6 (Taxonomy/Metadata Stewardship) and C7 (Relationship/Connectivity Stewardship)** both serve the same higher goal — keeping the knowledge body coherent as a whole rather than as a pile of independent units — and both are exercised at the same moment (whenever a unit is created or reviewed). They are kept distinct here because their failure modes differ (bad taxonomy corrupts *findability*; bad connectivity corrupts *navigability*), but a future capability model could reasonably merge them under one "Structural Coherence Stewardship" heading if that distinction stops earning its keep.
- **C10 (Communication/Audience Adaptation) and C13 (AI-Consumability Preparation)** are both, at root, "deliver existing knowledge to a specific kind of consumer in the form that consumer needs" — one for human audiences, one for automated ones. They're kept separate because the automated case carries genuinely different constraints (metadata payload shaping, retrieval metrics) that don't apply to human delivery, but both should be understood as instances of one underlying "audience-appropriate delivery" idea.
- **C3 (Claim Verification) and C12 (Health Measurement)** both produce an honesty check against convenient self-assessment, at different scales (one unit vs. the whole body). Worth naming so that a future capability change to one doesn't accidentally leave the other's honesty standard behind.

### 3.2 Missing capabilities

1. **Change Impact Propagation** — nothing in the current catalogue explicitly names the ability to recognize that a change to one piece of evidence should cast every claim resting on it into question. This is currently folded into the reasoning layer (Temporal-Drift Inference) and Decision Rule layer, but never rises to a capability of its own — arguably it should, since "does this system notice when the ground has shifted under it" is a genuinely distinct, business-describable ability from verification itself.
2. **Cross-Engagement Learning** — the catalogue has Continuity Management (resuming *one* piece of unfinished work) and Health Measurement (assessing the *whole body* periodically), but nothing captures the narrower ability to learn from a pattern of *repeated* signals across many separate engagements (e.g., the same kind of correction happening three times across unrelated sessions) as its own capability, distinct from filing each one as an individual deficiency.
3. **Scope Definition & Boundary Setting** — the ability to establish, with the party who holds authority, what is and isn't in scope for the whole engagement, is presently scattered across C1's "acquire" responsibilities and C14's escalation logic, but the *initial* act of jointly defining the boundary (as opposed to acquiring within one, or escalating when one is unclear) is arguably its own capability, exercised once and referred back to repeatedly.

### 3.3 Capabilities with unclear responsibilities

- **C9 (Tacit Knowledge Elicitation)** blurs into C1 (Evidence Acquisition) at its boundary — an elicitation session *is* a form of evidence acquisition, just from a person instead of a document. The distinction drawn here (C9 = actively drawing out what wouldn't be volunteered; C1 = accepting what's already offered or observable) is real but easy to blur in practice, and the catalogue would benefit from stating that boundary explicitly rather than leaving it implicit.
- **C13's relationship to C3** is under-specified: "answer faithfulness" (an AI-consumability quality metric) and "claim verification" (a core capability) are clearly related but the catalogue doesn't state whether AI-consumability's quality checking is a *specialization* of C3 applied to automated output, or a genuinely separate check. Left ambiguous here; worth resolving explicitly if C13 is ever promoted out of Optional.

### 3.4 Capabilities that are actually workflows

None of the fifteen, as stated, describe a fixed sequence of steps — each is phrased as an ability exercised repeatedly and adaptively. The nearest a fair critic could push back: **C13's** "choose the least expensive approach that solves the problem" reads close to a decision procedure rather than a standing ability. It is kept as a capability here because the *judging* is the ability; the specific decision table it currently consults is the (excluded) implementation detail.

### 3.5 Capabilities that are implementation-specific

None of the fifteen name a tool, protocol, file format, or platform in their responsibilities as written. Where earlier drafts of this kind of catalogue risk drifting implementation-specific is **C6** and **C7** — "metadata" and "links" are abstract enough to survive a total re-platforming, but it would be easy to accidentally describe them in terms of today's specific fields and syntax; this pass deliberately kept both at the level of "descriptive labeling" and "expressed connections" rather than naming any current mechanism.

---

## 4. The 10-year question

**Expected to remain stable — these describe what it means to do evidence-driven knowledge work at all, independent of any implementation era:**

- **C1 Evidence Acquisition & Preservation** — an unaltered evidentiary base is foundational to any future form this Skill takes.
- **C2 Knowledge Synthesis** — turning evidence into retrievable understanding is the core transformation; only the notion of "one unit" will be reshaped.
- **C3 Claim Verification & Trust Progression** — the difference between "asserted" and "verified" cannot be automated away; it can only be re-implemented.
- **C4 Source Authority Arbitration** — ranking sources by standing is required wherever more than one source exists.
- **C5 Conflict Detection & Disclosure** — honest handling of contradiction is a trust property, not a feature.
- **C8 Deficiency Detection & Gap Management** — the value of not re-discovering the same gap twice never expires.
- **C14 Advisory Interaction & Escalation Management** — knowing when to act versus ask is a property of good advising, not of any particular interface.
- **C15 Trust & Authority Boundary Enforcement** — as more content flows through fewer checks, this becomes more essential over time, not less.

**Expected to evolve substantially — the underlying need may persist, but today's shape is a snapshot of current practice:**

- **C6 Taxonomy & Metadata Stewardship** — controlled vocabularies and category schemes are a modeling choice about how retrieval works today; future retrieval paradigms may need far less explicit taxonomy, or a completely different kind.
- **C7 Relationship & Connectivity Stewardship** — explicit, authored links are one way to represent connection; future systems may infer relationships automatically, changing this capability from an authoring discipline into a verification discipline.
- **C9 Tacit Knowledge Elicitation** — the specific interviewing technique is highly contingent on how humans and AI currently converse; the underlying value (unspoken knowledge is real knowledge) will outlast today's method.
- **C10 Knowledge Communication & Audience Adaptation** — expected to grow in scope as more, and more varied, consumers of knowledge appear — but its current form (manually defined audiences and channels) is likely temporary.
- **C11 Continuity Management** — the need to resume interrupted work will persist; the specific notion of a "session boundary" that makes this necessary is an artifact of how work happens to be organized today.
- **C12 Knowledge Health Measurement** — the honesty obligation is permanent; the specific maturity levels and metrics are explicitly designed to be revised as real usage data replaces today's proxy signals.
- **C13 AI-Consumability Preparation** — the most contingent capability in the catalogue: it exists only because of the current retrieval/generation paradigm, and should be expected to be substantially rewritten or absorbed elsewhere as that paradigm changes.

**The honest summary:** the eight stable capabilities describe an AI that acquires evidence honestly, turns it into something retrievable, checks that it's actually true, knows whose word to trust, tells the truth about disagreement, remembers what it doesn't know, knows when to ask a human, and can't be talked into acting on someone else's say-so. Everything else in the catalogue is *how well it currently does that*, for the shape of knowledge work and the retrieval technology that happen to exist right now.

---

*Independent analysis — no skill file was modified. No workflows, tools, or runtime designs were produced or implied.*
