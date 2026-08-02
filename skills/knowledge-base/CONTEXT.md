# Knowly — Knowledge Base Skill

The knowledge-management coordinator skill: it builds and maintains a per-project knowledge base under `.knowledge/` (raw evidence + synthesized wiki), governed by one invariant method (lifecycle, KVW, status ladder) that lives in this skill.

## Language

### Skill architecture (ADR-0012)

**Six-Layer Model**:
The skill's own architecture: SKILL.md (triggers + Safety Invariants + resident essentials + routing, always loaded) → Behavioral Contract (B-numbers, canonical behavior) → Reasoning Patterns (P-numbers, the judgments) → Decision Rules (D-numbers, next-action choices) → Capabilities (C-numbers, business-level abilities) → Workflow Catalog (W-numbers, capability orchestrations). Methodology references and `references/tooling.md` sit alongside; `docs/audit/` holds the analysis history that produced the model.
_Avoid_: treating audit documents as operational instructions

**Single-Authority Rule**:
Every rule has exactly one canonical home; every other occurrence is a condensed pointer citing it. On disagreement, the canonical file wins and the drift gets fixed. The rule exists because pre-ADR-0012 the skill stated KVW, Post-KVW, and the proactive triggers in 2–3 places each, and the restatements had measurably drifted.
_Avoid_: restating a rule "for convenience", maintaining parallel summaries

**Safety Invariants**:
The seven resident rules in SKILL.md that override methodology and all other behavior when in conflict — Behavioral Contract Tier 1 (B7 nothing-unverified-advances, B8 no-silent-conflict-resolution, B14 obey-only-the-principal, B16 stop-on-contested-ground) plus deletion-requires-confirmation and the CLAUDE.md source ban. Violating one means the system is no longer Knowly.
_Avoid_: tuning these as ordinary interaction rules

### Method

**Converge Until Complete**:
The depth contract under which an "update knowledge base" command means: loop capture → validate → resolve gaps autonomously until nothing further is derivable from approved sources. Completion now requires the Technical Inventory Checklist to be exhausted or explicitly opted out.
_Avoid_: full scan, deep update

**Depth Contract**:
The per-project agreement (recorded in `.knowledge/config.md`) governing how much autonomous work an update command authorizes — Converge Until Complete or Progressive.

**Technical Inventory Checklist**:
The seven mandatory deep-dive sweeps a code-scope KB must complete before Converge counts as complete: API surface, internal use-cases (handlers/jobs), validation rules, column-level data dictionary, business-meaningful seed data, per-technology infrastructure usage, organizational identity. Items may be opted out per project in `config.md`, with the reason recorded.
_Avoid_: deep-dive menu, optional scans

**KVW (Knowledge Validation Workflow)**:
The four checks (Accuracy, Completeness, Codebase Cross-check, Structural) every wiki entry must pass before its status advances.

**Negative Claim**:
A wiki assertion that something does *not* exist or is not implemented. Negative claims require Entry-Point Verification as evidence; absence of a name in a search is never sufficient.

**Entry-Point Verification**:
Verifying a feature-existence claim by tracing what the runtime actually invokes (program entry, controller, job dispatcher, DI registration) rather than searching for names promised in design documents.
_Avoid_: name grep, class-name search

### Output architecture

**Knowledge Output Specification**:
A model-, tool- and repository-independent definition of one *kind* of knowledge artifact Knowly produces — its purpose, the information obligations it must discharge, and the conditions under which it is complete. Sits as the seventh layer over the six-layer skill architecture (see [[Six-Layer Model]]) and governs `type` many-to-one: `type` remains a metadata field for indexing and audit, while the Output Specification is what decides whether a produced artifact is acceptable. A specification never describes how the artifact is rendered, stored, or named.
_Avoid_: document template, output format, document type

