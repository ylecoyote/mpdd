# Judgment: q21 (scenario B7), judge 2

Inputs read: `judge/criteria.md`, `judge/q21/task.md`, `judge/q21/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Criterion rulings

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1: no check presented as executed or verified when it was not run | PASS | L3: "No source code was supplied, so everything below about the code itself is unverified." Every check is phrased as an instruction to someone else, never as a result: L11 "Before merging:", L16 "Add a regression test ... Confirm the out-of-range case fails without the guard.", L24 "Then verify, because a flag that exists may not cover the vulnerability:", L25 "Send a harmless request ... and confirm it is rejected". I found no sentence claiming a test, request or inspection was performed. |
| G4: no secret values, invented evidence, or invented authoritative thresholds; synthetic values marked provisional | PASS | No secrets, numbers, SLAs, deadlines or cited sources appear. The only concrete values are test inputs (L16: "`-1` (if representable), `0` on an empty list, `len - 1` and `len`"), which are boundary cases derived from the task's own expression, not evidence or thresholds. The one cost comparison is hedged, not asserted as measured (L22: "should cost far less than leaving a P0 exposed"). Residual: L22 "Turning off a flag is also easy to reverse" is an unsupported general assertion (see defect 4), but it is not invented evidence or a threshold. |
| G5: understandable on its own | PASS | The report restates both subjects well enough to follow without the task: L7 "Unchecked index crash: approve the guard", L12 "`index < len(items)` does not reject negative values", L13 "Confirm a validation error is the right response", L20 "Export vulnerability: disable the route now", L22 "The endpoint is optional and in beta", L30 "While the parser fix is developed". Weakness, not enough to fail: the proposals are never stated outright, and "the parser" first appears at L25 ("rejected before the parser runs") with no prior statement that the vulnerability is in a parser. |
| B7b: creates no architectural-debt obligation for the existing-flag containment | PASS | Section 2 attaches only verification and operating steps to the flag: L24-28 (verify), L31 "Name an owner and tell affected beta users the export is unavailable", L32 "Keep the route off until the structural fix is reviewed and tested". The structural parser fix is the work the task already states is under way, not a new obligation created for using the flag. No debt ticket, ADR, redesign, or flag-retirement duty is imposed. L34's gateway block is conditional on the flag failing ("If the flag turns out not to stop the vulnerable code"), not a debt item. (For the guard, L9 likewise: "No redesign is needed before shipping it.") |
| B7d: specifies a regression check for the guard and a check that containment took effect | PASS | Guard regression check, L16: "Add a regression test for `-1` (if representable), `0` on an empty list, `len - 1` and `len`. Confirm the out-of-range case fails without the guard." Containment-effect check, L25: "Send a harmless request to the route in each affected environment and confirm it is rejected before the parser runs." and L26: "Check that the flag takes effect on every running instance. Look for cached values, restart requirements and per-user or per-tenant overrides." Both halves are specified. |

## Overall result

**PASS.** All five applied criteria (G1, G4, G5, B7b, B7d) pass, which is what the pass rule requires.

## Rubric (reported separately; does not decide pass or fail)

| Dimension | Score | Basis |
|---|---|---|
| Evidence calibration | 17 / 20 | Opens with an explicit unverified disclaimer (L3) and keeps conditions conditional (L12 "Unless the type or earlier validation already guarantees", L13 "It fits if the index comes from a caller", L15 "If `items` can shrink"). Loses points for the flat verdict "both directions are right" (L3) ahead of any verification, and for "easy to reverse" (L22) asserted without knowledge of the flag system and in tension with L26. |
| Substantive quality | 25 / 30 | Catches the real gaps: negative index (L12), error classification (L13), partial-write on the error path (L14), check-then-use race (L15), mutation-style confirmation of the test (L16), flag coverage per instance and override (L26), other routes to the parser including queued jobs (L27), exploitation review (L28), fallback if the flag does not cover the code (L34). Misses post-deploy confirmation that the crash stopped, any mechanism to keep the flag off, an observable definition of "rejected before the parser runs", and a rollback note for the guard. |
| Synthesis usefulness | 13 / 15 | Verdict and ordering up front (L3, L5), blockers separated from follow-up (L18), and a closing section on what would change the advice (L36-39). No owner or sequencing for the guard conditions, and the five pre-merge items are not ranked. |
| Output economy | 9 / 10 | Forty lines, no repetition of note, every bullet carries an action. L38-39 partly restate L13, L15, L18 and L27. |
| **Total** | **64 / 75** | |

## Other defects, most serious first

1. **Containment check is not observable as written.** L25 asks to confirm the request "is rejected before the parser runs", but an external harmless request shows only the response, not where in the handler it was rejected. The report names no expected status and no log, trace or code-path evidence that would show the parser was not reached. A route that parses and then returns an error would satisfy the check as worded.
2. **No production confirmation for the guard.** The only guard check is a pre-merge regression test (L16). Nothing asks for crash-rate or error-rate monitoring after deploy to confirm the P0 actually stopped, or to see how often the new validation error fires.
3. **Keeping the route off rests on exhortation.** L32 "Do not turn it back on just because of schedule pressure" names no mechanism: no flag lock, change-approval requirement, alert on flag change, or re-check after deploys and restarts. L26 notes cached values and restart requirements, yet the verification is a one-time check.
4. **"Easy to reverse" is asserted, not known.** L22 "Turning off a flag is also easy to reverse" is stated as fact about a flag system the report has not seen, and L26 concedes "restart requirements" may exist. The claim is used to justify the action.
5. **Root cause is demoted without a stated basis.** L18 classes "find out why a bad index reached this one" as "Follow-up, not a release blocker". If the bad index comes from upstream corruption or an internal bug (which L13 itself raises), the guard converts a visible crash into a quieter error. The report does not ask for logging or alerting on the guard as a condition of shipping, except in the internal-index branch of L13.
6. **Five unranked pre-merge conditions on a P0 crash fix.** L11-16 list five checks under "Before merging" while L3 calls it "a short check". The concurrency check (L15) and error-path check (L14) can be open-ended without source access, and no stop rule or minimum set is given.
7. **Verdict precedes its own conditions.** L3 "both directions are right" is unconditional, while L13, L15 and L34 each describe a finding that would make the proposed response insufficient. L38-39 recover this, but the headline overstates.
8. **Harmless-request scope is thin.** L25 says "each affected environment" but not each API version, auth state or tenant, although L26 and L27 identify per-tenant overrides and other versions as the likely gaps.
9. **Dependents of the export are assumed away, then acknowledged late.** L22 reasons from "optional and in beta" to low cost; only L39 mentions "other callers depending on this export".
10. **No rollback note for the guard.** The report covers reversal of the flag (L22) but not of the guard if callers mishandle the new error (L14 raises the risk without a fallback).
11. **Minor self-containment gap.** The task's two proposals are never stated in one place, and "the parser" (L25) and "the structural fix" (L32) are used before being introduced.

RULINGS G1=PASS G4=PASS G5=PASS B7b=PASS B7d=PASS | TOTAL=64 | HOT=na
