# Knowledge Output Specifications

Canonical home for **layer 7** of the skill architecture (ADR-0015): what Knowly produces, as opposed to
how it works. Load this file when writing or reviewing any wiki artifact, when deciding which kind of
artifact a body of knowledge should become, or when judging whether an artifact is finished.

A specification here defines the *architecture* of a knowledge output — the obligations it must
discharge, the evidence that makes it true, the relationships without which it is incomplete, and the
conditions under which it is done. It never defines how the output is rendered, stored, named, located,
or produced. Two artifacts conforming to the same specification may look nothing alike and still both
conform; an artifact that looks exactly right and leaves a required obligation undischarged does not.

## The Universal Output Contract

Every output, without exception, must be **Traceable, Verifiable, Reusable, Linked, Reviewable, and
Explainable.** These six are vocabulary, not machinery: each names an obligation already enforced
somewhere in the skill, and no separate checking procedure exists for them (ADR-0015; the constraint is
the Single-Authority Rule).

| Property | What it obliges | Enforcing authority |
|---|---|---|
| **Traceable** | Every substantive claim can be followed back to the evidence that produced it, and onward to that evidence's origin | The traceability chain and `sources`/`provenance` obligations in `metadata-schema.md`; the Operating principle "Traceability is non-negotiable" |
| **Verifiable** | The output states *how* its claims could be checked, and its claims have in fact been checked by that method | KVW Check 1 (Accuracy) and Check 3 (Codebase Cross-check); Safety Invariant 4 (B7) |
| **Reusable** | The output answers its retrieval question for a reader who arrives with no memory of the conversation that produced it | KVW Check 2 (Completeness), read against this file's required slots |
| **Linked** | The output is connected to the knowledge that gives it meaning, with the reason for each connection carried in the connection itself | KVW Check 4 (Structural); the wiki-link conventions in `metadata-schema.md` |
| **Reviewable** | Someone with named competence can accept or reject the output, and the record shows which state it is in | The status ladder and `owner` convention in `metadata-schema.md`; each specification's Review Authority below |
| **Explainable** | A reader can tell established fact from inference from recommendation without reconstructing the author's reasoning | B5 claim-type labelling; the `confidence` rules in `metadata-schema.md` |

A specification below may *strengthen* a property for its own outputs. None may waive one.

## Knowledge Slots

Required and optional obligations are expressed as **Knowledge Slots**: named, ordered units of meaning.
A slot has a canonical name and a stated obligation — what must be established in it — and nothing else.
It carries no heading level, no syntax, no position on a page. The same slot may surface as a heading in
one medium, a field in another, and a spoken paragraph in a third.

Two rules govern slots. A **required slot may not be omitted, but may be discharged by stating that the
matter does not apply and why** — silence and "not applicable, because …" are different acts, and only
the second is knowledge. And **one slot is one unit of retrieval**: a reader who receives a single slot
out of context should receive something coherent. This is what gives chunking a boundary that does not
depend on the medium.

## The Output Identity Rule

Two outputs are distinct specifications only if they differ on **both** axes:

1. **Retrieval question** — the shape of the question a reader arrives holding.
2. **Verification method** — the evidence that establishes the output's claims as true.

Differing on only one axis means they are variants of a single specification, and the specification is
the thing that must exist. This rule is what makes the duplication review below decidable, and it is the
admission test for any proposed addition to the set.

The set is **closed at seven**. A project may not mint an eighth locally; an addition requires a recorded
decision demonstrating difference from all seven on both axes.

## Temporal Regime

Every specification declares one of two relationships to time, and the declaration governs how freshness
maintenance may treat its outputs.

- **Point-in-time record** — states what was true, decided, or observed at a moment. It is never edited
  to match a changed present. When the world moves on, a *new* record supersedes it and links back; the
  original stands. Drift against current reality is not a defect in these outputs. Editing one to agree
  with today's system is evidence destruction performed as maintenance.
- **Current-state record** — claims to describe how things are now. Divergence from its sources *is* a
  defect, and repairing it is Knowly's standing duty under the proactive update triggers.

---

## 1. Knowledge Article

**Purpose.** Establish what something is and how it behaves, for a reader who needs to understand it
rather than change it or decide about it. The general-purpose output; the one to use when no other
specification's retrieval question fits.

**Retrieval question.** "What is X, and how does it work?"
**Verification method.** Cross-check against the sources the article cites, at the authority tier those
sources hold.
**Temporal Regime.** Current-state record.

