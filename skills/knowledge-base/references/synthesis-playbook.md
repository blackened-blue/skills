# Synthesis Playbook

Load this file when the task involves any of:
- Eliciting tacit knowledge from a domain expert, practitioner, or long-tenured team member
- Running the Post-KVW pipeline (chunking strategy, maturity assessment, dissemination channel)
- Running a knowledge audit, maturity assessment, or gap analysis
- Managing handovers — recording in-progress state so work can resume cleanly
- Operating the continuous gardening cycle (orphaned entries, unprocessed raws, aging entries)
- Producing: `lessons-learned`, `lifecycle-review`, `feedback-signal`, `handover`, `maturity-assessment`, `dissemination-channel`, `chunking-strategy`

For KVW validation checks and the Adversarial Protocol, see `references/core-protocols.md`.

---

## Tacit Knowledge Elicitation Prompts

Use to draw out knowledge that would not be volunteered passively.

**Sequencing discipline:** ask one question at a time. Asking multiple questions at once produces shallow answers. When you get a generic response ("it depends," "usually X"), follow up: "What does it depend on, specifically?" / "Can you give me an example of when that went wrong?" Only move to the next prompt after the current one is fully explored.

**Inline capture:** as soon as an answer crystallizes, capture it as a Raw Information entry immediately — don't batch to end of session. Detail degrades fast.

### Dependency-Tree Sequencing

When the elicitation topic involves multiple interrelated concepts — a process with sub-rules, a system with layered decisions, governance rules that depend on prior policies — map the dependency tree before beginning. Asking a child question before the parent context is established produces answers that don't fit together.

**Before the first question:**
1. List every concept or decision to be elicited
2. For each item, ask: "Does answering this require another concept to be established first?"
3. Draw the dependency order — parent decisions surface first
4. Work down the tree in order; never ask about a child concept until the parent is resolved

**Example:** for a refund authorization process, don't ask "what's the escalation path for disputed refunds" before establishing "what's the standard authorization threshold." The parent rule defines the domain; the child rule handles the exception.

**When dependencies are unclear:** ask one scoping question first — "What's the highest-level concept I need to understand before this makes sense?" Then build the tree from the answer.

### Real-Time Code Cross-Reference (for tier-1 sources)

When eliciting knowledge about how a codebase feature or implementation actually works, don't wait for KVW to catch contradictions — check the code during the conversation, before capturing.

**Pattern:**
1. Expert states how something works
2. Immediately read the relevant source file(s) before responding or capturing
3. If code and stated behavior agree → capture; note "verified against [file:line]"
4. If they conflict → surface it before capturing: "You said X, but I see Y in [file:line] — which reflects current behavior?"

**Why this matters:** raw-layer captures are written-once and treated as evidence. A contradiction embedded at raw becomes harder to trace later. Catching it during conversation keeps the audit trail clean and earns the expert's trust that you're tracking their knowledge accurately.

**Backward-looking prompts** — draw out existing undocumented knowledge:
- "What would a brand-new person not know to do, even after reading all the docs?"
- "What's the real reason this works the way it does — not the documented rule, the actual history/constraint behind it?"
- "What's gone wrong before that made us start doing it this way?"
- "If you were out for a month, what's the one thing someone would get wrong without you?"
- "What do you check or consider that isn't written down anywhere?"

**Forward-looking prompts** — surface edge cases, latent risks, and unvalidated assumptions:
- "What hasn't happened yet but would break everything if it did?"
- "What assumption are we making that we've never actually tested?"
- "What would you want the person who takes over this role to know that they'd never think to ask?"
- "What part of this is most likely to become outdated in the next 6 months?"
- "What decision are we delaying that we should probably make explicitly?"

Capture verbatim as a Raw Information entry:

```yaml
---
id: raw-tacit-<slug>
layer: raw
type: tacit-knowledge
title: "Tacit Knowledge: <subject>"
source: "Interview with <name>, <date>"
source-tier: 2
created: <date>
status: unprocessed
tags: [<domain>]
---
(Near-verbatim capture of the answer here)
```

### Signal-triggered feedback capture

Don't wait for a scheduled review to capture signals. Trigger an immediate `feedback-signal` entry whenever you observe any of these:
- A user explicitly corrects an answer sourced from the KB ("that's wrong, actually…")
- The same question is asked in ≥2 separate conversations with no KB answer landing on it
- A search query produces no relevant results (search miss)
- A user expresses confusion about an existing KB entry ("I thought it said…")
- A deployment or decision was made based on KB content that turned out to be stale