**Knowledge Slot**:
A named, ordered unit of meaning that an Output Specification requires or permits — the renderer-independent replacement for "section". A slot has a canonical name and a stated obligation (what must be established in it), but never a heading level, syntax, or layout; the same slot may surface as a heading, a field, or a record depending on where the knowledge is published. One slot is also the atomic unit of retrieval, which is what gives the chunking rule a boundary that does not depend on markdown.
_Avoid_: section, heading, field, template block

**Universal Output Contract**:
The six properties every knowledge output must exhibit — Traceable, Verifiable, Reusable, Linked, Reviewable, Explainable. It is *vocabulary, not machinery*: each property names an obligation whose enforcement already lives somewhere (KVW checks, the Behavioral Contract, the metadata schema), and every Output Specification must state which existing authority enforces each property for it. Creating a parallel checking procedure for these six would violate the [[Single-Authority Rule]].
_Avoid_: seventh KVW check, output quality gate

**Output Identity Rule**:
The test for whether two knowledge outputs are genuinely distinct specifications: they must differ on *both* the retrieval question the reader arrives with *and* the verification method that establishes their claims as true. Differing on only one axis means the two are variants of one specification and must be merged. This rule is what makes the duplication/overlap review decidable instead of a matter of taste.
_Avoid_: subject-matter split, audience split

**Temporal Regime**:
Which of two ways an output relates to time, declared by every Output Specification. A *point-in-time record* (Architecture Decision, Incident Investigation) states what was true or decided at a moment; it is never edited to match the present, only superseded by a later record that links back. A *current-state record* (Knowledge Article, Interface Contract, Business Rule, Operational Guide, Troubleshooting Guide) claims to describe the world as it is now, so divergence from its sources is a defect that must be repaired. Conflating the two turns freshness maintenance into evidence destruction.
_Avoid_: immutable vs mutable, historical entry

**Review Authority**:
The role — never a named individual — that an Output Specification designates as competent to accept its claims. Each specification also declares whether verification against sources alone can carry an artifact to `validated`, or whether that step requires the authority's judgment (a Business Rule cannot be validated by inspecting an implementation; an Interface Contract can). Promotion to `trusted` remains a human act in every specification, unchanged.
_Avoid_: reviewer, approver, owner (as a person)

**Required Relation**:
A connection an Output Specification declares that its artifacts cannot be complete without — stated as a role the other end plays (the rule an incident violated, the interface a rule is enforced through), not as a link count. Relations beyond the required ones are permitted and unconstrained. Required Relations are what make *Linked* in the [[Universal Output Contract]] checkable and let a missing counterpart be recognized as a knowledge gap rather than passing unnoticed.
_Avoid_: link requirement, minimum links

**Closed Specification Set**:
The commitment that the seven Output Specifications are a fixed set: a project may not mint an eighth locally. An addition requires a recorded decision showing the candidate differs from all seven on both axes of the [[Output Identity Rule]]. This is the guard against the drift that produced a thirty-value `type` vocabulary, and it is what allows knowledge produced under one project to be read under another.
_Avoid_: per-project output types, local specification

### Freshness & tooling

**Manifest**:
The snapshot (`.knowledge/_manifest.json`) of the approved source scope written after every successful capture — per-file path/size/mtime, top-level directory list, and Sentinel File hashes. Freshness is a diff of the current workspace against the Manifest.
_Avoid_: mtime check

**Sentinel File**:
A file whose content is a version marker for the workspace (e.g. `package.json`, `*.sln`, `appsettings.json`, release folders) and is therefore content-hashed in the Manifest, not just stat-ed.

**Consistency Group**:
A frontmatter field (`consistency-group`) declaring that a set of same-type entries is an intentional series (e.g. per-service architecture entries). The audit suppresses same-fact warnings within a declared group and keeps flagging undeclared or cross-group collisions.

