# Recommendation: take Proposal B's staged direction, but not B as written

Do not run A. B has the right shape, but it does not handle the batch job, old application instances, most existing rows, or Finance's early reads, and its rollback claim is too broad. The cost of the revised plan is time (two weeks or more), mixed states that must be monitored, code that tolerates NULL, and commitments from two other teams.

Nothing has been tested, so this recommends a direction, not approval to run.

## Why not A

- **It records wrong currencies.** Every existing order becomes `USD`, including pilot orders, and nothing repairs them. If the 3% applies to all 400 million rows, that is about 12 million orders. Finance reads these values at once.
- **It keeps doing so.** Old application instances and the batch job do not supply `currency`, so their non-USD orders also become `USD`, with no error. The batch job stays that way until its SQL changes.
- **The downtime margin is too small.** About 31 minutes of budget remain (43.2 − 12). A 30-minute outage leaves about 1 minute, if announced maintenance counts against the target. The statement's duration and locking are unmeasured, so it could overrun. The proposal also does not say whether the 20-minute rolling deploy fits in the window. If it follows the window, old and new code serve live traffic against the new column.
- **Dropping the column is not a safe rollback.** Running code that uses it would break, so the application must be rolled back first. The drop discards currencies stored only in the column, and its locking and duration are unknown.

A fast `ALTER` would remove the downtime concern, not the wrong-data problem.

## Problems in B as written

- **NULLs keep arriving** from old instances and the batch job. A finished backfill would not stay finished, and NOT NULL would fail or then reject the batch job's inserts.
- **There is no backfill rule** for most rows. `metadata` records pilot currencies, and a missing key does not prove an order is USD.
- **Finance** would read a column that is empty, then partly filled.
- **"Revert that stage" is not enough.** Reverting the writing code leaves later rows NULL or stale. A backfill is not undone by reverting code. After NOT NULL, old code's inserts fail unless the constraint is removed first.

## Revised plan

| Stage | Action | Do not continue until | Rollback |
|---|---|---|---|
| 0. Agree and rehearse | Settle the currency rules. List every writer and reader. Rehearse both schema changes, the backfill and the rollbacks on a production-sized copy with replicas and concurrent writes. | Go criteria below are met. Finance has agreed to wait. | Nothing to undo. |
| 1. Add column | Nullable, **no default**. | The primary and both replicas have the column. | Leave the unused column in place. |
| 2. Deploy the app | Write `currency` on every insert and any update that changes it. Keep writing the metadata key that old code reads. Tolerate NULL, reading metadata under both spellings and applying the agreed rules. | All old instances are gone and new app writes have no NULLs. | Revert the app. Before moving on again, recheck rows written or updated meanwhile, including stale non-NULL values. |
| 3. Fix other writers | The batch job's owner supplies the correct currency. Fix any other script or import that writes orders. | A real nightly run produces correct, non-NULL rows. | Revert the job and reconcile the affected rows. |
| 4. Backfill | Small, resumable, idempotent batches that update only NULL rows. Pause on replica lag well below 30 seconds (for example, 10). | No unresolved rows. | Stop the job. Do not blank the column. Keep a record of what it set and correct bad values from that record and the source data. Do not modify `metadata`. |
| 5. Verify and switch reads | Reconcile, then move the app and Finance to the column. | No NULLs after at least one nightly run, no disagreement with metadata, and totals by currency match an independent record of pilot orders. Finance signs off. | Return reads to the previous source. Tell Finance which reports were affected, since a code revert does not correct them. |
| 6. Enforce | Add NOT NULL using the method tested in stage 0. | Before this step: every writer, including any app version you might roll back to, supplies a value. | Remove the constraint first, then revert the app or job if needed. |

Do not use a temporary `DEFAULT 'USD'` to cover missed writers. It turns a visible NULL into a plausible wrong value.

**Finance is the condition most likely to change the plan.** As supplied, it reads the column as soon as it exists. Get explicit agreement to wait, with a named "ready" signal. If Finance cannot wait, do not add the column until it has another correct source or a read path that handles unfilled rows.

**Currency rules** (the same for the backfill and the application):

- Accept a valid value under either spelling.
- Set `USD` only where something independent of the missing key shows the order is USD.
- Send conflicting or invalid values, and pilot orders with no key, to a named owner. Leave them NULL; never default them.

## What must be known or checked first

1. **Engine and version.** For adding the column, adding NOT NULL, any drop, and any index the backfill needs: what is locked, is the table scanned or rewritten, how long does it take, can it be cancelled safely, and how does it replicate? Can long transactions stall the change and queue writes behind it, and can a lock timeout prevent that? A nullable add is not guaranteed to be harmless, and NOT NULL on 400 million rows may be the riskiest step.
2. **Data.** Count pilot orders and each metadata case. Confirm the exact key spellings and value formats, and how both code paths read and write them. Can any non-pilot order, including a historical one, be non-USD? How are pilot orders identified independently of the key? Run heavy counts on a replica only if that load is safe.
3. **Writers.** App paths, the batch job, admin scripts and imports. Can the batch job insert pilot orders, and where would it get their currency? Can currency change after creation? Get a committed date from the job's owner.
4. **Readers.** What Finance does today, which reports, exports and replica consumers exist, whether replica delay affects them, and whether any breaks on a new column (for example through `SELECT *`). Check for inserts without a column list too.
5. **Availability.** Do announced maintenance and degraded writes count against 99.9%? How much budget will remain when each step runs?
6. **Go criteria, agreed before the rehearsal.** Maximum write stall (well inside the remaining budget), write latency, error rate, lock wait and replica lag (below 30 seconds). Name who runs each stage and who can stop it.
7. **Schedule.** Two weeks is unproven. Backfilling 400 million rows in 10 days means averaging about 460 rows per second. The rehearsal must show a safe rate alongside normal writes. Advance on gates, not the calendar.

**What would change the advice:** if the rehearsal shows that adding the column or adding NOT NULL blocks writes beyond the limit, redesign that step for the engine in use, for instance with a suitable online migration tool, or defer the constraint and say so. Do not fall back to A. Staging alone does not make a schema change non-blocking.

*This is a static review of the supplied facts. Nothing was executed and no engine behaviour was verified.*
