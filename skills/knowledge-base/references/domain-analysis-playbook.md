# Domain Analysis Playbook

Load this file when the task involves any of:
- Mapping user or business requirements to system or process context
- Analyzing stakeholder behavior, needs, or decision drivers
- Documenting how a business process works — steps, branches, failure modes
- Identifying business rules, constraints, or policies that govern behavior
- Understanding how users interact with a product, service, or workflow
- Communicating a change, decision, or initiative to a specific audience
- Identifying knowledge silos or reasons knowledge is not reaching the people who need it
- Creating onboarding materials or orientation guides
- Managing a change-management initiative and stakeholder engagement
- Producing: `business-process`, `business-rule`, `stakeholder-map`, `user-journey`, `user-research-finding`, `requirement-mapping`, `glossary`, `knowledge-gap` (gap-silo), `comms-update`, `onboarding-guide`, `change-initiative`

Ground all output in workspace evidence. Always search `.knowledge/raw/` and `.knowledge/wiki/` first. The analytical frameworks below apply regardless of workspace coverage — they structure and diagnose; workspace content fills in the specifics.

---

## Analytical Frameworks

### Business Process Modeling (BPMN vocabulary)

Four elements — a process description missing one of them is usually incomplete:
- **Events** — what starts and ends the process (trigger and outcome).
- **Tasks** — steps performed, each ideally a single clear action by a single actor.
- **Gateways** — decision points. Distinguish exclusive (XOR: exactly one branch) from parallel (AND: multiple paths simultaneously) — conflating these is the most common source of unclear process descriptions.
- **Swimlanes** — which role or actor owns each task. No clear lane assignment usually means responsibility is actually ambiguous, not just undocumented.

**Failure mode to avoid:** a "process description" that's really a list of UI features in order of appearance, with no real trigger, decision logic, or actor attribution. Push for the real trigger and real decision logic.

### Customer / User Journey Mapping

Journey map structure — fill in every column for every stage:

| Stage | User goal | Touchpoints (including outside the product) | Friction / emotional state | Information need | Gap |
|---|---|---|---|---|---|

- **Touchpoints outside the product** are often where the real story is — search engines, colleagues, a Slack channel, a competitor's docs.
- **Friction/emotional state** is what makes a journey map diagnostic — "what made this hard" points at what to fix.
- **Information need** is most directly useful for KM: at each stage, what does the user need to know, and does anything currently give it to them?

**Failure mode to avoid:** mapping the *intended* journey (what was designed) instead of the *actual* journey (what evidence shows people really doing). When they diverge, the divergence itself is the most valuable finding.

### Root Cause Analysis

**5 Whys** — start from the symptom, ask "why" repeatedly:
> Users abandon setup at the API key step. Why? They can't find the key. Why? The wizard doesn't show it. Why? Wizard copy was written before the key-display feature existed. Why? No one re-reviewed copy after that feature shipped. Why? No process triggers a documentation review when a related feature changes.

Stop when the answer points at something that, if fixed, would prevent the *category* of problem recurring. Depth matters more than reaching exactly five.

**Fishbone / Ishikawa** — when a problem could plausibly stem from several categories, check each explicitly rather than anchoring on the first plausible story:
- *People* — skills, training, turnover
- *Process* — the steps themselves, or their absence
- *Tools/System* — what the software does or doesn't support
- *Policy* — rules that constrain options
- *Information* — knowledge that's missing, wrong, or unreachable

**Pareto principle** — when there are many instances of a problem, check the frequency distribution before treating all categories as equally worth fixing. A small number of root causes often accounts for most volume — fix those first. Treat the long tail as lower priority unless severity (not just frequency) says otherwise.

### Stakeholder Analysis — Power-Interest Grid (Mendelow, 1991)

Plot every stakeholder on: **power** (budget, authority, veto) × **interest** (how much they care about this specific thing):

| | Low interest | High interest |
|---|---|---|
| **High power** | Keep satisfied — minimal but reliable updates, no surprises | Manage closely — active engagement, involve in decisions |
| **Low power** | Monitor — light awareness | Keep informed — regular updates |

**Failure mode:** treating every stakeholder identically regardless of quadrant. High-power/low-interest stakeholders disengage from too much detail; high-interest/low-power stakeholders feel unheard if under-communicated.

### ADKAR (Prosci)

Change happens one person at a time, through five sequential blocks:

| Block | Question | What's missing if weak |
|---|---|---|
| **Awareness** | Why is this change needed? | People don't understand or don't believe the reason |
| **Desire** | What's in it for me to support this? | People understand but don't want to — passive or active resistance |
| **Knowledge** | How do I change? | People want to but don't know the mechanics |
| **Ability** | Can I actually do it? | People know what to do but lack skill, time, or tools |
| **Reinforcement** | What makes this stick? | The change reverts once attention moves elsewhere |

**Diagnostic use:** when a change is stalling, resist the reflex to "communicate more" (only addresses Awareness). Diagnose which specific block is weak — Ability and Reinforcement problems look like Awareness problems until you check.

### Kotter's 8-Step Change Model

Organization-level complement to ADKAR. Skipping early steps is the most common reason later steps fail:

1. Create urgency — a real, felt reason to change now.
2. Build a guiding coalition — credible authority behind it.
3. Form a strategic vision — clear picture of what success looks like.
4. Enlist volunteers — broad base actively choosing to participate.
5. Remove barriers — structural/process obstacles blocking the new way.
6. Generate short-term wins — visible early proof it's working.
7. Sustain momentum — keep going past the first win.
8. Institutionalize the change — embed it so it doesn't depend on continued special attention.

**Diagnostic use:** check which step the plan is actually at. A plan heavy on announcement (steps 6–7 messaging) with no urgency-building (step 1) or coalition (step 2) is missing the foundation — common shape of a rollout that stalls.

### Communities of Practice (Wenger)

Knowledge-sharing culture is more durable when it grows around a genuine community. Three elements must be present together:
- **Domain** — a shared area of interest members actually care about.
- **Community** — relationships; members interact, not just consume content in isolation.
- **Practice** — shared frameworks, tools, ways of doing things developed together over time.

**Practical use:** "build a knowledge-sharing culture" often gets reduced to "make people write more docs" — which addresses domain/practice but skips community. Publishing more content into a repository won't build culture if there's no actual interaction. Look for or seed a community structure alongside the content work.

---

## Output Type Templates

All templates follow `references/metadata-schema.md` for frontmatter. Connections go as `[[wiki links]]` in body prose — not in a `links:` YAML field.

These templates say how a type is *rendered and when it is captured*; what each one must establish to be complete is decided by its governing Output Specification (`references/output-specifications.md`, layer 7 — ADR-0015), and where the two disagree the specification wins. `business-rule` is governed by **Business Rule**; `business-process` and `onboarding-guide` by **Operational Guide**; `stakeholder-map`, `user-journey`, `user-research-finding`, `requirement-mapping`, `glossary`, `comms-update`, and `change-initiative` by **Knowledge Article**. `knowledge-gap` is a governance artifact outside the specification set.

### `business-process`

**Look for in raw evidence:** requirements docs, process descriptions in tickets, "how does X work" explanations in meeting notes, support runbooks.

**Ask:** What triggers this process? What are the steps in order? Who (role, not named person) performs each step? Where are the decision points and what determines each branch? What can go wrong? What's the end state when it succeeds?

```yaml
---
id: kb-<process-slug>
layer: knowledge
type: business-process
title: <Process Name>
status: draft
classification: [<domain>]
tags: [<domain>]
sources: [<raw-ids>]
provenance: workspace
confidence: medium
---

**Trigger:** [what starts this process]

**Steps:**
1. [step — actor performs action]
2. ...

**Actors:** [roles involved]
**Exceptions:** [what bypasses or alters the normal flow, with source reference]
**Outcome:** [end state when process succeeds]
```

---

### `business-rule`

**Look for in raw evidence:** explicit policy statements, validation logic in requirements, "we don't allow X because Y" statements, compliance docs.

**Ask:** What's the condition and what action/constraint follows? Who or what is the authority (law, internal policy, a stakeholder decision)? What are the exceptions? What breaks if this rule is violated?

```yaml
---
id: kb-<rule-slug>
layer: knowledge
type: business-rule
title: <Rule Name>
status: draft
classification: [<domain>]
tags: [<domain>]
sources: [<raw-ids>]
provenance: workspace
confidence: high
---

**Rule:** [condition → constraint or action]

**Authority:** [internal policy | legal requirement | stakeholder decision] (source reference)
**Exceptions:** [conditions where the rule doesn't apply or is different]
**Why it matters:** [what would break, drift, or go wrong if this rule were unknown or violated]
```

---

### `stakeholder-map`

**Look for in raw evidence:** "who asked for this," CC'd names in requirement docs, approvers, people who complain when something breaks, org-chart hints in conversations.

**Ask:** Who actually has a stake here — include approvers, downstream-affected parties, maintainers. What does each stakeholder need from this process/system? What happens to each if it changes or breaks?