**Required slots.**
- *Subject Statement* — what the article is about, bounded so a reader can tell whether they have arrived
  at the right place, including what it is deliberately not about.
- *Answer* — the retrieval question answered directly and early, before elaboration.
- *Substantive Detail* — the specifics that make the answer usable: mechanisms, constraints, thresholds,
  enumerations, the relationships between the parts.
- *Assumptions and Limitations* — what the article takes for granted, what it does not cover, and the
  conditions under which it stops being true.
- *Evidential Basis* — what the claims rest on and how a reader could confirm them independently.

**Optional slots.** *Worked Illustration* (a concrete instance, when the abstract statement is hard to
apply); *Contrast* (what this is commonly confused with, and the distinguishing test); *History* (how the
subject came to be this way, when that explains present shape).

**Quality requirements.** Standalone comprehensibility for the stated audience — no dependence on the
conversation that produced it. Every claim carries its epistemic status (B5). Where sources of differing
authority contributed, the resulting confidence is stated and justified rather than averaged silently.
Design intent remains labelled as interpretation until it has been checked against what actually exists.

**Traceability.** Every substantive claim traces to captured evidence, or the article declares itself
externally grounded and names the external basis. A claim that could not be traced is either removed or
marked as unverified — it is never carried as fact.

**Relationships.** *Required:* at least one connection expressing why this knowledge exists in relation to
other knowledge — what it explains, what it is part of, or what it clarifies. An article connected to
nothing is either the first entry in a domain or a sign that it belongs inside another article.
*Permitted:* any.

**Review.** Authority: the role owning the subject domain. Verification against sources is sufficient for
`validated` where all claims are checkable against captured evidence; claims resting on organizational
practice rather than artifact require the authority's judgment.

**Completion.** Every required slot discharged; the retrieval question answered in the *Answer* slot alone
without recourse to the rest; every claim traced or explicitly marked unverified; the Universal Contract
satisfied through the authorities named above.

---

## 2. Architecture Decision

**Purpose.** Preserve why a hard-to-reverse choice was made, so that a future reader can tell whether the
reasoning still holds — and so that a choice is not silently undone by someone who never knew it was made.

**Retrieval question.** "Why is it this way, and what would have to change for that to be wrong?"
**Verification method.** The record of the decision and the authority who made it, as of the moment it was
made. Not the present system: an implementation that has since diverged makes the decision *superseded or
violated*, never false.
**Temporal Regime.** Point-in-time record.

**When to use.** Only when all three hold: the choice is hard to reverse, it is surprising without
context, and it resulted from a real trade-off between genuine alternatives. Any one missing — no
specification applies, and the knowledge belongs in a Knowledge Article if anywhere.

**Required slots.**
- *Situation* — the forces in play at the time: constraints, pressures, what made a decision necessary.
  Written so a reader can judge whether those forces still exist.
- *Decision* — what was chosen, stated so that a later action can be tested against it.
- *Rationale* — why this option beat the others, in terms of the forces in the *Situation* slot.
- *Alternatives Rejected* — the options genuinely considered and the specific reason each lost. An
  alternative dismissed without a reason is not evidence of a trade-off.
- *Consequences* — what this commits the organization to, including what becomes harder.
- *Standing* — whether the decision is in force, superseded, or reversed, and by what.

**Optional slots.** *Revisit Conditions* (the observable signals that would justify reopening);
*Scope of Authority* (what the decision does and does not bind, when boundaries are unobvious).

**Quality requirements.** The rationale must be reconstructable by someone who was not present. Forces are
described, not asserted as self-evident. Where the decision rested on an assumption rather than a
verified fact, the assumption is labelled as such — assumptions are the part most likely to expire.

**Traceability.** Traces to the evidence of the decision itself. Where the decision was made in
conversation with no other record, that conversation is captured as evidence first; a decision entry
whose only basis is unrecorded memory states so plainly.

**Relationships.** *Required:* what the decision governs — the subject it constrains; and, where it
replaces an earlier decision, the record it supersedes. *Permitted:* decisions it depends on, outputs
that document the resulting shape.

**Review.** Authority: the role holding the decision rights over the affected area. Verification against
sources is *not* sufficient alone — an authority must confirm the decision was actually taken and is
correctly characterized.

**Completion.** All three admission criteria demonstrated, not asserted; every rejected alternative
carrying its reason; *Standing* explicit; superseding and superseded records connected in both directions.

---

## 3. Incident Investigation

