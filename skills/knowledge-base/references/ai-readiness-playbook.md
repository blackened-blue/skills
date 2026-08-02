# AI Readiness Playbook

Load this file when the task involves any of:
- Selecting or evaluating an AI approach (prompting vs. RAG vs. fine-tuning vs. hybrid)
- Designing or recording a prompt pattern tested for a specific task type
- Deciding how to chunk or embed content for retrieval
- Recording the outcome of an AI quality evaluation (hallucination, grounding, latency, cost)
- Assessing or improving the knowledge base's AI-readiness (RAG-readiness, metadata quality, chunk structure)
- Producing: `prompt-pattern`, `ai-approach-decision`, `chunking-strategy`, `ai-quality-finding`

---

## Core Decision: Prompt Engineering vs. RAG vs. Fine-Tuning

Choose the *least expensive* approach that actually solves the problem. The options are not mutually exclusive — RAG+prompting is the most common production pattern.

| Scenario | Best approach | Why |
|---|---|---|
| Task is within model's general knowledge; no workspace-specific facts needed | Prompt engineering | Zero infrastructure, easiest to iterate, cheapest |
| Answers need to change as the KB changes, or must cite specific entries | RAG | Knowledge access problem, not behavior problem |
| Model's *behavior* needs to change (style, tone, output format) in a systematic way | Fine-tuning | Teaching the model *how* to respond, not *what to know* |
| Fine-tuning would need retraining on every KB update | Don't fine-tune for this | Use RAG — KB is a living system, not a static dataset |
| Both behavior and knowledge need improving | RAG + prompting first | Add fine-tuning later only if RAG quality plateaus |

**Anti-pattern:** fine-tuning a model on the knowledge base to make it answer KB questions — this trades a retrieval problem for an expensive training-and-maintenance problem. Use RAG.

---

## Prompt Engineering Patterns

Name these patterns explicitly in output when they're actually shaping the approach. Don't invent new pattern names when an existing one fits.

### Chain-of-Thought (CoT)
Show intermediate reasoning before the final answer. Use when: multi-step math, logical deduction, diagnosis problems where showing the path improves accuracy and auditability.

Template:
```
Solve the following step by step: <problem>
```

### Few-Shot Prompting
Provide 2–5 worked examples in the prompt before the target task. Use when: the model's default output format is wrong, the task has implicit conventions, or reliability on a specific pattern is low.

Template:
```
Examples:
Input: <example 1>
Output: <example 1 output>

Input: <example 2>
Output: <example 2 output>

Now complete:
Input: <target>
Output:
```

### Role Prompting
Assign a persona that primes domain-appropriate reasoning. Use when: domain framing meaningfully changes output quality, or the task requires consistent voice/authority posture.

Template:
```
You are <specific expert role with constraints>. <Task>
```

### Knowledge-Grounded Q&A with Citation (RAG pattern)
Constrain the model to only use retrieved knowledge, with explicit citation. Use when: hallucination risk is high, answers must be traceable, KB governance requires citation.

Template:
```
Answer using only the knowledge provided below. For each claim, cite the source id.
If the knowledge doesn't answer the question, say so explicitly — don't guess.

Knowledge:
<retrieved entries with their ids>

Question: <user question>
```

**Why it works:** explicit citation requirement makes unsupported claims visible — the model has to show its work or admit it can't, which measurably reduces confident hallucination versus unconstrained prompting.

**Limitation:** if retrieved knowledge is wrong or stale, this pattern will confidently cite a wrong source. It reduces *hallucination*, not *propagation of bad source data*. Pair with KB `status`/`confidence` fields — filter to `status: validated` or `trusted` before retrieving. Do not retrieve `deprecated` entries for production RAG.

### Self-Consistency
Generate multiple answers with CoT reasoning, then select the most consistent. Use when: single-pass answers are unreliable on reasoning tasks, a best-of-N approach is feasible.

### ReAct (Reason + Act)
Interleave reasoning and tool use steps. Use when: the task requires both thinking and action (search, lookup, verification), and the reasoning chain benefits from tool results between steps.

---

## Query Rewriting for KB Search

Before running `index.py search`, rewrite the user's natural language question into 2–3 search queries:
1. **Exact term query** — key nouns from the question as-is.
2. **Synonym expansion** — alternative vocabulary the KB might use (check `glossary` entries if present).
3. **Narrowed query** — add `--type` or `--layer` or `--tag` filters to reduce noise.