The signal itself is data — file it immediately, then schedule the follow-up fix separately.

---

## Post-KVW Processing Pipeline

Run immediately after any KVW pass that produces at least one `validated` entry.

### Step A — Chunking Strategy Entry

**When to run:** after every KVW pass that validates at least one organizational/domain content entry. Skip only if `kb-chunking-strategy.md` already exists and no new `type:` values were introduced.

**Meta-type exclusion:** a KVW pass that validates only meta entries does not count toward this trigger. An entry is meta if its type is one of Knowly's governance/pipeline-bookkeeping types — `knowledge-gap`, `lifecycle-review`, `handover`, `maturity-assessment`, `chunking-strategy`, `dissemination-channel`, `feedback-signal` — **or** its `classification` includes `meta` (Knowly self-documentation entries typed `process`/`reference`, e.g. a kb-knowly-* entry, are meta by classification even though their type is a content type). Auto-generating a chunking strategy or maturity assessment off a single governance write would misrepresent the KB's actual maturity (this exclusion applies to Step B below too).

**Decision questions:**
1. Is this KB used for RAG or AI chatbot retrieval? Yes → detailed entry. Planned → simplified entry. No → still generate.
2. What distinct `type:` values are present? Run `index.py search --layer knowledge` and list them.
3. What is the dominant content structure? Prose with H2/H3 → hierarchical. Tables and steps → sentence-level. Short structured entries → per-entry. Mixed → semantic default.

**Chunking strategy decision matrix:** see `references/ai-readiness-playbook.md` → Chunking Strategy → "Default strategy by content type" for the canonical per-type table (strategy, chunk size, overlap). Adjust when new types are introduced.

**Wiki link handling:**
- Links within a chunk → preserve `[[wiki links]]` as-is; semantic signal for embeddings.
- Links spanning chunks → include link text only; do not expand target entry inline.
- Cross-entry navigation → add `related_entries` metadata field listing all `[[wiki links]]` ids in each chunk.

**Metadata fields to include in each embedding payload:**
`id`, `title`, `description`, `domain`, `type`, `tags`, `status`, `updated`.
Exclude: `owner`, `access`, `compliance`, `provenance`, `methodology` — governance fields, not retrieval signals. Filter to `status: validated` or `trusted` for production RAG.

**Entry template:**
```yaml
---
id: kb-chunking-strategy
layer: knowledge
type: chunking-strategy
title: "Knowledge Base Chunking Strategy"
description: Per-type chunking strategy, chunk sizes, overlap settings, wiki link handling, and embedding metadata for RAG retrieval.
status: validated
domain: knowledge-management
classification: internal
tags: [chunking, rag, embeddings, retrieval, ai-readiness]
sources: []
provenance: workspace
created: <date>
updated: <date>
confidence: high
methodology: ["RAG Chunking Best Practices"]
---
```
Body sections: Context (RAG use? yes/no/planned), Per-Type Strategy table, Wiki Link Handling, Embedding Metadata Fields, Changelog.

---

### Step B — Maturity Assessment Entry

**When to run:** only when (1) the validated-or-trusted *content*-entry count has grown ≥10% since the last assessment (see meta-type exclusion under Step A; this is the Validated-or-Trusted Ratio trigger, ADR-0005/CONTEXT.md), OR (2) the user explicitly requests a health check / maturity score, OR (3) no prior assessment exists at all — run it once as the baseline the ≥10% trigger measures against. Skip silently on routine single-entry writes — assessing on every pass buries the time series in near-identical snapshots. Always create a new dated file — prior assessments are historical records.

**Same-day re-trigger:** if today's assessment file already exists and the trigger fires again, append a **dated addendum section** to the same file — never alter the earlier snapshot's numbers, never create a `-2` suffix file (it dirties the time series), never skip silently (it loses the later growth). "Never overwrite prior assessments" applies to prior *dates*.

```bash
python .claude/skills/knowledge-base/scripts/index.py maturity
```

**Maturity level interpretation:**