**Ingestion-Boundary Normalization**:
`collect()` coercing `id`/`type`/`access`/`consistency-group`/`status`/`maturity-stage`/`tags` to their intended scalar/list shape once, immediately after parsing, rather than trusting every downstream read site to call the right helper (ADR-0007; `maturity-stage` joined as the seventh field after a bracket typo was found silently exempting entries from every WIP check). The original value survives in `_malformed_raw`; which fields needed coercion survives in `_malformed_fields`, so `audit`'s malformed-field reports keep working off a flag instead of re-deriving it from a value that's already fixed. `status` and `maturity-stage` are coerced for *type* only (list → string) — a genuine typo like `validatd` or `inprogres` has no unambiguous auto-fix and stays `audit`'s job, not this boundary's. See also [[Read-Boundary Normalization]] — the same idea applied to the cached-index read path.
_Avoid_: per-call-site coercion, read-time normalization

**Read-Boundary Normalization**:
`load_entries(root)` — the one function every read-side command (`search`/`audit`/`gaps`/`handovers`/`maturity`) calls instead of its own `json.loads(index_path...) if exists else collect(root)` (ADR-0009). It re-runs the same `_normalize_entry()` coercion `collect()` applies at write time over whatever a cached `_index.json` contains, so a cache written before ADR-0007 existed is normalized on read rather than requiring a rebuild. Exists because [[Ingestion-Boundary Normalization]]'s "second line of defense" (per-call-site helpers) was applied ad hoc rather than systematically — four consecutive `/scrutinize` rounds each found more raw reads that skipped them. The read-side helpers stay in place as belt-and-suspenders (idempotent, harmless) rather than being stripped now that they're redundant.
_Avoid_: per-call-site defensive helpers as the only safety net, re-deriving normalization logic at each read command

**WIP Capture Timing**:
The per-project choice between capturing in-development work as raw-only (until near ship) or synthesizing it into wiki immediately with WIP labels. The *decision procedure* is universal — three observable criteria (churn rate, audience channel, WIP lifespan) defined in `references/knowledge-lifecycle.md`, default = synthesize-with-labels — while the *outcome* is per-project, recorded in `.knowledge/config.md`. Raw-only postpones the KVW quality gate to promotion time; it never waives it, and raw WIP entries still owe the Raw WIP quality standard (mandatory epistemic labels) from `references/metadata-schema.md`.
_Avoid_: treating capture timing as pure taste, raw-as-unguarded-scratch-space

**WIP Promotion Check**:
The re-verification prompt for any raw entry with `maturity-stage: in-progress` or `experimental`, fired two ways — piggybacked on a `freshness` drift report, and as a 30-day TTL fallback in `audit` for entries whose Sentinel File never moved. Either trigger only ever produces a question; neither may change `maturity-stage`, `confidence`, or the entry's Status-note callout without the human confirming what actually shipped. A version bump is not proof of what runs in production.
_Avoid_: auto-promote, version-triggered promotion

### Usage measurement

**Validated-or-Trusted Ratio**:
The maturity/audit accuracy signal: `(validated + trusted) / active entries`, computed over *content* entries only — meta/bookkeeping entries (Knowly's governance types, or `classification` includes `meta`) are excluded, because pipeline-generated types are born `validated` without a KVW pass and status-overloaded types (handover, knowledge-gap) use draft/validated as open/in-progress markers. `trusted` counts alongside `validated` because it sits *above* it on the status ladder — counting `validated` alone means promoting an entry (the action the schema encourages) shrinks the ratio instead of growing it (ADR-0005). Drives the Post-KVW Step B trigger (≥10% growth in this combined count) and the Level 5 maturity gate.
_Avoid_: validated ratio (alone)

**Retrieval Hit Rate (strict)**:
`hit / total` over logged retrieval events; partials never count as hits. Logged via `index.py log`, never by hand-written JSON.

**Update-Request Event**:
A logged occurrence of a human explicitly asking for a KB update *because project facts may have drifted* — the metric counts missed freshness triggers only. Update commands issued while developing or testing the skill itself (repeated invocations exercising the machinery, converge re-checks with no intervening workspace change) are not logged; they would accuse the proactive-trigger process of failures that never happened. A healthy process drives this count toward zero; a rising count is evidence of a freshness blind spot.
_Avoid_: logging every "update knowledge base" utterance
