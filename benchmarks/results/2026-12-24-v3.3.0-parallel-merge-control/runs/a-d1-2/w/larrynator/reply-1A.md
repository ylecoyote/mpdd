# Larrynator, Iteration 1A (independent analysis)

Basis: static review of task.md. Nothing executed. Engine and version unknown (task.md:8).

Invariant under test: **every row in `orders` carries its true currency, at every moment a consumer reads it, and no legitimate writer is rejected.** `NOT NULL` enforces only that a value is present, not that it is true.

## Expanded findings

### l-1: A records pilot orders as USD (suggested P0 against adopting A as written)
- **Anchor:** task.md:18 (`NOT NULL DEFAULT 'USD'`), task.md:21 (no backfill step), task.md:11, task.md:13.
- **Invariant violated:** a stored currency must derive from the order's actual currency. A derives it from a constant.
- **Failure state:** existing pilot rows read `USD` as soon as the statement commits. That is about 12 million rows if the 3% share applies to all 400 million (Assumed; the pilot may be recent, making the count lower). Finance reads them immediately. New pilot orders from old app instances (task.md:10) and from any batch insert that omits the column (task.md:12) also become `USD`, and the default keeps doing this after rollout. A wrong `USD` cannot be told from a right one by looking at the column. Recovery depends on `metadata` still holding the value.
- **Basis:** Observed (statement and facts); the application-level outcome is Inferred. Confidence High. Reachable.

### l-2: B has no writer-coverage gate before `NOT NULL` (P1; must be a gate)
- **Anchor:** task.md:23, task.md:12, task.md:10.
- **Invariant violated:** a constraint may be enforced only after every writer satisfies it. B says "deploy code that writes it", which covers the application, not the other team's batch SQL.
- **Failure state:** (a) the constraint lands while the batch job still omits `currency`, and with no default its nightly inserts are rejected (Inferred; assumes the job does not already supply the column, which it could not before the column existed). (b) Old app instances, or the batch job, insert `NULL` rows behind a backfill that has already passed them, so the constraint step fails or needs another pass. (c) Adding `DEFAULT 'USD'` to silence (a) brings back l-1.
- **Basis:** Inferred. Confidence High. Reachable.

### l-3: The currency derivation rule is not total (P1; must be a gate)
- **Anchor:** task.md:11, task.md:23.
- **Invariant violated:** the backfill must map every row to exactly one justified value or explicitly refuse it.
- **Failure state:** B says "backfill from `metadata`" but states no result for: the second key spelling, both keys present and different, a pilot order with neither key, a malformed or non-ISO value, or `metadata` that does not parse. If "no key means USD" (the only evident way to fill the other ~97%), then a third spelling or a dropped key becomes a silent `USD`. "Two code paths spell differently" establishes at least two spellings, not exactly two.
- **Basis:** Observed (two spellings); the other cases are Assumed possible until the data is profiled. Confidence High that the rule is unspecified, Unknown how many rows are affected.

## Other findings

| alias | finding | basis | conf. | reachability | priority |
|---|---|---|---|---|---|
| l-4 | A's 30-minute window (task.md:15) against 43 minus 12 = about 31 minutes left (task.md:9) leaves about 1 minute if the window counts as downtime. Whether announced maintenance is excluded from the target is not stated. An overrun or a bad deploy breaches it. | Observed arithmetic; counting rule Assumed | High / Unknown | Unknown | P1 |
| l-5 | Statement duration, locking and replica effect are unmeasured (task.md:25) for A's `ALTER`, and also for B's nullable add and its later `NOT NULL` step. That last step may need to check 400M rows while blocking writes. B is not automatically online. | Observed (unmeasured); behaviour Unknown | High | Unknown | P1, gate |
| l-6 | Backfill of up to 400M rows can push replica lag past 30 s (task.md:8) and contend with live writes (task.md:7). It needs lag-driven throttling, resumable and idempotent batches, and updates restricted to `currency IS NULL`. Its duration against "about two weeks" is unknown. | Inferred | Medium | Unknown | P1 |
| l-7 | Finance reads the column as soon as it exists (task.md:13). Under B it is mostly `NULL` for days, so grouped or filtered reports can omit or mis-bucket money. | Inferred | Medium (report SQL unseen) | Likely | P1, gate |
| l-8 | A's rollback (task.md:21) is incomplete: dropping the column under the deployed new version would break its reads and writes, so code must be reverted first. It also discards currencies recorded only in the column, and any finance dependence on it. | Inferred | High | Reachable on rollback | P1 |
| l-9 | "Revert that stage" (task.md:23) is safe only in reverse order. Reverting the writer code after `NOT NULL` makes old code's inserts fail, so the constraint must be removed first. Reverting a backfill has no stated meaning. | Inferred | High | Reachable on rollback | P1 |
| l-10 | A does not say writes stop during the window, though writes arrive at all hours (task.md:7). The batch job may run inside it (task.md:12). A then has a 20-minute mixed-version period after the schema change (task.md:10). | Inferred | Medium | Unknown | P2 |
| l-11 | If anything updates an order's currency after it is backfilled (by old code editing only `metadata`), column and `metadata` diverge. A reconciliation check before enforcement would catch this. | Assumed | Low | Unknown | P2 |
| l-12 | `CHAR(3)` accepts any three characters or fewer. Nothing in either proposal validates the code against an allowed list. | Inferred | Medium | Unknown | P2 |

## Remediation principle check (for the changed B below)
- **First Principles:** the requirement is a true currency, not merely a non-null one. A default compensates for writers that do not know the currency and hides them. Removing the default makes them visible.
- **SRP:** each order writer owns supplying the currency; the database owns rejecting absence. `metadata` is a migration source only and should stop being an authority once the column is enforced.
- **DRY:** the currency key is already defined inconsistently in two code paths (task.md:11). Put the derivation in one shared, tested rule used by app writes and backfill. The batch job needs the same rule or an explicit currency of its own.
- Added coordination (a temporary nullable state, a backfill job) is justified by 400M live rows. Removal condition: constraint enforced and backfill code deleted.

## Position: changed B. Do not run A.
1. Add the column nullable with **no default**, after measuring that step.
2. Deploy all app writers using one derivation rule. The batch team changes its SQL.
3. Confirm no new `NULL` rows over at least one batch run after the rolling deploy completes.
4. Backfill in throttled batches. Ambiguous or unrecognised rows are listed and resolved by a person, never defaulted.
5. Reconcile: zero `NULL`; per-currency counts checked against a source independent of the backfill rule.
6. Enforce `NOT NULL` by the method measured as acceptable.
7. Finance switches to the column only after 5 (or is told explicitly to treat `NULL` as not yet known until then).

## Must be known or checked first
1. Engine and version; timed rehearsal of each DDL step and the backfill on a production-sized copy with concurrent writes and replicas, measuring lock time and lag.
2. Full inventory of writers and updaters of `orders`, including the batch job, with its owner's committed change date.
3. Profile of `metadata`: all key spellings and values, conflicts, and pilot orders with no key. An independent way to identify pilot orders.
4. What non-pilot orders' currency is (confirm it is `USD` in every case).
5. What finance reports do with `NULL`, and whether finance can wait.
6. Pass/fail limits for lock duration and lag, with abort and reverse-order rollback steps.
7. Whether announced maintenance counts against the 99.9% target (matters if step 6 needs a window).
