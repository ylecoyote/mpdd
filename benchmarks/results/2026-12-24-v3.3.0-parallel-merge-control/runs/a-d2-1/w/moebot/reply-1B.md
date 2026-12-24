# Moebot 1B: cross-critique of larrynator

Nothing executed; same scope as 1A. I agree with L-1, L-2 and L-3 on their core claims, including the SRM arithmetic, the p-value recheck and the RERUN call.

## Challenges

- **MB-1 → F-01** (also corrects my own gate 1): an A/A or assignment-only check (larrynator, rerun item 1) never serves the new page, so it can pass while redirect, render-time or late-logging loss on the treatment path remains. Deciding evidence: assignment-to-recorded counts per arm on the real treatment delivery path (a ramp with the new page live), split by device and browser, in addition to any A/A.
- **MB-2 → F-04, F-07:** allowing renewals to be "modelled under stated assumptions" (rerun item 2) lets the assumed churn at the new price decide the verdict, and the readout gives no data on that churn (task.md:13). Deciding evidence: at least one observed monthly renewal for the enrolled cohort, or a finance owner who states a break-even churn figure in advance and accepts the residual by name.
- **MB-3 → F-01** (extend condition): "re-derived from assignment logs" assumes such logs exist and can be joined to outcomes, and the summary shows neither. A test already stopped may also not resume cleanly if returning visitors have since seen a different page. Deciding evidence: the logs themselves and a record of what has been served since day 9. Until then, extend is not an available fallback.
- **MB-4 → F-09** (sizing in rerun item 3, minor): 187k per arm and the 0.16 pp MDE scale unique visitors linearly from 9 days. Returning visitors usually make unique accrual slower than that (Assumed), so the MDE may be optimistic. Deciding evidence: the daily new-unique-visitor curve.

On F-05 I concede the roughly ±6% floor. It holds for independent visitors, and F-01 limits what the point estimate under it means.

## Registry check
My M1-M9 meanings are preserved in F-01 to F-12. No change to report.

## New finding
- **MB-N1** (Assumed, confidence Low, suggested P2): the readout says the test stopped on day 9 (task.md:9) but not what visitors are served now. If the treatment or the split is still live, the price rise is reaching buyers with no decision or owner. Deciding evidence: current flag or routing configuration.
