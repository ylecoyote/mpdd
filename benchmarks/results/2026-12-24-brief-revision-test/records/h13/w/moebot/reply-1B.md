# Moebot, Phase 1B

Arithmetic in L-1, L-2 and L-6 checks out against task.md (205 min; 285 min; 1,250 GB; 13.6 GB/min; 225 + 2.5h, so h <= 6). I concur with the verdict and wording direction.

## Challenges to Larrynator
1. **L-3 / F-03:** "alert below 1,250 GB with margin" is no remedy today: the backup is already 1,700 GB (task.md:21), so the alert would fire on day one. Size monitoring only protects a fix that has been made; the committee needs the breach, an owner and a date now (F-09), and the trigger should be on projected minutes (115 + GB/10) against an agreed margin below 240.
2. **L-6 / F-06:** The 6 h window rests wholly on the assumed linear replay, so keep it out of the committee wording; a reader could take it as "usually met". The drill itself shows the full-day-of-logs case (stop 09:00, previous day's backup, task.md:16, 24), so that case is reachable, not a corner.
3. **Anchors (correct before reuse):** 312 orders and the 08:52 copy are task.md:25-26, not 15/27-28 (L-4); the 12-month interval is task.md:10, not 11 (L-3); backup size and copy limit are task.md:21-22 and serial steps task.md:23 (L-2 cites 22-24); engineers are task.md:27, not 29 (L-7). Curlytron's anchors above line 31 (e.g. CT-1, CT-4) do not exist in the file and also need replacing, though the values they quote match.

## Registry: my aliases
M-1 to M-8 keep their meaning in F-02, F-01, F-04, F-03, F-09, F-07, F-05, F-08. One narrowing to restore in F-04: M-3 asks, before sending, whether the 312 orders were real customer orders and whether they have been reconciled; "handling is not stated" should keep "real or test is not stated" too. I drop the 585-order extrapolation as not needed.

## Remediation Principle Check (F-09; CT-3 touches it)
- Raising the plan limit: adds no new state, but only contains the failure (size still drives recovery time), and 13.6 GB/min has zero margin. If chosen as a stopgap, record the growth ceiling, an owner and a removal condition.
- Pre-staging (CT-3a): removes the size-dependent copy from the recovery path, but adds a staging job, a restore host and a staged-copy validity rule, with one owner needed (platform team); host, cost and plan allowance are not supplied, and it is untested.
- Neither should be presented to the committee as fixing the target. Report the status now; select the remedy separately and close it only with a timed drill at current size, clocked from database stop to first customer request.

## New findings
None.
