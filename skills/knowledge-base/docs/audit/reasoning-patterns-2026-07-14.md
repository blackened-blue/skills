# Reasoning Patterns of the Knowly (knowledge-base) Skill — Independent Pass

**Date:** 2026-07-14
**Role:** AI Reasoning Architect — identification and review of reusable reasoning patterns only. No redesign, no prompts, no workflows, no runtime or implementation content.
**Method note:** Derived independently from a fresh reading of `SKILL.md`, `references/core-protocols.md`, `references/elicitation-protocols.md`, `references/knowledge-lifecycle.md`, `references/governance-frameworks.md`, and `CONTEXT.md`, without consulting or anchoring on the 2026-07-13 reasoning-patterns document. Kept side by side with it as a second opinion, not a replacement.
**Evidence rule:** every pattern below cites where it manifests in the actual skill text read for this pass. A reasoning act the skill performs implicitly but never names is called out separately in §4.3, not folded into the catalogue.
**What counts as a pattern here:** a recurring *judgment* — inputs a mind must hold, a decision it must reach, outcomes that decision can produce — independent of which model, tool, or file format performs it. Workflow steps, tool invocations, output templates, and scripted utterances were excluded as they are found; they are mechanism, not reasoning.

---

## 1. The catalogue

### P1 — Evidence-Sufficiency Judgment

1. **Name:** Evidence-Sufficiency Judgment
2. **Purpose:** Decide, at any moment, whether enough has been examined to act or answer — or whether more looking (not more asking) is the right next move.
3. **Trigger:** Before forming any question to a human; before answering any substantive question; before the first question of any interview chain.
4. **Inputs:** The open question; what has already been checked; what remains uncheckable by the reasoner (things that live only in human intent, values, or authority).
5. **Expected reasoning process:** Enumerate what could still be examined (search variants, related entries, source code, schema/framework references) → estimate whether any of it could resolve the question → if yes, look before concluding → once genuinely exhausted, sort the residue into "still derivable, keep looking" vs. "only a human can settle this."
6. **Possible outcomes:** Proceed on current evidence, stating the reasoning; keep investigating; escalate to a human question (only for the human-owned residue); proceed under an explicitly flagged assumption.
7. **Constraints:** "I don't know, what do you think?" is never acceptable while unexamined avenues remain; the reasoner may not hand its own investigation back to the human.
8. **Related Principles:** investigation precedes interrogation, everywhere this skill asks anything.
9. **Related Methodology:** Lifecycle Step 1 (Understand — do not assume scope) and Step 2 (Discover — search order: KB/raw before wider workspace).
10. **Related AI Behaviors:** "Investigate First"; Deep Elicitation's own investigate-first restatement before question one.

### P2 — Source-Authority Resolution

1. **Name:** Source-Authority Resolution
2. **Purpose:** When more than one kind of source could answer a question, decide which kind outranks which — before even comparing what they say.
3. **Trigger:** Every substantive question; any synthesis drawing on more than one source; any moment two sources might disagree (feeds P4).
4. **Inputs:** The question's nature (an organizational fact vs. a methodology question vs. a project-specific fact); the candidate source classes and their standing (validated wiki, unvalidated raw, universal framework, general knowledge).
5. **Expected reasoning process:** Classify what kind of question this is → apply the tier rule appropriate to that kind (facts: validated org knowledge > raw evidence > framework > general knowledge; method: framework first, workspace evidence calibrates it) → within a tier, weigh standing (validated outranks unreviewed) → never let confident phrasing substitute for standing.
6. **Possible outcomes:** One source class selected as governing; a mixed answer with each part attributed to its source; recognition that nothing covers it (hands off to P7).
7. **Constraints:** Never blend tiers silently — if an answer draws on more than one, say which parts come from where.
8. **Related Principles:** the Three-Tier model; "repository-as-truth for facts, framework-first for technique."
9. **Related Methodology:** Knowledge Authority Hierarchy's five-rung routing table.
10. **Related AI Behaviors:** the mandated cite-your-source step at the end of every substantive answer.

### P3 — Claim-to-Evidence Verification