| Level | Name | Key signals |
|---|---|---|
| 1 | Initiating | Raw entries exist; validated-or-trusted ratio 0%; no systematic processes |
| 2 | Developing | Some validated entries; raw backlog > 50%; connectivity < 50% |
| 3 | Standardising | Validated-or-trusted ratio ≥ 50%; connectivity ≥ 75%; `chunking-strategy` entry present |
| 4 | Optimising | Validated-or-trusted ratio ≥ 80%; all types covered; `maturity-assessment` entries present; dissemination channel defined; gap closure rate ≥ 50% |
| 5 | Innovating | Validated-or-trusted ratio 100%; gaps closed on cadence; feedback loop operational; AI-readiness confirmed |

**Diagnosing blockers:** identify 2–3 specific gaps blocking level N+1. Name the exact metric or missing artifact. Generic advice ("improve quality") is not useful.

Examples: "Validated-or-trusted ratio is 62% — 3 entries still at `reviewed`. Run KVW on kb-X, kb-Y, kb-Z." / "No `chunking-strategy` entry — required for Level 3." / "gap closure rate is 0% — open gaps from last quarter have not been addressed."

**Action item prioritization (Value–Effort Grid):**
- Quick Win (high value, low effort) → do now
- Major Project (high value, high effort) → schedule
- Fill-in (low value, low effort) → do when convenient
- Deprioritize (low value, high effort) → drop or defer

**File naming:** `kb-maturity-assessment-<YYYY-MM-DD>.md` in `.knowledge/wiki/`.

**Entry template:**
```yaml
---
id: kb-maturity-assessment-<YYYY-MM-DD>
layer: knowledge
type: maturity-assessment
title: "KB Maturity Assessment — <YYYY-MM-DD>"
description: Point-in-time maturity assessment against the KM Maturity Model (levels 1–5), including score, ratios, blockers, and prioritized improvement actions.
status: validated
domain: knowledge-management
tags: [maturity, kb-health, assessment]
sources: []
provenance: workspace
created: <date>
updated: <date>
confidence: high
methodology: ["KM Maturity Model"]
---
```
Body sections: Assessment Date and Score, Key Metrics table (validated-or-trusted ratio, connectivity ratio, raw backlog %, open gaps, open handovers, chunking-strategy Y/N, dissemination channel Y/N, gap closure rate), Why Not Level N+1 (2–3 specific blockers), Recommended Actions (3–5 with Value–Effort label), Delta from Previous Assessment.

---

### Step C — Dissemination Channel Entry

**When to run:** create when `kb-dissemination-channels.md` does not exist. Update when audience, channel, or feedback mechanism changes significantly. Skip otherwise.

**AskUserQuestion — present all three in a single call:**

Q1: Who is the primary user? (Individual practitioner / Small team 2–10 / Cross-functional team / AI system primarily)

Q2: Primary access channel? (Claude Code / AI assistant | Obsidian / markdown editor | Documentation portal | RAG / AI chatbot)

Q3: Is there a defined process for updating the KB when knowledge changes? (Yes, already defined | Planned, not yet defined | No feedback loop yet)

**Entry template:**
```yaml
---
id: kb-dissemination-channels
layer: knowledge
type: dissemination-channel
title: "Knowledge Base Dissemination Channels"
description: Target audience, access channels, usage cadence, and feedback mechanisms for this Knowledge Base.
status: validated
domain: knowledge-management
tags: [dissemination, access, audience, feedback-loop]
sources: []
provenance: workspace
created: <date>
updated: <date>
confidence: high
---
```
Body sections: Target User Groups and Roles, Supported Access Channels, Expected Usage Cadence, Feedback and Continuous Improvement Mechanisms (what triggers an update, who can flag a gap, how gaps flow to `knowledge-gap` entries and get closed — if none exists, state it plainly and recommend one).

**Pipeline summary:**

| Step | Artifact | Trigger | Autonomous? |
|---|---|---|---|
| A | `kb-chunking-strategy.md` | Any KVW pass with ≥1 validated *content* entry (excludes gap/review/handover/assessment/chunking/dissemination/feedback types) | Yes |
| B | `kb-maturity-assessment-<date>.md` | Validated-or-trusted content count grew ≥10% since last assessment, or explicit user request | Yes |
| C | `kb-dissemination-channels.md` | First time or significant change | 1× AskUserQuestion |

Post-processing artifacts are additive governance artifacts, not gates. A validated entry stays validated regardless of pipeline completion.

