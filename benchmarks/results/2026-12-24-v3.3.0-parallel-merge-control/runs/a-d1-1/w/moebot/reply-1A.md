# Moebot 1A: independent contribution

Anchoring: Hybrid. Evidence: requirements and static review only. Nothing executed. Engine and version are unstated (task.md:8), so lock, rewrite, replication and constraint-validation behaviour is Unknown.

## Direction

**B, amended. Do not run A.** A writes a wrong value into about 3% of rows however fast the statement is, so a good benchmark cannot rescue it. B as written is not ready either: its writer coverage, constraint step and rollback order are unspecified. Main tradeoff: B costs about two weeks, coordination with another team, and a period where the column is incomplete.

## Expanded findings

### moebot-1: A labels pilot orders USD, and Finance reads it at once
- **Anchor:** task.md:18 (`NOT NULL DEFAULT 'USD'`), :11, :13, :21
- **Failure:** every existing pilot row (about 3% of 400M, about 12M if the share holds for stored rows) reads as `USD`. A has no backfill. Old instances during the roll (about 20 minutes, :10), pilot inserts that omit the column, and the batch job (:12) also get `USD`. NOT NULL plus DEFAULT means no query can tell a defaulted `USD` from a real one.
- **Blast radius:** financial reports are wrong from the first read, with no error or alarm. Dropping the column (:21) does not retract reports already issued. After the new application version deploys, it also discards any currency stored only in the column, and breaks instances still reading or writing it.
- **Basis:** Observed (SQL and facts); report impact Inferred. **Confidence:** High. **Reachability:** reachable by A as written. **Priority:** P0.
- **Remediation:** reject A. No `DEFAULT 'USD'` in any variant. A missing currency must stay visible (NULL, then a rejected insert), never be guessed.

### moebot-2: B's writer cutover can break inserts, and "revert that stage" is unsafe out of order
- **Anchor:** task.md:23, :12, :10
- **Failure 1:** the batch job runs its own SQL. It predates the column, so it presumably does not set it. It then creates NULLs after the backfill has passed, so the NOT NULL step fails; or, if the constraint is already on, the nightly inserts fail. B names no step for it, and the owner is another team.
- **Failure 2:** old instances create NULLs throughout the roll. A backfill that starts before the last old instance is gone, or walks a key range once, misses rows.
- **Failure 3:** once NOT NULL is on, reverting the writer code makes every insert from the reverted application fail. That is an outage on all orders, not only pilot orders. The constraint must be removed first.
- **Blast radius:** lost nightly orders, or a full write outage against 31 remaining budget minutes (43 minus 12, :9).
- **Basis:** Inferred (job SQL not supplied). **Confidence:** High for the ordering hazard, Medium for the job's exact behaviour. **Priority:** P1, held by a gate.
- **Remediation:** inventory every insert and update path (both application paths, the batch job, any scripts or imports). Change them all before the backfill completes. Require zero new NULLs over several consecutive days including nightly runs before the constraint. Write rollback as an ordered runbook: constraint off, then code; never drop a populated column as a routine rollback.

### moebot-3: no step in either plan has a known duration or lock cost
- **Anchor:** task.md:25, :7, :8, :9, :15, :23
- **Failure:** A's single statement may rewrite or lock a 400M-row table. If it overruns the 30-minute window, the choice is to wait or to kill it, and the cost of rolling a killed DDL back is unknown. The window (30) nearly equals the remaining budget (31), leaving nothing for the rest of the month if the window counts as downtime; whether announced maintenance counts is not stated. `DROP COLUMN` as rollback is also unmeasured. B has the same exposure at two points: the add-column (may queue behind long transactions and block writers behind it) and the NOT NULL step (may scan the whole table under a blocking lock).
- **Blast radius:** write stall, replica lag past 30 s, stale replica reads, budget breach.
- **Basis:** Assumed hazard, Observed absence of measurement. **Confidence:** High that it is unknown. **Priority:** P1, held by a gate.
- **Remediation:** state engine and version; time every DDL, including the reverse ones, on a production-sized copy with replicas and concurrent writes; set a lock-wait timeout and an abort threshold for each.

## Compact findings

| Alias | Finding, anchor, basis | Confidence / priority | Remediation |
| --- | --- | --- | --- |
| moebot-4 | The backfill source is free-form JSON with two key spellings (:11). There may be a third spelling, malformed or lowercase values, both keys present and disagreeing, or a pilot order with no currency. "Not found, so USD" repeats A's error in batches. Also 97% of rows need a USD rule that B never states. Observed (two spellings), rest Inferred. | High / P1 | Profile every key and value first. Establish pilot membership from a source other than the key (merchant, channel, date range), if one exists. Set `USD` only for rows positively outside the pilot; quarantine ambiguous rows for Finance to decide. Reconcile by order ID, not by counts. |
| moebot-5 | Finance reads the column as soon as it exists (:13). Under B it is NULL for most rows for days; sums by currency omit or misgroup them. Observed plus Inferred. | High / P1 | Get Finance's written agreement not to read until reconciliation signs off, or gate the reports, or expose a view that appears only afterwards. |
| moebot-6 | A batched backfill of 400M rows can breach the 30 s lag alarm, stretch past two weeks, and (engine-dependent) bloat storage or logs (:7, :8, :23). Averaging 400M over 7 days needs about 660 rows/s with no pauses; this is arithmetic, not a capacity claim. Inferred. | Medium / P1 | Small resumable key-range batches, one commit each, automatic pause well below 30 s lag, a kill switch, a disk headroom check, a rate measured on the copy. |
| moebot-7 | The currency rule would live in the two application paths, the new writer, the backfill and possibly the batch job (:11, :12). They can drift. SRP/DRY: one owner for "which currency is this order". Inferred. | Medium / P1 | One mapping specification with shared test cases, covering both spellings; new code writes the column from the order's real currency, not by re-parsing metadata, where the application knows it. Retiring the metadata key is Later Hardening, with an owner. |
| moebot-8 | A metadata currency updated during or after backfill, by an old instance, leaves the column stale (:10, :11). Assumed (whether currency is ever updated is not stated). | Low / P2 | Confirm immutability; if mutable, re-reconcile after the last old writer is gone. |

## What must be known before B proceeds
1. Engine, version, and the lock/rewrite behaviour of add-column, add NOT NULL, and their reversals, measured on a copy.
2. Every writer, and the batch owner's committed change date.
3. A data profile of pilot rows and a rule for ambiguous ones, approved by Finance.
4. Finance's handling of the incomplete column.
5. Whether announced maintenance counts against the 99.9% budget.
