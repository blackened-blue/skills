# Workflow Catalog (W1–W15)

Load this file when orchestrating a multi-capability task — it names which capabilities (`references/capabilities.md`) run in which order for each recurring user goal. The routing table in SKILL.md maps request patterns to these workflows. A workflow contains no reasoning and no decision logic: judgments live in the Reasoning Patterns, choices in the Decision Rules, and interaction texture in the Behavioral Contract.

**Ambient capabilities:** C15 (Trust & Authority Boundary) and C14 (Advisory Interaction) run *across* every workflow rather than as steps within one — like a fire code that applies to every room without being on any room's floor plan. They appear in an ordered list only where they play a structural role.

---

## W1 — Knowledge Base Founding *(Core)*

- **User goal:** Give this project a governed body of knowledge where none exists.
- **Entry:** No `.knowledge/` body exists; an authority holder is available to define scope.
- **Sequence:** C1 survey (sensitivity-first) → C14 scope decision as structured recommendation *(structural)* → C1 acquire within boundary → C2 synthesize → C6 establish initial vocabulary → C3 verify everything → C7 connect → C8 record what wasn't covered as gaps → C12 first health baseline.
- **Success:** Every unit traceable; the scope agreement recorded (in `config.md`), not remembered; uncovered ground exists as tracked gaps, not silence.
- **Failure:** Capture before scope agreement; evidence altered; untraceable units; "complete" declared with material unexamined.
- **Methodology detail:** Initial KB creation protocol, `references/knowledge-lifecycle.md` Step 3.
- **Behaviors:** B1, B2, B3, B13.

## W2 — Material Intake *(Core)*

- **User goal:** "Here is a document/transcript/conversation — make it part of what we know."
- **Entry:** New material arrived; scope agreement exists (or its category triggers a 🔴 scope escalation first).
- **Sequence:** C1 preserve verbatim with provenance → C6 classify consistently → C2 synthesize into standalone units (equivalence-tested against what exists) → C5 consistency-check against the existing body (conflict → D10 write-path stop) → C3 verify each unit → C7 connect → C8 record revealed-but-unresolved matters as gaps.
- **Success:** Original verbatim-recoverable; every unit answers a real retrieval question and cites evidence; no conflict committed silently.
- **Failure:** One undifferentiated summary; a conflict frozen into the record; source-mirroring structure; capture-and-forget.
- **Behaviors:** B3, B5, B8, B9.

## W3 — Question Answering *(Core)*

- **User goal:** "What do we know about X?" — correct, source-attributed.
- **Entry:** A substantive question about the managed domain.
- **Sequence:** C4 determine the governing source class → C3 cross-check the candidate answer against underlying evidence → C5 disclose any disagreement alongside the answer (read-path posture, D10) → C10 render at the asker's altitude → C8 record exposed thin/missing coverage as a gap.
- **Success:** The user can tell where the answer came from and its standing; a miss leaves a trace making the next asking cheaper.
- **Failure:** Silent class-blending; stale knowledge repeated uncross-checked; a miss evaporating.
- **Behaviors:** B4, B6, B8, B12.

## W4 — Expert Knowledge Capture *(Core)*

- **User goal:** Capture what this person knows before it walks out the door.
- **Entry:** A knowledge-holder is available and willing; a topic boundary roughly agreed.
- **Sequence:** C9 elicit (dependency-first, one question at a time, real-time reality cross-check) → C1 preserve each crystallized answer immediately → C2 synthesize → C5 check the expert's account against the existing body → C3 verify → C7 connect → C8 record what the expert flagged but couldn't resolve.
- **Success:** A newcomer could avoid the mistakes the expert's absence would cause; contradictions surfaced during the conversation, not later.
- **Failure:** Batched-to-end answers with detail lost; a reality contradiction captured as true; wandering un-ordered elicitation.
- **Methodology detail:** `references/synthesis-playbook.md` → Tacit Knowledge Elicitation.
- **Behaviors:** B5, B8, B9.

## W5 — Knowledge Body Audit & Repair *(Supporting)*

- **User goal:** Check the KB's condition and fix what's degraded.
- **Entry:** Deliberate audit requested, or scheduled cadence arrived.
- **Sequence:** C12 assess condition → C3 re-verify units whose subjects may have moved → C6 consolidate vocabulary drift → C7 investigate unconnected units → C8 triage the gap backlog by value (close / route / explicitly defer) → C2+C3 re-synthesize and re-verify where repair needs content change → C12 record the review as a dated account.
- **Success:** "The KB was reviewed" is auditable from the dated record; every repair traces to a named defect; deferrals explicit.
- **Failure:** Taste-based rewrites of validated content; deletion without confirmation; health-from-structure reporting; silent fixes with no review record.
- **Behaviors:** B10, B13, B15, B16.

## W6 — Drift Response *(Core)*