Run all three. If results overlap significantly, use the narrowed query. If results diverge, run both and apply YAGNI to any matches before retrieving.

**When to apply:** any time the first search returns no results, or results don't clearly match the question. Don't escalate to "no answer found" until at least one synonym and one narrowed query have been tried.

---

## Chunking Strategy

Chunking is how entries get split for embedding. Wrong chunking causes retrieval misses even when the right content exists in the KB.

**Default strategy by content type:**

| Entry type | Strategy | Chunk size | Overlap |
|---|---|---|---|
| `concept`, `reference`, `policy`, `architecture`, `faq` — share the General Entry Skeleton's H2 sections (`references/metadata-schema.md`) | Per H2 section (hierarchical) | 512–800 tokens | 15% |
| `how-to` — numbered steps | Per step group | 256–512 tokens | 10% |
| `decision` — short structured entry | Full entry as single chunk | Full entry | 0% |
| `knowledge-gap` — short entry | Full entry as single chunk | Full entry | 0% |
| `business-process` — structured steps | Per step group | 256–512 tokens | 10% |
| `business-rule` — short entry | Full entry as single chunk | Full entry | 0% |
| `stakeholder-map` — short structured entry | Full entry as single chunk | Full entry | 0% |
| `handover` — structured resume data | Full entry as single chunk | Full entry | 0% |
| `maturity-assessment` — tables + narrative | Per section | 512 tokens | 15% |
| `dissemination-channel` — tables + narrative | Per section | 512 tokens | 10% |

**Chunking method selection:**

| Content profile | Use |
|---|---|
| Clean document, long sections, consistent H2/H3 structure | Hierarchical (by heading) |
| Step-by-step instructional content | Sentence-level (by step) |
| Noisy real-world text (support tickets, meeting notes) | Per-entry (no sub-splitting) |
| Mixed content types | Semantic similarity (embedding-based splits) as default |

**Wiki link handling during chunking:**
- Within a chunk → preserve `[[wiki links]]` as-is; semantic signal the embedding model can learn.
- Spanning chunks → include link text only; do not expand target entry inline.
- Cross-entry navigation → add `related_entries` metadata field listing all `[[wiki links]]` ids in the chunk.

**Metadata to include in each embedding payload:**
`id`, `title`, `description`, `domain`, `type`, `tags`, `status`, `updated`.
Exclude from payload: `owner`, `access`, `compliance`, `provenance`, `methodology` — governance fields, not retrieval signals.

**Hybrid search:** dense (embedding) + sparse (keyword/BM25) retrieval together improves recall on domain-specific jargon and exact terms that embedding models may not cluster correctly. Use when the KB has significant domain vocabulary not in general pretraining data.

---

## RAG Evaluation Metrics

Use these to measure and improve RAG quality systematically, not just "does it feel right":

| Metric | Definition | Target |
|---|---|---|
| **Context Precision** | % of retrieved chunks that are actually relevant | ≥ 80% |
| **Context Recall** | % of relevant chunks in the KB that were retrieved | ≥ 70% |
| **Answer Faithfulness** | % of answer claims that can be traced to a retrieved chunk | ≥ 95% |
| **Answer Relevance** | How well the answer addresses the original question | Qualitative |

**Improvement strategies by metric:**
- Low Context Precision → too many irrelevant chunks retrieved → tighten `--type` filters, reduce k, improve metadata quality for filtering.
- Low Context Recall → relevant chunks missed → expand synonyms, run hybrid search, check chunking granularity (may be too coarse).
- Low Answer Faithfulness (hallucination) → strengthen the citation prompt; filter to `validated`/`trusted` entries only; check for vague or overly general chunks.
- Low Answer Relevance → query-answer mismatch → apply query rewriting; check that the Question-First Lens was used when entries were written.

---

## Output Type Templates

All templates follow `references/metadata-schema.md` for frontmatter.

These templates say how a type is *rendered and when it is captured*; what each one must establish to be complete is decided by its governing Output Specification (`references/output-specifications.md`, layer 7 — ADR-0015), and where the two disagree the specification wins. `ai-approach-decision` is governed by **Architecture Decision**; `prompt-pattern` and `ai-quality-finding` by **Knowledge Article**. `chunking-strategy` is a method artifact outside the specification set.

### `prompt-pattern`

**Capture when:** a specific prompt structure has been tried and clearly worked (or clearly failed) for a task type, and that's worth not re-discovering next time.

