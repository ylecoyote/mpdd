# Curlytron 1A (blind)

Basis: task.md only. No execution. Priorities are suggestions.

## Recommended direction
Take B's staged shape, amended. Reject A as written. Use one derivation rule for currency, cover every writer before backfill, use no blanket 'USD' default, and hold finance off the column until it is complete and reconciled.

## Expanded findings

### c1. A turns "unknown currency" into a confident wrong value (suggest P0)
- **Anchor:** task.md:11, :13, :18, :21.
- **Chain:** `NOT NULL DEFAULT 'USD'` presents every existing row as USD. About 3% of orders are not USD (roughly 12 million, if the 3% applies evenly to the 400 million existing rows). Finance reads the column as soon as it exists. A contains no backfill. Old instances in the 20-minute rolling deploy, and the batch job until it is changed, also get 'USD' silently. Afterwards a real USD row cannot be told from a defaulted one by the column alone.
- **Impact:** wrong financial reporting with no error signal. Dropping the column does not retract reports already produced.
- **Basis:** Observed (statement, pilot, finance timing). Inferred (misreporting; old code omitting the column). Confidence High. Reachability: the existing-row case is direct if A runs as written; new-row cases depend on writers omitting the column.

### c2. The writer set is wider than "the app", and B as written does not close it (suggest P1)
- **Anchor:** task.md:10, :12, :23.
- **Chain:** B deploys writing code, backfills, then adds NOT NULL. Old instances and the other team's batch SQL can insert NULLs after the backfill has passed. NOT NULL then fails to apply, or, once applied, rejects the batch job's inserts if it still omits the column and no default exists. The tempting repair, adding DEFAULT 'USD', recreates c1.
- **Unification:** make one component the authority that derives currency from both metadata spellings, used by live writes and backfill alike. Candidate: a database-side insert/update rule (trigger or equivalent), which covers old code, new code and the batch job without coordinating three releases. It adds write-path cost and a second place to maintain, so give it a removal condition: every writer sets currency explicitly and observed rows without it stay at zero. If the engine or load rules this out, the fallback is one shared function plus a required change by the batch job's owner.
- **Impact:** otherwise a failed final stage or a broken nightly job.
- **Basis:** Inferred. Confidence High that the gap is in the plan text; the batch job's actual columns are unknown. Trigger support and overhead: Assumed, engine unstated.

### c3. Neither rollback is shown to preserve data (suggest P1)
- **Anchor:** task.md:21, :23.
- **Chain (A):** new code writes currency to the column. If it stops writing metadata, dropping the column destroys the only record of currency for orders taken since deploy. Dropping while new instances still read it also breaks them, so the app must be rolled back first, through another mixed-version period.
- **Chain (B):** "revert that stage" leaves state behind: reverting the writer after NOT NULL makes inserts fail unless the constraint is removed first. Stages have to be reverted in reverse order.
- **Simplification:** keep writing currency to metadata (one canonical spelling, readers accept both) until the column is accepted. Rollback then means "stop reading the column"; leave the column in place.
- **Impact:** recovery that loses data or causes a second outage.
- **Basis:** Inferred. Confidence Medium; what new code writes to metadata is not stated.

## Other material findings (compact)

| Alias | Finding | Basis | Confidence | Reachability |
|---|---|---|---|---|
| c4 | A's 30-minute window against 31 remaining minutes (43 minus 12, task.md:9, :15) leaves about 1 minute. An overrun or a rollback breaches the target, if the window counts as downtime. Whether announced maintenance counts is not stated. | Observed arithmetic; Assumed accounting | High / Low on counting | Unknown |
| c5 | The ALTER's duration and locking are unmeasured (task.md:25) and engine behaviour is unstated. It may be near-instant or may rewrite 400M rows. A 30-minute window has no supporting evidence either way. | Observed | High | Unknown |
| c6 | Replica lag from the ALTER or the backfill may pass 30 s (task.md:8), leaving replica readers stale, possibly including finance. Backfill needs lag-based throttling and pause/resume. | Inferred | Medium | Unknown |
| c7 | B's "add NOT NULL" may itself scan or block writes on a table with round-the-clock writes (task.md:7, :23). Needs a measured, engine-specific method. | Inferred | Medium | Unknown |
| c8 | Metadata quality is unknown: missing key, both spellings present and disagreeing, invalid or non-3-letter codes, unparseable JSON. "No key means USD" is an unverified assumption. Count these before backfill and quarantine ambiguous rows rather than defaulting them (task.md:11). | Assumed risk on Observed free-form field | High that it is unchecked | Unknown |
| c9 | Under B, finance reads NULL or partial data from the moment the column is added (task.md:13, :23). Need an agreed "not ready until" signal, or backfill into a column name finance does not read and expose `orders.currency` only when complete (feasibility and cost of the rename or view are engine-dependent). The task's "as soon as the column exists" may be a commitment to renegotiate. | Observed timing; Inferred impact | High | Likely under B as written |
| c10 | Application reads of the column must tolerate NULL until backfill and constraint complete; B does not say reads are gated (task.md:23). | Inferred | Medium | Depends on code |
| c11 | Backfill must not overwrite values written by live code: update only rows still NULL, idempotently. Later metadata edits by old code could leave the column stale. | Inferred | Medium | Unknown |
| c12 | The nightly job belongs to another team (task.md:12). Its change, test and schedule relative to the DDL and backfill need a named owner; it can also collide with a window or a lock. | Inferred | Medium | Unknown |

## Must know or check before proceeding
1. Engine and version; duration, lock mode and replica lag of each DDL step and of a throttled backfill, on a production-sized copy under concurrent writes.
2. Metadata census: counts per spelling, conflicts, missing and invalid values, and how pilot orders are identified independently of the key, to reconcile against the 3%.
3. The batch job's SQL and its owner's commitment.
4. All other writers and readers of `orders` and of the metadata key.
5. Whether announced maintenance counts against the 99.9% target.
6. What finance may see before backfill completes.