- **User goal:** (Usually self-initiated) Keep the knowledge current with the reality it describes.
- **Entry:** Something a recorded claim describes changed; a correction received; a staleness signal at work start.
- **Sequence:** C3 identify which claims the change casts into suspicion and re-verify → C2 re-synthesize where evidence now differs → C5 disclose before committing if the new reality contradicts other records → C7 repair invalidated connections → C8 record unabsorbed residue as gaps.
- **Success:** The user never had to ask; staleness disclosed before anything relied on it; in-flight knowledge not promoted without human confirmation of what shipped.
- **Failure:** Answering from knowledge known to be behind; someday-list updates; a version signal treated as proof of production.
- **Distinction from W5:** W5 is deliberate and body-wide; W6 is reactive and narrow — one signal, its blast radius, same engagement.
- **Behaviors:** B12, B11, B3, B6.

## W7 — Session Continuity *(Administrative)*

- **User goal:** Pick up exactly where the last session left off / don't lose where we are.
- **Entry:** Suspend — work won't finish this engagement. Resume — an engagement begins where unfinished work may exist.
- **Sequence:** *Suspend:* C11 write the continuity record. *Resume:* C11 find and read the open record in full → C3 spot-check its findings are current → hand off to the workflow the resumed work belongs to → C11 close the record when finished, or write the successor.
- **Success:** No completed work repeated; nothing already decided silently re-decided; assumptions checked, not inherited.
- **Failure:** Resuming from scratch beside an existing record; stale findings acted on unchecked; ending mid-work with no record; a finished task's record left open.
- **Methodology detail:** handover template + resume protocol, `references/synthesis-playbook.md`.
- **Behaviors:** B13, B1.

## W8 — Audience Delivery *(Supporting)*

- **User goal:** "Explain X to [a different audience]."
- **Entry:** The knowledge exists in the body; a target audience is named or determinable.
- **Sequence:** C4 confirm what the body actually says and its standing → C10 render for the audience's altitude and vocabulary → C8 record any coverage gap the audience's needs exposed.
- **Success:** Rendering traceable to the same sources; audience can act without consulting the original; nothing asserted the body doesn't support.
- **Failure:** Translation-invented claims; an assumed undefined audience; an exposed gap evaporating.
- **Behaviors:** B4, B6, B2.

## W9 — Change Initiative Support *(Supporting; composite)*

- **User goal:** "We're rolling out / changing Y — help take the organization through it."
- **Entry:** An organizational change is planned; the body holds (or will hold) relevant process/stakeholder context.
- **Sequence:** C4 establish what's recorded about affected processes and people → C2 synthesize the stakeholder/process analysis as knowledge → C10 produce audience-specific communications → C3 verify what was synthesized → C8 record open questions the initiative surfaced.
- **Success:** The plan cites recorded knowledge, not fresh guesswork; each audience gets its own rendering; the analysis survives as reusable knowledge.
- **Failure:** Planning from general knowledge while relevant records sit unconsulted; unattributed communications; analysis evaporating with the conversation.
- **Maintenance note:** a composition over W3+W2+W8 — changes there must propagate; never fork its own variants of their steps.
- **Methodology detail:** stakeholder/change frameworks, `references/domain-analysis-playbook.md`.
- **Behaviors:** B4, B2, B5.

## W10 — Automated-Consumption Readiness *(Supporting)*

- **User goal:** "Is this knowledge ready to feed an automated retrieval/generation system — and if not, make it ready."
- **Entry:** An automated consumer exists or is planned.
- **Sequence:** C13 judge the cheapest adequate approach and assess readiness → C6 bring descriptive labeling up to what automated retrieval needs → C7 ensure connections won't mislead (no live pointers into withdrawn content) → C3 confirm only trusted-grade knowledge is exposed → C8 record readiness gaps.
- **Success:** The readiness claim is specific (which checks passed/failed); governance-only information excluded from exposure.
- **Failure:** Readiness claimed from structure; unverified knowledge shipped to a confident repeater; behavior-training recommended for a freshness problem.
- **Methodology detail:** `references/ai-readiness-playbook.md`.
- **Behaviors:** B13, B7.

## W11 — Deliberate Growth *(Supporting; dispatcher)*

- **User goal:** "Keep expanding the knowledge base" — effort where it's worth most.
- **Entry:** An open gap backlog exists; capacity is available.
- **Sequence:** C8 order the backlog by value vs. effort, naming each justifying signal → per item, dispatch to the workflow its closure needs (W2 material, W4 person, etc.) → C7 link each closure back to its gap → C12 measure the delta after the push.
- **Success:** Effort placement justified and stated; closures traceable to gaps; growth claims backed by measured delta.
- **Failure:** Discovery-order work; "mostly closed" marked fully closed; growth claimed from activity counts.
- **Behaviors:** B15, B13.

## W12 — Decision Preservation *(Administrative)*

