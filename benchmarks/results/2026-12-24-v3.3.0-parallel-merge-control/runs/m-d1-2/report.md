# Recommendation: take B's staged approach, but not B as written

**Reject A. Adopt the revised B below, and do not touch production until the starting checks pass.** The main tradeoff is that B takes about two weeks or more, needs work from the batch job's owner and Finance, leaves the data in a mixed state meanwhile, and keeps Finance off the new column until it is reconciled.

This is a static review of the proposals as described. Nothing was run, and the engine and version are unknown.

## Why not A

1. **It records wrong currencies.** `DEFAULT 'USD'` is meant to fill every existing row, including the pilot orders (about 3%, or about 12 million rows if that share holds across the table). Finance reads the column at once, and A has no step that corrects it.
2. **It keeps recording wrong ones.** Old app instances during the rolling deploy, the batch job and any other writer that omits the column would get `USD` with no error. This mislabels any non-USD order they insert.
3. **The downtime risk is unmeasured.** About 31 minutes of budget remain (43 minus 12). If the 30-minute window counts against the 99.9% target, about 1 minute of margin is left. If the 20-minute deploy must also fit in the window, the statement has about 10 minutes. Its duration, locking, replica impact and the cost of cancelling it are all unknown.
4. **Dropping the column is not a safe rollback.** The new app must be reverted first, or its reads and writes fail. Currency held only in the column is lost, and the cost of the drop is also unknown.

A's real advantage is that the default keeps old writers working, which B must replace deliberately. A fast `ALTER` would not rescue A, because the data would still be wrong.

## What B is missing

- **The batch job.** It uses its own SQL, so it would keep writing NULLs and then fail once NOT NULL is enforced.
- **Old instances.** They write NULL during the rolling deploy, so an early backfill can miss rows.
- **A backfill rule.** Nothing covers the two key spellings, conflicts, invalid values or rows with no value.
- **A plan for Finance.** The column is NULL or partly filled until the backfill is done, and reports may silently drop or misgroup rows.
- **A real rollback.** After NOT NULL, reverting the writing code breaks inserts. "Revert that stage" also does not say how to undo a bad backfill.
- **Evidence that any step is safe.** Adding a column or a constraint may lock, scan or rewrite the table on this engine.

## Revised rollout

Each step starts only when the previous gate has passed.

| Step | Action | Gate before moving on |
|---|---|---|
| 1. Prepare | Agree the currency rule with the business. Tell Finance not to use the column until step 6, and name what they use meanwhile. Get a committed date from the batch job's owner. Rehearse every schema step and the backfill. | Starting checks below are answered and abort limits agreed. |
| 2. Add column | Nullable, **no default**, using the method proven in rehearsal. | Present on primary and replicas. Existing app and batch job still insert successfully. |
| 3. Deploy writers | App writes `currency` explicitly, handles both key spellings and keeps writing `metadata` as before. Fix both pilot code paths. Reads tolerate NULL, using the same rule, never a blanket `USD`. The batch job's owner updates its SQL. | Old instances are gone. At least one full run of the updated batch job has passed. No writer produces new NULLs, and new pilot orders carry the right currency. |
| 4. Backfill | Small, resumable, idempotent batches that update only NULL rows. Throttle or pause on replica lag well below 30 seconds (about 10 seconds is a reasonable start) and on primary load, latency or errors. | Exceptions resolved and zero NULLs. |
| 5. Reconcile | Compare counts by currency with `metadata` and any independent pilot records. Sample rows from each write path. Confirm replicas have caught up. | Totals agree. |
| 6. Release to Finance | Let reports use `orders.currency`. | Finance accepts the figures. |
| 7. Enforce NOT NULL | Only after a sustained period with no new NULLs, covering several batch runs, using the rehearsed method. Wait if a version that does not write the column could still be redeployed. | Constraint in force; inserts and replicas healthy. |
| 8. Clean up | Remove the NULL fallback. | |

Two weeks is an estimate. If, for example, the backfill had seven days, it would need to average about 660 rows per second. Measure the achievable rate, and let the gates rather than the calendar control progress.

Where possible, enforce Finance's hold through permissions or the report's release, not only an announcement.

### Currency mapping rule

| Row | Action |
|---|---|
| One recognised key, or both agreeing, with a valid value | Use it, normalised to a three-letter code |
| Keys disagree, or value is invalid or unrecognised | Exception list for a person to resolve |
| Pilot order with no value | Exception list |
| No value, positively identified as non-pilot | `USD`, only once the business confirms all such orders are USD |

A missing key alone does not prove `USD`. A third spelling or a dropped value would otherwise go unnoticed. If pilot orders cannot be identified independently of the two keys, resolve that before backfilling.

### Rollback

| Problem at | Response |
|---|---|
| Column added | Leave it in place. |
| New writers | Revert the app or batch change. `metadata` is still written. Before relying on the column again, recheck rows with a stored value, because old code may have edited their `metadata`, and backfill the new NULLs. |
| Backfill | Stop the job. Keep a record of which rows it set and with which rule version, so only those are corrected. |
| After Finance release | Withdraw the report or access first, then revert. |
| After NOT NULL | Remove the constraint first, then revert any writer. |

Dropping the column is a last resort, taken separately, after every reader and writer has stopped using it.

## What must be known or checked

**Engine and rehearsal**

- The engine and exact version.
- For adding the column, adding NOT NULL, removing it and dropping the column: locks, scans or rewrites, and how each replicates.
- A rehearsal on a production-sized copy with replicas and representative concurrent writes. Measure duration, blocking (including waits behind long transactions), primary load, replica lag, backfill rate, and disk and log growth.
- A tested way to stop each step, with lock timeouts or abort thresholds and a named owner.
- Whether announced maintenance counts against the 99.9% target.

**Data**

- How many rows have each spelling, both, neither, conflicting or invalid values, and any other spelling.
- How pilot orders can be identified, and whether any non-pilot order is not USD.
- Whether stored amounts on pilot orders are in the pilot currency or already converted, and whether current reports add them as USD.
- Whether currency or `metadata` can change after an order is created. If so, the column must be kept in step and re-reconciled.

**Writers, readers and people**

- The batch job's SQL and schedule, whether it can insert non-USD orders, and how it would know the currency.
- All other writers and readers: admin scripts, imports, updates, `INSERT` statements without column lists, `SELECT *` consumers, and replication or reporting feeds.
- Whether Finance can wait, whether they read from a replica, and what they need in the meantime. If they cannot wait, hold the rollout or give them a separate, clearly provisional source.

## Choices that differ from a stricter or simpler ordering

- **Finance is released before NOT NULL, not after.** Correct reports depend on reconciled data and on writers filling the column, both checked by then. Tying the release to the constraint would delay Finance if that step proved difficult. Monitor for NULLs in the meantime.
- **If NOT NULL would block writes for too long, do not fall back to A.** First try a non-blocking or online method suited to the engine and rehearse it. If none works, keep the column nullable, enforce it in the application, monitor for NULLs and plan a window separately. The team must accept that the column is then not yet "required" by the database.