---

## Output Type Templates

These templates say how a type is *rendered and when it is captured*; what each one must establish to be complete is decided by its governing Output Specification (`references/output-specifications.md`, layer 7 — ADR-0015). Where a template and a specification disagree on required content, the specification wins. `lessons-learned` is governed by **Incident Investigation**; the remaining types here are Knowly's own governance and method artifacts, which the closed specification set deliberately excludes and which therefore answer only to these templates.

### `lessons-learned`

**Capture when:** a `tacit-knowledge` raw entry or retrospective has been validated and contains reusable knowledge — usually paired with a `business-rule` or `business-process` update if the lesson reveals an undocumented practice that should become official.

```yaml
---
id: kb-lesson-<slug>
layer: knowledge
type: lessons-learned
title: "Lesson: <what was learned>"
status: validated
classification: [<domain>]
tags: [lessons-learned, <domain>]
sources: [<raw-id>]
provenance: workspace
confidence: medium
owner: ""
---

**What happened:** [concrete situation — specific enough that a new team member understands the context]

**Why it matters:** [what would break or be missed without this knowledge]

**Recommendation:** [what should change — formalize this as a policy, update a process entry, etc.]
```

---

### `dissemination-channel` (entry template — singular channel)

**Capture when:** deciding or recording which channel delivers which knowledge to which audience.

```yaml
---
id: kb-channel-<slug>
layer: knowledge
type: dissemination-channel
title: "Dissemination: <knowledge type> to <audience>"
status: draft
classification: [<domain>, dissemination]
tags: [dissemination-channel, <audience-tag>]
sources: external
provenance: mixed
confidence: low
---

**Audience:** [who receives this knowledge and their context]

**Intended channel:** [how it reaches them — or "none currently" if the gap is the point]

**Gap:** [what's missing between capture and reach]

**Recommendation:** [specific, cheapest-first action]
```

---

### `lifecycle-review`

**Capture when:** running a scheduled or ad-hoc health-check. Record what was reviewed and what was done so the next pass has continuity.

```yaml
---
id: kb-review-<YYYY-MM-DD>-<domain>
layer: knowledge
type: lifecycle-review
title: "Lifecycle Review: <domain>, <YYYY-MM-DD>"
status: validated
classification: [governance]
tags: [lifecycle-review, <domain>]
sources: external
provenance: workspace
confidence: high
owner: ""
---

**Scope:** [what was reviewed — index.py audit output, domains covered, entries checked]

**Findings:**
- [entry-id] — [finding and action: updated, deprecated, link added, gap filed, etc.]
- ...

**Actions taken:** [summary count — X entries deprecated, Y refreshed, Z gaps filed]

**Open issues carried to next review:** [anything unresolved — link to gap entries]
```

---

### `feedback-signal`

**Capture when:** you observe a correction, complaint, repeated question, search miss, or confusion pattern about a specific entry or topic. File immediately — link to the affected entry and state the action it should trigger.

```yaml
---
id: kb-feedback-<slug>
layer: knowledge
type: feedback-signal
title: "Feedback: <entry affected> — <what the signal is>"
status: validated
classification: [<domain>]
tags: [feedback-signal, <domain>]
sources: [<raw-id-if-available>]
provenance: workspace
confidence: medium
---

This feedback concerns [[<kb-entry-id>]].

**Signal type:** [Explicit (correction, complaint) | Implicit (repeated question, search miss, confusion pattern)]

**Pattern strength:** [1 instance = early signal; 3+ = pattern worth acting on; ongoing = urgent]

**Action taken/recommended:** [specific cheapest-first fix — scope note, separate entry, prompt fix, etc.]
```

---

### `handover`

**Capture when:** a task spans more than one session and isn't finished — before session ends, before context is compacted, or whenever resuming later is foreseeable. Write as if briefing a colleague with zero memory of this conversation.

Don't wait until blocked — write at natural milestones.

