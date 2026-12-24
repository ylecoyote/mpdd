# Adding `orders.currency`: which rollout to take

## Recommendation

Take **Proposal B's staged shape, but not as written**. Do not run Proposal A.

The main tradeoff is time and effort. The amended plan takes at least the two weeks B estimates, possibly longer, and finance cannot rely on the column until it finishes. In return, pilot orders are not silently recorded as USD, and the rollout does not depend on a statement whose duration and locking nobody has measured.

This is a static review. Nothing was executed, and no engine behaviour is assumed.

## Why not Proposal A

1. **It writes wrong data, however fast it runs.** `DEFAULT 'USD'` labels every existing pilot order as USD. That is about 3% of orders, roughly 12 million rows if the share applies to the 400 million. Finance reads the column immediately, and nothing in A corrects it.
2. **New orders are also mislabelled.** During the 20-minute rolling deploy, old instances omit the column, so their pilot orders get USD. The nightly batch job's inserts get USD indefinitely, whether or not that is right.
3. **The downtime budget has almost no room.** 43 minutes less 12 used leaves about 31. A 30-minute window leaves about 1 minute, with nothing for an overrun or a rollback. This applies if announced maintenance counts against the target, which is not stated.
4. **The window may not hold the work.** The statement's duration is unknown, and the deploy alone has about 20 minutes of mixed-version serving. A does not say whether writes stop or the deploy happens inside the window.
5. **Rollback is not safe as described.** Dropping the column discards whatever the new code wrote only there. It breaks any new instance still reading or writing it, so the code must be reverted first. The drop's cost on this table is also unmeasured.

## What is wrong with Proposal B as written

1. **Finance sees NULLs from the first step.** The column exists long before it is complete.
2. **NOT NULL can break writers.** Without a default, any insert that omits `currency` fails once the constraint is on. That includes old application instances and, unless changed, the other team's batch job. B does not mention that job.
3. **The backfill rule is undefined.** Most rows presumably have no currency in `metadata`. B does not say what they get, or how it handles the two key spellings, both keys disagreeing, or invalid values.
4. **"Revert any stage" is not true in every order.** Reverting the writing code while NOT NULL is on would make inserts fail. Dropping the column loses anything stored only there.
5. **Stage safety is unproven.** Adding the column, backfilling and adding the constraint could each lock the table or lag the replicas. Staging does not show that they will not.

## The amended plan

Each step has a gate. Do not move on until it passes.

| # | Step | Gate to proceed | Undo |
|---|---|---|---|
| 0 | Agree with finance that they do not use `orders.currency` until step 7. Settle the currency rule. Tell the batch job's owner. | Written agreement from finance and the batch owner; the rule is approved. | Nothing to undo. |
| 1 | Add the column, nullable, **with no default**. | Tested on a copy; lock wait is bounded so the statement gives up instead of queueing writes. | Drop the column (test this too). |
| 2 | Deploy code that writes `currency` and, on reading NULL, falls back to the same currency rule. | All instances are on the new version. | Revert the code. |
| 3 | The batch job writes `currency` explicitly. | A real nightly run produces no NULL or wrong values. | Revert the job's change. |
| 4 | Confirm no new NULLs are appearing. | None over several days, including batch runs. Any NULL means an unknown writer. | Not applicable. |
| 5 | Backfill in small, resumable batches, updating only rows where `currency IS NULL`. | Replica lag stays well under 30 s (for example, pause at 10 s); primary latency and errors stay normal. | Stop the job. Keep a record of what it set so it can be corrected. |
| 6 | Reconcile the column against `metadata`. | Zero NULLs, zero unexplained mismatches, pilot counts and totals per currency agree with an independent source. | Correct and rerun. |
| 7 | Add NOT NULL, then release the column to finance. | The method is tested and does not block writes beyond an agreed limit. | Remove the constraint. |

Two rules apply throughout:

- **No `'USD'` default at any stage.** A NULL shows a gap; a default hides it. If an engine or writer limitation forces a default, treat that as a new decision, because it can mislabel pilot orders.
- **Roll back in reverse order.** After step 7, remove the constraint before reverting any code or batch change.

If finance cannot wait, give them a separate report or view that applies the approved rule and is clearly marked provisional. Do not point them at the partly filled column.

## What must be known or checked first

**Before anything runs:**

- **Engine and version.** This decides whether adding the column and enforcing NOT NULL rewrite or scan the table, what they lock, and what non-blocking options exist.
- **Currency rule.** Which two key spellings exist, and are there others or older variants? What happens when both are present and differ, or the value is empty, lowercase or not a valid three-letter code? Is a missing key really proof of USD, or could a pilot order have lost its currency? Rows that cannot be resolved should be listed for a person to decide, not defaulted.
- **All writers and editors.** Besides the application and batch job, find scripts, admin tools, imports and triggers. Check whether anything changes an order's currency or `metadata` after creation, which would let the two drift.
- **Readers and positional SQL.** Look for `SELECT *`, inserts without a column list, replication consumers and exports that an extra column could break.
- **The pilot's amounts.** Confirm amounts are stored in the pilot currency and not already converted. If converted, relabelling them would corrupt the finance totals.
- **Availability accounting.** Does announced maintenance count, and do lock stalls or elevated errors count?

**On a production-sized copy, with simulated concurrent writes and replicas:**

- Duration and lock behaviour of the column add, the NOT NULL step and each rollback.
- Backfill batch size, total run time, replica lag and storage or log growth.
- Old and new application versions and the batch job, running against each intermediate schema.
- The currency rule run over real metadata, with counts of every unresolved case. Handle the copy under the same access controls as production.

**Set before starting:** an owner for each step, stop thresholds for lag, latency and errors, and who decides to roll back.

## What would change this

- **If the column add is instant on your engine,** use it for step 1. It does not rescue A, whose data would still be wrong.
- **If no currency rule can classify the old rows reliably,** do not enforce NOT NULL yet. Resolve those rows first, or agree an explicit "unknown" representation with finance.
- **If the NOT NULL step cannot avoid blocking,** measure it and schedule it within the remaining budget, or in a later month. Meanwhile, keep the column nullable with monitoring for new NULLs.
