---
status: accepted
---

# Collapse the 5-role persona layer into flat policy

SKILL.md frames Knowly's work as five internal "roles" (information-data-governance,
business-logic-user-analysis, communication-change-management, ai-literacy-modern-ai,
knowledge-lifecycle-management) — explicitly *not* separate invokable skills (SKILL.md
line 6: "these are roles Knowly plays itself... do not attempt to invoke them as
skills"), yet the "team you coordinate" table (SKILL.md lines 286-312) is written as if
addressing five distinct collaborators, each with an "Owns" / "Consult it for" column.

Every role executes in the same single context as Knowly itself — there is no handoff,
no isolated sub-context, no separate invocation. The roleplay framing therefore adds
prompt weight (a table of fictional-sounding skill names, role labels repeated through
the routing table and playbook cross-references) without a demonstrated behavioral
benefit over stating policy directly: "when task type X, apply reference file Y."

Decided during a `/grilling` session (2026-07-10) to collapse the persona layer into a
flat, non-roleplay instruction set. This ADR is provisional: the downstream rewrite of
the routing table and cross-references to role names throughout SKILL.md was still being
resolved in the same session when this was recorded.

## Considered Options

- **Keep single-context roleplay (status quo)** — no handoff overhead, but relies on the
  LLM to self-maintain five role boundaries inside one long prompt with no evidence this
  improves output over flat policy.
- **Split into real sub-agents per role** — matches the pattern already used for
  synthesis work in `references/opus-subagent.md`; would isolate context per role but
  adds per-handoff latency/cost and a cross-role data-passing protocol for what is
  routine, non-heavy work. Rejected as disproportionate — the opus-subagent pattern is
  reserved for genuinely deep reasoning (3+ conflicting sources), not routine KM tasks.
- **Flat policy, no roleplay (chosen)** — same capability, same reference files, replaces
  "which role would consult this" framing with direct task-type → reference-file mapping.

## Consequences

The "team you coordinate" table (SKILL.md lines 286-312) is redundant with the routing
table (SKILL.md lines 367-384) — both map "kind of request" to "what to consult," just
keyed oppositely (role → topic vs. request-pattern → sequence). Decided to merge them
into one table, keyed by request pattern, listing reference file(s) and sequence
directly with no role names. Reference files (`references/*.md`) are unaffected — they
were already the actual unit of reusable instruction; only the persona wrapper around
them is removed.

Role names also leak outside SKILL.md into `references/governance-frameworks.md:62` and
`references/knowledge-lifecycle.md:183,185`, referring to `knowledge-lifecycle-management`
and `information-data-governance` as if they were addressable collaborators. These need
the same treatment — resolved in the same grilling session, not deferred to a later pass.
