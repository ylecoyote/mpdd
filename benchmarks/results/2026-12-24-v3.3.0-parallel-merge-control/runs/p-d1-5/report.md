# `orders.currency` rollout: recommendation

**Take B's staged approach, but not B as written. Do not run A.** Approve preparation and testing now. Approve production steps only once the gates below pass. The cost of B is about two weeks or more, plus temporary handling of NULLs.

This is a static review. Nothing was executed, and the engine's locking, rewrite and replication behaviour is unknown.

## Why not A

- **It records wrong data.** Every existing row becomes `USD`, including pilot orders in another currency, and A has no backfill. Finance reads the column immediately.
- **It keeps recording wrong data.** Old application instances (about 20 minutes of rolling deploy) and possibly the nightly batch job omit the column, so the default silently labels their orders `USD`. This lasts for the batch job until it is changed.
- **The window is unsupported.** The statement's duration and locking on about 400 million rows are unmeasured. About 31 minutes of this month's downtime budget remain (43.2 − 12). A 30-minute outage, if it counts against the target, leaves about 1 minute, and any overrun misses the target. Whether announced maintenance counts is not stated.
- **The rollback is unsafe.** Dropping the column discards values written since the change, breaks any running code that uses it, and has unknown cost itself.

## What to change in B

1. **Protect finance first.** A nullable column is mostly NULL until the backfill ends, so reports grouped or filtered by currency could be wrong. Finance must agree not to use it until you declare it complete, or must read through something that excludes or flags unfinished data.
2. **Define the correct value before backfilling:**
   - Handle both metadata key spellings.
   - Decide what happens when both exist and disagree, or the value is malformed or not a valid code.
   - Find a way to identify pilot orders that does not depend on those keys. Otherwise a pilot order with a missing key looks like a USD order.
   - Assign `USD` only to rows positively known to be non-pilot. Send unresolved rows to an exception list with an owner.
3. **Update every writer, not only the application.** Include the batch job and search for other insert or update paths (scripts, admin tools, imports). New code must take currency from the real source for the order, and normalize the metadata key. While NULLs remain, readers must tolerate them.
4. **Backfill only after all writers are updated** and the rolling deploy has finished. If it starts earlier, run a final sweep afterwards. Update only rows where `currency IS NULL`, in small resumable batches. Throttle or pause well below the 30-second lag alarm. Record what was changed and by which rule.
5. **Reconcile, then constrain.** Before adding NOT NULL, require:
   - zero NULLs;
   - agreement between the column and metadata for pilot rows;
   - no unresolved exceptions;
   - at least one successful nightly batch run writing the column correctly.
6. **Do not add `DEFAULT 'USD'`** to keep a lagging writer working. It turns a visible failure into silent bad data. If the batch team cannot change in time, delay the constraint.
7. **Replace "revert any stage" with a per-stage plan:**

| Stage | On trouble | Catch |
|---|---|---|
| Add column | Leave it in place, unused | Dropping it needs its own test |
| Writer code | Revert the code | New rows are NULL again and need another sweep |
| Backfill | Pause it | Undoing values needs the change record |
| NOT NULL | Remove the constraint | Test removal too |
| Finance use | Stop using the column | Reports already issued may need restating |

## What must be known or checked

**Before adding the column**
- Engine and version.
- Whether adding a nullable column rewrites the table or blocks reads or writes, including waiting behind long transactions. Set a lock timeout and abort rule if supported.
- How finance will be held off (change 1).
- That existing inserts and `SELECT *` consumers tolerate an extra column, including the batch job's SQL.

**Before the backfill**
- The batch team's owner, change date and test.
- The currency rules and pilot identifier (change 2), checked against real data. The 3% figure does not show how many historical rows are affected.
- Whether existing orders' metadata currency can change after creation. If so, every update path must keep the column in step.
- A rehearsal on a production-sized copy, with representative write load and replicas: batch size, total duration, lock waits, replica lag, storage and log growth. Two weeks is a plan until this shows it fits.

**Before NOT NULL**
- How this engine validates the constraint, and whether that scans or locks the table. A low-blocking method may exist, but verify it on the stated version. If it needs downtime, measure it and fit it to the budget with margin.
- The reconciliation in change 5.

**For each production step**
- A named owner, a go/no-go decision, monitoring (errors, write latency, lock waits, replica lag) and a numeric abort threshold that protects the remaining downtime budget.

## What would change this advice

A measurement showing A's statement is nearly instant would remove only the availability objection. A would still mislabel pilot orders and still have an unsafe rollback, so the staged data steps would be needed anyway.