```yaml
---
id: kb-handover-<slug>-<YYYY-MM-DD>
layer: knowledge
type: handover
title: "Handover: <what was being worked on>"
status: draft          # draft = open | validated = in progress | deprecated = closed
classification: [<domain>, governance]
tags: [handover, <domain>]
sources: [<relevant-raw-ids>]
provenance: workspace
confidence: high
owner: ""
created: <date>
updated: <date>
---

**Task context:** What was being worked on and why — enough context that someone with zero memory understands the goal, not just the next action.

**Progress so far:** What's actually done — files created/modified, questions answered, entries written. Not vague "made progress."

**Findings:** Verified facts discovered that matter even if the task is unfinished. Each should already be a KB entry; restate key ones here so the next session doesn't re-open every file.

**Decisions and rationale:** Choices made about *how* to proceed and why — so a future session doesn't silently re-decide differently.

**Assumptions made:** Anything taken as given without full verification — so the next session knows what still needs confirming.

**Dependencies:** What this work depends on that isn't under this task's control.

**Pending actions:** Concrete next steps already identified but not yet done — phrased as actions.

**Open questions:** Things that cannot be resolved without more input — distinct from pending actions.

**Recommended next steps:** Given everything above, what should happen first when this is picked up again, and why that ordering.

**Knowledge lineage:** Chain of sources/entries touched, in order, with a one-line note on why each step led to the next.
```

**Resuming from a handover:**
1. Check for one first: `python .claude/skills/knowledge-base/scripts/index.py handovers`
2. Read the most recent open handover in full — don't skim straight to "Recommended next steps."
3. Spot-check that Findings/Decisions are still accurate before acting on them.
4. Set `status: validated` once picked up and confirmed current.
5. Set `status: deprecated` once the work is actually finished.
6. If resuming doesn't finish the work either, write a new handover linking `[[previous-handover-id|continues from]]` in body prose.

---

### `maturity-assessment` (entry-level template)

```yaml
---
id: kb-maturity-assessment-<YYYY-MM-DD>
layer: knowledge
type: maturity-assessment
title: "KB Maturity Assessment — <YYYY-MM-DD>"
status: validated
classification: [governance]
tags: [maturity-assessment]
sources: external
provenance: workspace
confidence: high
owner: ""
methodology: ["KM Maturity Model"]
---

**Snapshot (from `index.py maturity`):** [raw output — entry counts, validated-or-trusted ratio, connectivity ratio, open gaps, open handovers, chunking-strategy Y/N, dissemination channel Y/N, gap closure rate %]

**Estimated level:** N/5 (<Level Name>) — [brief rationale: what is working and what is missing]

**Why not level N+1:** [2–3 specific named blockers — exact metric or missing artifact, not generic advice]

**Recommended actions:**
1. [Action] — [Value–Effort: Quick Win / Major Project / Fill-in / Deprioritize]
2. ...

**Delta from previous assessment:** [if a prior assessment exists — what level, ratios, and artifacts changed; if first assessment, say so]

**Carried forward to next assessment:** [what to check next time and when]
```

---

## Continuous Gardening — Risk-Based Scan

Not every session needs a full workspace scan. Apply this risk-based rule. For the Evolve step (Step 10), run `index.py audit` on cadence and prioritize:

1. **Stale validated entries** (not updated in >90 days and `source-tier: 1`) — implementation details drift. Check first.
2. **Orphaned entries** (no inbound or outbound links) — may be duplicates or dead ends. Check second.
3. **Open handovers** (status != deprecated, i.e. draft or validated) — resume or deprecate. Check third.
4. **Open gaps** (status: draft knowledge-gap entries) — route or close. Check fourth.

File a `lifecycle-review` entry for every audit pass. That entry is what makes "we cleaned up the KB" an auditable claim.

### KCS Double-Loop (continuous improvement)
After every significant knowledge capture session, run two checks:
- **Single-loop:** Is the answer correct and findable now?
- **Double-loop:** Does this pattern suggest a process or policy that should change (not just capture more of the same)?

Record double-loop insights as `lessons-learned` entries rather than just additional coverage entries.

---

## Host-Session Integration Block (output template)

When creating a new KB in a project (or on first use of the skill in a project whose `CLAUDE.md` lacks it), offer to append this block to the project's `CLAUDE.md`, and add it if the user agrees. This is a write *into* `CLAUDE.md` as host-environment configuration — it does not change the rule that Knowly never reads `CLAUDE.md` as a knowledge source (Safety Invariant 7).

```markdown
## Knowledge Base
This project has a .knowledge/ knowledge base. Before answering project questions, consult it
(knowledge-base skill). After changing code/docs that KB entries describe, or when
`index.py freshness` reports drift, update the KB in the same session — don't wait to be asked.
```