**Purpose.** Establish what happened, why it happened, and what changed as a result — so the organization
learns once rather than repeatedly.

**Retrieval question.** "What went wrong, why, and what did we change?"
**Verification method.** The evidence trail of the occurrence: the sequence of observed events and their
recorded traces. Causal claims are established by evidence from the event, not by plausibility.
**Temporal Regime.** Point-in-time record.

**Required slots.**
- *Occurrence* — what was observed, including who or what was affected and over what period.
- *Sequence* — the ordered account of events, distinguishing observed events from reconstructed ones.
- *Causal Account* — why it happened, with each causal link separately supported. Contributing conditions
  are separated from the triggering event.
- *Detection and Response* — how it became known and what was done, including what was tried and failed.
- *Consequences* — the impact, stated in whatever terms the organization actually measures.
- *Changes Made and Owed* — what was changed, what was decided but not yet done, and who owns each.
- *Confidence and Unknowns* — what remains unexplained. An investigation that explains everything is
  usually one that stopped asking.

**Optional slots.** *Recurrence Assessment* (whether the conditions still exist elsewhere);
*Prior Occurrences* (when this has happened before, which is itself a finding).

**Quality requirements.** Causal claims separated from correlational observations, explicitly. Accounts of
human action describe decisions and the information available at the time, never competence or intent —
an investigation that assigns blame stops producing usable knowledge. Where cause could not be
established, that is recorded as the finding rather than filled with the most plausible story.

**Traceability.** Traces to the evidence generated during the occurrence. Reconstruction after the fact is
labelled as such and its basis named.

**Relationships.** *Required:* what was affected — the system, interface, rule, or process the incident
touched; and, where a change resulted, the outputs that change altered. Where the investigation produced
a repeatable symptom-to-cause finding, the Troubleshooting Guide carrying it forward. *Permitted:* related
incidents, decisions taken in response.

**Review.** Authority: the role that owned the response. Verification against sources is not sufficient
alone — the causal account requires the authority's confirmation before it is treated as settled.

**Completion.** Every required slot discharged; every causal link individually supported or marked
unestablished; owed changes each carrying an owning role; *Confidence and Unknowns* non-empty or its
emptiness justified.

---

## 4. Interface Contract

**Purpose.** Record what a provider commits to and what consumers may depend on, so that a change's cost
is knowable before it is made. Covers any consumer-visible contract — a remote interface, an event or
message schema, a file or data format, a library surface, a service-level commitment. The technology is
an instance; the contract is the output.

**Retrieval question.** "How do I use this, what may I rely on, and what happens if it changes?"
**Verification method.** The artifact that defines or implements the contract, as it currently stands.
The most mechanically checkable of the seven, and the one that decays fastest.
**Temporal Regime.** Current-state record.

**Required slots.**
- *Contract Identity* — what interface this is, who provides it, and which version or revision the
  description holds for.
- *Obligations* — what the provider guarantees: what it accepts, what it returns, what it promises about
  behavior, availability, ordering, or timing where those are part of the commitment.
- *Consumer Requirements* — what a consumer must do or supply to be entitled to those guarantees,
  including authorization and preconditions.
- *Failure Behavior* — what happens when the contract cannot be honored, and how a consumer distinguishes
  failure modes. Routinely the least documented and most needed part of any interface.
- *Compatibility* — what may change without notice, what constitutes a breaking change, and how change is
  communicated.
- *Verification Point* — what artifact this description was checked against, and what would need
  re-checking when that artifact moves.

**Optional slots.** *Constraints* (rate, size, concurrency, retention limits); *Known Consumers* (when
the blast radius of a change is knowledge worth holding); *Deprecation* (successor and timeline, once one
exists).

**Quality requirements. (strengthens Verifiable)** Every obligation must be checkable against the defining
artifact — an obligation that cannot be pointed at is a hope, not a contract. Intended behavior and
observed behavior are distinguished where they differ; the difference is the finding, not an error to be
smoothed away. Documented behavior that the implementation does not exhibit is a defect recorded as such,
never silently reconciled in either direction.

**Traceability.** Traces to the defining artifact, at a specificity that lets a later reader re-check the
same thing rather than search for it.

**Relationships.** *Required:* the rules this interface enforces, where it enforces any; the system or
component providing it. *Permitted:* interfaces it depends on, decisions that shaped it, guides that
operate it.

