# Recommendation: take Proposal B, but not as written. Reject Proposal A.

The main cost of B is at least two weeks or so of transitional code and extra work, with a column that is incomplete and must not be trusted during that time. Neither proposal has been tested or measured, so neither is ready for production yet.

This rests only on the supplied facts. Nothing was executed, and no engine behaviour is assumed.

## Why not A

1. **It records wrong currencies.** `DEFAULT 'USD'` labels existing pilot orders as USD. A has no backfill to correct them, and Finance reads the column as soon as it exists. The errors would look like valid data.
2. **It keeps recording wrong currencies.** During the 20-minute rolling deploy, old instances omit the column, so their pilot orders become USD. The nightly batch job does the same for any non-USD order until its SQL is changed. `NOT NULL` does not catch this, because the default satisfies it.
3. **It can miss the availability target.** 43 − 12 leaves about 31 minutes this month. If the announced window counts against the target (check this), a 30-minute outage leaves about 1 minute. The statement's duration is unmeasured, so it could overrun, and the deploy still has to follow.
4. **Its rollback is unsafe.** Dropping the column breaks deployed code or reports that use it unless they are reverted first. It discards currency values written since the change, and the cost and locking of the drop are unknown.

A fast `ALTER` would answer the downtime concern, but not the wrong data.

## What is wrong with B as written

- **Finance would read NULLs** in a partly filled column for two weeks or longer.
- **Old instances and the batch job write NULL.** A backfill that has already passed those rows would miss them. Once `NOT NULL` is enforced, inserts that omit the column would fail.
- **The backfill has no rule** for a missing key, two key spellings, conflicting values or invalid values.
- **Each step's cost is unknown.** Adding the column or the constraint on about 400 million rows may lock, rewrite or scan. Staging alone does not make it safe.
- **"Revert that stage" is not a rollback plan.** For example, reverting the writing code leaves new rows NULL.

## Proposed sequence

Each step starts only when the one before it has passed its exit check.

| Step | Action | Exit check | If it goes wrong |
|---|---|---|---|
| 0 | Finance agrees not to use `orders.currency` until step 6. | Written agreement with a named owner, and any report changes made. | Do not add the column. |
| 1 | Rehearse steps 2–7 and their rollbacks on a production-sized copy with replicas, representative writes and long-running transactions. | Duration, lock waits, blocked writes, disk and log growth, and replica lag are measured. Abort limits are set. | Redesign the failing step. |
| 2 | Add `currency CHAR(3)`, nullable, with **no default**. | The column is on the primary and both replicas. Writes are healthy, including from old code and the batch job. | Abort at the preset lock-wait or duration limit. |
| 3 | Deploy code that sets `currency` on every new order and keeps writing `metadata` as before. It does not yet rely on the column for reads. | All old instances are gone. | Revert the code. Backfill the affected rows later. |
| 4 | The batch job's owners change its SQL to set `currency` explicitly. | Several real nightly runs produce correct, non-NULL values. | Revert the job. `NOT NULL` stays blocked. |
| 5 | Backfill NULL rows only, in small, resumable batches that are safe to rerun, keyed on a stable key. | Every row is filled or listed as an exception. | Pause. Correct wrong values using a record of what each batch changed and under which rule version. |
| 6 | Resolve exceptions, reconcile, then switch application reads and Finance to the column. | No NULLs or unresolved conflicts. Currency counts and pilot totals match an independent record. Finance signs off. | Switch reads back and keep Finance off the column. |
| 7 | Add `NOT NULL`, using the rehearsed method. | No NULLs have appeared over several days, including batch runs. The constraint is in force and inserts succeed. | Remove the constraint. |

Steps 3 and 4 can be prepared in parallel. Both must be live before the final backfill and reconciliation pass.

**Rollback cautions**

- Do not drop the column as a routine rollback. An unused nullable column is usually the safer fallback, and dropping it should be a separate, checked operation.
- After step 7, remove the constraint **before** reverting to any writer that omits `currency`.
- After any writer is reverted, rerun the backfill and reconcile again, because rows may be NULL or stale.

## Backfill and writing rules

- Use one normalisation rule for both `metadata` key spellings, and any others the data reveals. Both application code paths should share it.
- Validate values against an allowed list of currency codes.
- Set `USD` only where there is positive evidence that the order is USD, such as merchant, region or pilot dates. A missing key is enough only if the team confirms that no pilot order can lack one.
- Leave conflicting, invalid and unexplained rows NULL and put them on an exception list for a person to resolve. Do not guess.
- For a new pilot order with no determinable currency, alert rather than silently writing `USD`. Decide with the business whether to reject it.
- Throttle on lag at either replica, pausing well below the 30-second alarm (for example at 10 seconds).
- If currency or `metadata` can change after insert, old instances or other writers may leave the column stale. Recheck recently changed rows after they are gone, and keep the column in sync.

Zero NULLs does not show that the values are correct, which is why step 6 needs an independent comparison. If some pilot currencies cannot be recovered, the business must decide how to represent "unknown". Do not fill them with `USD`, and do not add `NOT NULL` until that is settled.

## What must be known or checked

**Before the production schema change**

1. **Engine and exact version.** For adding the column, enforcing `NOT NULL`, removing the constraint and dropping the column: does each rewrite or scan the table, which locks does it take, how does it behave behind long transactions, and what does it do to replicas?
2. **Rehearsal results** from step 1. A quiet copy is not enough.
3. **Every reader and writer of `orders`:** the app, the batch job, scripts, admin tools, imports, other services, triggers, views, exports and replication consumers. Look for `SELECT *` and inserts without a column list.
4. **Finance.** Can they wait, and what do they use meanwhile? If they cannot, solve that first, for example with a separate reporting view or table. If their reports would pick up the column automatically and cannot be changed, do not add it under that name yet. If pilot orders are currently summed as USD, raise that existing problem now.
5. **Availability.** Do announced windows count against the 99.9% target, and how much of the remaining 31 minutes may this change use?
6. **Operations.** Who can pause the work, and what are the abort limits for replica lag, lock waits, latency and write errors? Can replica readers tolerate the expected lag?

**Before the backfill**

7. **Data profile:** the two key spellings, value formats, and row counts for each, both, neither, conflicting and invalid. Was any other non-USD currency ever used?
8. **Ground truth for the pilot:** how to identify pilot orders from something other than `metadata`, such as payment records if they exist. The 3% figure is only a rough sanity check. Also ask whether the batch job ever creates non-USD orders.
9. **Schedule.** Two weeks is an estimate. For scale, filling all 400 million rows in 5 days needs about 930 rows per second sustained. Measure the safe rate under live load.

## Decision for the team

Approve B's direction now, along with the Finance hold, the rehearsal and the data profile. Do not approve the production schema change until checks 1–6 pass.

A near-instant `ALTER` would not rescue A, because its values would still be wrong. If any step of B blocks writes for longer than the service can accept, change that step's method rather than falling back to A. If `NOT NULL` cannot be enforced within the availability and lag limits, keep the column nullable, alert on NULLs and plan the constraint separately.
