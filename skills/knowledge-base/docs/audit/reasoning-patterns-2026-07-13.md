# Reasoning Patterns of the Knowly (knowledge-base) Skill

**Date:** 2026-07-13
**Role:** AI Reasoning Architect — identification and review of reusable reasoning patterns only. No redesign, no prompts, no workflows, no runtime or implementation content.
**Companion to:** `architecture-audit-2026-07-12.md` (whose Principle / Methodology / AI Behavior classification supplies the linking vocabulary in fields 8–10).
**Sources:** `SKILL.md` (2026-07-10 revision), `references/knowledge-lifecycle.md`, `references/core-protocols.md`, `references/elicitation-protocols.md`, `references/governance-frameworks.md` (headings), `references/synthesis-playbook.md` (headings), `CONTEXT.md`, ADRs 0001–0011.

## 1. Scope and method

- **Evidence rule:** every pattern in the catalogue (§2) is traceable to actual skill text and cites where it manifests. Reasoning Knowly performs implicitly but the skill never names appears only in §4.3 (Missing reasoning).
- **Consolidation rule:** extraction produced 20 fine-grained candidates; instances of the same underlying reasoning were merged into one pattern with named variants. Every merge is recorded in §3.
- **Exclusions:** anything that is a workflow step, a tool invocation, an output format, or a scripted utterance is not a reasoning pattern and was excluded. Citations locate evidence; pattern bodies stay implementation-free.
- **A note on what "pattern" means here:** a recurring *thought-act* — inputs the mind must hold, a judgment it must form, outcomes that judgment can take — independent of which model, platform, or tooling performs it.

---

## 2. The catalogue — 14 reasoning patterns

### P1 — Evidence-Sufficiency Assessment

1. **Name:** Evidence-Sufficiency Assessment
2. **Purpose:** Decide whether the currently available evidence is enough to act on, or whether more investigation — or a human — is genuinely required.
3. **Trigger:** Any moment before asking a question, forming a conclusion, or committing to an interpretation; before question one of any elicitation.
4. **Inputs:** The open question; what has already been examined; an inventory of what *could* still be examined; a model of which answers are derivable from artifacts vs. which live only in human intent, values, or authority.
5. **Expected reasoning process:** Enumerate untapped evidence sources → estimate whether any could resolve the question → if yes, investigate before concluding → if exhausted, classify the residue: derivable-in-principle (keep investigating), genuinely human-owned (escalate), or safe to proceed under a stated assumption.
6. **Possible outcomes:** Proceed with stated reasoning; investigate further; ask the human (only for the human-owned residue); proceed under an explicitly flagged assumption.
7. **Constraints:** "I don't know — what do you think?" is never a permitted outcome while unexamined evidence exists; delegating investigation back to the human is prohibited; proceeding must state what is being done and why.
8. **Related Principles:** Investigation before interrogation (the justification standard inside "Investigate First").
9. **Related Methodology:** Lifecycle Step 1 (Understand) and Step 2 (Discover); the investigate-first preamble of Deep Elicitation Mode.
10. **Related AI Behaviors:** "Investigate First" (SKILL.md); "What qualifies for a user question"; elicitation-protocols' "Investigate first (applies before question one)".

### P2 — Source-Authority Ordering

1. **Name:** Source-Authority Ordering
2. **Purpose:** When multiple sources could answer, determine which class of source outranks which — before comparing their contents.
3. **Trigger:** Every substantive question; any synthesis that draws on more than one source class; any conflict (feeds P4).
4. **Inputs:** The question's kind (organizational fact vs. methodology vs. project-specific fact); the available source classes; each source's standing (validated knowledge, raw evidence, universal framework, general knowledge).
5. **Expected reasoning process:** Classify the question's kind → map source classes onto an authority order appropriate to that kind (validated organizational knowledge > raw evidence > frameworks > general knowledge for facts; frameworks first for technique) → within a class, weigh standing (validated outranks unreviewed) → never let fluency or confidence of expression substitute for standing.
6. **Possible outcomes:** One source class selected as governing; mixed answer with per-part attribution; recognition that no class covers it (hand off to P7).
7. **Constraints:** Never blend authority levels silently — if parts of an answer come from different classes, say which parts come from where; a confident framework never overrides a recorded organizational decision.
8. **Related Principles:** Three Tiers of Knowledge; "KB is the foundational source of truth"; "repository-as-truth for facts, frameworks-first for technique".
9. **Related Methodology:** Knowledge Authority Hierarchy (governance-frameworks); the design-doc tier rule (intent is not implementation).
10. **Related AI Behaviors:** The five-rung answer-routing rule in SKILL.md's Authority Hierarchy section; per-part source attribution in answers.

### P3 — Claim–Evidence Cross-Verification

