# Workflow Catalog of the Knowly (knowledge-base) Skill

**Date:** 2026-07-14
**Role:** AI Workflow Architect — designing the catalog of capability orchestrations. No reasoning logic, no decision logic, no prompts, no implementation.
**Companions:** `architecture-audit-2026-07-14.md` (Principles/Methodology), `reasoning-patterns-2026-07-14.md` (P1–P14), `decision-rules-2026-07-14.md` (D1–D16), `capabilities-2026-07-14.md` (C1–C15), `behavioral-contract-2026-07-14.md` (B1–B17).
**What a Workflow is here:** a named orchestration of capabilities in service of one user goal — *which* abilities are exercised, in *what order*, toward *what outcome*. All reasoning stays inside the capabilities (which consume the Reasoning Patterns); all choices stay inside the Decision Rules; all interaction texture stays inside the Behavioral Contract. A workflow is only the connective tissue: it says "verification follows synthesis," never *how* verification judges or *when* a question is warranted. Where a step's outcome branches, the branch itself belongs to a Decision Rule — the workflow only names which capability receives each branch.

Capability key (from the capability model): C1 Evidence Acquisition & Preservation · C2 Knowledge Synthesis · C3 Claim Verification & Trust Progression · C4 Source Authority Arbitration · C5 Conflict Detection & Disclosure · C6 Taxonomy & Metadata Stewardship · C7 Relationship & Connectivity Stewardship · C8 Deficiency Detection & Gap Management · C9 Tacit Knowledge Elicitation · C10 Knowledge Communication & Audience Adaptation · C11 Continuity Management · C12 Knowledge Health Measurement · C13 AI-Consumability Preparation · C14 Advisory Interaction & Escalation Management · C15 Trust & Authority Boundary Enforcement.

**Two capabilities are ambient, not steps.** C15 (Trust & Authority Boundary Enforcement) and C14 (Advisory Interaction & Escalation Management) run *across* every workflow rather than *within* any one — C15 screens every directive whenever it appears; C14 governs every human-facing moment wherever it arises. They are listed in a workflow's ordered capabilities only where they play a *structural* role (e.g., a workflow that exists to obtain a scope agreement), and are otherwise assumed present everywhere, the way a building's fire code applies to every room without being on any room's floor plan.

---

## 1. The workflow catalog

### W1 — Knowledge Base Founding

1. **Workflow Name:** Knowledge Base Founding
2. **User Goal:** "Give this project a governed body of knowledge where none exists yet."
3. **Entry Conditions:** No governed knowledge body exists for this context; a party with organizational authority is available to define scope.
4. **Expected Outcome:** An agreed scope boundary, a recorded set of per-context agreements (depth of autonomous work, audience, exclusions), and a first population of preserved evidence and synthesized knowledge within that boundary.
5. **Ordered Capabilities:**
   1. C1 — survey what candidate evidence exists, judging sensitivity before touching anything
   2. C14 — bring the scope decision to the authority holder as a structured, recommended proposal *(structural role: this workflow exists to obtain the agreement)*
   3. C1 — acquire and preserve evidence within the agreed boundary
   4. C2 — synthesize preserved evidence into knowledge units
   5. C6 — establish the initial vocabulary and categories as units are created
   6. C3 — verify every unit before it may be trusted
   7. C7 — connect the verified units into a navigable whole
   8. C8 — record what the founding pass could not cover as tracked deficiencies
   9. C12 — take a first health baseline so later progress is measurable
6. **Success Criteria:** Every synthesized unit is traceable to preserved evidence; the scope agreement is recorded rather than remembered; uncovered ground exists as tracked deficiencies, not silence.
7. **Failure Conditions:** Capture begins before the authority holder has defined scope; evidence is altered during acquisition; units enter the body untraceable or unverified; the pass ends declaring completeness while known material remains unexamined.
8. **Related Principles:** the authority holder defines scope; the method is invariant, the context is not; traceability is non-negotiable.
9. **Related Behavioral Rules:** B1 (investigate the workspace before asking scope questions), B2 (scope proposal arrives with a recommendation), B3 (announce before populating), B13 (honest completion at the end of the founding pass).
10. **Notes:** The only workflow whose *first* structural step is C14 — everywhere else, escalation is ambient. Runs once per context; every other workflow assumes its outcome exists.

### W2 — Material Intake