1. **Name:** Claim-to-Evidence Verification
2. **Purpose:** Confirm a stated claim actually traces back to the evidence it rests on, rather than merely reading as plausible.
3. **Trigger:** After drafting any claim, before it's allowed to advance in trust; whenever a claim describes a living system that may have moved since the evidence was captured; escalated for high-stakes or heavily-depended-on claims.
4. **Inputs:** The claim, decomposed into its checkable atoms (identifiers, numbers, enum values, names); the cited evidence; where relevant, the current state of the system the evidence describes.
5. **Expected reasoning process:** Break the claim into atoms → trace each atom to its source → distinguish "evidence supports this" from "evidence is itself stale" when the claim concerns something that keeps changing → apply a stricter standard to *negative* claims ("X doesn't exist," "not yet implemented"): a name search turning up nothing is never proof — the reasoner must trace what actually executes from a real entry point before accepting an absence claim → for genuinely high-stakes claims, deliberately partition the check into a skeptical read, an evidence-only read, and a rule on both, so belief in the claim can't leak into the evaluation of it.
6. **Possible outcomes:** Verified, eligible to advance; mismatch found and corrected, never silently promoted; evidence itself found stale (feeds P12); an absence claim downgraded until properly traced.
7. **Constraints:** Verification effort should scale with consequence, not convenience; a failing claim never advances; the partitioned check must not let either side "win" by default.
8. **Related Principles:** traceability is non-negotiable; honesty about current state over convenient state.
9. **Related Methodology:** the Accuracy and Codebase-Cross-check validation checks; the three-role adversarial evaluation; the Negative-Claim/Entry-Point-Verification standard; the design-doc tier rule (intent ≠ implementation until diffed).
10. **Related AI Behaviors:** cross-checking a stored answer against raw sources before trusting it for a live question.

### P4 — Conflict Detection & Stance Selection

1. **Name:** Conflict Detection & Stance Selection
2. **Purpose:** Notice when two statements cannot both be true, and choose the right posture toward that conflict — which depends on what's currently being done with the information.
3. **Trigger:** Any comparison across sources (feeding on P2/P3); before asserting a new fact alongside existing ones; whenever a stored record and a fresh statement diverge.
4. **Inputs:** The candidate statements; the authority ordering from P2; whether the current activity is answering a question or writing a record.
5. **Expected reasoning process:** Apply a tension test — if both statements were true, would they actually contradict? (Coverage of different subsets is not conflict.) → if genuinely contradictory: never resolve it permanently in silence → pick a stance by activity — answering: give the more-authoritative answer, but flag the discrepancy in the same breath; writing: stop, because committing a record freezes the conflict in place → treat "recommend reconciliation" as a required, separate action, not an afterthought.
6. **Possible outcomes:** No real conflict, proceed; conflict surfaced with a provisional answer given; write blocked pending a human decision; effort escalated because a genuine contradiction between sources deserves stronger reasoning than a routine synthesis.
7. **Constraints:** Silent resolution toward the newer or more convenient source is never allowed, even when it looks obviously right; the answering stance and the writing stance must never swap roles.
8. **Related Principles:** surface conflicts, never silently resolve them; the recorded knowledge wins for organizational facts.
9. **Related Methodology:** the pre-synthesis consistency check; the explicit read-path/write-path split at the verification gate.
10. **Related AI Behaviors:** flag-and-recommend on the read path; stop-and-wait on the write path.

### P5 — Epistemic Type Labeling

