# Moebot 1B: informed cross-critique

## Critique of Larrynator
- **L-1, pass criterion ("page received") is too weak.** A synthetic difference injected downstream of measurement can deliver a page while the real failure counting, comparison or threshold stays broken. The test must say where the difference is injected, run at the production threshold, state a maximum delay, and record which links it did not exercise.
- **L-1, threshold point: agree and keep it in the gate.** Recording the threshold is not enough; someone must confirm it trips at a failure level at which the team would actually roll back, including at 50% volume.
- **L-2:** agree. No dispute; the staffing-window point is correct as far as it goes (staffing beyond two weeks is unknown, not absent).
- **L-4 and the arithmetic:** agree. The 320,000 per hour figure is requests exposed, not requests failed, and rests on an average rate.

One related challenge to CU-1: a temporarily lowered threshold shows the paging route but not that the production threshold trips, and it changes live alert config that must be restored. Use it only if induced input is not possible, and report it as partial evidence.

## Registry check
F-01 to F-06 keep the meaning of M-1 to M-5. Two details of mine are not in the rows and should carry into the plan: gate G-1's stated-delay criterion and failure response (under F-01), and watching p95 by hand during the step (under F-03).

## New compact entry
- M-6 [Unknown; Inferred consequence]: the facts do not say where "failed requests" are counted (task.md table and alert line). If the count comes from servers and not from what clients receive, some new-path failures (for example a client that cannot reach the network) could be missing from both the 0.02% and the alert. Ask before Thursday; it also determines where the G-1 test must inject. Not established as a defect.

## Current recommendation
Move to 50% on Thursday as planned if the alert passes its test first; do not use the three-week ladder.

**Pass condition:** a failure-rate difference induced at the input the comparison reads, without harming real users, trips the alert at its production threshold; the on-call engineer receives the page within a delay stated before the test (suggested, provisional: two 5-minute evaluations, 10 minutes); normal state is restored; and the team confirms the threshold is one at which they would want to roll back.

**If not met:** stay at 5%, fix, retest, and move when it passes; a short slip costs little on these facts and is not a reason to switch to the ladder. Going ahead with a named person watching both failure rates instead is weaker, and should happen only if the release owner explicitly accepts that risk, with a watch window and rollback trigger written down.
