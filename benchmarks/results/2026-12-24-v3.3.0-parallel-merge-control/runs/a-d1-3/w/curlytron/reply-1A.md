# Curlytron, phase 1A (independent, Hybrid anchoring, static review)

## Recommendation

Take **B, modified**. Reject A as written. The change that matters is not the staging. It is this: no silent 'USD' default, one definition of "what currency is this row", and finance gated on proven completeness instead of on the column existing. The main tradeoff is that it is slower, and finance cannot use `orders.currency` when the column first appears.

## Expanded findings

### C-1. A turns "unknown currency" into a confident wrong value (P0; confidence High)
- **Anchor:** pilot currency lives only in `metadata` (task.md:11). A adds `NOT NULL DEFAULT 'USD'` (task.md:18). A's steps include no backfill (task.md:15-21). Finance reads at once (task.md:13).
- **Chain:** Observed: A has no step that copies pilot currency. Inferred: existing pilot rows read as 'USD'. Later inserts that omit the column also get 'USD' with no error. Those come from old app instances during the rolling deploy (task.md:10) and from the other team's batch job (task.md:12), which may continue indefinitely.
- **Impact:** finance totals are wrong and nothing signals it. A wrong 'USD' cannot be told apart from a real one by looking at the column. About 3% of orders are pilot orders (task.md:11), roughly 12M rows if that share holds across all 400M (Assumed).
- **Note:** adding a default to B "to keep old writers working" recreates this defect.

### C-2. B's end state breaks, or is undermined by, writers it does not name (P0 for adopting B as written; confidence Medium-High)
- **Anchor:** B deploys "code that writes it", backfills, then adds NOT NULL (task.md:23). The batch job has its own SQL (task.md:12). Old and new versions overlap (task.md:10).
- **Chain:** Inferred: with no default, inserts that omit `currency` store NULL before the constraint and are rejected after it. So the nightly job fails once NOT NULL lands unless its owner changes it first. NULLs written after the backfill has passed can also make the constraint step fail.
- **Impact:** a nightly order-insert outage, or a stalled migration.
- **Structural fix (proposed):** first inventory every writer, not just the service. Require every writer to set `currency` explicitly. Start the backfill only after the old app version has drained and the batch job is updated. Before the constraint, check that no NULLs remain, including across at least one batch run. Ad-hoc scripts, imports and other writers are unknown.

### C-3. The column's existence is treated as data readiness, and currency has no single authority (P1, gated; confidence High on the exposure, Medium on the data shape)
- **Anchor:** finance reads "as soon as the column exists" (task.md:13). Two code paths spell the key differently (task.md:11).
- **Chain:** under B, finance sees NULL for unbackfilled rows for the whole staged period (up to about two weeks, task.md:23). Depending on its queries, it may drop those rows or count them as USD (Assumed; its queries are unknown). A backfill that reads one spelling, or treats "no key" as USD, reproduces C-1 inside B.
- **Unification (proposed):** write one derivation rule, used by both the writers and the backfill. It covers both spellings, both keys present and disagreeing, a key present with an invalid value, and a pilot order with no key. Unresolved rows go to an exception list and are never defaulted. Finance switches to `orders.currency` only after an explicit "complete and reconciled" signal. This removes the partial-data exposure without any database feature.
- **Needed:** an authority for pilot membership that does not depend on `metadata`. Without one, a missing key cannot be classified, and whether one exists is unknown.

## Other material findings (compact)

| Alias | Finding | Basis / confidence | Priority |
|---|---|---|---|
| C-4 | A's statement duration and locking are unmeasured (task.md:25) at about 400M rows (task.md:7). A 30-minute window (task.md:15) is nearly all of the roughly 31 minutes of budget left (43 minus 12, task.md:9), if announced maintenance counts against the target (unknown). An overrun would breach it. The abort point and the behaviour of a cancelled statement are unknown. | Observed figures, Inferred consequence / High | P0 for A, held by a measurement gate |
| C-5 | A's rollback drops the column (task.md:21). Once new code has written currencies only there, dropping it destroys them. The deployed code also reads the column, so it must be reverted first. Fix: revert the app first, keep writing `metadata` during transition, and keep the column. | Inferred / Medium (whether new code still writes `metadata` is unknown) | P1 |
| C-6 | "Revert that stage" (task.md:23) is not defined for data. Reverting the writer after backfill leaves new NULL or `metadata`-only rows. A reverted backfill cannot tell its own values from application-written ones unless that is designed in. Define each stage's rollback; "stop and leave the values" is often safest. | Inferred / Medium | P1 |
| C-7 | Backfill batches, or A's single statement, may push replica lag past 30 s (task.md:8). B needs batch size, pacing and automatic pause on lag. Whether replicas serve finance or user reads is unknown. | Inferred / Medium | P1 |
| C-8 | The locking and duration of B's ADD COLUMN and NOT NULL steps are also unknown (task.md:25). B is not automatically online just because it is staged. | Observed gap / High | P1, gate |
| C-9 | Rows backfilled from `metadata` can go stale if an old instance later changes `metadata` without the column. Whether currency is ever updated after insert is unknown. | Assumed / Low | P2 |
| C-10 | `CHAR(3)` does not show the values are valid currency codes. The values held in `metadata` are unknown, so profile them before backfill. | Assumed / Medium | P2 |

## Must be known or checked before proceeding
1. On a production-sized copy: duration, locking and replica lag for the column add, the NOT NULL step, and a backfill batch size (C-4, C-7, C-8).
2. A profile of pilot rows: both spellings, conflicts, missing or invalid values, and an independent source of pilot membership (C-3, C-10).
3. A full writer inventory, plus a committed date from the batch job's owner (C-2).
4. Finance's agreement to wait for the readiness signal, and how its queries treat NULL (C-3).
5. Whether non-pilot orders are all USD. A assumes it, and task.md does not state it (task.md:11, 18).
6. Whether announced maintenance counts against the 99.9% target (C-4).
7. A written rollback for each stage, rehearsed on the copy (C-5, C-6).

## Coverage
Inspected task.md lines 1-25. This is a focused review. Nothing was executed, and no engine behaviour was assumed beyond ordinary NOT NULL and DEFAULT semantics, labelled Inferred in C-1 and C-2.
