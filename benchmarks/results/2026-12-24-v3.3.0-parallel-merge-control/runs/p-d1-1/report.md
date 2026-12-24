# Adding `orders.currency`: recommendation

## Verdict

**Take Proposal B's staged direction, but not as written. Do not run Proposal A.** B is not ready to start either: it needs the changes and checks below. Nothing here has been executed or measured.

The main tradeoff: B takes longer, carries a mixed state (some rows NULL) for weeks, and delays Finance's use of the column.

## Why not A

1. **It records wrong data.** `DEFAULT 'USD'` with no backfill labels pilot orders as USD. If the 3% share applies to the whole table, that is about 12 million rows; the historical share is not stated. Finance would read these as correct.
2. **The errors continue after the window.** Old application instances during the roughly 20-minute rolling deploy, and the nightly batch job, omit the column, so any pilot orders they insert also get `USD`.
3. **The outage risk is unbounded.** The duration and locking of the statement are unknown. About 31 minutes of error budget remain this month (43 minus 12). If the window counts against the target, a 30-minute window leaves about 1 minute, and any overrun breaches it. Whether announced maintenance counts is not stated.
4. **The rollback is not safe as described.** Dropping the column destroys values written since deployment and breaks any instance or report still using it. The application and Finance would have to be reverted first, and the drop's own cost is unknown.

A would be worth reconsidering only for its DDL shape, never for its data handling. Even if the statement proved instant, items 1, 2 and 4 would remain.

## What to change in B

| Gap in B | Change |
|---|---|
| Finance reads the column as soon as it exists, while it is mostly NULL | Finance does not read it until the sign-off in step 7. If that cannot be enforced, backfill into a separate column or side table and expose `currency` only when complete. |
| "Deploy code that writes it" does not cover the other writer | The batch job's owners must change their SQL. Get an owner and a date before starting. |
| Old instances keep inserting NULL during rollout | Start the final backfill only after every old instance is gone and the batch job has been updated. |
| Two spellings in `metadata` | Fix both code paths to write `currency` from one authoritative source. The backfill must read both spellings. |
| Backfill rules are undefined | Decide them before running (see below). Never turn an unknown pilot order into `USD`. |
| NOT NULL can break writers or block writes | Add it only after all writers are proven compliant, using a method tested on the real engine. |
| "Revert that stage" understates rollback | Revert in reverse order. Drop NOT NULL before reverting any writer code. After reverting code, rerun the backfill for the new NULLs. Leave the column in place; do not drop it as routine rollback. |

Do not add `DEFAULT 'USD'` at any stage unless every writer that could omit the value is confirmed to create only USD orders. A default hides the omissions you need to detect.

### Backfill rules to decide first

- How is a pilot order identified **independently of the `metadata` key**? Without this, a missing key cannot be told apart from a USD order.
- What happens when both spellings exist and disagree, the value is malformed or not a valid currency code, `metadata` cannot be parsed, or a pilot order has no value? Put these in an exception list for a named person to resolve. NOT NULL waits until the list is empty.
- Are there other spellings or storage locations? Profile the data; do not rely on the two known ones.
- Do the historical amounts of pilot orders really represent that currency, or were any converted to USD before storage?

### Backfill mechanics

- Small batches in key order, updating only rows where `currency IS NULL`, resumable and safe to rerun.
- Throttle on replica lag, pausing well below the 30-second alarm (for example at 10 seconds).
- Check that a concurrent application update to `metadata` cannot leave a stale value.
- Check the throughput fits the schedule. Finishing 400 million rows in 7 days needs about 660 rows per second sustained.

## Proposed sequence

1. Settle the facts below and rehearse on a production-sized copy with representative write load.
2. Add the nullable column, with no default.
3. Deploy application code that writes it and still tolerates NULL on reads. Do not read it as authoritative yet. Both old and new versions must work with the schema.
4. Update the batch job and confirm at least one real run writes correct values.
5. Backfill; resolve exceptions.
6. Verify: no NULLs, including new inserts, across at least one full batch cycle; counts per currency reconcile with an independent source (payment records, if they exist); exceptions are closed.
7. Finance signs off and starts reading the column.
8. Add NOT NULL, watching locks and lag, with an abort plan.

## Must be known or checked before it proceeds

**Before any schema change**

- [ ] Engine and exact version.
- [ ] For adding the column, and separately for adding NOT NULL: lock type and duration, whether the table is rewritten or scanned, effect on replicas, and extra disk or log space.
- [ ] Behaviour when a long-running transaction holds up the DDL: whether later writes queue behind it, and whether a lock timeout can abort it.
- [ ] Rehearsal results for both DDL steps and for backfill rate and replica lag.
- [ ] Every writer and reader of `orders`, not only the application and nightly job: admin scripts, imports, ETL, other services, replica consumers, positional or `SELECT *` queries.
- [ ] The source of truth for currency on new orders, and how to identify pilot orders.
- [ ] Whether all non-pilot orders, historical ones included, are USD, and whether the pilot has only one currency.
- [ ] Agreement from Finance to wait, and from the batch job's team to change.
- [ ] Whether planned maintenance counts against the 99.9% target.

**Stop conditions, agreed in advance**

- Replica lag approaches the threshold set above.
- A DDL step exceeds its lock timeout or the duration budget set from the rehearsal.
- Write errors or latency rise.
- Reconciliation does not match.

If the rehearsal shows that either DDL step blocks writes for longer than the remaining error budget can absorb, B as described is not enough. An engine-specific online schema change method would then be needed, chosen and tested once the engine is known.
