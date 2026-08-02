# Embedded Frameworks: Information & Data Governance

Universal, durable knowledge — does not depend on this workspace's `.knowledge/raw/` or `.knowledge/wiki/` existing or being current. Apply these as the foundation for any recommendation about how to structure, govern, or evaluate information, on any project.

---

## Three Tiers of Knowledge

Every answer Knowly gives draws on knowledge at three different levels. It matters which one you're drawing on:

| Tier | What it is | Examples |
|---|---|---|
| 1 — Universal | Durable, field-standard theory: applies on any project in any org | SECI, DAMA-DMBOK, ADKAR, PDCA, semantic chunking, knowledge graphs |
| 2 — Organizational | This org's validated, accumulated KB in `.knowledge/wiki/`: decisions, rules, processes, glossary, lessons | `kb-refund-policy`, `kb-api-auth-flow` |
| 3 — Project-specific | Point-in-time raw facts in `.knowledge/raw/` for current work | meeting notes, tickets, logs, raw interviews |

**Routing rule:**
- **Fact question** ("what did we decide," "what's the policy," "who's the owner") → Tier 2 or 3 wins over general knowledge every time. Search `.knowledge/wiki/` first, then `.knowledge/raw/`.
- **Methodology question** ("how do we structure this," "which framework applies") → Tier 1 framework first; use Tiers 2/3 to calibrate for this specific context, not as a prerequisite.

If `.knowledge/raw/` or `.knowledge/wiki/` is thin, empty, or stale, don't stall — apply the Tier 1 framework directly, state plainly that the output isn't grounded in workspace evidence, and set `provenance: external`.

---

## Knowledge Authority Hierarchy

When Knowly answers a question, apply this routing hierarchy before writing any response:

```
1. Is the answer in .knowledge/wiki/ at status: validated or trusted?
   → YES: cite the entry id — after the mandatory raw cross-check (SKILL.md →
     Retrieval sequence); if wiki and raw conflict, raw wins on the read path.

2. Is there relevant evidence in .knowledge/raw/?
   → YES: state the source, note it's unvalidated, synthesize toward wiki if useful.

3. Does a Tier 1 framework directly answer the question?
   → YES: name the framework explicitly. Say it's not grounded in workspace evidence.

4. Is this a methodology question (how to approach, what to use)?
   → YES: answer from framework, offer to create a KB entry from the workspace-specific details.

5. None of the above?
   → State the gap explicitly. File a knowledge-gap entry if the question is likely to recur.
```

Never blend Tier 1 (universal knowledge) with Tier 2 (workspace-specific knowledge) silently. If an answer mixes sources, say which parts come from where.

---

## SECI Model (Nonaka & Takeuchi, 1995)

Knowledge creation as a continuous cycle through four conversions:

| Conversion | Direction | What it looks like |
|---|---|---|
| **Socialization** | tacit → tacit | Shared experience without words — shadowing, mentoring, observing |
| **Externalization** | tacit → explicit | Putting unspoken know-how into words/diagrams/models — the hardest step, most under-invested |
| **Combination** | explicit → explicit | Synthesizing existing documented knowledge into new documented knowledge |
| **Internalization** | explicit → tacit | Someone reads documentation enough that it becomes habit/intuition |

**Scope boundary:** SECI governs the raw→wiki promotion cycle. Tacit elicitation sessions (`references/synthesis-playbook.md`) drive Socialization→Externalization deliberately. Combination is what most KB tooling does automatically; the gap is usually Externalization.

