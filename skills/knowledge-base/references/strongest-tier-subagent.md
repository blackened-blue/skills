# Strongest-Tier Sub-Agent Pattern

Load this file before spawning a strongest-tier reasoning sub-agent for any of the qualifying task types below. "Strongest tier" means the most capable reasoning model available in the current environment — think in capability tiers, not model names (names rot; see `references/tooling.md` → Model capability tiers).

---

## When to spawn

Spawn a strongest-tier sub-agent when the task meets **one or more** of these:

- **Multi-source synthesis** — synthesizing 3+ raw entries simultaneously where tensions and relationships between sources matter
- **Tacit knowledge elicitation** — extracting implicit/tacit knowledge from expert descriptions; requires deep empathetic reasoning and concept modelling
- **Conflict resolution** — two or more wiki entries make contradictory claims that need reconciliation into a single authoritative account
- **Taxonomy design** — designing new classification structures across the full KB from scratch

Do not spawn for single-source synthesis, validation passes, routine status updates, or anything the active model handles cleanly — sub-agent overhead is only worth paying for genuinely complex reasoning.

---

## How to spawn

The sub-agent starts completely cold — it has no conversation context. Everything it needs must be in the prompt.

**Step 1 — Gather context inline first.** Before spawning, read all relevant raw entries and existing wiki entries yourself. Identify which existing entries the new entry should link to.

**Step 2 — Resolve any 🔴 decisions before spawning.** If the task has unresolved ambiguities (scope, framing, which sources take precedence), use `AskUserQuestion` to resolve them inline. Sub-agents cannot ask the user directly — once spawned they work from the prompt alone.

**Step 3 — Spawn with the strongest-tier model available** (e.g. `model: "opus"` in today's harness):

```
Agent({
  model: "<strongest-tier alias>",
  description: "Synthesize [topic] into kb-<slug>",
  prompt: "<self-contained prompt — see template below>"
})
```

**Step 4 — Review the output.** Check: required frontmatter fields present, `[[wiki links]]` embedded in body prose (not as bare lists), `sources:` traceability correct, `status: draft`. Promote to `reviewed` after review, not before.

---

## Prompt template

Pass this structure as the `prompt` argument. Fill in the bracketed sections:

```
You are synthesizing knowledge for a Knowledge Management workspace.

## Task
[Specific task — e.g., "Create wiki entry kb-<slug> synthesizing the following sources on [topic].
Set status: draft. Use [[wiki links]] in body prose to connect to related entries listed below."]

## Metadata schema (required frontmatter fields)
id, layer: knowledge, type, title, description, status: draft, domain, classification,
tags, sources, provenance, created, updated, owner: "", access: internal, compliance: [],
confidence, methodology

## Source material
[Full content of each raw entry — paste verbatim]

## Existing entries to link to (titles + ids only)
[List: "kb-seci-model — SECI knowledge creation spiral", etc.]

## Output
Write the complete wiki entry as a single markdown file with YAML frontmatter.
Embed [[wiki links]] in meaningful prose sentences, not as bare lists.
Do not promote status beyond draft — Knowly reviews before promoting.
```

---

## Token budget

Keep total prompt under ~8 000 tokens. If source material exceeds this:
- Summarize each raw entry to its key claims and conclusions; preserve exact quotes only where the precise wording matters
- If sources span multiple clusters, split into one sub-agent per cluster and reconcile the outputs inline before writing the final entry

---

## What the sub-agent cannot do

- Ask the user questions — resolve all ambiguities before spawning
- Access conversation history or prior context
- Run `index.py` commands — pass any needed index output as text in the prompt