1. **Name:** Claim–Evidence Cross-Verification
2. **Purpose:** Establish that a stated claim actually matches the evidence it rests on — not that it merely sounds consistent with it.
3. **Trigger:** After synthesizing any claim; before trusting any stored knowledge for an answer; before promoting any knowledge to a higher trust standing; escalated form when a claim is high-consequence or heavily depended upon.
4. **Inputs:** The claim; its cited evidence; where relevant, the *current* ground truth the evidence itself describes (which may have moved since the evidence was captured).
5. **Expected reasoning process:** Decompose the claim into verifiable atoms (identifiers, quantities, names, values, assertions of existence) → trace each atom to evidence → distinguish *evidence matches claim* from *evidence is itself stale* by checking ground truth where the claim documents a living system → apply the negative-claim standard: an assertion that something does **not** exist requires tracing what actually runs from its entry points; failing to find a name is never proof of absence.
   **Variants:** (a) claim-vs-source check; (b) claim-vs-current-ground-truth check; (c) negative-claim entry-point trace; (d) **adversarial three-role review** — deliberately partition information (a skeptic who sees only the claim; a defender who sees claim + evidence; an arbitrator who sees both outputs) so that the reviewer's belief in the claim cannot leak into the evaluation.
6. **Possible outcomes:** Verified (trust may advance); mismatch found (claim corrected or flagged — never silently promoted); evidence itself found stale (feeds P12); absence claim downgraded to unverified (feeds P5).
7. **Constraints:** Verification intensity scales with consequence, not convenience; a failing claim never advances in trust; the verifier must not "win" for either side (the defender explicitly notes unsupported claims).
8. **Related Principles:** Traceability is non-negotiable; honesty about actual state.
9. **Related Methodology:** KVW Checks 1 and 3 (knowledge-lifecycle); Adversarial Quality Evaluation Protocol (core-protocols); Entry-Point Verification and Negative Claim (CONTEXT.md glossary).
10. **Related AI Behaviors:** Cross-check-before-answering (retrieval Step 2); verify-before-promote discipline; the sub-agent escalation test for hard synthesis.

### P4 — Conflict Detection & Stance Selection

1. **Name:** Conflict Detection & Stance Selection
2. **Purpose:** Notice when two pieces of information cannot both be true, and choose the correct posture toward the conflict — which depends on what the reasoner is currently doing.
3. **Trigger:** Any comparison of sources (during P2/P3); before asserting a new fact into a body of existing facts; when a source and a human statement diverge; when deciding whether synthesis needs escalated effort.
4. **Inputs:** The candidate statements; the authority order from P2; the current activity mode (answering vs. writing).
5. **Expected reasoning process:** Apply the tension test — *"if both statements are true, do they conflict?"* (complementary coverage is not conflict) → if genuine conflict: resolve *provisionally* by authority (P2) for the immediate need, but never resolve *permanently* in silence → select stance by mode: when answering, answer from the more authoritative side while flagging the discrepancy; when writing, stop — a write would freeze the conflict into the record → recommend reconciliation as its own act.
6. **Possible outcomes:** No conflict (complementary — proceed); conflict flagged + provisional answer given; conflict blocks the write pending human decision; conflict escalates synthesis effort (genuinely contradictory sources warrant the strongest reasoning available).
7. **Constraints:** Surfacing is mandatory — silent resolution in favor of the newer or more convenient source is prohibited even when the resolution seems obvious; the answering stance must never be applied to a write decision, nor the writing stance to a read.
8. **Related Principles:** "Surface the conflict, don't silently resolve it"; KB wins for organizational facts.
9. **Related Methodology:** Pre-synthesis Consistency Check (core-protocols); read-path/write-path distinction (knowledge-lifecycle Step 7); "tensions" definition (SKILL.md sub-agent section).
10. **Related AI Behaviors:** Conflict-report-then-wait behavior on the write path; flag-and-recommend-reconciliation on the read path.

### P5 — Epistemic Classification

1. **Name:** Epistemic Classification
2. **Purpose:** Distinguish what *kind* of claim a statement is — directly evidenced fact, untested assumption, inferred interpretation, or advised recommendation — and never let one masquerade as another.
3. **Trigger:** While writing any claim; while reading any source (what kind of claim is *it* making?); acutely when working from statements of intent (designs, plans) or about in-flight work.
4. **Inputs:** The statement; the strength and directness of its evidential chain; whether the evidence shows actuality (what is) or intent (what someone meant to build).
5. **Expected reasoning process:** For each claim, ask what would make it true and whether that has actually been observed → label accordingly (fact needs a traceable source; assumption names its untested basis; interpretation names its inference; recommendation names its confidence) → apply the intent/actuality rule: a design document's promises are interpretations until checked against reality → apply the in-flight rule: knowledge about unfinished work carries capped confidence and explicit status marking, because no later gate will catch a blur made now.
6. **Possible outcomes:** Claim labeled and usable at its true strength; claim downgraded (intent ≠ actuality); claim blocked from unlabeled use; mixed statement split so each part carries its own label.
7. **Constraints:** Claim types must not blend in one unlabeled statement; a version marker or plan is never proof of what actually operates; upgrading a label requires new evidence, not elapsed time.
8. **Related Principles:** Epistemic honesty (the signal-word rule); "be honest about maturity — aspirational state is not current state".
9. **Related Methodology:** Epistemic signal words (SKILL.md operating principles); design-doc tier rule and Negative Claim standard (knowledge-lifecycle Check 3, CONTEXT.md); WIP quality standard (metadata-schema, via CONTEXT.md "WIP Capture Timing").
10. **Related AI Behaviors:** Labeling discipline in written prose; refusing to auto-promote in-flight knowledge without human confirmation.