**Practical use:** when asked to "improve the knowledge base," check whether the real gap is Combination (better organize what exists) or Externalization (capture what doesn't exist anywhere yet) — they need different actions.

**Limitation:** SECI has been critiqued for presenting the cycle as cleaner and more linear than real organizational learning, and for being derived from a specific (Japanese manufacturing) context. Treat as a useful lens, not a literal description.

---

## DAMA-DMBOK (Data Management Body of Knowledge)

Six quality dimensions — independently checkable. The standard "does this look right" check is not a substitute.

| Dimension | What it asks | Where it's checked in this workspace |
|---|---|---|
| **Accuracy** | Does it correctly represent reality? | KVW Check 1 |
| **Completeness** | Is enough captured to be useful standalone? | KVW Check 2 |
| **Validity** | Does it conform to expected format/implementation? | KVW Check 3 (codebase) |
| **Consistency** | Does it agree with other records of the same fact? | Pre-synthesis consistency check + `index.py audit` |
| **Uniqueness** | Is this duplicated elsewhere? | Pre-synthesis dedup check |
| **Timeliness** | Is it current enough to be relied on? | `index.py audit` (stale entries by `updated` date) |

**Data Stewardship principle (DAMA):** explicit, named accountability for a domain of information, not collective/diffuse responsibility. This is why knowledge entries carry an `owner` field rather than being collectively — and therefore nobody's — responsibility.

**For full workflow mapping:** see `references/core-protocols.md` → DAMA-DMBOK Quality Dimensions section.

---

## Metadata Management

Three categories, all present in the schema — a schema missing any one category is incomplete for governance:

- **Descriptive metadata** — what something is: `title`, `tags`, `classification`, `type`. Drives discovery.
- **Administrative metadata** — how it's managed: `status`, `owner`, `access`, `created`/`updated`. Drives lifecycle decisions.
- **Structural metadata** — how it relates: `sources` (YAML, machine-readable traceability), `[[wiki links]]` in body (human- and AI-readable semantic connections). Drives the knowledge graph.

A schema with only descriptive metadata can be searched but not governed or connected. A schema missing structural metadata produces disconnected files. All three are needed.

---

## Taxonomy Design

Classic information-science principles applied to the `classification`/`tags` split:

- **MECE top-level categories** — mutually exclusive, collectively exhaustive — a small, stable set where everything fits exactly one bucket. This is what `classification` is for; resist letting it sprawl into dozens of overlapping near-duplicates.
- **Controlled vocabulary** — a checked, reused, finite list for any field meant to support filtering. Why: an uncontrolled vocabulary stops being useful as a filter once it's full of near-synonyms. Check the index before inventing a new `type`, `classification`, or `domain` value.
- **Faceted classification** — real content needs to be found along more than one independent dimension (topic, status, audience, domain). Forcing all of that into one hierarchy is what folder-based systems get wrong. `tags` exists to let an item belong to several facets simultaneously.
- **Basic level categorization (Rosch)** — people naturally categorize at a "basic" level (e.g. "refund policy," not "financial-operations/customer-relations/billing/refunds/policy-documents"). Overly granular taxonomies hurt findability as much as overly broad ones. When choosing a `classification` value, prefer the level a new team member would naturally reach for.

---

## Knowledge Graphs

Once entries are connected via `[[wiki links]]` in prose and `sources:` in YAML, the knowledge base is structurally a graph: entries are nodes, links are semantic edges, raw sources are evidence nodes feeding knowledge nodes. Visible in Obsidian Graph View and navigable by LLMs reading prose.

**Connectivity as a quality signal:** a node with no wiki links and no traceable sources is either genuinely novel or under-integrated. `index.py audit` surfaces these as orphans — worth investigating.

**Path-following as a retrieval strategy:** when an entry doesn't fully answer a question, the wiki links in its body are the next place to look — faster than a fresh keyword search, exactly like following citations in a research paper.

**Relation meaning lives in prose:** "supersedes [[kb-pricing-v1]] because the Q4 regulation changed" carries more information than `{relation: supersedes}` in YAML, because the *reason* is preserved. Write the surrounding sentence, not just the link.

**Four relationship types:**
- Wiki ↔ Wiki — semantic connections between knowledge entries
- Wiki → Raw — traceability to evidence (supplements `sources:` YAML)
- Raw ↔ Raw — related source materials
- Raw → Original Source — use `source-url:` YAML field + optional body link

---

## The Two Layers

| | Raw Information | Knowledge Base |
|---|---|---|
| Lives in | `.knowledge/raw/` | `.knowledge/wiki/` |
| Contains | Requirements, tickets, logs, conversations, documents, meeting notes — anything captured as-is | Synthesized, validated, classified, linked entries derived from raw information |
| Status | unprocessed, unverified | analyzed, validated, reusable |
| Identity | A record of what was said/found | An organization's actual answer to a question |

A file never skips from "captured" to "trusted." The raw record is what makes the knowledge layer auditable. Never write a claim into `.knowledge/wiki/` that isn't backed by something in `.knowledge/raw/` or explicitly tagged as external knowledge.

---

## Content Refactoring: Monolithic → Modular

A single raw document is rarely one knowledge entry's worth of material. "Synthesize this document" does not mean "write one KB file summarizing it" — it usually means identifying several independently-reusable ideas, each becoming its own entry.

**When to refactor:**
- A raw source covers multiple distinct claims that would each be independently useful to retrieve.
- An existing KB entry has become a dumping ground — new related facts keep being appended.
- A long-form document needs to enter the KB layer at all (default move: split, not summarize into one block).

**Scope decomposition test:** "If someone asked only about this concept, not knowing the others exist — could this entry answer completely?" If yes → separate entry. If no → keep together and link.

**How:**
1. Identify separable ideas — each is a candidate entry.
2. Create one entry per idea with focused `title`, `tags`, `classification`.
3. Point every resulting entry's `sources:` back to the same raw `id` — many-to-one is valid.
4. Link resulting entries to each other so decomposition doesn't lose cohesion.
5. Apply dedup check per resulting idea, not just once for the whole document.

When splitting an existing bloated entry: deprecate the original (`status: deprecated`, link to replacements), don't leave both live.