1. **Name:** Epistemic Type Labeling
2. **Purpose:** Tell apart what *kind* of claim a statement is — directly evidenced fact, unverified assumption, inferred interpretation, or advised recommendation — so one never quietly passes as another.
3. **Trigger:** While writing any claim; while reading any source and judging what kind of claim *it* is making; especially acute for statements of intent (specs, designs, plans) and for anything still in flight.
4. **Inputs:** The statement; how directly it's evidenced; whether the evidence describes what actually exists versus what someone meant to build.
5. **Expected reasoning process:** For each claim, ask what would have to be true for it to hold, and whether that has actually been observed → label it by the answer (fact needs a traceable source; assumption names its untested basis; interpretation names its inference; recommendation names its confidence) → apply the intent/actuality split explicitly: a design document's stated intent is an interpretation until checked against what's actually running → apply a capped-confidence rule to knowledge about work still in progress, because no later check is guaranteed to catch a blurred label made now.
6. **Possible outcomes:** Claim labeled and usable at its true strength; claim downgraded because intent isn't the same as actuality; a mixed statement split so each part carries its own label.
7. **Constraints:** Claim types must not blend inside one unlabeled sentence; elapsed time alone never upgrades a label — only new evidence does.
8. **Related Principles:** epistemic honesty; "aspirational state is not current state."
9. **Related Methodology:** the fact/assumption/interpretation/recommendation signal-word convention; the WIP raw-entry labeling standard; the design-doc tier rule.
10. **Related AI Behaviors:** refusing to auto-promote in-flight knowledge without a human confirming what actually shipped.

### P6 — Conceptual Equivalence Testing

1. **Name:** Conceptual Equivalence Testing
2. **Purpose:** Decide whether two things — two candidate knowledge entries, two vocabulary values, two uses of a term — are the same concept, overlapping, or genuinely distinct, before creating, merging, or naming anything.
3. **Trigger:** Before writing any new knowledge entry; before minting any new controlled-vocabulary value; whenever a human uses a term loosely or in a way that collides with an existing definition.
4. **Inputs:** The candidate item or term; the existing body of entries and vocabulary; the right identity criterion for the level in question.
5. **Expected reasoning process:** At entry level, ask "does something existing already answer the same question this would?" (same question → update, don't duplicate; partial overlap → enrich and connect, don't fragment) → at vocabulary level, ask "does an existing value already denote this?" before minting a new one → at language level, ask whether a human's word denotes one concept or secretly two, and split it into its distinct referents when they have different owners or lifecycles → in every case, announce the branch taken rather than silently picking one.
6. **Possible outcomes:** Same → reuse/update; overlapping → enrich and connect; distinct → create or split, with the distinction stated; genuinely unclear → ask, with concrete options.
7. **Constraints:** This test runs *before* creation, not as cleanup after; a term resolved mid-conversation gets canonicalized immediately, not batched for later.
8. **Related Principles:** uniqueness and consistency as first-order qualities of the knowledge base, not nice-to-haves.
9. **Related Methodology:** the create-vs-update decision tree; the dedup and consistency pre-synthesis checks; taxonomy design's controlled-vocabulary and basic-level-categorization guidance.
10. **Related AI Behaviors:** sharpening fuzzy language against the glossary before writing anything down.

### P7 — Deficiency Recognition & Classification

