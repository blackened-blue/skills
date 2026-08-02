# `trusted` entries count toward the validated-ratio and gate Level 5, not just `validated`

`index.py maturity` checked `status == "validated"` exactly, so promoting entries to `trusted` — the status ladder's *highest* tier (`draft → reviewed → validated → trusted → deprecated`) — made the validated ratio *drop*, since those entries stopped being counted at all. Discovered by using the tool as intended: promoting 4 entries to `trusted` dropped the reported ratio from 100% to 90.2%. We decided the ratio counts `validated + trusted`, the printed summary reports `trusted` as its own number alongside `validated`, and Level 5 additionally requires `len(trusted) >= 1` — otherwise a KB could hit the top heuristic score without ever demonstrating the human-promotion practice SKILL.md names as the strongest usage proxy.

## Consequences

A future maintainer might see `validated` and `trusted` both feeding one ratio and assume it's a bug — it isn't; it reflects the ladder's ordering, not two disjoint categories. If a sixth status is ever added above `trusted`, it must be added to this ratio too.
