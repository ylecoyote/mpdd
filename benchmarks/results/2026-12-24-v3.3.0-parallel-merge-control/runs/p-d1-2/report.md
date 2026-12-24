# Adding `orders.currency`: recommendation

## Verdict

**Take Proposal B's direction, but not as written. Do not run Proposal A.**

This is a requirements and static review. Nothing was executed, and no engine behaviour is assumed. Neither proposal has a measured duration or locking profile, so neither is ready to run today.

## Why not A

1. **It writes wrong data.** `DEFAULT 'USD'` with `NOT NULL` labels every existing row USD, including the pilot orders (about 3%, roughly 12 million if that share holds across the table). A has no backfill. Finance reads the column as soon as it exists, so the reports would be wrong with no NULL or error to show it.
2. **It keeps writing wrong data.** Old application instances and the nightly batch job omit the column, so any non-USD order they insert is also stored as USD.
3. **The window barely fits the budget.** 43.2 minutes minus 12 used leaves about 31. A 30-minute window leaves about 1 minute if it counts against availability. The statement's duration is unknown, and it is also unstated whether the 20-minute rolling deploy fits inside the window.
4. **The rollback is not safe.** Dropping the column fails any deployed code that uses it, so code must be reverted first (another mixed-version period). It discards currency values held only in the column, and the drop is itself an unmeasured schema change.

A faster engine would not fix points 1 and 2.

## What B still gets wrong

| Gap | Consequence |
|---|---|
| Finance reads the column while it is partly NULL | Missing values, or pilot orders treated as USD if a report fills NULLs |
| Backfill "from `metadata`" has no mapping rule | Two key spellings, and rows with no key, both keys, conflicting or invalid values, are undefined |
| The batch job is not mentioned | Its inserts leave NULLs, then **fail** once `NOT NULL` is added |
| Backfill timing against the rolling deploy is not stated | Old instances can insert NULLs behind the backfill |
| No read fallback | New code can see NULL on old rows and on rows written by old instances |
| `NOT NULL` is treated as a cheap last step | It may scan or block a 400-million-row table |
| "Revert that stage" | Reverting stages out of order breaks things. Removing the writing code while `NOT NULL` is in place makes inserts fail |

## Recommended rollout

Each stage starts only when the previous exit condition is met.

| Stage | Action | Exit condition | Rollback |
|---|---|---|---|
| 0 | Complete the checks below | All answered and rehearsed | Nothing to undo |
| 1 | Add `currency CHAR(3)`, nullable, **no default** | Column visible on primary and both replicas | Leave the unused column in place |
| 2 | Deploy code that writes the column **and keeps writing `metadata`**. Reads use the column, else the normalized `metadata` value, else the agreed USD rule | All instances on the new version; new rows have correct values | Revert the code; the column stays |
| 3 | Batch job owner supplies `currency` explicitly | At least one real nightly run verified | Revert their SQL (only before stage 6) |
| 4 | Backfill in small batches by primary key, only where `currency IS NULL`, resumable and throttled | No NULLs except listed exceptions | Stop the job. To redo values, use a corrected rerun based on `metadata` |
| 5 | Reconcile and resolve exceptions | Zero NULLs, zero mismatches with `metadata`, pilot totals agreed with Finance, clean across several nightly runs | Nothing to undo |
| 6 | Enforce `NOT NULL` by the method proven in rehearsal | Constraint active | Drop the constraint first, before reverting any writer |

Rules that hold across stages:

- **Finance does not use `orders.currency` until stage 5 passes.** If Finance cannot hold its reports back, give the column a name they do not already read.
- **Never default an unclear row to USD.** Leave it NULL and report it. A permanent `DEFAULT 'USD'` would hide the same error A creates.
- **Use one normalization rule** for both key spellings, shared by the application and the backfill.
- **Start the backfill only after old instances are gone.** Sweep for NULLs again before stage 6.
- **Throttle on replica lag** well below the alarm (for example, pause at 10 seconds; tune in rehearsal).

## What must be known or checked first

**Data and ownership**

1. Is every non-pilot order USD? Is the pilot one currency or several?
2. What are the exact two key spellings, value formats and precedence when they conflict? Profile the real data for missing, invalid and conflicting values.
3. Is there a signal outside `metadata` that identifies pilot orders? Without one, a pilot order with a missing key cannot be told apart from a USD order.
4. Can an order's currency change after insert? If so, old-version updates during the deploy can make the column stale.
5. Which code paths read or write orders, including both `metadata` paths and any other direct SQL writers?
6. Will Finance wait for stage 5, and will the batch job owner commit to a date? These are go/no-go.

**Engine and operations**

7. What are the engine and version?
8. On a production-sized copy with replicas and concurrent writes, measure for stages 1, 4 and 6 (and any constraint removal): duration, locks and blocked writes, replica lag, and disk and transaction log growth.
9. Can each schema statement be given a lock or statement timeout and be cancelled safely? A short statement can still stall writes while waiting for a lock.
10. Does the backfill rate fit the schedule? Finishing 400 million rows in 14 days of continuous running needs about 330 rows per second. Less running time needs a higher rate.
11. Does announced maintenance count against the 99.9% target? Set an abort threshold for every schema step within the roughly 31 minutes left this month, keeping a reserve. A new month's budget does not remove the need for the threshold.

## What would change the plan

- **Test results** may change how stages 1 and 6 are carried out, or show that one needs its own window. If `NOT NULL` cannot be enforced safely, keep the column nullable while you find a method, and monitor for NULLs.
- **The schedule** should follow the exit conditions. "About two weeks" is an estimate until the backfill rate and the batch job change are confirmed.
