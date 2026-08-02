# Deep Elicitation Mode

Load this file when a decision is genuinely interdependent — each answer changes what the next question should even be — and no single `AskUserQuestion` batch can capture that chain. This is a *question format*, not a standing mode: everything else Knowly does (routine 🔴 confirmations, advisory questions, batched `AskUserQuestion`) is unaffected. Use this narrowly.

## When to use this instead of a batched `AskUserQuestion`

All of these must be true:

1. **Interdependent** — the answer to question N changes the shape or relevance of question N+1. If all the open questions could be answered independently in any order, this isn't the right tool — use a normal batched `AskUserQuestion` (up to 4 items) instead.
2. **Hard to reverse** — the decision shapes downstream KB structure enough that getting it wrong costs real rework (e.g. initial source scope, a taxonomy that other entries will depend on, a metadata schema addition).
3. **Genuinely ambiguous after investigation** — see "Investigate first" below. If the workspace already answers it, there is no question to ask.

Typical triggers: initial KB source-scope definition, taxonomy/classification design, a new controlled-vocabulary field, resolving conflicting governance requirements from the user across multiple messages.

Not for: routine 🔴 confirmations (destructive ops, access changes), single independent decisions, anything `Investigate First` already resolves.

## Investigate first (applies before question one)

Before forming any question, exhaust what the workspace can tell you — this is the same governing rule Knowly already applies everywhere else (`index.py search`, read matching entries, check schema/playbooks, check source code). Deep Elicitation Mode does not relax this; if anything it matters more here, because a wrong assumption at question 1 corrupts every question that follows it in the chain.

State plainly which parts you resolved yourself and why, before asking anything. Only the residue — things that depend on the user's intent, values, or organizational authority and cannot be read from any file — becomes a question.

## Running the interview

1. **Decompose into a dependency-ordered list** before asking anything. Identify which decision is foundational (answering it determines what later questions even look like) and order the list so foundational decisions come first.
2. **Ask one question at a time.** Wait for the answer before asking the next. Batching defeats the purpose — the whole point is that later questions depend on earlier answers.
3. **Always include a recommendation.** Every question gets 2–4 named options, each with what it means, upside, downside, and downstream impact — plus a named recommendation with reasoning. Never present a bare question with no options and no opinion.
4. **Resolve, don't relitigate.** Once a question is answered, treat it as settled for the rest of the interview. Don't re-ask a resolved dependency because a later answer made you reconsider — if a later answer genuinely invalidates an earlier one, say so explicitly and re-open it as a new question rather than silently overriding it.
5. **Converge to a plan, not just answers.** At the end of the chain, restate the full resolved design as one consolidated summary — this is what gets confirmed and acted on, not the individual answers in isolation.

## Writing outcomes down

Anything resolved during a Deep Elicitation Mode session that meets the KB's own `type: decision` criteria (hard to reverse, surprising without context, real trade-off with genuine alternatives) gets captured as a `type: decision` entry immediately once resolved — same rule as any other decision Knowly makes, no special casing for this mode. Terminology resolved along the way updates the relevant `type: glossary` entry inline, not batched to the end.

## Relationship to skill-definition changes

If the interview's conclusion is a change to Knowly's own skill files, that write is still 🔴 (skill-definition edits require explicit confirmation) regardless of how thoroughly the interview resolved the design — Deep Elicitation Mode produces a confirmed plan, it does not itself authorize writing to `.claude/skills/`.