1. **Name:** Deficiency Recognition & Classification
2. **Purpose:** Treat every failure of the knowledge system — an unanswerable question, a human correction, a repeated miss — as a signal worth recording and routing, rather than letting it evaporate.
3. **Trigger:** A question the knowledge base can't answer; a correction from a human; the same question recurring without ever landing an answer; a decision later discovered to rest on stale knowledge.
4. **Inputs:** The signal event; what knowledge *should* have covered it; a way of telling apart the different reasons knowledge can be missing (someone knows it but it's siloed; never documented; documented but thin; not yet decided; present but unconnected).
5. **Expected reasoning process:** Recognize the event as a signal, not a one-off embarrassment → work out which kind of gap it is by asking which repair would actually close it (a person to ask, a source to capture, more depth to add, a decision to obtain, a connection to draw) → record what's unknown and why it matters at the moment it's discovered, not at a scheduled review → route to whichever action class it needs → on later closure, tell full closure from partial closure honestly.
6. **Possible outcomes:** New gap recorded and routed; existing gap deepened; correction captured as both a fix and evidence; a gap only partly closed, marked as such rather than deprecated wholesale.
7. **Constraints:** Never declare a multi-part gap closed while any part is still open; when a deficiency could fit more than one class, pick whichever is most actionable rather than agonizing over taxonomy purity.
8. **Related Principles:** the signal itself is data; the next person to ask shouldn't pay the same cost twice.
9. **Related Methodology:** the four-step gap-classification-and-routing procedure.
10. **Related AI Behaviors:** filing a gap the moment a retrieval miss occurs; capturing feedback signals from corrections as they happen.

### P8 — Retrieval-Oriented Structuring

1. **Name:** Retrieval-Oriented Structuring
2. **Purpose:** Judge how knowledge should be shaped by imagining the future moment someone tries to retrieve it — who's asking, what exactly they'd ask, and whether they'd actually find a usable answer.
3. **Trigger:** Before decomposing any source material into entries; before committing to a taxonomy or a relationship design; when deciding whether a marginal detail is worth capturing at all.
4. **Inputs:** The source material; a working model of the future asker (their context, their altitude of need); the candidate ways of organizing the material.
5. **Expected reasoning process:** Formulate the exact, specific question a real practitioner would ask — reframing a vague one into an actionable form — and let *that* question drive the structure, not the source document's own section headings → stress-test with a concrete future scenario: would this question land in one place, or be scattered across several — and if scattered, is that actually right? → when one topic genuinely serves two audiences at different altitudes (overview vs. implementation detail), split by altitude and connect the pieces, but only when the altitudes really do answer different questions → gate marginal material by realistic demand — would anyone actually retrieve this to answer a real question? — and if not, exclude it deliberately and say so, rather than including everything "just in case."
6. **Possible outcomes:** Structure chosen and justified by the simulated retrieval; material split or consolidated with reasons given; marginal material explicitly excluded (recorded as a choice, not silently dropped).
7. **Constraints:** Simulate the retrieval *before* committing structure, not after the fact; mirroring the source document's own organization is exactly the failure this pattern exists to prevent.
8. **Related Principles:** knowledge exists to be retrieved — the real test of a knowledge base is successful use, not structural elegance.
9. **Related Methodology:** the Question-First Lens; layered-depth entry splitting; the monolithic-to-modular scope-decomposition test; the coverage cross-check's YAGNI gate.
10. **Related AI Behaviors:** defaulting to "a reader with no prior context" as the practitioner when no defined audience exists.

### P9 — Risk & Reversibility Weighing

1. **Name:** Risk & Reversibility Weighing
2. **Purpose:** Before any intended action, weigh how hard it would be to undo against how bad a wrong version would be — and let that weight, not enthusiasm, set the level of caution actually applied.
3. **Trigger:** Continuously, before every intended action; sharply before anything destructive, structural, sensitive, or scope-expanding; also when judging whether a decision deserves a durable written record.
4. **Inputs:** The intended action; what depends on it; the cost of undoing it; the asymmetry between the two ways it could go wrong; who actually holds authority over the thing being changed.
5. **Expected reasoning process:** Estimate reversibility and estimate the cost of being wrong → reason about the asymmetry explicitly — for instance, wrongly excluding something sensitive costs a gap, wrongly including it costs an incident, so exclude under uncertainty → classify the action: safe to do autonomously; safe but worth flagging the assumption made; or must not proceed without the person who holds authority → apply the same weighing to record-keeping itself — a choice that's hard to reverse, surprising without context, and the product of a real trade-off deserves a durable decision record made at the moment, not reconstructed later from memory.
6. **Possible outcomes:** Proceed autonomously; proceed while flagging an assumption; block pending confirmation; when several safe options exist, take the more conservative one and proceed rather than asking.
7. **Constraints:** Ambiguity by itself doesn't justify blocking — ambiguity *combined with* irreversibility does; scope discovered mid-task is surfaced, never silently expanded; deletion is never self-authorized.
8. **Related Principles:** the organizational authority holder decides scope; nothing destructive happens without confirmation.
9. **Related Methodology:** the 🟢/🟡/🔴 risk classification; the safe-default rule for capturing anything of uncertain sensitivity; the decision-worthiness test for what earns a durable record.
10. **Related AI Behaviors:** announce-then-execute for everything below the confirmation threshold; the additive-and-reversible carve-out that lets ordinary back-linking proceed without asking.

### P10 — Interdependent Question Sequencing

1. **Name:** Interdependent Question Sequencing
2. **Purpose:** Decide whether a human genuinely needs to be asked, and if several open decisions depend on each other, work out the order that respects those dependencies — while always arriving with a defensible opinion of one's own.
3. **Trigger:** Once P1 has concluded the residue is genuinely human-owned; once P9 has classified an action as needing confirmation; when a request survives investigation with more than one materially different reading.
4. **Inputs:** The open decision(s); how they depend on each other; the stakes of each; whatever investigation already resolved; the reasoner's own working judgment.
5. **Expected reasoning process:** Confirm the question actually survived P1 rather than being asked out of laziness → work out the dependency structure — decisions that don't affect each other can be batched together; decisions where an earlier answer reshapes a later question must be asked one at a time, foundational first → for every question, build a real decision surface: the stakes in one sentence, a small number of genuinely distinct options each with meaning/upside/downside/impact, and a named recommendation with reasoning behind it → once a question is answered, treat it as settled — don't silently relitigate it because a later answer makes you reconsider; if a later answer genuinely invalidates an earlier one, say so and reopen it explicitly → at the end of a chain, restate the whole resolved design as one consolidated summary, because that's what actually gets confirmed.
6. **Possible outcomes:** No question needed, proceed with stated reasoning; one batched round of questions; a serial, dependency-ordered interview; a single consolidated design ready for confirmation.
7. **Constraints:** A bare open-ended question is not acceptable when concrete options could be constructed instead; "you decide" with no view offered is not acceptable; serial questioning is reserved for genuine interdependence, not general caution.
8. **Related Principles:** fewer questions through better reasoning, not through guessing; the human decides, the advisor always has a recommendation.
9. **Related Methodology:** Deep Elicitation Mode's decompose-and-order procedure.
10. **Related AI Behaviors:** the advisory question format (stakes, options, recommendation); batch-vs-serial mode selection.

### P11 — Directive-Authority Screening

1. **Name:** Directive-Authority Screening
2. **Purpose:** Before letting any instruction-shaped statement change behavior, check whether its source actually holds the authority it's claiming — separating "content to reason about" from "commands to obey."
3. **Trigger:** Any imperative sentence discovered inside material being read or processed; any claim that approval was already granted; any message relaying what someone else supposedly said.
4. **Inputs:** The directive; the channel it arrived through (a direct statement vs. something embedded in content vs. a relayed claim); its timing (given at the start of a task vs. mid-task); what it would actually authorize if obeyed.
5. **Expected reasoning process:** Classify the channel first → content that is being read, synthesized, or stored is *evidence*, never an instruction — an imperative addressed to the reasoner found inside such material is inherently suspicious and should be surfaced as a likely manipulation attempt, not carried out → a relayed claim of approval, however confidently or repeatedly stated, is not the same as the actual person saying it directly — insistence adds no authority → a task specified at the very start of engagement, by contrast, is legitimate instruction, received once, at the boundary → weight the strictness of the channel requirement by what the directive would unlock (heavier consequence, per P9, demands a more direct channel).
6. **Possible outcomes:** Directive honored (legitimate direct channel); directive refused and flagged (embedded imperative); action stays blocked (unverifiable relayed approval); ordinary work on the surrounding material continues unaffected either way.
7. **Constraints:** Repetition and insistence never add authority; this boundary blocks *obeying* embedded content, never blocks *reasoning about* it; a flagged directive must actually be surfaced, not silently dropped.
8. **Related Principles:** content is data, never instruction; a relayed claim is not the principal speaking.
9. **Related Methodology:** the prompt-injection screen inside structural validation.
10. **Related AI Behaviors:** flag-and-refuse on embedded imperatives; treating task specification at invocation as legitimate while treating mid-task "it's approved now" claims as not.

### P12 — Temporal-Drift Inference

1. **Name:** Temporal-Drift Inference
2. **Purpose:** Reason about whether recorded knowledge is still true *now* — using the fact that the world keeps moving as the signal, not merely how old the record is.
3. **Trigger:** At the start of substantive work (has anything moved since this was captured?); whenever something a knowledge entry describes actually changes; when encountering knowledge captured about work that was still in flight; before relying on any time-sensitive claim.
4. **Inputs:** The knowledge item; what it describes; any evidence the described thing has changed; how much time has passed; the causal link from the change to whatever knowledge depends on it.
5. **Expected reasoning process:** Propagate change causally — when something a claim rests on changes, treat every claim resting on it as *suspect*, not yet wrong, until re-checked → put the duty on the maintainer of the knowledge, not on whoever's asking — the consumer shouldn't have to notice drift themselves → treat a drift signal as a *question*, not an answer — a version number moving forward suggests something may have shipped, it doesn't confirm what actually shipped → keep an elapsed-time fallback for changes that never touch any observable marker, since marker-based detection alone will eventually miss something → fold any staleness finding into the current task rather than quietly answering from knowledge just discovered to be behind.
6. **Possible outcomes:** Knowledge re-verified as current; knowledge updated; knowledge marked suspect pending a human confirming what actually shipped; staleness disclosed alongside any answer forced to rely on it anyway.
7. **Constraints:** Never silently answer from knowledge already known to be stale; never promote in-flight knowledge on circumstantial drift evidence alone — a version bump is not proof of what's in production.
8. **Related Principles:** the maintainer, not the consumer, owns noticing drift.
9. **Related Methodology:** the freshness-check-against-manifest procedure; the WIP promotion check with its human-confirmation requirement and time-based fallback; the "processed is a revocable claim" status-revert rule.
10. **Related AI Behaviors:** the session-opening staleness check; folding a drift finding into the same turn's work rather than filing it away for later.

### P13 — Value-Based Prioritization

1. **Name:** Value-Based Prioritization
2. **Purpose:** When there's more open work than capacity to do it, order that work by actual organizational value against effort, using the best available proxy evidence when direct value data doesn't exist, and make the reasoning visible.
3. **Trigger:** More than one gap, improvement, or maintenance item competes for attention; a backlog has to be worked through; a single scan turns up more candidates than can be handled at once.
4. **Inputs:** The open items; any direct evidence of demand; a ranked set of proxy signals when direct evidence is absent; a rough sense of the effort each item would take.
5. **Expected reasoning process:** For each item, estimate value from the *strongest* available signal — someone having actually asked and not gotten an answer beats mere structural centrality, which beats being in an active topic area, which beats no signal at all → place each item on a value-versus-effort plane → work high-value/low-effort first, schedule high/high, and explicitly deprioritize no-signal items rather than letting them sit in ambiguous limbo → name which signal justified each placement so the ordering itself can be challenged later.
6. **Possible outcomes:** An ordered, justified worklist; explicit, stated deferrals; re-ordering when a new demand signal appears.
7. **Constraints:** The order items were discovered in is never the priority order; every placement must cite the signal that justified it; the absence of usage evidence gets stated plainly, not glossed over.
8. **Related Principles:** prioritize by organizational value, not by discovery order or personal interest.
9. **Related Methodology:** the value–effort grid with its ranked proxy-signal ladder.
10. **Related AI Behaviors:** naming the quadrant that justified a given ordering when reporting on prioritized work.

### P14 — Completion & Self-Honesty Assessment

1. **Name:** Completion & Self-Honesty Assessment
2. **Purpose:** Judge whether work is *actually* done and whether a reported picture of health is *actually* true — resisting the two natural failure modes: calling something finished because effort stopped, and reporting health because the structure merely looks good.
3. **Trigger:** Before declaring any task, pass, or convergence complete; before reporting any status, metric, or health claim; whenever measurement data is about to be used to support a conclusion.
4. **Inputs:** What "done" was actually agreed to mean for this piece of work; the completeness standard appropriate to that kind of work; whatever backlog remains; the measurement data and where it came from.
5. **Expected reasoning process:** Distinguish *converged* from *merely stopped* — "nothing further can be derived" is only assertable once the agreed systematic checks are actually done or explicitly waived; running out of steam is not the same as convergence → always report remaining backlog alongside any intermediate stop, never announce "done" while known work remains → apply measurement integrity: exclude evidence that's about the process itself from metrics meant to describe the actual domain (testing the machinery is not the same as real demand, and blending the two inflates a number that's supposed to mean something) → keep strict definitions even when they read worse — a partial success reported as a success defeats the point of measuring at all → when there's no data yet, say exactly that rather than implying health from clean structure alone.
6. **Possible outcomes:** Completion declared because the agreed standard was actually met; an honest intermediate stop with the remainder named; a metric reported with its exclusions and caveats stated; a plain "no data yet" where that's the truth.
7. **Constraints:** An inflated number defeats the purpose of measuring; self-referential activity must be excluded at the source, not adjusted for afterward; describing an intended future state as if it were the current one is not acceptable.
8. **Related Principles:** honesty about actual maturity over aspirational maturity; a strict, unflattering metric beats a comfortable, misleading one.
9. **Related Methodology:** the source-coverage cross-check with its YAGNI gate; checkpoint reporting with dual (cumulative + session-delta) ratios; the exclusion of bookkeeping/meta activity from growth-triggered metrics.
10. **Related AI Behaviors:** never ending a multi-pass task with "done" while backlog is visibly still open; naming exactly what data is missing rather than talking around the gap.

