# Curlytron, Iteration 3 (delta only; all Proposed, unexecuted)

- **One classifier, narrow scope (F-04, F-09a).** The orders team keeps one versioned table of vectors, `(metadata input) -> CODE | NO_KEY | UNRESOLVED`, with no fallback branch. It interprets legacy `metadata` only. Live writers take the code from the order's own input. The backfill derives and writes in one statement, `WHERE currency IS NULL`, so there is no read-then-write gap.

- **One diff query (F-09b, F-18).** Run it after each backfill range, after any revert, and daily from the post-drain watermark. It returns rows where `column <> classify(metadata)` (mismatch), or where there is no key but the row is from a pilot cohort. Mismatches are listed, never auto-overwritten. It is circular for backfilled rows, and for any writer that fills the column from `metadata`; record those as unchecked.

- **No independent source.** Shrink the unknown first: keyless rows created before the pilot began are USD, if Finance confirms the start date and that all other orders are USD (assumes a trustworthy creation time). For keyless rows after it, a named Finance owner either accepts "no key = USD" with the row count recorded, or the backfill fails. An explicit "unknown" code (ISO 4217 `XXX`, unverified recollection) is possible only as a Finance decision, backfill-only, and totalled separately.

## New material finding

| Alias | Finding | Basis | Conf. | Reachability | Priority |
|---|---|---|---|---|---|
| c-16 | F-18's per-writer reconciliation needs to know which writer created each row. task.md states no such marker. Without one (existing field, batch run id ranges, or writer-side logs), a wrong-`USD` writer with no `metadata` key is invisible. | Assumed (schema unseen) | Medium | Unknown | P1, gate |
