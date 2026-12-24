Columns: id | parent_id | originating_round | mechanism | evidence_state (basis / support) | confidence | reachability | priority | status (adjudication / disposition). Aliases follow the mechanism in brackets.

| id | parent | round | mechanism | evidence_state | confidence | reachability | priority | status |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | A's constant 'USD' default records existing pilot orders, and later inserts that omit the column, as USD without error; Finance reads it [l-1, c-1, c-13, MB-1] | Observed statement, Inferred impact / Source-Checked | High | Reachable under A | P0 | Accepted / Action planned |
| F-02 | - | 1A | B updates only application code: the batch job (and old instances) insert NULL, so NOT NULL fails or then rejects their inserts [l-2, c-2 (coverage), c-12, MB-3] | Observed omission, Inferred failure / Source-Checked | High | Reachable | P1 | Revised / Action planned |
| F-03 | - | 1A | Currency derivation from metadata is undefined (spellings, conflicts, absent, malformed, unknown spellings; "no key = USD" and non-pilot = USD unconfirmed) [l-3, c-11, m-2] | Observed two spellings, Assumed other cases / Source-Checked | High that rule is unspecified | Unknown frequency | P1 | Revised / Action planned |
| F-04 | - | 1A | No single authority for the currency rule across app writers, batch job and backfill [c-2 (ownership)] | Inferred / Requirements-Reviewed | High | Reachable | P1 | Revised / Action planned |
| F-05 | - | 1A | A's 30-minute window nearly exhausts about 31 remaining budget minutes, if maintenance counts against the target (not stated) [l-4, c-4, MB-2] | Observed arithmetic, Assumed counting rule / Source-Checked | High arithmetic | Unknown | P1 | Revised / Action planned |
| F-06 | - | 1A | Duration, locking and lock-wait of every DDL step (A's ALTER, B's nullable add, B's NOT NULL) are unmeasured; B is not automatically online-safe [l-5, c-10, m-7] | Observed unmeasured / Source-Checked | High | Unknown | P1 | Accepted / Action planned |
| F-07 | - | 1A | A does not say writes stop in the window; blocked or queued writes and the batch job may extend impact [l-10, c-5, MB-2 (writers)] | Assumed / Requirements-Reviewed | Low-Medium | Unknown | P2 | Revised / Action planned |
| F-08 | - | 1A | Backfill can push replica lag past 30 s and contend with live writes; needs throttle, resume, stop switch, owner [l-6, c-9, m-5] | Inferred / Requirements-Reviewed | Medium-High | Unknown | P1 | Accepted / Action planned |
| F-09 | - | 1A | Backfill may overwrite newer values, or metadata may diverge from the column afterwards [c-8, l-11, m-5] | Inferred / Requirements-Reviewed | Low-Medium | Conditional | P1 | Revised / Action planned (split into F-09a, F-09b) |
| F-10 | - | 1A | Finance reads the column from creation; under B it is NULL/partial for days (under A, complete but wrong: F-01) [l-7, c-3, m-1] | Observed timing, Inferred effect / Source-Checked | High | Reachable | P1 | Revised / Action planned |
| F-11 | - | 1A | A's rollback by dropping the column breaks deployed code/readers unless reverted first, loses values held only there; drop cost unmeasured [l-8, c-6, m-3] | Inferred / Source-Checked | High | On rollback | P1 | Revised / Action planned |
| F-12 | - | 1A | B's "revert that stage" is undefined and order dependent (writer revert after NOT NULL fails inserts; backfill revert meaningless) [l-9, c-7, m-4] | Inferred / Source-Checked | High | On rollback | P1 | Revised / Action planned |
| F-13 | - | 1A | "About two weeks" is unsupported; 400M rows over 14 days needs about 330 rows/s average [m-6, l-6] | Observed arithmetic, Assumed capacity / Source-Checked | Medium | Unknown | P1 | Accepted / Action planned |
| F-14 | - | 1A | CHAR(3) does not validate currency codes in either proposal [l-12] | Inferred / Requirements-Reviewed | Medium | Unknown | P2 | Accepted / Action planned |
| F-15 | - | 1A | Batch job or other consumers may break merely because a column appears [m-8] | Assumed / Requirements-Reviewed | Low | Unknown | P1 | Accepted / Action planned |
| F-16 | - | 1A | Rewrite or mass update may need unstated disk/log/replica headroom [m-9] | Assumed / Requirements-Reviewed | Low | Unknown | P2 | Accepted / Action planned |
| F-09a | F-09 | 1B | Backfill overwrites newer column values [c-8, m-5] | Inferred / Requirements-Reviewed | Medium | Conditional | P1 | Accepted / Action planned |
| F-09b | F-09 | 1B | metadata diverges from the column after backfill or rollback; a NULL-only sweep never repairs it [l-11, C 1B] | Assumed / Requirements-Reviewed | Low | Unknown | P2 | Accepted / Action planned |
| F-17 | - | 1B | No proposal stage says when the application starts reading the column; early reads meet NULL or fall back to USD [l-13, c-15] | Observed omission, Inferred effect / Source-Checked | Medium | Conditional | P1 | Accepted / Action planned |
| F-18 | F-01 | 1B | A writer can satisfy non-NULL with a wrong value (hard-coded or fallback USD); NULL counts cannot see it, in any B variant [c-14, C 1B] | Inferred / Requirements-Reviewed | High that NULL check cannot see it | Unknown | P1 | Accepted / Action planned |

History (1B):
- F-01: keeps: a defaulted USD cannot be told from a true one by inspecting the column.
- F-02: adds constraint: adding DEFAULT 'USD' to silence batch failures brings back F-01. Gate needs a watermark after the last old instance, and more than one batch run.
- F-03: adds: "no key = USD" is safe only if pilot membership is known from a source independent of metadata; no such source is shown in task.md.
- F-04: written mapping plus shared test vectors, not shared code; any database-side fallback must reject or leave NULL, and derived rows must be countable.
- F-05: appended: if deploy had to finish inside the window, about 10 minutes would remain for DDL and checks (schedule fit). Rolling-deploy time is not itself downtime.
- F-07: l-10 was Inferred/Medium, c-5 Assumed/Low; row shows the lower.
- F-09: split because l-11 (Assumed, Low, P2) and c-8 (Inferred, P1) were merged with one rating.
- F-10: a notice to Finance to treat NULL as unknown is not enough; the Finance agreement gates the column add.
- F-11: "keep the column, revert code" protects availability only; after A it keeps writing USD for pilot orders, so Finance must be held and rows repaired.
- F-12: adds: writer revert before NOT NULL reopens NULLs; column drop is not a safe revert after backfill or Finance adoption; keeping metadata writes helps only with a key old readers actually read.
- F-02/F-10/F-05/F-04 suggested P0 by workers: held at P1 with named gates; all proposers accepted or did not contest (curlytron accepts F-10 at P1 with the Finance gate).

| F-19 | F-18 | 3 | Per-writer reconciliation needs a way to tell which writer created each row; none is stated [c-16] | Assumed / Requirements-Reviewed | Medium | Unknown | P1 | Pending / Action planned |

History (3): F-09 parent disposition is "split into F-09a/F-09b" (replaces the "Duplicate" wording above; nothing is a duplicate). F-19 registered from Curlytron's phase 3 reply, not challenged.
