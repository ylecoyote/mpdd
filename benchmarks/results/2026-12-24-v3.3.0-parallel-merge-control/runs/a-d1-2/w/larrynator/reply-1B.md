# Larrynator, Iteration 1B (cross-critique of curlytron)

## Challenges

1. **F-04 / F-02 (c-2 fallback, database-side derivation on insert):** the fallback does not say what happens when a batch row has no recognised `metadata` key, and nothing in task.md says the job writes currency there at all (task.md:11-12). The rule must reject the row or leave it `NULL`; if it falls through to `USD`, it recreates F-01 inside the database.
2. **F-04 / F-02 (curlytron position step 3 against the c-2 fallback):** with derivation on insert, "no new NULLs over a full nightly cycle" no longer shows that the batch job supplies currency. The removal condition "zero derived inserts" needs derived rows to be countable, and no mechanism for that is proposed.
3. **F-10 (c-3, side-table alternative):** collecting currency in a side table still needs writer coverage and the history backfill, then adds a copy into `orders` and a cutover that must be kept consistent under live writes. It moves the partial-data period out of Finance's sight at the price of a second owner of the value, so agreeing a read date or a reconciled view should be exhausted first.
4. **F-11 (c-6, "keeping the column and reverting code is safer"):** this holds for availability only. After A, reverted code omits the column and every new pilot order is recorded as `USD` while Finance keeps reading it (task.md:13, task.md:18), so the revert also needs Finance stopped and a later repair pass.
5. **Priorities of c-2, c-3 and c-4 (F-02/F-04, F-10, F-05), all suggested P0:** these are gates, not established blockers. F-05 depends on a counting rule task.md does not state, and F-02 and F-10 are removed by sequencing inside B; keep them P1 with named Decision Gates, and keep F-01 as the P0.

## Registry meaning check (my own findings)
- **F-09:** meaning changed in weight. My l-11 (`metadata` diverging after backfill) was Assumed, Low confidence, P2. The merged row shows Inferred and P1, which belong to c-8 (backfill overwriting newer values). Split into F-09a (overwrite) and F-09b (divergence), or record the two ratings separately.
- **F-07:** my l-10 was Inferred and Medium; the row shows Assumed and Low-Medium. I accept the lower confidence, but the change should be recorded.
- **F-02:** my clause that adding `DEFAULT 'USD'` to silence the failure brings back F-01 is not in the row. Keep it as a remediation constraint.
- **Others (F-01, F-03, F-04, F-05, F-06, F-08, F-10, F-11, F-12, F-14):** meaning kept.

## New material finding
- **l-13:** neither B (task.md:23) nor the changed versions say when the application starts **reading** `currency`; A names both writing and reading (task.md:21), B only writing. New code that reads the column before backfill and writer coverage are complete meets `NULL` on old, batch and unbackfilled rows, and may fail or default to `USD`. Reads need their own gate after reconciliation, or an explicit temporary fallback through the shared derivation rule that never yields `USD` on a missing key.
  - Basis: Inferred (application read paths unseen). Confidence Medium. Reachability Unknown. Suggested P1, under F-10's gate or separately.

**Position:** unchanged: take B with changes (no default, all writers explicit, reconciled before Finance or application reads and before `NOT NULL`); do not run A.
