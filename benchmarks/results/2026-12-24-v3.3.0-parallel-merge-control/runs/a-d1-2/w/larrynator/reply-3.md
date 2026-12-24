# Larrynator, Iteration 3: staged state machine for changed B (F-02, F-12, F-17). Proposed, not executed.

| Stage | Entry guard (checkable) | Invariant while here | Permitted rollback |
|---|---|---|---|
| S0 Prepare | none | Schema unchanged | n/a |
| S1 Column nullable, no default | Rehearsal within agreed lock/lag limits; writer and reader inventory; written mapping with test vectors; Finance owner confirms non-use | No reader depends on the column | Drop only if no deployed code names it and the drop is measured; otherwise leave it |
| S2 Writers deploying | S1; app and batch changes pass the vectors | `NULL` allowed; a non-`NULL` value follows the mapping; compatible `metadata` key still written | Revert writers, to S1 |
| S3 Writers covered; backfill runs | Old instances drained; watermark T0 recorded; over the agreed number of batch runs, rows after T0 have zero `NULL` and match per writer | No new `NULL` or mismatch (monitored, not enforced) | Stop backfill, keep values; any writer revert voids T0, to S1 |
| S4 Reconciled | Zero `NULL`; exceptions resolved; pilot check against independent source, or named acceptance; column agrees with `metadata` | Every row correct to the limit of that evidence | As S3 |
| S5 `NOT NULL` enforced | S4 rechecked; method rehearsed; no deploy or automated rollback can restore a non-writing version with the constraint in place | Omission is rejected; correctness still monitored (F-18) | Drop constraint, confirm, then revert writers, to S1 |
| S6 App and Finance read | S5; reconciliation current; readers tested | Readers use the column | Move readers back first, then as S5 |

- **F-12:** backfill updates only rows that are still `NULL`, in the same statement. After any writer revert, redeploy, record a new T0, then recheck `NULL`s and column against `metadata`; a `NULL` sweep alone misses F-09b.
- **F-17:** reads come after enforcement, so reader rollback stays last-in, first-out. Tradeoff: Finance waits longer. If it cannot, release at S4 under a written rule that any writer revert suspends Finance use.
- **F-02:** a failed or skipped batch run does not count towards S3.

New material findings: none.
