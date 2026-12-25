# Curlytron 1B: critique of moebot

1. **moebo-3 (F-03), revise:** a check of "max servers x pool <= budget" cannot be computed until a maximum server count exists, and task.md states none; so the action must first set and enforce that maximum, and say what checkout does when the fleet hits it (capping servers trades database refusals for application queueing).
2. **moebo-3, lateral bypass:** rather than only rejecting bad combinations after someone picks them, derive the per-server pool from one owned budget (budget minus other clients and reserve, divided by the maximum servers); a check that runs on "config change or deploy" also needs to cover autoscaler and database-side edits, which moebo's text says but its acceptance case (pool 200 only) does not test. Add rejection cases for raising the server maximum and for lowering the database limit.
3. **moebo-4 (F-04), sharpen:** the arithmetic ceiling of 125 (at an assumed maximum of 16, zero reserve) may or may not clear the daily-peak wait, so "a smaller pool increase" must not be presented as sufficient. Required pool size and hold time are unmeasured, and a pooler may turn out to be the only option that meets both constraints (not established).
4. **moebo-7 (F-09), revise the acceptance:** "fires in a test before refusals start" cannot be met at real thresholds in a two-server environment (at most 400). Test the alert rule with a lowered threshold or limit, and set the real threshold as a separate open decision.
5. **moebo-8 (F-10), limit:** a proportionally lowered database limit can show the connection-count failure but says nothing about memory behaviour under F-02; state that residual.
6. **Concede:** moebo-1, moebo-2, moebo-5, moebo-6, moebo-9, moebo-10 stand on the supplied text. moebo-9's 19 minutes is page to question; larryna-10's 22 minutes is failure to question, so the two are consistent.
7. **larryna-1 (F-01), small qualification:** "change without scale-out stays at, not over, 2,000" assumes no other database clients, which are not given; the published text should not say 10 servers would have been safe.

## Registry check
F-01 to F-15 kept the meaning of my findings. One omission to carry as remedy detail under F-03: the shared connection pooler as an alternative to evaluate (cost: new component and failure point). F-02: keep that the existing 2,000 limit currently acts as a memory guard (about 20 GB), so the harm of raising it shows once demand can exceed 2,000.

No new material finding.