```yaml
---
id: kb-stakeholders-<slug>
layer: knowledge
type: stakeholder-map
title: Stakeholders — <context>
status: draft
classification: [<domain>]
tags: [stakeholders, <domain>]
sources: [<raw-ids>]
provenance: workspace
confidence: medium
---

This stakeholder map covers [[<kb-process-or-entry>]].

| Stakeholder | Role | Power | Interest | Need | Impact if process breaks |
|---|---|---|---|---|---|
| [role] | [description] | High/Low | High/Low | [what they need] | [consequence] |

**Engagement strategy by quadrant:**
- High power, high interest: [active engagement approach]
- High power, low interest: [minimal but reliable update approach]
- Low power, high interest: [regular information approach]
- Low power, low interest: [light awareness approach]
```

---

### `user-journey`

**Look for in raw evidence:** session logs, support conversations describing what a user tried before contacting support, user interview notes, anything describing a sequence of actions over time — not just a single interaction.

**Ask:** What is the user's actual goal (not the feature name — the outcome they want)? What stages do they pass through, including outside the product? At each stage, what information do they need and where do they look? Where do they get stuck, give up, or go around the intended path?

```yaml
---
id: kb-journey-<slug>
layer: knowledge
type: user-journey
title: <User> Journey — <context>
status: draft
classification: [<domain>]
tags: [user-journey, <domain>]
sources: [<raw-ids>]
provenance: workspace
confidence: medium
---

**Goal:** [the outcome the user wants — not the feature they're using]

**Stages:**
1. *<Stage name>* — [touchpoints, information need, friction point if any]
2. ...

**Gap identified:** [if any stage shows an unmet information need — candidate for a knowledge-gap or requirement-mapping entry]
```

---

### `user-research-finding`

**Look for in raw evidence:** clusters of similar support tickets, repeated questions across multiple raw sources, search/query logs, recurring themes in meeting notes about user complaints.