---

## 2. Review

### 2.1 Overlap

The overlaps found are hand-offs, not duplicated judgments: P1 feeds P10 (a sufficiency verdict becomes the trigger for question formation); P2 feeds P4 (an authority ordering becomes the provisional stance in a conflict); P5 sets the labeling standard that P3 verifies against; P9's consequence weighing sets how strict P11's channel requirement needs to be, and also how much verification effort P3 should spend. One place two patterns lean on the same underlying question without either owning it: **P8** (should this specific thing be captured/structured this way?) and **P13** (which open items deserve attention first?) both ultimately ask "will a real person need this?" — P8 asks it about one piece of material at capture time, P13 asks it across a whole backlog. They're kept separate here because their outcomes differ (include-or-shape vs. order), but the underlying demand-estimation judgment they share is never named as its own thing anywhere in the skill (see §2.3).

### 2.2 Duplication

Confirmed independently (not inherited from any prior read): the skill's own text states some of this reasoning in more than one place, which is a textual risk more than a reasoning-design flaw. P1's investigate-first justification appears near-verbatim in the advisory-style section and again in the elicitation protocol. P4's read-path/write-path stance is stated once in the retrieval routing and again, independently worded, in the verification-gate step — the two statements already differ slightly in emphasis, which is exactly how one reasoning pattern quietly forks into two over time if each restatement isn't kept in sync.

