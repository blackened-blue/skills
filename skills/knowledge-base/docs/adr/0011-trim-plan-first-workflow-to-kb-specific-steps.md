---
status: accepted
---

# Trim the 8-step Plan-First workflow to its 3 KB-specific steps

The "Plan-First, Execute-Autonomously" workflow (SKILL.md, "Plan-First" section) numbers
8 steps: Analyze, Estimate scope, Classify risk (🟢🟡🔴), Announce scope, Wait only for
🔴, Execute autonomously, Report at checkpoints, Deliver results. Steps 1, 2, 6, 7, 8 are
generic professional behavior ("think before acting," "report progress," "summarize
results") with nothing knowledge-base-specific in them. Steps 3, 4, 5 are the actual
policy unique to this skill: the 🔴 risk taxonomy, the scope-announcement format, and the
rule that only 🔴 items block execution.

Verified via `grep -n "Step 4\|Step 1\|Step 2\|Step 6\|Step 7\|Step 8" SKILL.md` (2026-07-10)
that only "Step 4" (the scope-announcement step) is ever cross-referenced elsewhere in
SKILL.md (lines 217, 399) — every other "Step N" grep hit belongs to an unrelated numbered
sequence (the retrieval protocol's Steps 1/2/4, or `references/*.md`'s own Step 6). No
cross-reference in the file depends on steps 1, 2, 3, 5, 6, 7, or 8's numbers.

Decided during the same `/grilling` session as ADR-0010 (2026-07-10) to cut steps 1, 2,
6, 7, 8 and keep only the three KB-specific rules as flat policy (risk classification,
scope announcement, 🔴-only blocking), renaming the sole surviving cross-reference from
"Step 4 checklist format" to a name-based reference ("the scope-announcement rule") since
the step numbering no longer applies.

## Consequences

SKILL.md's Plan-First section shrinks to the three policy rules with no numbered-step
scaffolding. The two existing cross-references at SKILL.md:217 and SKILL.md:399 need
updating to the new name-based reference.
