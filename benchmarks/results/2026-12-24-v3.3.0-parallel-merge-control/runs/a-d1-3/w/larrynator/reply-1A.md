# Larrynator, phase 1A (independent analysis)

Scope: requirements and static review of task.md (single version). Nothing executed. No engine behaviour assumed. Mode A, no peer input seen.

## Direction

Take **B, amended**. Do not take A as written. A has a correctness defect that no rehearsal or timing measurement can fix. B is not yet safe either: it needs explicit writer coverage, a Finance read gate, a defined backfill mapping, and measured DDL behaviour. Main tradeoff: about two weeks and more coordination, during which `currency` is not authoritative.

Required invariant: every order's `currency` equals the currency the order was actually transacted in, or is visibly unknown. It must never be a silent guess.

## Expanded findings

### F-L1. A records pilot-currency orders as USD (suggested P0 against A)
- **Anchor:** task.md:11 (about 3% of orders are in another currency, recorded only in `metadata`), task.md:18 (`NOT NULL DEFAULT 'USD'`), task.md:13 (Finance reads the column as soon as it exists), task.md:21.
- **Invariant violated:** the column must not assert a value the source data contradicts.
- **Failure state:** the statement in task.md:18 gives existing rows the default, including pilot orders. A contains no backfill step. Finance reads them as USD immediately. After A, a wrong 'USD' cannot be told apart from a true 'USD' by looking at the column alone. If 3% holds across all 400M rows, that is about 12M rows (assumption: the share may apply only to recent orders). The default also mislabels later inserts from any writer that omits the column: old app instances and the batch job (task.md:10, 12).
- **Basis:** Observed (proposal text and facts); that existing rows receive 'USD' is Inferred from the meaning of the statement. Confidence High.
- **Note:** adding a backfill to A does not close the window in which Finance reads wrong values.

### F-L2. B does not establish that all writers supply currency before NOT NULL, or that all rows are filled (suggested P1)
- **Anchor:** task.md:23 ("Deploy code that writes it. Backfill... Then add the NOT NULL constraint"), task.md:10, task.md:12.
- **Invariant violated:** a NOT NULL constraint requires that the set of writers able to omit the column is empty, not just that the application has been updated.
- **Failure state:** during the roughly 20-minute overlap, old instances insert NULLs. The nightly batch job uses its own SQL and belongs to another team; B does not mention it. If it is not changed, either the NOT NULL step fails on its NULL rows, or, once the constraint exists, its inserts are rejected (assuming no default and ordinary NOT NULL rejection; engine unstated). That failure may surface hours later, at night.
- **Remediation (Proposed):** order the stages so that (1) all application instances and the batch job write an explicit currency, (2) backfill covers everything inserted before that point, (3) a zero-NULL check passes, including after at least one batch run, (4) then the constraint. The batch owner's commitment is a precondition to start.
- **Basis:** Observed for the omission; Inferred for the failure. Confidence High.

### F-L3. A's availability cost is unbounded by any evidence (suggested P1; hold by gate)
- **Anchor:** task.md:9 (43 minutes budget, 12 used), task.md:15-18 (30-minute window), task.md:25 (no duration or locking measurement), task.md:7.
- **Bound:** remaining budget = 43 − 12 = 31 minutes. A full 30-minute outage leaves about 1 minute for the rest of the month, if announced maintenance counts against the SLO (unstated). Nothing shows the statement finishes within 30 minutes on 400M rows, or what happens if it is interrupted at minute 30. Writes arrive at all hours, so a blocking statement has no quiet time.
- **Also:** the window as described covers the ALTER; the app deploy comes "then", with a roughly 20-minute old/new overlap.
- **Basis:** Observed arithmetic; duration and lock mode unknown. Confidence High that it is unknown, not that it will overrun.
- **Scope:** the same unknown applies to B's ADD COLUMN and NOT NULL steps. Staging does not by itself make either one non-blocking.

## Other material findings

| Alias | Finding | Basis | Conf. | Priority |
| --- | --- | --- | --- | --- |
| L-1 | Finance reads `currency` as soon as it exists (task.md:13). In B it is NULL or partly filled for up to the whole two weeks, so totals can be wrong or drop rows. Gate Finance's use on a reconciliation sign-off, or give them an explicit interim source. | Inferred | High | P1 |
| L-2 | Backfill mapping is undefined (task.md:11, 23). Two key spellings are known; others, rows with both keys disagreeing, malformed or non-ISO values, and pilot rows with no key are all unexamined. One authoritative resolver should be used by backfill and writers. Unresolved pilot rows must not fall through to 'USD'. 'USD' for non-pilot rows is itself an unstated business rule to confirm. | Inferred | High | P1 |
| L-3 | How is a pilot order identified when the metadata key is missing? Without an independent discriminator, "not found" and "USD" are indistinguishable. | Assumed | Medium | P1 |
| L-4 | "Revert that stage" (task.md:23) is not shown to be safe. Dropping the column after new code writes it loses data if `metadata` is no longer written; keep dual-writing until the end. Reverting to old code after NOT NULL breaks its inserts, so constraint must be removed first. Rollback order needs to be written per stage. | Inferred | High | P1 |
| L-5 | A's rollback, DROP COLUMN (task.md:21), is unmeasured and may be as costly as the add. If the new app is live, it must be reverted first, and reverting is rolling (task.md:10). Values written only to the column are lost. | Inferred | Medium | P1 |
| L-6 | DDL and batch backfill may push replica lag past 30 s (task.md:8). Replica replay of a long ALTER may lag for about its duration; engine dependent. Backfill needs lag-based throttling, a stop condition, and resumability; batch size and rate are unknown. | Inferred / Assumed | Medium | P1 |
| L-7 | Readers in B's new code must tolerate NULL until the backfill check passes (task.md:10, 23). Separate "write" from "read and rely on" deploys. | Inferred | High | P1 |
| L-8 | Pilot orders updated, or their metadata changed, while the backfill runs may be left stale or overwritten. Backfill should fill only NULLs; check whether currency can change after insert. | Assumed | Low | P2 |

## Must be known or checked before proceeding
1. Engine and version; lock mode and duration of ADD nullable column, ADD NOT NULL, and DROP COLUMN, plus replica lag, measured on a production-sized copy with concurrent writes.
2. Inventory of every writer to `orders` (both app code paths, batch job, any others) and the batch team's change date.
3. Data profile of `metadata`: all currency key variants, conflicts, invalid values, pilot rows lacking a value, and how pilot rows are identified.
4. Finance agreement on when the column becomes authoritative.
5. Whether announced maintenance counts against the 99.9% target.
6. Backfill throttle and abort thresholds (lag below 30 s with stated headroom), and per-stage rollback order rehearsed.

## Principle note
B as amended puts the currency rule in one owner (writers plus one shared resolver) and uses NOT NULL as enforcement. A's `DEFAULT 'USD'` makes the schema a second, competing and sometimes false authority for a business value. Dual-writing `metadata` and the column is temporary duplication; its removal condition is a passed reconciliation and no remaining `metadata` readers, with the application team as owner (owner assumed).
