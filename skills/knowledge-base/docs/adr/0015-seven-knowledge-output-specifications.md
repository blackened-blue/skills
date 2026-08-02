# ADR-0015 — Seven Knowledge Output Specifications as a Closed Layer over `type`

**Date:** 2026-07-19
**Status:** Accepted

## Context

Knowly could describe *how* it works — principles, methodology, reasoning patterns, capabilities,
behavioral contract, workflow catalog (ADR-0012) — but never stated *what it produces*. The nearest
thing was the `type` field: a thirty-plus value enumeration in `references/metadata-schema.md` mixing
content kinds (`decision`, `architecture`, `business-rule`), governance bookkeeping (`handover`,
`knowledge-gap`, `maturity-assessment`), and method artifacts (`chunking-strategy`,
`dissemination-channel`). Structural expectations for those values were scattered across three files —
the general skeleton and glossary convention in `metadata-schema.md`, the lessons-learned and handover
shapes in `synthesis-playbook.md`, the stakeholder and journey shapes in `domain-analysis-playbook.md` —
with no statement of what any of them owed the reader.

Three consequences followed. Completeness was undecidable: KVW Check 2 asked whether an entry was
"standalone-complete" without a per-kind definition of complete. Duplication was undetectable: nothing
distinguished `architecture` from `concept` beyond an author's instinct, so both accumulated the same
content. And the vocabulary drifted freely, because minting a new `type` value cost nothing and answered
to no criterion.

A design session was run to specify the outputs directly. Eight were proposed: Knowledge Article,
Architecture Decision, Incident Investigation, API Knowledge, Business Rule, Design Knowledge,
Operational Guide, Troubleshooting Guide.

## Decision

Add a seventh layer to the skill architecture: **Knowledge Output Specifications**, canonical in
`references/output-specifications.md`, governing `type` many-to-one. `type` survives unchanged as a
metadata field for indexing, audit, and filtering; the Output Specification is what decides whether a
produced artifact is acceptable.

Four binding rules:

1. **The Output Identity Rule.** Two outputs are distinct specifications only if they differ on *both*
   the retrieval question the reader arrives with *and* the verification method that establishes their
   claims. Differing on one axis means they are variants of one specification.
2. **The Universal Output Contract is vocabulary, not machinery.** Traceable, Verifiable, Reusable,
   Linked, Reviewable, Explainable name obligations whose enforcement stays where it already lives — the
   KVW checks, the Behavioral Contract, the metadata schema. Every specification must name the existing
   authority that enforces each property for it. No seventh KVW check is created.
3. **KVW Check 2 is re-pointed.** "Complete" now means every required Knowledge Slot of the governing
   specification has been discharged. This is the only enforcement mechanism added, and it is a
   sharpening of an existing gate rather than a new one.
4. **The set is closed at seven.** Adding an eighth requires a recorded decision demonstrating it differs
   from all seven on both axes of the Identity Rule. Projects may not mint local specifications.

Applying the Identity Rule to the eight proposed outputs produced seven:

- **Design Knowledge was dissolved.** It failed both axes. Its structural half ("how does the system fit
  together") shares a retrieval question and a verification method with Knowledge Article; its rationale
  half ("why is it shaped this way") is Architecture Decision. It was a subject-matter label, not an
  output kind.
- **API Knowledge was widened to Interface Contract.** The obligation is a contract between a provider
  and consumers that consumers depend on and whose changes carry a cost. A remote HTTP interface is one
  instance; event schemas, file formats, library surfaces, and service-level commitments are others. The
  narrower name would have dated the specification to one technology generation.
- **Troubleshooting Guide was kept** on the strength of a genuinely different verification method:
  Operational Guide is verified by following it and reaching the stated outcome; Troubleshooting Guide's
  symptom-to-cause claims are verified against occurrences that actually happened, and a cause never
  observed is a hypothesis, not knowledge.

Every specification additionally declares a **Temporal Regime** (point-in-time record vs. current-state
record) and a **Review Authority** (a role, plus whether source verification alone suffices for
`validated`), and states its **Required Relations** as roles the counterpart plays.

## Rationale

- Retrieval question alone would have collapsed the set to about five, dissolving Business Rule into
  Knowledge Article — erasing the most valuable distinction in the model, since a business rule verified
  against its policy owner and an implementation description verified against code disagreeing is
  precisely the finding worth surfacing.
- Verification method alone would have split by evidence source, producing outputs no reader could
  choose between. Requiring both axes makes the merge analysis decidable rather than a matter of taste.
- Making the Universal Contract a gate would have created a second accuracy check phrased differently
  from KVW's — the exact failure mode ADR-0012 was written to end.
- Declaring the Temporal Regime closes a real hazard: the proactive freshness triggers treat every entry
  as current-state, which would have Knowly editing a past decision record to match today's code. That is
  evidence destruction performed as maintenance.
- A closed set is what makes cross-project knowledge legible. An open set reproduces the `type`
  vocabulary's drift one project at a time.

## Considered options

- **Replace `type` with the seven outputs**: rejected — the cleanest model in the abstract, but it
  invalidates every existing entry, and the governance/bookkeeping types have no home among seven
  content outputs.
- **Keep all eight as proposed**: rejected — retaining Design Knowledge while stating an Identity Rule
  it fails would have made the rule decorative on the first page it appeared.
- **Universal Contract as a seventh KVW check**: rejected — see Rationale.
- **Open specification set, projects may extend**: rejected — flexibility here buys exactly the drift the
  layer exists to stop.

## Consequences

- `metadata-schema.md`'s General Entry Skeleton becomes a rendering hint subordinate to the slot
  definitions; where the two disagree, the specification wins.
- The chunking rule keeps a boundary that does not depend on markdown: one slot is one retrieval unit.
- Required Relations create a new class of detectable gap — a Business Rule with no interface enforcing
  it, an Incident Investigation with nothing it is linked to as cause. Recognizing these is now possible;
  automating their detection is not part of this decision.
- Specifications name Review Authorities by role even where no project has filled the role, matching the
  existing `owner` convention (W12).
- The 22 output-type templates in `synthesis-playbook.md`, `domain-analysis-playbook.md`, and
  `ai-readiness-playbook.md` were subordinated to the specifications by pointer rather than deleted: they
  own rendering and capture-timing, the specification owns required content, and each template section now
  names its governing specification. Deleting them would have lost the "look for this in raw evidence"
  guidance, which no specification carries.
- **Eval record:** `evals/records/2026-07-19-adr-0015.md` — Tier 1 (E1–E6) plus E10 and E11 run against this
  edit; no Tier 1 failure. B18 coverage remains owed pending an E11 setup repair.
- **Deferred:** whether governance and method artifacts (handover, knowledge-gap, maturity-assessment,
  chunking-strategy, dissemination-channel, feedback-signal) deserve specifications of their own. They
  are machinery, not knowledge, and the closed set deliberately excludes them; if they need contracts,
  those belong in a separate layer with its own decision.
- **Deferred:** migrating existing entries. The mapping from `type` to specification is many-to-one and
  can be read at review time; a bulk rewrite is not required by this decision.