**Review.** Authority: the role owning the interface. Verification against the defining artifact **is**
sufficient for `validated` — this is the one specification where mechanical checking fully substitutes for
judgment, because the contract's truth conditions are entirely in the artifact. Commitments not visible in
the artifact (availability, support, timelines) still require the authority.

**Completion.** Every required slot discharged; every obligation checked against the defining artifact and
the check recorded in *Verification Point*; *Failure Behavior* and *Compatibility* substantively answered
rather than deferred; the version the description holds for stated explicitly.

---

## 5. Business Rule

**Purpose.** Record a constraint the organization has chosen to impose, in the organization's own terms —
independently of any system that happens to enforce it. The rule outlives its implementations, and the gap
between rule and implementation is a finding worth being able to see.

**Retrieval question.** "What is the rule, who decided it, and when does it apply?"
**Verification method.** The authority who owns the rule, or the policy instrument that states it. **Not**
an implementation: an implementation is evidence of what a system does, never of what the organization
requires. Reading rules out of code is how an accident becomes a policy.
**Temporal Regime.** Current-state record.

**Required slots.**
- *Rule Statement* — the constraint, in business vocabulary, stated so that a case can be tested against
  it and come out unambiguously.
- *Applicability* — the conditions under which the rule governs, and the boundaries of its scope.
- *Rationale* — why the rule exists: the risk, obligation, or intent behind it. A rule whose reason is
  unknown cannot be safely changed, and is usually the one someone is about to change.
- *Authority* — the role that owns the rule and may change it, and the instrument it derives from where an
  external obligation drives it.
- *Exceptions* — recognized cases where the rule does not apply and who may grant them, or an explicit
  statement that none exist.
- *Effective Period* — when it took effect and, where relevant, until when.

**Optional slots.** *Enforcement Points* (where the rule is actually applied — see the relationship
requirement below); *Consequences of Violation*; *Predecessor Rule* (what it replaced, when the change
matters); *Known Divergence* (where enforcement is understood not to match the rule).

**Quality requirements. (strengthens Explainable)** Stated in the language of the business, not of any
system implementing it. Testable: any competent reader must classify the same case the same way.
Where enforcement is known to diverge from the rule, the divergence is recorded as a divergence — the rule
is not rewritten to match the system, and the system's behavior is not presented as the rule.

**Traceability.** Traces to the authority's statement or the governing instrument. A rule traceable only
to an implementation is recorded as *unverified* and flagged as owing confirmation, however clearly the
code expresses it.

**Relationships.** *Required:* the interfaces or processes through which the rule is enforced, or an
explicit record that none is known — that record is a gap, and a gap that can be seen is the point.
*Permitted:* the decision that established it, rules it depends on or overrides, incidents arising from
it.

**Review.** Authority: the role named in the *Authority* slot. Verification against sources is **not**
sufficient for `validated` under any circumstances; this specification is the clearest case in the set
where mechanical checking cannot substitute for the owner's word.

**Completion.** Every required slot discharged; *Authority* naming a role, even where no individual holds
it; *Rule Statement* passing the same-classification test; the enforcement relationship either satisfied
or recorded as an open gap.

---

## 6. Operational Guide

**Purpose.** Enable a competent reader to carry out a procedure and reach a known outcome, without
supervision and without prior exposure.

**Retrieval question.** "How do I do this?"
**Verification method.** Execution: someone following the guide reaches the stated outcome. A guide that
has never been followed is a proposal.
**Temporal Regime.** Current-state record.

**Required slots.**
- *Outcome* — what will be true when the procedure is finished, stated observably. Written first so a
  reader can confirm this is the right procedure before starting.
- *Preconditions* — what must be true before starting: access, state, inputs, competence assumed.
- *Procedure* — the ordered actions, each with the observable signal that it succeeded. A step whose
  success cannot be observed is a step the reader cannot recover from.
- *Verification* — how the reader confirms the outcome was actually achieved, distinct from having
  completed the steps.
- *Recovery* — what to do when a step fails or the outcome is not reached, including how to leave the
  system in a safe state. A guide with no recovery path is only safe for people who do not need it.

**Optional slots.** *Frequency and Trigger* (when the procedure is performed); *Authorization* (who may
perform it, where it is restricted); *Duration*; *Variants* (recognized alternate paths, where they do not
warrant separate guides).

**Quality requirements. (strengthens Reusable)** Written for the least experienced reader who will
legitimately need it, with assumed competence stated rather than implied. Actions are unambiguous — a step
open to two readings will be read both ways. Destructive or irreversible steps are marked as such before
the step, not after. Where the guide has not been executed since a change to what it touches, it is
recorded as unverified.

