# WIP entries never auto-promote on drift or TTL — always ask the human

`maturity-stage: in-progress`/`experimental` already existed as a way to retain pre-production knowledge without asserting it as current-state fact (confidence-capped, WIP-labeled, corroborating-only). What was missing was *when* to re-check whether a WIP entry has since shipped. We decided this is driven by two triggers — freshness-detected drift (a sentinel/file changed since last capture) and a 30-day TTL fallback for entries whose sentinel never moved — but **neither trigger may change `maturity-stage`, `confidence`, or the Status-note callout on its own**. Both only ever produce a question for the human to answer.

## Considered Options

- **Auto-promote on version bump** (e.g., if the sentinel version increases past some recorded threshold, flip `maturity-stage` to `production`) — rejected: a version bump in checked-in code is not proof of what's deployed. This exact divergence (workspace at 2.1.0, production still confirmed at 2.0.0 for part of a day) happened for real in this KB's own history; treating a code version as a production signal would have promoted entries that were still, in fact, not live.
- **TTL-only, no freshness trigger** — rejected: would leave WIP entries stale for up to 30 days after a relevant release even when the workspace scan already flagged the change same-session.
- **Freshness-only, no TTL** — rejected: some releases ship a feature without touching any tracked sentinel file (only some code files, no version bump), so drift-detection alone would never re-check that entry.

## Consequences

Every drift report and every audit pass now carries a small, unavoidable nag if WIP entries exist — this is intentional friction, not noise: the alternative is a WIP-tagged entry silently going stale as "still building this" long after it shipped. If this becomes too noisy in a large KB, revisit before removing the human-confirmation requirement — the cheaper fix is raising the TTL default, not automating away the question.