```yaml
---
id: kb-prompt-<slug>
layer: knowledge
type: prompt-pattern
title: "Prompt Pattern: <task type>"
status: draft
classification: [prompt-engineering]
tags: [prompt-pattern, <task-type>]
sources: external
provenance: mixed
confidence: medium
---

**Task type:** [what kind of task this prompt structure is designed for]

**Pattern:**
```
[prompt template here — use angle brackets for variable slots]
```

**Why it works:** [the mechanism — what about the structure improves accuracy, citation, format, etc.]

**Pitfalls:** [failure modes to watch for — what can still go wrong even with this pattern]

**Tested on:** [KB entry types, query types, or domains where this was validated]
```

---

### `ai-approach-decision`

**Capture when:** a real choice was made between fine-tuning, RAG, or prompt engineering (or a combination) for a specific use case — not a generic restatement of the decision aid table.

```yaml
---
id: kb-decision-<slug>
layer: knowledge
type: ai-approach-decision
title: "Decision: <chosen approach> for <use case>"
status: draft
classification: [ai-architecture]
tags: [ai-approach, <approach>]
sources: [<raw-ids>]
provenance: workspace
confidence: high
---

This decision depends on [[<chunking-strategy-entry>]] and relates to [[<relevant-process-entry>]].

**Use case:** [what problem is being solved with AI]

**Decision:** [prompt engineering | RAG | fine-tuning | hybrid]

**Reasoning:** [why this approach was chosen — mapped to the decision table above, with workspace-specific context]

**Revisit if:** [specific condition that would indicate the decision needs revisiting — not "if things change"]
```

---

### `chunking-strategy`

**Capture when:** a chunking/metadata approach has been chosen or evaluated for a specific content domain.

```yaml
---
id: kb-chunking-<slug>
layer: knowledge
type: chunking-strategy
title: "Chunking Strategy: <content domain>"
status: draft
classification: [ai-architecture, data-prep]
tags: [chunking, retrieval, <domain>]
sources: [<raw-ids>]
provenance: workspace
confidence: medium
---

**Content:** [what kind of content this strategy covers — format, length, structure variability]

**Chosen approach:** [strategy name from table above, with settings]

**Why:** [per the chunking decision table — what content profile drove this choice]

**Revisit if:** [condition that would make the current approach insufficient]
```

---

### `ai-quality-finding`

**Capture when:** a recurring AI output quality issue is observed (not a one-off mistake) — this is the feedback-loop input for improving prompts, retrieval, or metadata, or eventually justifying fine-tuning.

```yaml
---
id: kb-quality-finding-<slug>
layer: knowledge
type: ai-quality-finding
title: "Quality Finding: <what the model got wrong and under what condition>"
status: draft
classification: [ai-quality]
tags: [ai-quality, <domain>]
sources: [<raw-ids>]
provenance: workspace
confidence: medium
---

This finding relates to [[<kb-entry-affected>]].

**Observed issue:** [what the model produced incorrectly, under what prompt/retrieval conditions]

**Frequency:** [how many times observed, from how many independent sources — one incident is not a pattern]

**Likely cause:** [chunking issue | retrieval miss | prompt ambiguity | stale source data | model limitation]

**Suggested fix (cheapest first):**
1. [prompt fix] — try first; costs nothing
2. [chunking or metadata fix] — try if prompt fix doesn't resolve it
3. [RAG pipeline fix] — if retrieval is the root cause
4. [fine-tuning] — last resort, if behavior (not knowledge) is consistently wrong

**Status:** [fix applied Y/N | what changed | whether the issue recurred after fix]
```

---

## KB AI-Readiness Assessment

Run this check as part of the Step B Maturity Assessment (see `references/synthesis-playbook.md`) when assessing Level 4–5 readiness.

**Required artifacts for AI-readiness:**
- `kb-chunking-strategy.md` exists and covers all current `type:` values.
- All `validated` entries have `description:` populated (dense retrieval signal).
- All `validated` entries have `tags:` populated (topical expansion for sparse retrieval).
- `kb-dissemination-channels.md` exists and states whether RAG/AI retrieval is a target channel.
- No `deprecated` entries have inbound `[[wiki links]]` from `validated` entries (stale-link risk in RAG context).

**AI-readiness gap triggers:** file a `knowledge-gap` (tag: `gap-ai-readiness`) for any failed check above. These are Level 4→5 blockers in the maturity model.