**Ask:** What pattern shows up across multiple *independent* raw sources? (One ticket isn't a pattern — three tickets about the same thing is.) What does it suggest about unmet intent or a knowledge gap? How frequent and how severe?

```yaml
---
id: kb-finding-<slug>
layer: knowledge
type: user-research-finding
title: <Finding — one sentence statement of the pattern>
status: draft
classification: [<domain>]
tags: [user-research, <domain>]
sources: [<raw-ids — multiple, to demonstrate the pattern>]
provenance: workspace
confidence: medium
---

This finding connects to [[<user-journey-entry>]] at the [stage name] stage.

**Pattern:** [what appears across multiple sources — be specific about frequency and sources]

**Interpretation:** [what the pattern suggests about user mental model or system gap]

**Confidence note:** [how strong the evidence is, what's still unknown, what would strengthen it]
```

---

### `requirement-mapping`

**Look for in raw evidence:** requirement docs, ticket descriptions of a requested feature, design docs describing implementation, architecture entries already in this workspace.

**Ask:** What business requirement or user need is this in service of (link to a `business-rule`/`user-research-finding`)? What system capability is supposed to satisfy it? What's the actual implementation? Is there a gap between what was required and what was built?

```yaml
---
id: kb-mapping-<slug>
layer: knowledge
type: requirement-mapping
title: <Feature/Capability> — Requirement to Implementation
status: draft
classification: [<domain>]
tags: [requirement-mapping, <domain>]
sources: [<raw-ids>]
provenance: workspace
confidence: medium
---

**Business/user need:** [what this exists to satisfy] — see [[<finding-or-process-entry>]] for evidence base.

**System capability required:** [what the software needs to do]

**Current implementation:** [what actually exists, or "not yet implemented" if gap] — see [[<architecture-entry>]] if one exists.

**Next step:** [action or gap to file if current implementation doesn't match requirement]
```

---

### `glossary`

**Look for in raw evidence:** terms used inconsistently across sources, acronyms redefined by different people, jargon that shows up in support tickets as something users misunderstand.

**Terminology discipline:** when multiple words exist for the same concept, pick the single best one and list others under `_Avoid_`. A glossary entry should make clear which definition applies here.

**Template:** use `references/metadata-schema.md` → Glossary Entry Convention — that file is canonical for `type: glossary` frontmatter and body structure. Default `sources: external`/`provenance: external` (a canonicalization convention, not a workspace fact); use `sources: [<raw-ids>]`/`provenance: workspace` instead when the term was derived from specific raw evidence found during domain analysis (e.g. a support ticket showing the term used inconsistently).

---

### `knowledge-gap` (gap-silo variant)

**Look for in raw evidence:** the same question recurring across multiple tickets with no durable answer; a raw source explicitly saying "only so-and-so knows how this works"; two teams describing the same thing with incompatible vocabulary.

**Ask:** What specifically is missing or not reaching whom? What's the evidence this is recurring, not a one-off? Who's affected, and what's the cost of the gap persisting?

```yaml
---
id: kb-gap-<slug>
layer: knowledge
type: knowledge-gap
title: "Gap: <what specifically is not reaching whom>"
status: draft
classification: [<domain>]
tags: [knowledge-gap, gap-silo]
sources: [<raw-ids>]
provenance: workspace
confidence: high
---

This gap surfaced through [[<finding-or-evidence-entry>]].

**Gap:** [one sentence — what specific knowledge is not reaching which specific audience]

**Evidence it's recurring:** [sources + pattern strength — X tickets, Y conversations, etc.]

**Who's affected:** [specific roles, with downstream consequence for each]

**Suggested fix owner:** [role, team, or person best positioned to close this gap]
```

---

### `comms-update`

**Look for in raw evidence:** the decision or change being communicated should already exist as a `decision`/`business-rule`/other entry where possible — this type is for the communication *about* it, tailored to an audience, not a re-derivation of the underlying fact.

**Ask:** What changed? Why (link to the real reason — don't invent a clean narrative if reality was messier)? Who's this for, and what do they specifically need to do or know? What's the risk if this doesn't reach them?

```yaml
---
id: kb-comms-<slug>
layer: knowledge
type: comms-update
title: "Comms: <what changed> — <audience>"
status: draft
classification: [<domain>]
tags: [comms, <domain>]
sources: [<raw-ids>]
provenance: workspace
confidence: high
audience: <audience-tag>
---

**What changed:** [concrete, specific — see [[<authoritative-kb-entry>]] for the full rule or decision]

**Why:** [real reason — tied to a policy, decision, or compliance requirement, not softened messaging]

**Who needs to know / what to do:** [audience-specific action — what they must do differently and when]

**Risk if not communicated:** [what goes wrong if this doesn't reach the audience]
```

---

### `onboarding-guide`

**Look for in raw evidence:** don't write new explanations — find and sequence existing knowledge-base entries relevant to the role or domain. The onboarding guide is a curated reading path, not a new document.

**Ask:** What does someone in this role need to understand, in what order, to be productive? What's the minimum connective narrative needed to make the sequence coherent versus what's already covered by existing entries?

```yaml
---
id: kb-onboarding-<role>-<domain>
layer: knowledge
type: onboarding-guide
title: "Onboarding: <Role> — <Domain>"
status: draft
classification: [<domain>, onboarding]
tags: [onboarding, <role>]
sources: external
provenance: mixed
confidence: medium
---

**For:** [role and context — who this is for and what they're being onboarded onto]

**Read in this order:**
1. [[<entry-id>]] — [one-line reason why this comes first]
2. [[<entry-id>]] — [one-line reason]
3. ...

**Not yet covered in the workspace (gap):** [what the onboardee should ask a human about until the gap is closed — link to the gap entry if filed]
```

---

### `change-initiative`

**Look for in raw evidence:** requirement docs or decisions describing an upcoming change, plus any `stakeholder-map` entries about who's affected. Apply ADKAR to diagnose readiness and Kotter's steps to check the plan's overall shape.

**Ask:** What's actually changing? Who's affected and how (reuse a `stakeholder-map`)? What's the plan for reaching each affected group, and when? What feedback or resistance signal has come in so far?

```yaml
---
id: kb-change-<slug>
layer: knowledge
type: change-initiative
title: "Change: <what is changing>"
status: draft
classification: [<domain>]
tags: [change-management, <domain>]
sources: [<raw-ids>]
provenance: workspace
confidence: medium
---

**Change:** [what is changing, concretely] See [[<stakeholder-map>]] for who's affected and [[<comms-update>]] for the communication plan.

**Affected stakeholders:** [reference the stakeholder-map entry — don't re-derive]

**ADKAR readiness check:**
- Awareness: [strong / weak / unknown]
- Desire: [strong / weak / unknown]
- Knowledge: [strong / weak / unknown]
- Ability: [strong / weak / unknown]
- Reinforcement: [in place / missing / unknown]
Weakest block: [name it — this is where the effort should focus]

**Kotter step assessment:** [which step is the plan actually at? Are foundational steps done?]

**Status / feedback so far:** [not yet rolled out | in progress — update with feedback as it arrives]
```