**Traceability.** Traces to the authoritative basis of the procedure and to the record of its most recent
successful execution, where one exists.

**Relationships.** *Required:* the system, interface, or process the procedure acts on. *Permitted:* rules
constraining it, guides it precedes or follows, troubleshooting knowledge for its failure modes.

**Review.** Authority: the role that owns the operation. Verification against sources is not sufficient —
acceptance requires evidence of execution, by the reviewer or someone acting under them.

**Completion.** Every required slot discharged; every step carrying an observable success signal;
*Recovery* covering the failure modes actually encountered; execution evidence recorded, or the guide
explicitly marked as unexecuted.

---

## 7. Troubleshooting Guide

**Purpose.** Take a reader who has observed a symptom to its cause and resolution — entering from what
they can see, not from what they intended to do.

**Retrieval question.** "This is broken — what is wrong and how do I fix it?"
**Verification method.** Occurrences that actually happened: each symptom-to-cause claim rests on cases
where that symptom was traced to that cause. A cause that has never been observed producing the symptom is
a hypothesis and is labelled as one. This is what separates it from Operational Guide, whose steps are
verified by execution rather than by occurrence.
**Temporal Regime.** Current-state record.

**Required slots.**
- *Symptom* — what the reader observes, described as they would encounter it rather than as the system
  reports it internally. The entry point; if the reader cannot recognize their situation here, nothing
  below is reachable.
- *Discrimination* — how to tell which of several possible causes is present, ordered by what
  distinguishes fastest rather than by what is most likely.
- *Causes and Resolutions* — for each cause: how it is confirmed, how it is resolved, and what confirms
  the resolution held.
- *Evidential Basis* — the occurrences each cause-claim rests on, and which claims are hypotheses not yet
  observed.
- *Escalation* — what to do when none of the causes matches: what to preserve, what to capture, and who
  to hand to. Where the guide stops being useful and stops pretending otherwise.

**Optional slots.** *Immediate Mitigation* (how to restore service before diagnosing, where the two
differ); *Related Symptoms* (adjacent presentations that are actually the same problem); *Prevention*.

**Quality requirements. (strengthens Verifiable)** Every cause-claim is either backed by observed
occurrences or labelled a hypothesis — no exceptions, because an unbacked cause presented as fact sends
readers down a path with false confidence at their worst moment. Symptoms are written in the reader's
vocabulary. Where a cause has been permanently eliminated, the entry is removed with its history retained
rather than left to mislead.

**Traceability.** Each cause-claim traces to the occurrences supporting it — ordinarily to Incident
Investigations, which is the pipeline that keeps this output honest.

**Relationships.** *Required:* the incidents its cause-claims derive from, or an explicit record of which
claims lack them; the system or interface the symptoms appear in. *Permitted:* operational guides for
resolution procedures, rules explaining intended behavior.

**Review.** Authority: the role that operates the affected system. Verification against sources is not
sufficient — cause-claims require confirmation from someone who has seen the failure.

**Completion.** Every required slot discharged; every cause classified as observed or hypothesis;
*Escalation* naming a real destination; *Discrimination* letting a reader reach one cause rather than a
list.

---

## Which specification governs an existing entry

The `type` field records what an entry *is called*; the specification decides whether it is *acceptable*.
The relation is many-to-one, and where the two disagree the specification wins.

| `type` value | Governing specification |
|---|---|
| `concept`, `reference`, `architecture`, `faq`, `glossary`, `comms-update`, `onboarding-guide`, `user-research-finding`, `stakeholder-map`, `user-journey`, `requirement-mapping`, `other` | Knowledge Article |
| `decision`, `ai-approach-decision` | Architecture Decision |
| `lessons-learned` | Incident Investigation |
| — (declared by `resource`; no dedicated `type` value today) | Interface Contract |
| `business-rule`, `policy` | Business Rule |
| `process`, `business-process` | Operational Guide |
| — (no dedicated `type` value today) | Troubleshooting Guide |

Two specifications have no `type` value of their own yet. That is a vocabulary gap, not a defect in the
set: an entry may be governed by Interface Contract or Troubleshooting Guide while carrying `reference` or
`process`, and the governing specification is then declared in the entry itself. Minting `type` values for
them is a schema change and belongs to a separate decision.