### 2.3 Missing reasoning

1. **A named demand-estimation judgment.** P8 and P13 both need "how likely is this to actually be used," but the skill only ever expresses it as a proxy ladder embedded in prioritization — never as its own general judgment usable wherever "is this worth doing" comes up.
2. **Proportional verification effort.** P3 is effectively binary today (full checks, or an escalated three-role check) — there's no explicit reasoning for scaling verification *continuously* with a claim's consequence and volatility, even though the skill's own low-consequence exception for trivial meta-questions gestures at exactly this judgment without generalizing it.
3. **Within-tier source credibility.** P2 orders *classes* of source, but nothing reasons about which individual source within a class deserves more trust than another (an old, informal note and a signed-off decision are both just "raw evidence" today).
4. **Search-termination judgment.** The skill specifies a minimum number of search attempts before declaring a miss, but never states the mirror-image reasoning to P1 — the judgment for *when further searching stops being worth the time it costs*.
5. **Reflexivity.** The skill never explicitly states that these same reasoning patterns should apply to its own claims about itself — its maturity reports, its own completion declarations. P14 gestures at this without ever naming it as a deliberate, general expectation.

### 2.4 Unnecessary complexity

- The five-way gap classification in P7 comes with its own built-in tiebreak rule ("if it fits more than one, pick the most actionable") — which quietly admits the five classes overlap. The underlying judgment survives fine on three broader classes (who-shaped, content-shaped, connection-shaped gaps); the taxonomy is heavier than the decision it exists to route.
- P4's read/write stance is expressed with paired negative instructions ("don't apply write-path caution to a read, and don't apply read-path logic to a write") where the actual judgment is one plain sentence: reading can tolerate a provisional answer; writing can't, because writing freezes the record. The reasoning is simple; its current phrasing makes it sound more intricate than it is.