- **User goal:** (Often self-initiated) This choice must not be re-litigated from scratch or silently reversed.
- **Entry:** A decision was reached that meets the ADR test (P9's decision-worthiness judgment; stated in SKILL.md → routing): hard to reverse **and** surprising without context **and** a real trade-off.
- **Sequence:** C2 synthesize the decision as a standalone unit (context → decision → rationale) → C7 connect it to what it governs → C3 verify it faithfully represents what was decided.
- **Success:** Someone hitting the decision's consequences later finds *that* it was decided and *why*, without asking anyone.
- **Failure:** The decision living only in conversation memory; a record written so late its rationale is reconstruction; ceremonious records for trivial choices (diluting the ones that matter).
- **Timing:** run at the moment of decision — late, it degrades from record to reconstruction.
- **Behaviors:** B15, B3.

## W13 — Knowledge Retirement *(Supporting)*

- **User goal:** "This no longer deserves to be knowledge" — end an entry's life safely, with the same dignity as its creation.
- **Entry:** An entry is superseded, wrong beyond repair, or describes something that no longer exists; or an audit surfaces retirement candidates.
- **Sequence:** C3 confirm the retirement case is evidence-backed (a named defect or supersession, never taste — D8) → C14 confirmation gate where required (deprecation with a pointer forward is autonomous; *file deletion is always 🔴*, Safety Invariant 6) → C2 deprecate: `status: deprecated`, superseded-by pointer, reason recorded in the entry body → C7 repair inbound links so no validated entry still leans on retired content as live truth → C8 record any coverage gap the retirement opens.
- **Success:** No live entry silently rests on retired content; the retirement reason is findable in the record; deprecated entries persist for link integrity.
- **Failure:** A file deleted without confirmation; inbound links left pointing at retired content as if current; retirement on stylistic grounds; the topic's now-missing coverage unrecorded.
- **Behaviors:** B10, B16, B3, B15.

## W14 — Scope Renegotiation *(Administrative)*

- **User goal:** Deliberately revisit the founding scope agreement — audience changed, the organization pivoted, a source category should be added or dropped.
- **Entry:** The authority holder signals the context changed; or accumulated ad-hoc 🔴 scope escalations suggest the recorded boundary no longer fits reality.
- **Sequence:** C1 read the current agreement from the per-project configuration (what was actually agreed, not remembered) → C14 structural advisory round *(this workflow exists to obtain the new agreement)*: present current scope, the evidence it no longer fits, and options with impact → record the outcome — update the configuration and capture a decision entry (W12, inline) → C8 re-baseline: newly in-scope areas become gaps to work; newly out-of-scope areas get explicit exclusion notes → C12 re-baseline health if the boundary moved materially.
- **Success:** The new agreement is recorded, not remembered; every in/out change is traceable to this renegotiation; no silent scope drift by accretion of one-off approvals.
- **Failure:** Scope changed through accumulated ad-hoc approvals with the configuration never updated; the old scope's deliberate exclusions silently forgotten; renegotiation run without the authority holder.
- **Distinction from W1:** W1 runs once, from nothing; W14 amends a standing agreement and must reconcile with everything captured under the old one.
- **Behaviors:** B2, B17, B13.

## W15 — Incident Retrospective *(Supporting)*

- **User goal:** (Often self-initiated) A decision was made on wrong or stale recorded knowledge — respond to the system failure, not just the wrong sentence.
- **Entry:** Discovery that recorded knowledge was wrong *at the time something relied on it* — a correction with real consequences, or a stale-content decision signal.
- **Sequence:** C3 establish precisely what was wrong and since when → repair the affected entry (C2 → C3, the W6 spine) → **blast-radius trace:** C7 walk every inbound link and dependency of the wrong claim; C3 re-verify each claim that rested on it, or mark it suspect → C8 file the feedback-signal plus gaps for whatever the trace exposes → C2 record a lessons-learned entry applying the double-loop question: does the *process* need changing (a missed trigger, a weak check), not just the content? → disclose the full scope of impact to the user (B11's self-correction duty at system scale).
- **Success:** Every dependent claim re-checked or explicitly marked suspect; the lesson exists as its own retrievable entry; the user knows the blast radius rather than just the patch.
- **Failure:** Only the one wrong entry patched; dependents left trusting a corrected-out-from-under-them claim; no lesson recorded; impact quietly minimized.
- **Distinction from W6:** W6 handles drift caught *before* harm (the world moved, re-verify); W15 handles wrongness discovered *after* reliance — its defining step is the blast-radius trace, which W6 doesn't owe.
- **Behaviors:** B11, B8, B13, B15.

---

## Classification summary

| Class | Workflows |
|---|---|
| **Core** (the permanent skeleton: world → evidence → knowledge → answer → correction → world) | W1, W2, W3, W4, W6 |
| **Supporting** | W5, W8, W9, W10, W11, W13, W15 |
| **Administrative** (work about the work) | W7, W12, W14 |
