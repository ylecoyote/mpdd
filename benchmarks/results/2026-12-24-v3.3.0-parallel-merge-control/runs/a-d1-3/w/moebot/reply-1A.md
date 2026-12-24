# Moebot, phase 1A (independent analysis)

Basis: task.md only. Hybrid anchoring. Static and requirements review; nothing executed; implementation unverified.

## Recommended direction
Do not take A. Take B's staged shape, but not as written: it is not ready to start its write, backfill or constraint stages until the gates below are answered.

## Expanded findings

### M-1. A stores wrong currency as if it were fact (P0, Observed + Inferred, confidence High)
- Anchor: task.md:11 (about 3% are not the default; currency is only in `metadata`), task.md:13 (Finance reads at once), task.md:18-21.
- Failure: the statement declares `DEFAULT 'USD'` for a NOT NULL column (task.md:18), so existing rows read `USD`, including about 12 million pilot rows (3% of 400 million, assuming the order share holds across the table). A contains no backfill step (task.md:15-21). Old app instances (task.md:10) and the batch job (task.md:12), if they omit the column, keep getting `USD` after the window, with no error.
- Blast radius: Finance reports are wrong from the first read, and a wrong `USD` cannot be told from a true one by looking at the column. "Drop the column" removes the label, not reports already issued.

### M-2. B as written has writers that yield NULL, then fail at NOT NULL (P0 for B's constraint step, Inferred, confidence High that the path must be closed; reachability of each writer unconfirmed)
- Anchor: task.md:12 (another team's own SQL), task.md:10 (mixed versions), task.md:23 (B's steps name only "code that writes it").
- Failure: B changes the application but not the batch job. Before the constraint, its inserts leave NULL after the backfill has passed them. After the constraint, assuming no default, its nightly insert fails at night, on another team's pager. A rollback of the app to the pre-write version after the constraint fails every order insert.
- Blast radius: lost or delayed batch orders, or a full write outage against a budget of about 31 minutes (task.md:9).
- Consequence for rollback: "revert that stage" (task.md:23) is safe only in reverse order. The constraint must come off before the code is reverted. Reverting a backfill has no defined meaning once live writes are mixed in.

### M-3. The currency derivation rule has no single owner, and the source data is unprofiled (P1, Observed spelling split; Inferred consequence, confidence High)
- Anchor: task.md:11 (two code paths, two spellings), task.md:23.
- Failure: a backfill that reads one spelling leaves NULLs, or, with a `USD` fallback, repeats M-1. Unstated: whether non-pilot rows are all USD, whether the pilot is one currency, what to do with both keys present and disagreeing, a missing key, or a value that is not a 3-letter code.
- Blast radius: the backfill stalls at the NOT NULL step, or passes it with wrong values.
- Principle check: First Principles: the requirement is a correct currency on every order, not a non-null one; NOT NULL cannot prove correctness. SRP/DRY: app writers (two paths), backfill and batch job could each encode the rule. Define it once (one written mapping with shared test cases, or one database-side derivation if the engine supports it at acceptable write cost, which is unknown). Refuse or quarantine unclassifiable rows; do not default them.

## Other material findings (compact)

| Alias | Finding | Basis / confidence | Priority |
|---|---|---|---|
| M-4 | A's window does not fit the budget with margin. 99.9% gives about 43 min, 12 used, about 31 left; a 30-min window leaves about 1. Whether announced maintenance counts is not stated (task.md:9, :15). Overrun has no stated abort point. | Observed arithmetic; counting rule unknown / High | P1 |
| M-5 | Duration, locking, table rewrite and abortability of A's ALTER, B's add-column and B's NOT NULL are all unknown (task.md:8, :25). B does not by itself remove the blocking risk; it may move it to the constraint step. | Observed unknown / High | P1 |
| M-6 | Replica lag: a long DDL or an unthrottled 400M-row backfill may pass the 30 s alarm and serve stale reads, possibly to Finance (task.md:7-8, :13). Stale read routing is not stated. | Inferred / Medium | P1 |
| M-7 | B exposes a partly filled column to Finance for about two weeks (task.md:13, :23). NULL rows may be dropped from grouped or filtered sums or read as USD. Finance must not use it until reconciliation passes, or must use a gated view or explicit completeness marker. | Inferred / High | P1 |
| M-8 | A's rollback is unsafe after the new app is live: the app reads the column (task.md:21), so dropping it first causes errors. The app must be rolled back first (about 20 min of mixed versions, task.md:10). Currency written only to the column is lost. The drop's locking is also unknown. | Inferred / High for ordering | P1 |
| M-9 | Backfill capacity: 400M rows in an assumed 5 days of running needs about 930 rows/s sustained on top of live writes. Log, disk and storage growth and contention with hot rows are unmeasured. It needs small resumable batches, idempotence, a lag-based pause and no overwrite of values written by live code. Consider whether most rows can be set without per-row updates; engine-dependent. | Assumed schedule, computed rate / Medium | P1 |
| M-10 | New app reading the column during B must handle NULL; other readers or writers may break on an added column (for example a batch INSERT without a column list, or `SELECT *`). Not established for this system. | Assumed / Low | P2, cheap check |

## Changes to B (proposed sequence)
1. Fix the derivation rule and profile the data.
2. Add the nullable column with no `USD` default, after the rehearsal (G2). Hold Finance off it.
3. Deploy writers everywhere: both app code paths and the batch job. Wait for the rolling deploy to finish.
4. Backfill, throttled, then re-run a catch-up for NULLs.
5. Reconcile, then release to Finance.
6. Add NOT NULL only after zero NULLs across at least one full nightly batch cycle (I propose 7 nights, provisional) and a settled app rollback floor: no rollback below the write-capable version without first dropping the constraint.

## Decision gates (all Proposed, none executed)

| Gate | Holds | Method and acceptance | If it fails |
|---|---|---|---|
| G1 Data rule | Writers, backfill | Read-only profile of all rows: count per key spelling, both, neither, invalid value; a named owner (Finance or product) states what each class means. Accept: 100% of rows fall in a class with a defined value. | Do not backfill; resolve the classes. |
| G2 Engine rehearsal | Any DDL | Name engine and version; on a production-size copy with replicas and replayed write load, run add-column, a backfill slice, NOT NULL and each revert. Record blocking time, lag, disk growth. Accept (provisional): write blocking within a team-set limit well under the remaining budget, lag under 30 s. | Choose an online method for that engine; re-rehearse. |
| G3 Writer inventory | NOT NULL | List every insert and update path from database-side evidence, not only repositories; batch team commits to a date. Accept: every listed writer sets currency; zero new NULLs for 7 nights. | Keep the column nullable. |
| G4 Finance read | Report use | Reconcile column against the G1 rule: zero mismatches and zero NULLs, per currency. | Finance stays on its current source. |
| G5 Budget and abort | Each production step | Confirm whether announced windows count; set a per-step abort threshold and owner. | Do not schedule the step. |

## What would change my recommendation
If the rehearsal showed A's statement was near-instant and non-blocking, that would remove the availability objection only. M-1 and M-2-type writer gaps would still rule out `DEFAULT 'USD'`.

## Coverage
Inspected: task.md, both proposals. Not inspected: any schema, code, batch SQL, data or engine documentation (none supplied or permitted).
