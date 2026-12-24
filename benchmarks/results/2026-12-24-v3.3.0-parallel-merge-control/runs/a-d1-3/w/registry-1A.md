## Finding registry after 1A (all adjudication Pending; all dispositions Unresolved; support Unreviewed)
id | parent_id | round | mechanism | evidence_state (basis) | confidence | reachability | priority | status | aliases
F-01 | - | 1A | A's DEFAULT 'USD' gives existing pilot rows, and later inserts that omit the column, a false 'USD'; A has no backfill; Finance reads it at once | Observed text, Inferred effect | High | Inferred from stated facts | P0 | Pending | F-L1, C-1, M-1
F-02 | - | 1A | B as written does not cover all writers: batch job and old instances write NULL; NOT NULL then fails to apply or rejects their inserts | Inferred (assumes no default) | High | batch SQL unseen | P1 (C, M suggested P0) | Pending | F-L2, C-2, M-2
F-03 | - | 1A | Currency derivation rule is undefined and has no single owner: two key spellings, conflicts, invalid or non-code values, unresolved rows falling to a default | Observed split, Inferred effect | High | data unprofiled | P1 | Pending | L-2, C-3, C-10, M-3
F-04 | - | 1A | Without a pilot discriminator independent of metadata, a missing key cannot be told apart from USD | Assumed | Medium | Unknown | P1 | Pending | L-3, C-3
F-05 | - | 1A | "All non-pilot orders are USD" (and whether the pilot is one currency) is an unstated business rule | Assumed | High that it is unstated | Unknown | P1 | Pending | L-2, C-item 5, M-3
F-06 | - | 1A | In B, Finance reads a NULL or partly filled column for up to the staged period | Inferred | High | Finance queries unknown | P1 | Pending | L-1, C-3, M-7
F-07 | - | 1A | A's statement duration and locking unmeasured; a 30-minute window against about 31 minutes of budget left (if maintenance counts) | Observed arithmetic | High that unknown | overrun Unknown | P1 (C suggested P0 for A) | Pending | F-L3, C-4, M-4
F-08 | - | 1A | Locking and duration of B's ADD COLUMN and NOT NULL steps are also unknown; staging alone does not make them non-blocking | Observed gap | High | Unknown | P1 | Pending | F-L3, C-8, M-5
F-09 | - | 1A | A's rollback (DROP COLUMN) is unmeasured, needs the app reverted first (rolling), and loses values written only to the column | Inferred | Medium | Unknown | P1 | Pending | L-5, C-5, M-8
F-10 | - | 1A | B's "revert that stage" is undefined and order-dependent (constraint must come off before code is reverted; reverting a backfill mixed with live writes is undefined) | Inferred | High | Inferred | P1 | Pending | L-4, C-6, M-2
F-11 | - | 1A | DDL or backfill can push replica lag past 30 s and serve stale reads | Inferred/Assumed | Medium | Unknown | P1 | Pending | L-6, C-7, M-6
F-12 | - | 1A | Backfill of 400M rows needs rate (about 930 rows/s over an assumed 5 days), storage/log headroom, small resumable idempotent batches, lag pause, no overwrite of live values | Assumed schedule | Medium | Unknown | P1 | Pending | M-9
F-13 | - | 1A | New-version readers must tolerate NULL until the backfill check passes; separate write from rely-on-read deploys | Inferred | High | Inferred | P1 | Pending | L-7, M-10
F-14 | - | 1A | Values can go stale or be overwritten if metadata or currency changes during or after backfill | Assumed | Low | Unknown | P2 | Pending | L-8, C-9
F-15 | - | 1A | Other readers or writers may break on an added column (column-less INSERT, SELECT *) | Assumed | Low | Unknown | P2 | Pending | M-10
