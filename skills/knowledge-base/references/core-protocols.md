# Core Protocols

Load this file for: Adversarial Quality Evaluation, DAMA-DMBOK quality dimension mapping, gap classification, and pre-synthesis consistency checks. **The 10-step knowledge lifecycle and the KVW four-check validation protocol live in `references/knowledge-lifecycle.md` — load that file for those.**

---

## Adversarial Quality Evaluation Protocol

**Auto-trigger criteria (run after KVW on entries matching any of these):**
- `type:` is `decision`, `policy`, `business-rule`, or `architecture`
- Entry has ≥3 inbound wiki links (other entries depend on it)
- `access: restricted` or `access: confidential`
- `compliance:` has one or more values

For all other entries, standard KVW 4 checks are sufficient.

Run the three roles sequentially. The discipline comes from holding each role's information restriction, not from needing three separate reviewers.

### Role 1 — Challenger
**Sees:** only the entry body, title, and type. Not the raw sources.

**Task:** read as a skeptic. Flag:
- Claims too clean, certain, or complete to be credible without verification.
- Assertions that could be stale.
- Internal contradictions within the entry.
- Missing context a reader would need to apply this correctly.

Write down every specific concern before proceeding.

### Role 2 — Defender
**Sees:** the full entry AND all raw sources in `sources:`.

**Task:** for each Challenger concern, find evidence that confirms or contradicts it. Note whether each claim is directly supported, partially supported, or unsupported. If the raw sources don't support a claim, say so — the Defender isn't trying to win.

### Role 3 — Arbitrator
**Sees:** the Challenger's concerns AND the Defender's evidence.

**Task:** for each concern, rule: Sustained (entry needs correction), Partially sustained (entry needs qualification), or Overruled (source support is sufficient). Produce a list of required edits before promotion.

**Outcome:** address all Sustained items, then re-run KVW Check 1 before promoting.

---

## Pre-Synthesis Checks (run before creating any new wiki entry)

### Dedup Check
Run `index.py search` with 2–3 query terms covering the topic. Apply the Create vs Update decision tree (`references/knowledge-lifecycle.md` → Step 6, Synthesize) before writing anything.

### Consistency Check
After the dedup search, scan entries in the same domain with overlapping tags. For any facts the new entry will assert, check whether existing entries state the same fact differently. If a conflict is found:
- Write path: 🔴 stop, surface the discrepancy, wait for user decision.
- Read path: answer from raw source (more authoritative), flag the discrepancy, recommend reconciliation, wait for approval before writing.

---

## DAMA-DMBOK Quality Dimensions — Workflow Mapping

Each dimension has a natural home in the workflow. Do not try to check all six in KVW:

| Dimension | Definition | Where it's checked |
|---|---|---|
| **Accuracy** | Claims correctly represent their source | KVW Check 1 |
| **Completeness** | Enough is captured to be useful standalone | KVW Check 2 |
| **Validity** | Conforms to expected format/implementation | KVW Check 3 (codebase) |
| **Consistency** | Agrees with other records of the same fact | Pre-synthesis consistency check + `index.py audit` |
| **Uniqueness** | Not duplicated elsewhere | Pre-synthesis dedup check |
| **Timeliness** | Currently accurate, not stale | `index.py audit` (stale entries by `updated` date) |

KVW's own Check 4 (Structural: metadata/links/methodology fields correct) isn't one of DAMA-DMBOK's six canonical dimensions — it's specific to this skill's schema and doesn't map to an external-framework row above.

---

## Gap Classification

When a question cannot be answered, classify and record it immediately.

### Step 1 — Classify
| Question | If yes → |
|---|---|
| *"Is there someone who would know this?"* | `gap-silo` |
| *"Has this ever been documented, even informally?"* | `gap-coverage` |
| *"Do you know the basics but not the full picture?"* | `gap-depth` |
| *"Hasn't been decided yet?"* | `gap-policy` |
| *"Should be linked to related entries but isn't?"* | `gap-relationship` |

If it fits more than one, pick the most actionable.

### Step 2 — Record immediately
```yaml
---
id: kb-gap-<slug>
layer: knowledge
type: knowledge-gap
title: "Gap: <what specifically is unknown>"
status: draft
classification: [<domain>]
tags: [knowledge-gap, gap-<type>]
sources: external
provenance: external
confidence: low
owner: ""
---

**What is unknown:** [one sentence — the specific unanswerable question]

**Why it matters:** [what breaks or gets guessed wrong while this stays open]

**Context:** [when/how this gap was discovered]

**What is needed to close it:** [information, decision, or person required]
```

### Step 3 — Route
| Gap type | Next action |
|---|---|
| `gap-silo` | Name who to ask. Formulate the exact question. Schedule follow-up. |
| `gap-coverage` | Search KB first. If genuinely missing, identify best source and plan capture. |
| `gap-depth` | Link gap to the thin entry. Plan targeted follow-up. |
| `gap-policy` | Create `type: decision` at `status: draft`. Name `owner`. |
| `gap-relationship` | Identify the two entries that should be linked. Link them. |

### Step 4 — Close
When resolved: create/update the KB entry, link back to gap with `[[kb-gap-xxx|addresses this gap]]`.

**Partial closure:** if a gap covers multiple questions and only some are closed, update the gap body to mark `✓ Closed: X — see [[kb-xxx]]` and `✗ Still open: Y, Z`. Do not deprecate until fully closed or all remaining parts explicitly excluded.

**Full closure:** set `status: deprecated`.

---

**Coverage Cross-Check and Checkpoint Report Format** now live in `references/knowledge-lifecycle.md` → "Closing Out a Task" — load that file for the source coverage cross-check protocol and the checkpoint report template.