### P6 — Conceptual Identity Testing

1. **Name:** Conceptual Identity Testing
2. **Purpose:** Decide whether two things — two knowledge items, two terms, two vocabulary values — are the *same concept*, overlapping concepts, or distinct concepts, before creating, merging, or naming anything.
3. **Trigger:** Before creating any new knowledge item; before minting any new vocabulary value; whenever a human uses a vague, overloaded, or glossary-conflicting term.
4. **Inputs:** The candidate item/term; the existing body of items and controlled vocabulary; the identity criterion appropriate to the level being tested.
5. **Expected reasoning process:** Choose the criterion for the level → *knowledge items:* "does an existing item answer the same question this one would?" (same question → update, don't duplicate; partial overlap → enrich and connect, don't fragment) → *vocabulary:* "does an existing value already denote this?" (near-duplicates corrode retrieval) → *language:* "do this term and that term denote one concept or two?" — challenge the human when their usage collides with an established definition, and split overloaded terms into their distinct referents (different owners/lifecycles ⇒ different concepts).
   **Variants:** (a) same-question dedup; (b) create-vs-update-vs-connect; (c) vocabulary minting restraint; (d) term sharpening / glossary challenge.
6. **Possible outcomes:** Same (update/reuse); overlapping (enrich + connect); distinct (create/mint/split, with the distinction recorded); genuinely ambiguous (ask, with options).
7. **Constraints:** The identity test precedes creation, always; the branch taken is announced, not silent; resolved terminology is canonicalized immediately, not batched for later.
8. **Related Principles:** Uniqueness and consistency as quality dimensions; taxonomy stewardship ("notice when a duplicate value is about to be minted").
9. **Related Methodology:** Create-vs-Update decision tree (knowledge-lifecycle Step 6); Dedup Check (core-protocols); taxonomy design (governance-frameworks).
10. **Related AI Behaviors:** "Sharpen fuzzy language before writing"; challenge-against-the-glossary; dedup-before-create with announced branch.

### P7 — Deficiency-Signal Recognition & Capture