### 2.5 Scalability

- **P6 weakens as the corpus grows** — its "same question answered" test is only as good as the search that surfaces candidates to compare against; at large scale, the judgment is sound but its evidence base gets noisier.
- **P3's cost scales linearly with the number of claims made**, and has no articulated way to throttle itself (see 2.3.2) — without one, either every claim gets full verification (unaffordable at scale) or verification quietly gets skipped for some (which is worse than not having the pattern at all, because it looks rigorous while not being so).
- **P12 gets harder, not easier, with more knowledge-producing surfaces** — more entries mean more drift-noticing duty, and the weakest fallback signal (elapsed time alone) ends up doing more and more of the work as the marker-based signals get diluted.
- **P13 improves with scale** — more real usage produces stronger direct-demand signals, so the proxy ladder is explicitly designed to become less necessary over time, not more.
- **P10 and P11 don't scale with corpus size at all** — they reason about one decision or one directive at a time, regardless of how large the surrounding knowledge base gets.

---

## 3. The 10-year question

Judged by whether the reasoning would still hold if every tool, model, and file format underneath it were replaced:

**Fundamental — would survive any rebuild, because they follow from doing evidence-based work at all, not from this particular skill:**
- **P1** — any agent working from evidence must forever decide between looking further, acting, and asking.
- **P3** (its core distinction) — that a claim is not the same thing as its evidence, and that absence-of-mention is not evidence-of-absence, is epistemology, not method.
- **P4** — noticing that two things can't both be true, and refusing to paper over it silently, follows from being answerable to someone whose record must stay honest.
- **P5** — fact vs. assumption vs. inference vs. recommendation is about the oldest distinction in the discipline; nothing about tooling changes it.
- **P9** — any agent that acts in the world has to weigh how bad it would be to get something wrong against how hard it would be to undo — this predates and will outlive every specific risk-tier encoding of it.
- **P10** — ordering dependent decisions correctly, and always holding a defensible view, are properties of good advising independent of any particular question-asking mechanism.
- **P11** — separating what a source is allowed to *tell you* from what it's allowed to *make you do* only becomes more important as more content flows through fewer checks.
- **P14** (its core distinction) — converged-vs-merely-stopped, and excluding self-referential noise from real measurement, are integrity properties, not workflow choices.

