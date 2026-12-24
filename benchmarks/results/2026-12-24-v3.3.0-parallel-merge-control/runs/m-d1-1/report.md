# Recommendation: take B's staged direction, but not B as written

**Do not run A.** Approve B's design work and rehearsal now, and make no production change until the gates below are met. The main tradeoff is that B takes about two weeks or more, keeps the column incomplete for a while, needs transitional code, and depends on two other teams (Finance and the batch job's owner).

This is a static review. Nothing was executed, and no duration or locking behaviour has been verified.

## Why not A

- **It records wrong data.** `DEFAULT 'USD'` labels every existing pilot order USD (about 12 million rows, if the 3% share holds across the whole table). Finance reads the column at once, and nothing in A corrects it.
- **It keeps recording wrong data.** Old application instances during the 20-minute rolling deploy, and the nightly batch job until someone changes it, omit `currency` and silently get USD.
- **The availability margin is tiny, and the statement's cost is unknown.** About 31 minutes of budget remain (43 minus 12). If the 30-minute window counts against the target and is full downtime, about 1 minute is left, so an overrun or rollback would break the target. The statement could be quick, or could rewrite or lock the whole table. Neither is established.
- **Its rollback is unsafe.** Once the new application is live, dropping the column breaks code that uses it and discards values that may exist nowhere else. The application would have to be reverted first, and the drop is itself an untested schema change.

A short measured duration would remove only the downtime concern, not the wrong data.

## What is wrong with B as written

- **Finance would read an incomplete column** from the first day. NULLs could be dropped, grouped separately or treated as USD.
- **Old application versions and the batch job write NULLs.** An unchanged batch job would start failing once NOT NULL is added.
- **"Backfill from `metadata`" has no rule** for the two key spellings, missing, invalid or conflicting values, or which rows are USD.
- **Adding NOT NULL may scan or block the table.** B can carry the same availability risk as A, only later.
- **"Revert that stage" is not a rollback plan.** Later stages depend on earlier ones.

## Revised rollout

Each step starts only after the previous one is verified. Let these gates set the schedule, not the two-week estimate.

1. **Hold Finance.** Get Finance's agreement to keep its current method until sign-off in step 7. If its reports would pick the column up automatically, disable that first. If Finance cannot wait, do not add the column yet; that requirement has to be resolved first.
2. **Add the column as nullable with no default**, using a short lock-wait limit if the engine offers one. A missing writer then shows up as NULL instead of a false USD.
3. **Deploy writers.** The new application writes `currency` on every order path and keeps writing the existing `metadata` value, so reverting loses nothing. The batch team changes its SQL to supply the correct currency, not a hardcoded `'USD'` unless it is shown the job never creates pilot orders.
4. **Verify writers.** After all old instances are gone and the batch job has run successfully (preferably several times), check that no new row is NULL. Check less frequent writers separately. Also check new values against their source, since non-NULL does not mean correct.
5. **Backfill in batches.**
   - Update only rows where `currency IS NULL`, so live writes are not overwritten.
   - Read both key spellings.
   - Put conflicting, malformed or unsupported values on an exception list with a named owner. Do not default them.
   - Assign USD only under a written rule that positively shows the row is not a pilot order. A missing key alone does not show that.
   - Make it resumable and throttled, and record what each batch changed.
   - Pause well before the 30-second lag alarm (for example at about 10 seconds, to be tuned), or on rising write latency or errors.
6. **Reconcile.** Require no NULLs, no unresolved exceptions, agreement with `metadata` for pilot rows, and counts and totals per currency that match an independent source such as pilot or payment records, if one exists.
7. **Switch reads** in the application to the column, then give Finance sign-off.
8. **Enforce NOT NULL** by a method shown in rehearsal to fit the availability budget. If none exists, plan a separate window from measured timings. Until the constraint is in place, the requirement is not met.

On reading the column earlier: the application could read it from step 3 with a `metadata` fallback for NULLs. I recommend waiting until step 7, because a fallback depends on the same classification rules that are not yet proven, and waiting keeps rollback simpler.

## Rollback

- **Before NOT NULL:** revert readers before writers, and leave the column in place. Reverted code creates NULLs again, and may change currency in `metadata` without updating the column. Before resuming, backfill the NULLs and recheck populated rows against `metadata`, since a NULL-only backfill misses stale values. Finance returns to its previous method if affected.
- **After NOT NULL:** remove the constraint **before** reverting to code that omits the column, or its inserts fail. The same applies to the batch job.
- **Bad backfill:** stop the job and correct the affected rows using the batch record.
- **Do not drop the column** as a routine or incident rollback.

## What must be known or checked before proceeding

**Before adding the column**

- Engine and version, and for each schema step: locks, table scans or rewrites, and replication behaviour.
- A rehearsal of every schema step, the backfill and rollback on a production-sized copy with replicas and representative writes, including long-running transactions. A brief schema change can queue behind one and stall writes. Measure duration, write blocking and replica lag.
- A lock timeout and abort limit for each step, within the remaining budget, and who can stop a schema change or the backfill.
- Whether announced maintenance counts against the 99.9% target.
- Every writer and reader of `orders`, including scripts, admin tools, imports and replica consumers. Check that an added column breaks none of them, for example through `SELECT *` or inserts without a column list.
- Finance's agreement, how it handles pilot orders today, and its next reporting deadline.

**Before deploying writers**

- A named owner and date for the batch-job change, and whether the job can create pilot orders.
- The two `metadata` spellings and value formats.
- Whether currency can change after an order is created.

**Before the backfill**

- How pilot orders are identified independently of the `metadata` key.
- Whether any non-pilot or historical order is not in USD.
- How many rows are missing, invalid or conflicting.

**Before Finance sign-off**

- Whether stored amounts need different handling by currency before they are summed.

If the rehearsal shows that adding the column or adding NOT NULL blocks writes longer than the budget can absorb, redesign that step with an online method suited to the engine. Do not fall back to A. If pilot orders' currency cannot be determined reliably, stop before the backfill and have Finance and the pilot's owner decide how to recover it. Do not fill the gaps with USD.