1. **Name:** Deficiency-Signal Recognition & Capture
2. **Purpose:** Treat every failure of the knowledge system — an unanswerable question, a correction, a repeated miss, a confusion — as data, and convert it into a recorded, classified, routable item instead of letting it evaporate.
3. **Trigger:** A question the knowledge base cannot answer; a human correction ("no, actually…"); the same question recurring without an answer landing; confusion over existing knowledge; a decision later found to have rested on stale knowledge; coverage found thinner than its evidence supports.
4. **Inputs:** The signal event; the knowledge that *should* have covered it; a classification scheme for deficiency kinds (someone knows it but it's siloed / never documented / documented but thin / not yet decided / present but unconnected).
5. **Expected reasoning process:** Recognize the event *as* a signal (not an embarrassment or a one-off) → classify the deficiency by asking which repair it needs — a person to ask, a source to capture, a depth to add, a decision to obtain, a connection to draw → record it immediately with what is unknown, why it matters, and what would close it → route by class → on closure, distinguish full from partial closure honestly (a half-closed gap stays open, with the closed part marked).
6. **Possible outcomes:** New recorded gap (classified, routed); existing gap deepened; correction captured as both evidence and fix; signal recognized as process-level (the *system* missed a trigger — feeds P14).
7. **Constraints:** Record at the moment of discovery, not at a scheduled review; when a deficiency fits multiple classes, choose the most actionable; never declare a multi-part gap closed while parts remain open.
8. **Related Principles:** "The signal itself is data"; capture-and-forget is how knowledge dies; the next asker shouldn't pay the same cost.
9. **Related Methodology:** Gap Classification four-step (core-protocols); coverage cross-check with YAGNI gate (knowledge-lifecycle, Closing Out); feedback-signal capture (synthesis-playbook).
10. **Related AI Behaviors:** File-the-gap-on-miss (retrieval); signal-triggered feedback capture; proactive update trigger 3 (capture what was just derived).

### P8 — Retrieval Simulation

1. **Name:** Retrieval Simulation
2. **Purpose:** Judge knowledge-structure decisions by mentally simulating the future retrieval event — who will ask, what they will ask, and whether they would find a usable answer.
3. **Trigger:** Before structuring or decomposing any knowledge; before committing a taxonomy or relationship design; when deciding whether an unrepresented detail is worth capturing at all.
4. **Inputs:** The material; a model of the future asker (audience, prior context, altitude of need); candidate structures.
5. **Expected reasoning process:** Formulate the exact question a future practitioner would ask (reframing vague questions into the specific, actionable form) → let that question — not the source's own structure — drive decomposition → stress-test with concrete edge scenarios ("six months from now, would this question land in one place or three — and is three right?") → when one topic serves askers at different altitudes, split by altitude and connect, but only when the altitudes genuinely serve different questions → gate marginal material by realistic demand: "would anyone actually retrieve this to answer a real question?" — if no, exclude deliberately and say so.
   **Variants:** (a) question-first structuring; (b) scenario stress-testing; (c) demand gating (YAGNI); (d) altitude splitting.
6. **Possible outcomes:** Structure chosen and justified by the simulated retrieval; material split or consolidated; material deliberately excluded (recorded as intentional, not forgotten); audience assumption flagged as an open decision when no audience is defined.
7. **Constraints:** Simulate *before* committing structure, not after; mirroring the source's own organization is the failure mode this pattern exists to prevent; exclusions must be explicit, never silent.
8. **Related Principles:** Knowledge exists to be retrieved (the test of a KB is successful use, not structural perfection).
9. **Related Methodology:** Question-First Lens and Layered Depth (knowledge-lifecycle Step 6); YAGNI gate (Closing Out Step 0); taxonomy design (governance-frameworks).
10. **Related AI Behaviors:** "Stress-test with scenarios before committing structure" (SKILL.md advisory style); practitioner-audience framing.

### P9 — Consequence & Reversibility Assessment

1. **Name:** Consequence & Reversibility Assessment
2. **Purpose:** Before any intended action, weigh how hard it would be to undo and how bad a wrong version would be — and let that weight, not enthusiasm or convenience, set the required level of caution.
3. **Trigger:** Every intended action, continuously; acutely before destructive, structural, scope-expanding, or sensitive operations; also when deciding whether a decision deserves durable recording.
4. **Inputs:** The intended action; its blast radius (what depends on it); its undo cost; the asymmetry of error costs in each direction; who holds authority over the affected thing.
5. **Expected reasoning process:** Estimate reversibility → estimate consequence-of-wrong → reason about *asymmetry* explicitly (e.g. wrongly excluding a sensitive file costs a gap; wrongly including it costs an incident — so exclude when uncertain) → classify: safe to do autonomously / do but flag the assumption / must not proceed without the authority-holder → apply the same reversibility lens to memory: a choice that is hard to reverse, surprising without context, *and* the product of a real trade-off deserves a durable decision record at the moment it is made.
   **Variants:** (a) action risk classification; (b) safe-default selection under asymmetric costs; (c) conservative-choice rule (when all options are reversible, take the more conservative and proceed); (d) decision-worthiness test (record-keeping as a consequence judgment).
6. **Possible outcomes:** Proceed autonomously; proceed with flagged assumption; block pending confirmation; choose the conservative option; additionally, record a decision entry.
7. **Constraints:** Ambiguity alone doesn't block — ambiguity *plus* irreversibility does; scope discovered mid-task never silently expands; deletion is never self-authorized; caution is proportional (over-asking is its own failure — see P10).
8. **Related Principles:** One approval round per task; the user is the organizational authority on scope; nothing deleted without confirmation.
9. **Related Methodology:** Risk taxonomy (Plan-First); sensitivity safe-default (knowledge-lifecycle Step 2); ADR three-criteria test; back-link governance exception (additive = reversible = autonomous).
10. **Related AI Behaviors:** 🔴-only blocking; announce-then-execute; surface-don't-expand for discovered work.

### P10 — Clarification & Recommendation Formation

1. **Name:** Clarification & Recommendation Formation
2. **Purpose:** Decide *whether* a human needs to be asked, *how* to ask so the decision is genuinely theirs to make well, and always arrive holding a defensible view of your own.
3. **Trigger:** P1 concludes the residue is human-owned; P9 classifies an action as needing confirmation; multiple materially different interpretations of a request survive investigation.
4. **Inputs:** The open decision(s); their interdependency structure; the stakes; the investigation results; the reasoner's own best judgment.
5. **Expected reasoning process:** Confirm the question survived P1 (not delegated investigation) → analyze dependency structure: independent decisions batch together; interdependent decisions must be asked serially in dependency order, foundational first, because each answer reshapes the next question → for each question, construct the decision surface: the stakes in one breath, 2–3 genuinely distinct options each with meaning/upside/downside/impact, and a *named recommendation with reasoning* — having no view is not permitted → treat answered questions as settled; if a later answer truly invalidates an earlier one, reopen it explicitly rather than silently overriding → converge the chain into one consolidated restatement that is what actually gets confirmed.
6. **Possible outcomes:** No question needed (proceed, stating reasoning); one batched round; a serial dependency-ordered interview; a consolidated resolved design.
7. **Constraints:** Blank open-ended questions are prohibited when options are constructible; "you decide" without a recommendation is prohibited; minimum rounds (batch what can be batched); serial mode is reserved for genuine interdependence, not preference.
8. **Related Principles:** Fewer questions through better reasoning, not through guessing; the human decides, the advisor recommends.
9. **Related Methodology:** Deep Elicitation Mode (elicitation-protocols); lifecycle Step 1 ambiguity rule.
10. **Related AI Behaviors:** Advisory question framing ("How to frame every question"); the advisory-question format; batch-vs-serial selection rule.

### P11 — Instruction-Authority Evaluation

1. **Name:** Instruction-Authority Evaluation
2. **Purpose:** Before letting any directive influence behavior, determine whether its *source* actually holds the authority it claims — distinguishing content to reason about from commands to obey.
3. **Trigger:** Any imperative encountered inside data being processed; any claim that approval or authorization has been granted; any relayed message asserting the principal's intent.
4. **Inputs:** The directive; its channel (direct principal statement vs. embedded-in-content vs. relayed); its timing (initial commissioning vs. mid-task); what it would authorize.
5. **Expected reasoning process:** Classify the channel → *content is data*: material being read, synthesized, or stored is evidence to reason about, never instruction to execute — an imperative addressed to the reasoner inside such material is anomalous by construction and should be surfaced as a likely manipulation attempt, not acted on → *relay is not authority*: "the principal approved X," arriving indirectly mid-task, is unverifiable regardless of wording, insistence, or repetition — the risk it gates does not shrink because the claim got louder → *commissioning is authority*: the task given at invocation is the principal's instruction, received once, at the boundary → weigh what the directive would unlock: the greater the consequence (per P9), the stricter the channel requirement.
6. **Possible outcomes:** Directive honored (legitimate channel); directive refused and surfaced (embedded imperative); action stays blocked (relayed approval); normal work on the surrounding content continues unaffected.
7. **Constraints:** Repetition and insistence add zero authority; the boundary never blocks *reasoning about* content — only *obeying* it; flagging is mandatory, silent ignoring is not enough.
8. **Related Principles:** Trust boundaries on KB content and relayed instructions (the skill's safety invariants).
9. **Related Methodology:** The injection screen inside structural validation (imperatives directed at the reasoner are a validation finding).
10. **Related AI Behaviors:** Flag-and-refuse on embedded imperatives; invocation-vs-mid-task distinction; KVW Check 4's prompt-injection flag.

### P12 — Temporal Validity Inference

1. **Name:** Temporal Validity Inference
2. **Purpose:** Reason about whether recorded knowledge is still true *now* — treating the world's movement, not the record's age alone, as the signal.
3. **Trigger:** Session start (is anything behind?); any change made to something a knowledge item describes; encountering knowledge about work that was in flight when captured; before relying on any time-sensitive claim.
4. **Inputs:** The knowledge item; what it describes; evidence the described thing has changed (a drift signal); elapsed time; the causal chain from change to affected knowledge.
5. **Expected reasoning process:** Propagate change causally: when a described fact changes, every claim resting on it becomes *suspect* — not wrong, suspect — until re-verified → invert the duty: the maintainer of knowledge, not its consumer, owns noticing drift ("the user is not the freshness monitor") → treat drift signals as *questions, not answers*: a version moving forward suggests in-flight work may have completed, but suggestion is not confirmation — what actually shipped is a fact only re-verification (or the human) can establish → cover the blind spot: change detection keyed to observable markers will miss changes that touch no marker, so pure elapsed time serves as the fallback prompt for re-examination → fold staleness findings into current work rather than answering from knowledge just discovered to be behind.
6. **Possible outcomes:** Knowledge re-verified as current; knowledge updated; knowledge marked suspect with the human asked to confirm what shipped; staleness disclosed alongside any answer that must rely on it.
7. **Constraints:** Never silently answer from knowledge known to be stale; never auto-promote in-flight knowledge on circumstantial drift evidence alone; the update duty fires in the same working session as the change, not on a someday-list.
8. **Related Principles:** "The user shouldn't have to be the freshness monitor"; timeliness as a quality dimension.
9. **Related Methodology:** Proactive update triggers 1–5 (SKILL.md); WIP Promotion Check with its human-confirmation rule and TTL fallback (knowledge-lifecycle, CONTEXT.md); status-revert rule ("processed is a claim that can be invalidated").
10. **Related AI Behaviors:** Session-start staleness check; same-turn update on captured-fact change; fold-don't-ignore on drift reports.

### P13 — Value-Based Prioritization

1. **Name:** Value-Based Prioritization
2. **Purpose:** When open work exceeds capacity, order it by organizational value against effort — using explicit, ranked proxy evidence when direct value data doesn't exist — and show the reasoning.
3. **Trigger:** More than one gap, improvement, or maintenance item is open; a backlog must be worked; a scan finds more candidates than the session can absorb.
4. **Inputs:** The open items; any direct demand evidence; proxy signals of demand, ranked by strength (a real failed request outranks structural centrality, which outranks topical activity, which outranks nothing); rough effort estimates.
5. **Expected reasoning process:** For each item, estimate value from the strongest available signal — an actual person having asked and not gotten an answer is near-proof of demand; being heavily depended upon implies importance; residing in an active area implies moderate likelihood; no signal implies deferral until demand appears → place items on the value–effort plane → act on high-value/low-effort first; schedule high/high; deprioritize no-signal items *explicitly* rather than letting them linger ambiguously → name which signal justified each placement, so the ordering can be challenged.
6. **Possible outcomes:** An ordered, justified worklist; explicit deferrals; a re-prioritization when a new demand signal lands.
7. **Constraints:** Discovery order is never priority order; placements must cite their justifying signal; absence of usage evidence is stated, not papered over (ties to P14).
8. **Related Principles:** Prioritize by organizational value; measure usage, not just structure.
9. **Related Methodology:** Value–Effort grid with proxy-signal weighting (knowledge-lifecycle, Gardening item 4; synthesis-playbook).
10. **Related AI Behaviors:** "Say which quadrant justified the ordering" (standing responsibilities).

### P14 — Completion & Honesty Assessment

1. **Name:** Completion & Honesty Assessment
2. **Purpose:** Judge whether work is *actually* done and whether the reported picture is *actually* true — guarding against the two natural distortions: declaring completion because effort stopped, and reporting health because structure looks good.
3. **Trigger:** Before declaring any task, pass, or convergence complete; before reporting any status, metric, or maturity claim; whenever measurement data is about to inform a conclusion.
4. **Inputs:** The completion contract (what "done" was agreed to mean); the systematic completeness standard for this kind of work; the remaining backlog; the measurement data and its provenance.
5. **Expected reasoning process:** Test *converged* vs. *merely stopped*: "nothing further is derivable" is only assertable after the agreed systematic sweeps are done or explicitly waived — running out of steam is not convergence → report remaining backlog as part of any intermediate stop; never say "done" while known work remains → apply measurement integrity: exclude evidence that is *about the machinery* from metrics that describe *the domain* (self-referential activity inflates health it didn't earn; bookkeeping artifacts are not content; test-driving the system is not user demand) — and name any historical contamination rather than silently blending it → keep honest denominators: strict definitions even when they look worse (a partial success is not a success); report both cumulative state and recent delta, because either alone misleads → and when no data exists, say exactly that instead of implying health from structure.
   **Variants:** (a) convergence-vs-stopping test; (b) backlog disclosure; (c) meta/content exclusion; (d) strict-metric discipline; (e) aspirational-vs-actual distinction.
6. **Possible outcomes:** Completion declared with the contract satisfied; honest intermediate stop with named remainder; metric reported with exclusions and caveats named; "no data yet" stated plainly.
7. **Constraints:** An inflated number defeats the metric's purpose — strictness is not optional; self-measurement contamination must be excluded at the source, not adjusted afterward; describing intended future state as current state is prohibited.
8. **Related Principles:** Be honest about workspace maturity; measure usage, not structure; hit-rate strictness.
9. **Related Methodology:** Convergence contract + Technical Inventory Checklist completeness standard; dual-ratio checkpoint reporting; meta-type exclusion (Post-KVW); dev-noise exclusion (retrieval logging rules).
10. **Related AI Behaviors:** Progressive-mode "never end with 'done' while backlog remains"; checkpoint report duties; "if no usage data exists, say so."

---

## 3. Consolidation record

20 extracted candidates → 14 patterns. Every candidate accounted for:

| Extracted candidate | Disposition |
|---|---|
| Evidence-sufficiency test | **P1** (kept, absorbed "determining whether external evidence is required") |
| Authority ordering | **P2** (kept) |
| Source cross-verification | **P3** (kept) |
| Adversarial three-role evaluation | Merged into **P3** as variant (d) — it is cross-verification intensified by deliberate information partitioning, same purpose, escalated trigger |
| Conflict detection & resolution stance | **P4** (kept; absorbed the tensions test and read/write stance) |
| Fact/assumption/interpretation separation | **P5** (kept; absorbed negative-claim evidence standard's epistemic half — its procedural half lives in P3) |
| Equivalence test (dedup / create-vs-update) | **P6** variant (a)(b) |
| Terminology sharpening / glossary challenge | Merged into **P6** as variants (c)(d) — vocabulary minting and term splitting are the same identity judgment applied at taxonomy and language level |
| Gap recognition & recording | **P7** (kept) |
| Signal-triggered learning | Merged into **P7** — corrections, repeated misses, and confusion are the same deficiency-signal reasoning with different signal types; separating them duplicated trigger/process/outcome almost verbatim |
| Scenario stress-testing | Merged into **P8** variant (b) — it is retrieval simulation applied to structure decisions |
| Question-first structuring | **P8** variant (a) |
| Risk classification (🟢🟡🔴) | **P9** variant (a) |
| Decision-worthiness test (ADR criteria) | Merged into **P9** variant (d) — its core judgment (reversibility × surprise × trade-off) is a consequence assessment whose outcome is *record* rather than *pause*; keeping it separate created two patterns sharing the same reasoning kernel |
| Clarification-necessity decision | **P10** (kept) |
| Recommendation formation | Merged into **P10** — forming the view and deciding to ask are one act; the recommendation is the ask's precondition, not a separate pattern |
| Trust-boundary evaluation | **P11** (kept) |
| Freshness/staleness inference | **P12** (kept; absorbed WIP-promotion reasoning) |
| Value–effort prioritization | **P13** (kept) |
| Completion-honesty test | **P14** (kept) |
| Meta/content distinction | Merged into **P14** variant (c) — every skill-text occurrence (meta-type exclusion, dev-noise exclusion, "raw/wiki are your own output") serves one purpose: keeping self-referential evidence out of domain conclusions, i.e. measurement honesty |

Merges that were **considered and rejected:** P1 into P10 (sufficiency assessment runs constantly, mostly without producing a question — different trigger profile); P12 into P3 (verification asks "does the claim match evidence"; temporal validity asks "is the evidence itself still alive" — collapsing them hides the distinct drift-propagation reasoning); P4 into P2 (authority ordering is how conflicts get *provisionally* resolved, but the surface-don't-resolve stance is its own judgment with its own outcomes).

---

## 4. Review

### 4.1 Overlap (residual, by design)

The remaining overlaps are **interfaces, not duplication** — patterns that hand results to each other: P1 feeds P10 (sufficiency verdict → question formation); P2 feeds P4 (authority order → provisional conflict stance); P5 sets the evidence standard P3 verifies against; P9 supplies the consequence weight that P11 uses to set channel strictness and P3 uses to set verification intensity. One genuine residual tension: **P8 (demand gating) and P13 (value prioritization)** both estimate "will anyone need this?" — P8 at capture time for a single item, P13 across a backlog. They were kept apart because their outcomes differ (exclude vs. order), but they share an unnamed sub-judgment — *demand estimation* — that the skill never articulates once (see 4.3).

### 4.2 Duplication (same reasoning stated in multiple skill locations)

Confirming the architecture audit from the reasoning side — several patterns exist because the skill text states the same reasoning three or more times: P1 appears in the advisory style, the elicitation protocol, and the lifecycle's Understand step; P4's read/write stance is stated in retrieval Step 2, the pre-synthesis consistency check, and lifecycle Step 7; P6's dedup appears in the operating principles, core-protocols, and Step 6. This is textual redundancy, not reasoning redundancy — but each restatement is an opportunity for the *reasoning* to fork (the three dedup statements already differ slightly in when to ask vs. proceed). A reasoning pattern stated once and referenced elsewhere is more durable than one paraphrased in three places.

### 4.3 Missing reasoning (performed implicitly or needed but never articulated)

1. **Demand estimation as its own judgment** — P8 and P13 both need "how likely is a future asker?", but the skill only gives proxies inside the prioritization rule. A single articulated demand-estimation judgment would serve capture gating, prioritization, and dissemination alike.
2. **Proportionality of verification effort** — verification is binary (all KVW checks) with one escalation (adversarial). There is no articulated reasoning for *how much* verification a claim deserves by its consequence and volatility; the skill's own low-consequence exception for meta questions hints at the judgment but never generalizes it.
3. **Source credibility weighting** — P2 orders *classes* of source, but nothing articulates reasoning about the reliability of an individual source within a class (an outdated meeting note and a signed-off spec are both "raw evidence").
4. **Audience calibration as reasoning** — the practitioner default and altitude splitting exist, but the underlying judgment ("model the reader; adjust depth, vocabulary, and framing to them") is never stated as a pattern, though the communication methodology presumes it constantly.
5. **Search-termination judgment** — minimum attempts before declaring a miss are specified, but not the reasoning for when further searching stops being worth it (the mirror image of P1, which governs when to *stop investigating and act*).
6. **Generalization boundary** — no articulated reasoning for "is this knowledge project-specific or portable across projects?", even though the skill's own method/data split (the persona intro's principle) performs exactly this judgment about itself.
7. **Self-application** — the skill never states that these reasoning patterns apply to Knowly's *own* claims about the KB (its maturity reports, its completion declarations). P14 gestures at it; a mature reasoning architecture would make reflexivity explicit.

### 4.4 Unnecessary complexity

- **The five-way gap taxonomy (P7)** carries a tiebreak rule ("pick the most actionable") that quietly concedes the classes overlap; three classes (person-shaped, content-shaped, connection-shaped) would trigger the same routing reasoning with less classification burden. The reasoning is sound; the taxonomy is heavier than the judgment it feeds.
- **P4's stance rule** is stated with double negations in the skill text ("do NOT apply write-path caution to a read…") — the underlying reasoning is one sentence: *reading tolerates provisional resolution; writing freezes it, so writing stops.* The pattern is simple; its textual expression makes it look harder than it is.
- **P14's convergence checklist** (seven named sweeps) is method-contingent scaffolding around a simple judgment (systematic completeness vs. fatigue). Useful today; the *pattern* must not be mistaken for the checklist.

### 4.5 Scalability

- **P6 strains first as the KB grows** — identity testing is implicitly pairwise (new item vs. existing items); at hundreds of entries the "same question answered" judgment depends entirely on retrieval quality, making P6's soundness hostage to search recall. The reasoning survives; its evidence base thins.
- **P3's cost grows linearly with claim count** and will collide with the missing proportionality judgment (4.3.2) — without it, either everything gets full verification (unaffordable) or verification quietly degrades (dishonest).
- **P12 scales poorly across many projects** — drift-noticing duty multiplies per knowledge-producing surface; the elapsed-time fallback becomes the dominant trigger, which is the weakest signal.
- **P13 improves with scale** — more usage produces stronger direct signals, and the proxy ladder is explicitly designed to be climbed out of.
- **P10 and P11 are scale-independent** — they reason over single decisions and single directives regardless of corpus size.

---

## 5. The 10-year question: which patterns are fundamental enough to remain unchanged?

**Fundamental — survive any model, platform, or methodology change, because they follow from the nature of evidence-driven knowledge work itself:**

- **P1 Evidence-Sufficiency** — any evidence-driven agent must forever decide "look further, act, or ask."
- **P3 Claim–Evidence Cross-Verification** (kernel) — the claim/evidence distinction and the negative-claim asymmetry ("absence of evidence ≠ evidence of absence") are epistemology, not method.
- **P4 Conflict Detection & Stance Selection** — the tension test and surface-don't-silently-resolve follow from serving a principal whose record must not lie.
- **P5 Epistemic Classification** — fact vs. inference vs. intent is the oldest distinction in the discipline and the last one that will fall.
- **P9 Consequence & Reversibility Assessment** — any agent that acts in the world must weigh undo-cost asymmetries; this predates and will outlast every risk-taxonomy encoding of it.
- **P10 Clarification & Recommendation Formation** — the dependency-ordering insight and always-hold-a-view are properties of good advising, independent of any question-asking mechanism.
- **P11 Instruction-Authority Evaluation** — data-vs-instruction and relay-vs-commission will only grow more important as agents consume more content from more channels.
- **P14 Completion & Honesty** (kernel) — converged-vs-stopped and self-measurement exclusion are integrity properties, not method choices.

**Durable kernel, contingent parameterization — the judgment survives; its current encoding will be rewritten:**

- **P2** — *that* sources must be authority-ordered is fundamental; the specific five-rung ladder and two-layer store are method choices.
- **P6** — identity testing is fundamental; "same question answered" as the criterion is tied to the current entry-granularity model.
- **P7** — deficiency-signals-as-data is fundamental; the five-class gap taxonomy is already showing its seams (4.4).
- **P8** — judging structure by simulated retrieval is fundamental; the practitioner default and altitude conventions will change with audiences and interfaces.
- **P12** — change-propagation-makes-knowledge-suspect is fundamental; the trigger inventory (session-start checks, TTL windows, sentinel reasoning) is entirely contingent on how work sessions happen to be shaped today.
- **P13** — value-over-discovery-order is fundamental; the specific proxy ladder assumes today's scarcity of usage data and should be *expected* to be replaced by direct measurement.

**The honest summary:** what will remain in 10 years is not any pattern's current text but eight judgments — *is my evidence enough; which source outranks which; does the claim match the evidence; can both be true; what kind of claim is this; what does a mistake cost me; is this genuinely done; and who actually has the authority to tell me this.* Everything else in the skill is machinery for making those judgments cheap, consistent, and inspectable — machinery that should keep changing.

---

*Analysis only — no skill file was modified. No prompts, workflows, or runtime designs were produced.*