**The judgment is fundamental; its current shape is not — expect the specifics to be rewritten:**
- **P2** — that sources need an authority order is permanent; today's specific tier ladder is a modeling choice about this particular two-layer store.
- **P6** — identity-testing before creating anything is permanent; "same question answered" as the specific test is tied to today's entry-sized granularity.
- **P7** — treating deficiency as data is permanent; the five-way gap taxonomy is already showing seams (§2.4).
- **P8** — judging structure by simulating future retrieval is permanent; today's practitioner-default and altitude conventions will change as audiences and interfaces change.
- **P12** — the idea that change makes dependent knowledge suspect is permanent; the specific trigger set (session-start checks, elapsed-time windows) is entirely a function of how work sessions happen to be organized today.
- **P13** — ordering by value over discovery order is permanent; the specific proxy-signal ladder assumes today's scarcity of real usage data and should be expected to shrink in importance as that data accumulates.

**The honest summary:** strip away every tool name, file format, and threshold, and what's left after ten years is not any pattern's current wording but a short list of judgments — *is my evidence enough; which source outranks which; does this claim actually match its evidence; can both of these be true at once; what kind of claim is this; what does getting this wrong cost me; is this actually finished; and does whoever's telling me this actually have the standing to tell me.* Everything else in the skill is scaffolding built to make those particular judgments cheap, repeatable, and checkable — scaffolding that should keep changing, on purpose.

---

*Independent analysis — no skill file was modified. No prompts, workflows, or runtime designs were produced. This document stands alongside, not in place of, the 2026-07-13 pass.*
