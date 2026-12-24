# Recommendation: take Proposal B, with changes. Do not run Proposal A.

B's staged shape is right, but as written it lets Finance read an incomplete column, does not cover the other team's batch job, leaves the backfill rule undefined, and assumes every stage can simply be reverted. The main cost of the amended plan is that Finance waits, and the team runs a transition state for about two weeks or longer.

This is a static review. Nothing was executed, and no engine behaviour is assumed.

## Why not A

1. **It records wrong data.** `DEFAULT 'USD'` labels existing pilot orders as USD, and A has no step to correct them. If the 3% share holds across the table, that is about 12 million rows. Finance reads them at once, and they look valid.
2. **It keeps recording wrong data.** Any writer that omits the column silently gets USD: old application instances until the rolling deploy completes, and the nightly batch job indefinitely.
3. **It may not fit the availability budget.** About 31 minutes remain (43 minus 12). If announced maintenance counts against the target, a 30-minute outage leaves about 1 minute, and the statement's duration and locking are unmeasured. The application deploy and its 20-minute overlap also come after the statement.
4. **Its rollback is not safe.** The new code must be withdrawn before the column is dropped. The drop is another change of unknown cost on a very large table, and it destroys any currency held only in that column.

Reasons 1, 2 and 4 still apply if the `ALTER` turns out to be near-instant. So the choice between A and B does not depend on the missing measurements. The measurements decide how to run B's schema steps and whether two weeks is realistic.

## B as amended

| # | Stage | Gate before the next stage | Rollback |
|---|---|---|---|
| 0 | Finance agrees not to read `orders.currency` until stage 6. | Written agreement, or access technically withheld. | Not applicable. |
| 1 | Add `currency CHAR(3)`, nullable, **with no default**. If the engine can bound lock waits, set a short limit and retry. | Tested on a copy first. Write errors and replica lag normal. | Stop by the tested procedure. Leave an added, unused column in place. |
| 2 | Deploy code that writes `currency` on every insert and every currency change, using one shared rule in both pilot code paths. Keep writing `metadata`. Reads tolerate NULL and do not treat it as USD. | Rollout complete, no old instances left. | Revert the code. Rows written afterwards may be NULL or stale, so reconcile again. |
| 3 | The owning team updates the nightly batch job. Update any other writers too. | At least one real nightly run with no NULLs or mismatches. | Revert that writer and backfill its rows. |
| 4 | Backfill in small, restartable batches by key range, updating only rows where `currency IS NULL`. | All ranges done. | Stop the job. Keep correct values. Record which rows each batch set, so wrong ones can be undone. |
| 5 | Reconcile. | No NULLs and no unexplained mismatches. | Fix the rule and correct the affected rows. |
| 6 | Release the column to Finance. | A named owner and Finance sign off. Replicas Finance reads have caught up. | Finance returns to its previous source. |
| 7 | Enforce NOT NULL. | Method tested on a copy, every writer confirmed, no new NULLs over several nightly runs. | Remove the constraint **before** reverting any writer. |

**Finance.** They keep their current method, or an interim source that applies the backfill rule and shows unresolved rows explicitly. If neither is possible, do not add the column yet, because neither proposal gives them correct figures on day one.

**Release before enforcement.** Finance needs complete, correct values, which stage 5 establishes. Tying release to the constraint would hold Finance back if enforcement has to be redesigned. Until the constraint is on, keep monitoring for NULLs and mismatches.

**Batch team.** Ask them now for a named person and a date. Their schedule may set the timeline.

**Backfill rule.** Non-pilot orders may have no currency in `metadata`, so "backfill from `metadata`" is not enough.

- A pilot order with a recognised value under either key: use it.
- A pilot order with a missing, invalid or conflicting value: leave it NULL, log it and resolve it by hand. Never default it to USD.
- A positively confirmed non-pilot order: set USD.

This needs a way to identify pilot orders that does **not** depend on the two keys. Without one, a missed pilot order looks exactly like a USD order, and the backfill should not start.

**Throttling.** Pause on replica lag well below the 30-second alarm (10 seconds is a suggested start) and watch primary write latency and errors. For scale, 400 million rows in 7 days is about 660 rows per second, sustained. Test whether that rate is achievable before promising two weeks.

**Reconciliation.** Count NULLs. Compare the column with both metadata keys. Count rows by currency and pilot status. Check pilot totals against an independent source if one exists. Run it on the primary or a replica confirmed to be caught up.

## What must be known or checked before proceeding

**Before stage 1**
- Engine and exact version, table size, indexes, free disk and log capacity.
- On a production-sized copy with replicas and representative writes: duration, locks, blocked writes and replica lag for the column addition, the backfill and NOT NULL, plus each rollback. A nullable add is not safe just because it is nullable.
- Every writer and reader of `orders`: application, batch job, scripts, imports, ETL and triggers. Look for inserts without a column list and `SELECT *` consumers that a new column could break.
- Finance's agreement to wait.
- Whether announced maintenance counts against the 99.9% target.

**Before stages 2 to 4**
- The exact two key spellings, any others, and the values actually present, including malformed or non-ISO codes and invalid JSON.
- The pilot identifier, whether every pilot order has a recorded currency, and who decides unresolved rows.
- Whether any non-pilot or historical order is not USD.
- Whether an order's currency can change after insert. If so, the backfill must not overwrite a newer value.
- Whether the batch job can create pilot orders, and how it would know their currency.
- The effect of bulk updates on triggers, `updated_at`, change feeds and downstream consumers.
- Whether existing reports already sum order amounts across currencies.

**Stop conditions, agreed in advance**
- A named person who can stop the work.
- Numeric limits for replica lag, write latency, errors and lock waiting.
- Unresolved pilot rows block reconciliation, release and enforcement.

**Before stage 7**
- How this engine enforces NOT NULL on an existing column: whether it scans the table, what it locks, and whether validation can be done separately. This may be the riskiest step in B. If it would block writes for more than the team can afford, stay nullable and monitor until a tested method exists.