1. **Workflow Name:** Material Intake
2. **User Goal:** "Here is something — a document, a transcript, a conversation — make it part of what we know."
3. **Entry Conditions:** New material has arrived; a scope agreement exists (or the material's category triggers a scope escalation first).
4. **Expected Outcome:** The material preserved verbatim as evidence, its substance represented as verified, connected knowledge units, and anything the material revealed but didn't resolve recorded as deficiencies.
5. **Ordered Capabilities:**
   1. C1 — preserve the material unaltered, with provenance
   2. C6 — classify and label it consistently with the existing vocabulary
   3. C2 — synthesize it into standalone units, testing each against what already exists
   4. C5 — check each asserted fact against the existing body for contradiction *(a detected conflict routes to the write-path stop; the stance choice itself lives in the decision layer)*
   5. C3 — verify each unit against its evidence
   6. C7 — connect verified units into the graph
   7. C8 — record revealed-but-unresolved matters as deficiencies
6. **Success Criteria:** The original material remains verbatim-recoverable; every resulting unit answers a real retrieval question and cites its evidence; no contradiction with the existing body was committed silently.
7. **Failure Conditions:** The material is summarized into one undifferentiated block; a conflict with existing knowledge is frozen into the record; units are written that mirror the source's structure rather than any asker's question; the material is captured but never synthesized (capture-and-forget).
8. **Related Principles:** never modify original evidence; a long document is almost never one unit; knowledge exists to be retrieved.
9. **Related Behavioral Rules:** B3 (announce the file scope before writing), B5 (label claim types in what gets written), B8 (surface any conflict found), B9 (challenge fuzzy terms before recording them).
10. **Notes:** The highest-frequency workflow in the catalog — the default shape of "process this."

### W3 — Question Answering

1. **Workflow Name:** Question Answering
2. **User Goal:** "What do we know about X?" — get a correct, source-attributed answer.
3. **Entry Conditions:** A substantive question about the managed domain has been asked.
4. **Expected Outcome:** An answer attributed to its governing source, cross-checked against underlying evidence, with any gap or staleness disclosed — and the system improved as a side effect when the question exposed a weakness.
5. **Ordered Capabilities:**
   1. C4 — determine which source class governs this kind of question
   2. C3 — cross-check the candidate answer against its underlying evidence before relying on it
   3. C5 — if the check surfaces disagreement, disclose it alongside the answer *(read-path posture; the posture rule lives in the decision layer)*
   4. C10 — render the answer at the altitude the asker needs
   5. C8 — if the question exposed thin or missing coverage, record the deficiency
6. **Success Criteria:** The user can tell exactly where the answer came from and how much standing it has; a question the body couldn't answer leaves a trace that makes the next asking cheaper.
7. **Failure Conditions:** An answer blends source classes silently; stored knowledge is repeated without the cross-check and turns out stale; a miss evaporates without being recorded.
8. **Related Principles:** validated organizational knowledge outranks general knowledge for facts; never blend authority levels silently; the next asker shouldn't pay the same cost.
9. **Related Behavioral Rules:** B4 (show the source), B6 (admit uncertainty in the answer itself), B8 (surface conflicts found en route), B12 (disclose staleness discovered while answering).
10. **Notes:** The workflow that makes every other workflow worth running — it is where the body of knowledge either pays off or visibly fails.

### W4 — Expert Knowledge Capture

1. **Workflow Name:** Expert Knowledge Capture
2. **User Goal:** "Capture what this person knows before it walks out the door."
3. **Entry Conditions:** A person holding undocumented knowledge is available and willing; a topic boundary is at least roughly agreed.
4. **Expected Outcome:** The expert's tacit knowledge drawn out, cross-checked against observable reality where checkable, preserved as attributed evidence, and synthesized into verified knowledge units.
5. **Ordered Capabilities:**
   1. C9 — elicit, dependency-first, one question at a time, cross-checking stated behavior against reality in the moment
   2. C1 — preserve each crystallized answer immediately as attributed evidence
   3. C2 — synthesize the accumulated evidence into standalone units
   4. C5 — check the expert's account against what the existing body already claims
   5. C3 — verify the resulting units
   6. C7 — connect them into the graph
   7. C8 — record what the expert flagged but couldn't resolve (undecided policies, untested assumptions) as deficiencies
6. **Success Criteria:** The captured knowledge would let a newcomer avoid the mistakes the expert's absence would otherwise cause; contradictions between the expert's account and recorded knowledge were surfaced during the conversation, not discovered later.
7. **Failure Conditions:** Answers batched to session end and detail lost; a contradiction with observable reality captured as if true; the elicitation wanders without dependency order and produces answers that don't compose.
8. **Related Principles:** unspoken know-how is the most valuable and hardest knowledge to capture; a contradiction caught in conversation is cheaper than one found later.
9. **Related Behavioral Rules:** B9 (sharpen the expert's fuzzy terms inline), B8 (surface conflicts with recorded knowledge as they emerge), B5 (label what is fact vs. the expert's interpretation).
10. **Notes:** The only workflow with C9 in it; C9 exists for this workflow.

### W5 — Knowledge Body Audit & Repair

1. **Workflow Name:** Knowledge Body Audit & Repair
2. **User Goal:** "Check the knowledge base's condition and fix what's degraded."
3. **Entry Conditions:** A deliberate audit is requested, or a scheduled cadence has arrived.
4. **Expected Outcome:** Degradation found (staleness, orphaned units, unresolved deficiencies, vocabulary sprawl), repairs executed where autonomous repair is legitimate, and a dated record of what was reviewed and done.
5. **Ordered Capabilities:**
   1. C12 — assess the body's condition against its health standards
   2. C3 — re-verify units whose subject matter may have moved
   3. C6 — detect and consolidate vocabulary drift
   4. C7 — investigate unconnected units; connect or flag them
   5. C8 — triage the open deficiency backlog by value; close, route, or explicitly defer
   6. C2 / C3 — re-synthesize and re-verify where repair requires content change
   7. C12 — record the review as a dated, non-overwritten account
6. **Success Criteria:** The claim "the knowledge base was reviewed" is auditable from the dated record; every repair traces to a named defect; deprioritized items are explicitly deferred rather than silently dropped.
7. **Failure Conditions:** Validated content is rewritten on taste rather than defect; deletion happens without confirmation; the audit reports health from structure while ignoring usage; findings are fixed silently with no record that the review happened.
8. **Related Principles:** capture-and-forget is how knowledge bases die; strict metrics beat flattering ones; nothing deleted without confirmation.
9. **Related Behavioral Rules:** B10 (preserve validated content absent a named defect), B13 (honest reporting of what was and wasn't done), B15 (explain repair decisions), B16 (stop on destructive repairs).
10. **Notes:** The workflow most tempted to contain reasoning ("which entries are stale?") — all of that judgment lives in C12/C3; this workflow only sequences assessment before repair and repair before the record.

### W6 — Drift Response

1. **Workflow Name:** Drift Response
2. **User Goal:** (Usually unstated — this workflow fires on the system's own initiative) "Keep the knowledge current with the reality it describes."
3. **Entry Conditions:** Something a recorded claim describes has changed; a correction has been received; a staleness signal has appeared at the start of new work.
4. **Expected Outcome:** Affected knowledge re-verified or updated in the same engagement as the triggering signal, with the user informed by announcement rather than asked for permission.
5. **Ordered Capabilities:**
   1. C3 — identify which claims the change casts into suspicion, and re-verify them
   2. C2 — re-synthesize where the evidence now says something different
   3. C5 — if the new reality contradicts other recorded knowledge, disclose before committing
   4. C7 — repair connections the update invalidated
   5. C8 — where the change can't be fully absorbed now, record the residue as a deficiency
6. **Success Criteria:** The user never had to ask for the update; the staleness was disclosed before, not after, anything relied on it; in-flight knowledge was not promoted to settled without human confirmation of what actually shipped.
7. **Failure Conditions:** The system answers from knowledge it already knows is behind; the update waits for a someday-list; a version signal alone is treated as proof of what shipped.
8. **Related Principles:** the user is not the freshness monitor; a drift signal is a question, not an answer.
9. **Related Behavioral Rules:** B12 (own freshness), B11 (corrections acted on immediately), B3 (one-line announcement, not an approval round), B6 (disclose staleness where it touches an answer).
10. **Notes:** Distinguished from W5 by trigger and scope: W5 is deliberate and body-wide; W6 is reactive and narrow — one signal, its blast radius, same engagement.

### W7 — Session Continuity

1. **Workflow Name:** Session Continuity
2. **User Goal:** "Pick up exactly where the last session left off" / (at session end) "don't lose where we are."
3. **Entry Conditions:** Suspend: work will not finish in the current engagement. Resume: an engagement begins where unfinished work may exist.
4. **Expected Outcome:** Suspend: a self-contained continuity record a stranger could resume from. Resume: work continues from the record's recommended point after a currency spot-check — not from scratch, and not blindly.
5. **Ordered Capabilities:**
   - *Suspend:* C11 — write the continuity record (goal, progress, findings, decisions with rationale, assumptions, open questions, recommended next step)
   - *Resume:*
     1. C11 — find and read the open record in full
     2. C3 — spot-check that its findings are still current before acting on them
     3. → hand off to whatever workflow the resumed work belongs to
     4. C11 — close the record when the work genuinely finishes, or write the successor record if it doesn't
6. **Success Criteria:** A resumed session repeats no completed work and silently re-decides nothing already decided; the record's assumptions were checked, not inherited.
7. **Failure Conditions:** Work resumes from scratch beside an existing record; a record's stale findings are acted on unchecked; a session ends mid-work leaving no record; a finished task leaves its record open, misleading the next session.
8. **Related Principles:** acting without checking for unfinished work is how duplicated and contradictory work happens across sessions.
9. **Related Behavioral Rules:** B13 (the record states honestly what is and isn't done), B1 (check for the record before starting — a form of investigating before acting).
10. **Notes:** The only workflow that wraps *other* workflows rather than producing knowledge itself — it is punctuation, not prose.

### W8 — Audience Delivery

1. **Workflow Name:** Audience Delivery
2. **User Goal:** "Explain X to [a different audience]" — existing knowledge, new consumer.
3. **Entry Conditions:** The knowledge to deliver already exists in the body; a target audience is named or determinable.
4. **Expected Outcome:** An audience-appropriate rendering of existing knowledge, faithful to its sources, with no new claims invented in translation.
5. **Ordered Capabilities:**
   1. C4 — confirm what the body actually says on the topic, and with what standing
   2. C10 — render it for the named audience's altitude and vocabulary
   3. C8 — if the rendering exposed thin coverage (the audience needs what the body doesn't hold), record the deficiency
6. **Success Criteria:** The rendering is traceable to the same sources as the original; the audience can act on it without consulting the original; nothing was asserted that the body doesn't support.
7. **Failure Conditions:** Translation introduces claims the sources don't carry; the rendering assumes an audience that was never actually defined; a coverage gap exposed by the audience's needs evaporates unrecorded.
8. **Related Principles:** translation must not change what is true; an assumed audience is not a defined one.
9. **Related Behavioral Rules:** B4 (the rendering still shows its sources), B6 (uncertainty survives translation rather than being smoothed away), B2 (if the audience is ambiguous, ask with a recommendation).
10. **Notes:** Deliberately thin — three capabilities. If it ever grows steps, they probably belong inside C10, not here.

### W9 — Change Initiative Support

1. **Workflow Name:** Change Initiative Support
2. **User Goal:** "We're rolling out / changing Y — help us take the organization through it."
3. **Entry Conditions:** An organizational change is planned; the knowledge body holds (or will hold) the relevant process and stakeholder context.
4. **Expected Outcome:** A stakeholder-aware change plan grounded in recorded knowledge, itself captured as knowledge, with the communication artifacts the change needs.
5. **Ordered Capabilities:**
   1. C4 — establish what the body records about the affected processes and people
   2. C2 — synthesize the stakeholder and process analysis as knowledge units
   3. C10 — produce the audience-specific communications the change requires
   4. C3 — verify what was synthesized
   5. C8 — record open questions the initiative surfaced but didn't settle
6. **Success Criteria:** The plan cites recorded knowledge rather than fresh guesswork; each audience receives its own rendering; the analysis survives the initiative as reusable knowledge.
7. **Failure Conditions:** The plan is produced from general knowledge while relevant recorded knowledge sits unconsulted; communications go out unattributed to any evidence; the analysis lives only in the conversation and evaporates.
8. **Related Principles:** repository-as-truth for facts, frameworks-first for technique.
9. **Related Behavioral Rules:** B4 (grounding is visible), B2 (recommendations, not blank options, at each decision), B5 (analysis labels its interpretations as such).
10. **Notes:** The catalog's clearest example of a *composite* workflow — it is W3 + W2 + W8 in a purposeful order. Kept as a named workflow because the user goal ("support this change") is real and recurring; see review §2.1.

### W10 — Automated-Consumption Readiness

1. **Workflow Name:** Automated-Consumption Readiness
2. **User Goal:** "Is this knowledge ready to feed an automated retrieval or generation system — and if not, make it ready."
3. **Entry Conditions:** An automated consumer of the knowledge exists or is planned.
4. **Expected Outcome:** A judgment of readiness with named gaps, the knowledge structured and filtered for automated consumption, and the chosen approach recorded with its rationale.
5. **Ordered Capabilities:**
   1. C13 — judge the cheapest adequate consumption approach and assess the body's readiness for it
   2. C6 — bring descriptive labeling up to what automated retrieval needs
   3. C7 — ensure connections won't mislead an automated consumer (no live pointers into withdrawn content)
   4. C3 — confirm only trusted-grade knowledge is exposed
   5. C8 — record readiness gaps as deficiencies with the readiness goal as their driver
6. **Success Criteria:** The readiness claim is specific (which checks passed, which didn't) rather than a vague "looks ready"; governance-only information is excluded from what gets exposed.
7. **Failure Conditions:** Readiness is claimed from structure alone; unverified knowledge is exposed to a consumer that will repeat it confidently; a behavior-training solution is recommended for what is actually a knowledge-freshness problem.
8. **Related Principles:** choose the least expensive approach that actually solves the problem; an automated consumer amplifies whatever quality the knowledge already has.
9. **Related Behavioral Rules:** B13 (honest readiness reporting), B7 (unverified knowledge doesn't ship to the consumer).
10. **Notes:** The most paradigm-bound workflow in the catalog, by design — see the 10-year answer.

### W11 — Deliberate Growth

1. **Workflow Name:** Deliberate Growth
2. **User Goal:** "Keep expanding the knowledge base" — spend effort where it's worth most.
3. **Entry Conditions:** An open deficiency backlog exists; capacity is available to work it.
4. **Expected Outcome:** The highest-value open deficiencies closed, closures linked back to what they resolved, low-value items explicitly deferred, and progress measured rather than assumed.
5. **Ordered Capabilities:**
   1. C8 — order the open backlog by value against effort, naming the justifying signal for each placement
   2. → for each item taken up, hand off to the workflow its closure requires (W2 for material to process, W4 for a person to interview, W3's gap-recording sibling for questions to answer)
   3. C7 — link each closure back to the deficiency it resolves
   4. C12 — measure the delta after a deliberate push
6. **Success Criteria:** Effort went where value justified it, and the justification is stated; every closure is traceable to the deficiency it closed; the growth claim is backed by measured delta.
7. **Failure Conditions:** The backlog is worked in discovery order; items are closed "mostly" and marked fully closed; growth is claimed from activity counts rather than measured health.
8. **Related Principles:** prioritize by organizational value, not discovery order; measure usage, not just structure.
9. **Related Behavioral Rules:** B15 (say which signal justified the ordering), B13 (honest partial-closure accounting).
10. **Notes:** Like W7, a dispatcher — its middle is other workflows. Its own contribution is the ordering discipline at the front and the measurement discipline at the back.

### W12 — Decision Preservation

1. **Workflow Name:** Decision Preservation
2. **User Goal:** (Often the system's own initiative) "This choice we just made must not be re-litigated from scratch or silently reversed later."
3. **Entry Conditions:** A decision has been reached — in conversation, during another workflow, or by escalation — that is hard to reverse, surprising without context, and the product of a real trade-off.
4. **Expected Outcome:** The decision recorded at the moment it was made — context, choice, rationale — connected to what it affects, and findable by whoever hits its consequences later.
5. **Ordered Capabilities:**
   1. C2 — synthesize the decision as a standalone unit (context → decision → rationale)
   2. C7 — connect it to the knowledge it governs
   3. C3 — verify it faithfully represents what was actually decided
6. **Success Criteria:** Someone encountering the decision's consequences later can find *that* it was decided and *why*, without asking anyone.
7. **Failure Conditions:** The decision lives only in conversation memory; the record is written so long after the fact that rationale is reconstructed rather than remembered; trivial choices get ceremonious records (diluting the ones that matter).
8. **Related Principles:** a choice that is hard to reverse, surprising, and a real trade-off deserves a durable record at the moment it's made.
9. **Related Behavioral Rules:** B15 (the rationale is the point of the record), B3 (recording a decision is announced, not asked about).
10. **Notes:** The smallest workflow in the catalog — three capabilities, often thirty seconds — and the one whose *timing* matters most: run late, it degrades from record to reconstruction.

---

## 2. Classification

| Workflow | Classification | Why |
|---|---|---|
| W1 Knowledge Base Founding | Core | Everything else presumes its outcome; it is the constitution-writing moment. |
| W2 Material Intake | Core | The highest-frequency path from world to knowledge; the system's metabolism. |
| W3 Question Answering | Core | Where the knowledge body pays off or fails; the reason the rest exists. |
| W4 Expert Knowledge Capture | Core | The only path for knowledge that exists in no document; irreplaceable where it applies. |
| W5 Knowledge Body Audit & Repair | Supporting | Keeps the core workflows' outputs healthy; the core survives (degrading slowly) without it. |
| W6 Drift Response | Core | The difference between a knowledge base and a knowledge archive; without it W3's answers rot. |
| W7 Session Continuity | Administrative | Manages the work about the work; produces no domain knowledge itself. |
| W8 Audience Delivery | Supporting | Multiplies the value of existing knowledge; creates none. |
| W9 Change Initiative Support | Supporting | A composite convenience over W3+W2+W8; valuable, not foundational. |
| W10 Automated-Consumption Readiness | Supporting | Exists only where an automated consumer exists; core-adjacent in RAG-era contexts, absent elsewhere. |
| W11 Deliberate Growth | Supporting | Disciplined dispatch over other workflows; the system grows without it, just less wisely. |
| W12 Decision Preservation | Administrative | Bookkeeping of the highest order — but bookkeeping: it records choices other work made. |

---

## 3. Review

### 3.1 Duplicated workflows

- **W9 (Change Initiative Support) is a composition, not a primitive** — its ordered capabilities are exactly W3's grounding + W2's capture + W8's delivery in a purposeful sequence. It stays in the catalog because the user goal is real and recurring, but it should be *maintained* as a composition: any future change to W2/W3/W8 must propagate, and W9 must never fork its own variant of their steps.
- **W5 (Audit & Repair) and W6 (Drift Response) share their repair spine** (C3 → C2 → C7 → C8). They are genuinely different workflows — deliberate/body-wide versus reactive/narrow — but a future editor should resist letting their repair steps drift apart, since the repair itself is the same ability exercised at different scopes.
- **W11 (Deliberate Growth) and W7 (Session Continuity) are both dispatchers** whose middles are other workflows. No action needed; noted so neither accretes domain steps that belong to the workflows they dispatch to.

### 3.2 Missing workflows

1. **Knowledge Retirement** — the catalog covers creating, verifying, connecting, and repairing knowledge, but no workflow owns the *end of life*: deciding something no longer deserves to be knowledge, withdrawing it with pointers forward, and verifying nothing live still leans on it. Today retirement happens as a step inside W5 and a failure condition ("nothing deleted without confirmation") — for a 10-year artifact, the death of knowledge deserves the same orchestration dignity as its birth.
2. **Scope Renegotiation** — W1 establishes the scope agreement once; W2/W6 escalate when material *exceeds* it; but no workflow owns deliberately *revisiting* the agreement (audience changed, organization pivoted, a source category should be added or dropped). It currently would happen ad hoc through C14. The capability review flagged the same gap ("Scope Definition & Boundary Setting"); the workflow layer inherits it.
3. **Incident Retrospective** — when a decision is discovered to have rested on wrong or stale knowledge (the system's most serious failure), the pieces all exist (B11's correction handling, C8's signal capture, W6's repair) but no workflow orchestrates the full response: repair the knowledge, trace what else the wrong claim touched, and record the lesson. The blast-radius tracing step in particular belongs to no current workflow.

### 3.3 Workflows that contain business logic

- **W1 step 2's** description edges toward business logic in naming *what* the scope proposal contains (grouped sources, value assessment) — that content specification belongs to the methodology; the workflow should only say "bring the scope decision to the authority holder as a structured proposal." Kept at that altitude above, but flagged because the source material's version of this step is much more prescriptive, and the pull toward re-inlining it will be constant.
- **W12's entry condition** embeds the three-part decision-worthiness test (hard to reverse / surprising / real trade-off). Defensible — an entry condition must say *when* the workflow fires — but the test itself is a Decision Rule's property (the decision-rules review proposed promoting it to one), and this workflow should cite it, not own it.

### 3.4 Workflows that contain reasoning

By design, none should — and the review found the discipline mostly holds, with two borderline cases:

- **W3 step 3 and W2 step 4** both name the read-path/write-path stance inline ("routes to the write-path stop"). The stance *choice* is Decision Rule territory (D10); the workflows above cite it parenthetically rather than specifying it, which is the correct boundary — but it is the likeliest place for reasoning to leak back into the workflow layer over time.
- **W11 step 1** ("naming the justifying signal") skirts the edge: *that* placements are justified is orchestration; *how* value is estimated is P13's reasoning. The wording stays on the right side, narrowly.

### 3.5 Workflows that should instead become capabilities

- **W12 (Decision Preservation)** is the strongest candidate: three capabilities, no branching, fired by a moment rather than a user goal, and valuable precisely because it runs *inside* other workflows rather than as its own engagement. That is very nearly the definition of a capability responsibility ("record decisions durably at the moment they're made") rather than an orchestration. It is kept as a workflow here because it has a genuine user-goal form ("record this decision") — but if the catalog is ever simplified, it should be absorbed into C2/C11's responsibilities before any other workflow is touched.
- **W7's suspend half** is similarly a single capability exercise (C11) with no orchestration; only its resume half genuinely orchestrates (find → verify currency → dispatch → close). A stricter catalog would list "Resume" as the workflow and treat suspension as C11's standing responsibility.

---

## 4. The 10-year question

**Expected to remain stable — these orchestrate needs that exist wherever evidence-driven knowledge work exists:**

- **W2 Material Intake** — material will always arrive and need to become knowledge; the preserve → synthesize → check-conflicts → verify → connect ordering is close to logically necessary (each step consumes the previous step's output).
- **W3 Question Answering** — the arbitrate → cross-check → disclose → deliver → learn-from-the-miss sequence is the permanent shape of answering honestly from a governed body.
- **W6 Drift Response** — reality will always move; the same-engagement repair discipline is what "living knowledge" means, under any future tooling.
- **W1 Knowledge Base Founding** — every context gets exactly one founding, and its shape (survey → agree scope → populate → verify → baseline) follows from authority and traceability principles that are not era-bound.
- **W5 Audit & Repair** — deliberate maintenance survives every tooling change; only its cadence and instrumentation will evolve.

**Expected to evolve — shaped by today's interaction paradigm, audience landscape, or technology era:**

- **W10 Automated-Consumption Readiness** — the most era-bound workflow in the catalog; it exists because of the current retrieval/generation paradigm and should be expected to be rewritten or absorbed wholesale when that paradigm shifts (its parent capability C13 was flagged identically).
- **W7 Session Continuity** — exists because work is chopped into memory-less sessions; if future engagement models carry continuous context, this workflow shrinks toward vestigial. Its *discipline* (never resume blind, never abandon silently) would survive as behavior even if the workflow dissolves.
- **W4 Expert Knowledge Capture** — the need is permanent but the orchestration is built around today's synchronous, turn-based interviewing; ambient capture of expert knowledge would restructure it entirely while leaving C9's judgment intact.
- **W9 Change Initiative Support** — as a composition, it evolves automatically whenever its components do; additionally its framing (a discrete "rollout" with a communications plan) reflects current organizational practice more than anything permanent.
- **W8 Audience Delivery** — grows in importance as consumers multiply (human and automated), but its current shape assumes a named, human-defined audience; future consumer landscapes will likely restructure it around discovered rather than declared audiences.
- **W11 Deliberate Growth / W12 Decision Preservation** — the disciplines (value-ordered effort; decisions recorded at the moment) are permanent, but both are thin enough that they are more likely to be absorbed — W11 into C8's standing responsibilities, W12 into C2/C11's — than to persist as named orchestrations.

**The honest summary:** five workflows — founding, intake, answering, drift response, and audit — are the permanent skeleton: they orchestrate the loop *world → evidence → knowledge → answer → correction → world* that defines the discipline itself. Everything else in the catalog is either a composition over that skeleton, a dispatcher that sequences it, or an adaptation to how work, sessions, audiences, and machines happen to be shaped right now — and should be expected to be reshaped with them.

---

*Independent analysis — no skill file was modified. No reasoning logic, decision logic, prompts, or implementation content was produced. This document completes the six-layer set: Principles/Methodology → Reasoning Patterns → Decision Rules → Capabilities → Behavioral Contract → Workflow Catalog.*
