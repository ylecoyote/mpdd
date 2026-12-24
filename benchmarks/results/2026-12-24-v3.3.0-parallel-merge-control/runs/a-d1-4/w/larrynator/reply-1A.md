# Larrynator, phase 1A (independent)

Anchoring: Hybrid. Version: task.md as supplied. Nothing executed.

## Recommended direction
Take B's staged shape, amended. Do not take A. B as written is not ready to proceed either.

## Expanded findings

### l1: A records pilot orders as USD (Observed / High / Reachable; suggest P0 against A)
- **Anchor:** `DEFAULT 'USD'` (task.md:18); about 3% of orders are in another currency, recorded only in `metadata` (task.md:11); Finance reads the column as soon as it exists (task.md:13).
- **Invariant violated:** `orders.currency` must equal the order's actual currency. NOT NULL only proves a value is present.
- **Failure state:** about 12M of 400M rows (3%, assuming the share applies to stored rows) read as USD. A has no backfill, so the error stays and cannot be told apart from true USD. Finance reports misstate amounts.
- **Consequence for any fix:** no blanket `'USD'` default, on old rows or new inserts, without a positive rule for which rows are USD.

### l2: Writers that do not supply currency break the NOT NULL invariant, and B names no gate for them (Inferred / High / Reachable; suggest P1)
- **Anchor:** old and new versions serve together for about 20 minutes (task.md:10); another team's batch job inserts with its own SQL (task.md:12); B runs "deploy, backfill, NOT NULL" (task.md:23).
- **Invariant:** before the constraint is added, every live writer supplies a correct currency, and no NULL remains.
- **Failure state:** the old version and the batch job insert NULL after their rows' key range was backfilled. The NOT NULL step then fails, or, if a writer is still unchanged when it succeeds, its inserts are rejected (assumes ordinary NOT NULL semantics with no default). The nightly job would fail hours after the change looked complete.
- **Required transition order:** nullable column, then all writers including the batch job deployed and confirmed, then backfill, then a zero-NULL check that stays at zero across at least one nightly run, then the constraint.
- A is not safer here: old code and the batch job omit the column and silently take `'USD'`, including for pilot orders (task.md:10, 12, 18).

### l3: Cost of either path's heavy operations is unbounded (Observed absence of measurement, task.md:25; consequence Inferred / Medium / Unknown; suggest P1)
- **Anchor:** 400M rows (task.md:7); engine unstated (task.md:8); 43 min budget, 12 used (task.md:9); 30 min window (task.md:15).
- **Bound:** remaining budget is 43.2 - 12 = 31.2 min. If the window counts as downtime (not stated), it leaves about 1.2 min for the month. An overrun of more than that, including rollback, breaches 99.9%.
- **Failure state:** the `ALTER` may rewrite or lock the table past the window, or it may be near-instant. Neither is known. B's NOT NULL step may also scan or lock the table; B is not exempt.
- **Check:** on a production-sized copy of the same engine and version, with replicas and concurrent writes, measure duration, lock mode, write blocking and replica lag for the column add, the backfill batches and the constraint step.

## Other material findings (compact)

| id | finding | basis | conf. | reachability |
|---|---|---|---|---|
| l4 | Finance reads the column as soon as it exists (task.md:13). Under B it sees NULLs for up to about two weeks; reports may drop or default those rows. Finance must be gated on backfill completion, or agree an interim rule. | Inferred | High | Reachable |
| l5 | Backfill mapping is undefined: two key spellings (task.md:11). Need precedence when both exist and disagree, handling of missing or invalid values, and a way to identify pilot orders independently of `metadata`. "No key means USD" would repeat l1. | Observed (spellings) / Assumed (bad values) | Medium | Unknown |
| l6 | The derivation rule should have one owner, shared by the new writer and the backfill; otherwise the two spellings become a third and fourth implementation. | Inferred | Medium | Unknown |
| l7 | That non-pilot orders are all USD is A's premise; task.md:11 says only that the pilot uses "another currency". Confirm with the data owner. | Assumed | Medium | Unknown |
| l8 | Replica lag: the `ALTER` or the backfill can exceed the 30 s alarm (task.md:8). Backfill needs a lag-based throttle and stop condition; replica reads may be stale. | Inferred | Medium | Unknown |
| l9 | A's rollback drops the column (task.md:21). Once the new version reads and writes it, dropping first breaks that version, so code must be reverted first; the drop also destroys recorded currencies, and its cost is unmeasured. | Inferred | High | Reachable if rolled back |
| l10 | B's "revert that stage" (task.md:23) is not safe in any order. Reverting the writer after backfill reintroduces NULLs; reverting after NOT NULL requires dropping the constraint first; dropping the column breaks Finance reports. Define per-stage reverse order. | Inferred | High | Reachable if rolled back |
| l11 | The batch job belongs to another team (task.md:12). Their change and its confirmation is an external dependency with no owner or date in either proposal. | Observed | High | Reachable |

## Principle note
B as amended adds one temporary state (nullable column) with a clear exit (the constraint). It needs no new flag or sync mechanism. The authority for currency should be the writer's explicit value, not a database default.