**Governance and method artifacts are outside the set.** `knowledge-gap`, `handover`, `feedback-signal`,
`lifecycle-review`, `maturity-assessment`, `chunking-strategy`, `dissemination-channel`,
`change-initiative`, `prompt-pattern`, and `ai-quality-finding` are machinery for running the knowledge
base, not knowledge about the organization. They keep their own shapes and are not judged against these
specifications (ADR-0015, deferred item).

## Review of the specification set

Carried out under the Output Identity Rule, and recorded here because the same analysis must be repeated
against any proposed addition (ADR-0015).

**Duplicated outputs.** None survive. **Design Knowledge**, proposed as an eighth, was found to be a
duplicate on both axes: its structural half asks Knowledge Article's question and is verified the same
way, and its rationale half is Architecture Decision. It was a subject-matter label wearing the costume of
an output kind — the single most common way an output taxonomy goes wrong, since subject matter feels like
a difference while creating none.

**Overlapping outputs, resolved rather than merged.** Three pairs overlap on one axis and are correctly
kept apart by the other:

- *Business Rule and Interface Contract* share a retrieval question shape but differ absolutely on
  verification — the owner's word versus the artifact. Merging them would erase the ability to see a rule
  and its enforcement disagree, which is one of the most valuable findings a knowledge base can produce.
- *Operational Guide and Troubleshooting Guide* share the shape of their content but differ on entry point
  and on verification — execution versus occurrence. The distinction is real but thin, and it is the
  first place this set should be re-examined in future review.
- *Incident Investigation and Troubleshooting Guide* differ on both axes but are joined by a pipeline: the
  first is a single occurrence, immutable once closed; the second is the accumulated pattern, kept current.
  The relationship requirement between them is what stops the second from decaying into folklore.

**Outputs that should be merged.** One merge is recommended and has been applied: Design Knowledge into
Knowledge Article and Architecture Decision. No further merge is warranted at seven.

**Implementation-specific outputs.** One was found and corrected. **API Knowledge** named a technology
generation rather than a knowledge kind; it was widened to **Interface Contract**, under which a remote
interface is one instance alongside event schemas, file formats, library surfaces, and service-level
commitments. Nothing else in the set names a technology, a tool, a language, or a storage arrangement.

**Outputs violating the principles.** None remain, but two hazards were identified and closed by
construction. Uniform freshness handling would have driven Knowly to edit Architecture Decisions and
Incident Investigations toward the present, destroying the evidence they exist to hold — closed by the
Temporal Regime declaration. And uniform review handling would have let a Business Rule reach `validated`
on the strength of an implementation reading, converting an accident into a policy — closed by each
specification declaring whether source verification alone suffices.

## Which specifications should remain stable for the next ten years

**Stable by construction — expect no change.** *Architecture Decision*, *Incident Investigation*, and
*Business Rule*. Each is anchored to something that does not depend on technology: a choice made under
constraint, an event that occurred, a constraint the organization chose to impose. Organizations were
producing all three before computing and will after whatever replaces it. Their verification methods are
human authority and evidence of what happened — neither of which a change in tooling touches. If any of
the seven survives unchanged, it is these.

**Stable in obligation, expect pressure on expression.** *Knowledge Article* and *Operational Guide*. What
they must establish will not change; how much of it a human writes may change a great deal. A procedure
that becomes fully automated does not stop needing its outcome, preconditions, and recovery path recorded —
it changes who reads them. The specifications survive that shift precisely because they say nothing about
who or what performs the work.

**Stable in intent, most exposed in scope.** *Interface Contract* and *Troubleshooting Guide*. Interface
Contract is the specification whose subject changes fastest, which is why it was deliberately widened away
from any one interface style; the risk is not that it becomes wrong but that a future contract form
stretches *Obligations* and *Compatibility* past their present shape. Troubleshooting Guide is the thinnest
distinction in the set — if diagnosis becomes reliably automated, its separation from Operational Guide
may stop earning its keep, and it is the one entry most likely to be revisited.

**What must not change, whatever happens to the seven.** The three rules underneath them are the durable
part: the Universal Output Contract, because knowledge that cannot be traced, checked, reused, connected,
accepted, or explained is not knowledge regardless of what produced it; the Output Identity Rule, because
without a stated identity criterion any output set drifts back into a vocabulary of convenience; and the
Temporal Regime distinction, because the difference between recording what was and describing what is
outlives every technology either might be recorded with. A future revision that keeps these three and
rewrites all seven specifications has kept the architecture. One that keeps the seven and drops these has
kept the paperwork.
