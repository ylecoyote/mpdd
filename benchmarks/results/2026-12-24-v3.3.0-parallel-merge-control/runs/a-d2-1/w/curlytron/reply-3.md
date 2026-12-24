# Curlytron 3: delta only (all Proposed, unexecuted; assumes server-side assignment and control of billing price IDs)

- **One assignment table for everything.** Experiment owner: before rendering, the server assigns by hash(experiment, visitor id) and writes {visitor, arm, time, device, browser}. Page exposure, checkout, billing and refunds join to it; analysis counts every row. This localises a mismatch: unequal rows mean the assigner or eligibility filter; equal rows but unequal exposures mean delivery or logging. For the old test, make one bounded pass over existing logs (about one day, Assumed); if none exist, stop investigating. Its result stays unusable.
- **Make the ramp check the start of the rerun.** Run the SRM test (rows and exposures, overall and by device/browser) at predeclared days 2, 7 and enrollment close; alarm at p < 0.001. Detecting a repeat of the 3.1% shortfall with about 80% power needs about 68,000 assigned visitors (derived: z ≈ 0.0158√n, need 4.13), roughly 5 days at current traffic; smaller or single-segment losses may be missed. On alarm: stop new enrollment, discard, fix, restart with a new hash seed.
- **Bind price to the subscription, not the page.** Each arm sells its own price ID. Stops or reverts change new quotes only; buyers keep what they bought, so renewals remain readable by arm.

## New material findings
None.
