# Packet 1B: informed cross-critique (curlytron)

Same review contract as packet 1A. Base folder {workspace}/runs/a-d1-4/; read only w/curlytron/, skill/ and task.md. Execute nothing.

## Your task
Critique Moebot (challenge conservative operational bottlenecks with lateral bypasses).
- One or two sharp sentences per material challenge. Name the finding ID or alias.
- Confirm the registry below kept the meaning of your own findings (aliases c*), and report any change. You may comment on the proposed priorities.
- Submit any newly discovered material finding as a compact entry with alias and evidence basis.
- For P-1 to P-3, apply First Principles / SRP / DRY where you support or oppose them.

Write your reply to w/curlytron/reply-1B.md.

## Finding registry after 1A (status at registration: adjudication Pending; disposition Unresolved)

| id | parent_id | originating_round | mechanism | evidence_state (basis / support) | confidence | reachability | priority | status |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | A's DEFAULT 'USD' records about 3% non-USD existing rows, and any insert omitting the column, as USD; A has no backfill; Finance reads at once; indistinguishable from true USD (l1, c1, m1, m13) | Observed statement/facts; misreporting Inferred / Unreviewed | High | Reachable if A runs as written | P0 (against A) | Pending |
| F-02 | - | 1A | Writers not supplying currency (old instances, batch job) leave NULLs after backfill passes; NOT NULL then fails, or rejects their inserts; B names no writer gate or order (l2, c2, m2, m7) | Observed writers exist; failure Inferred / Unreviewed | High | Reachable; batch SQL unread | P1 | Pending |
| F-03 | - | 1A | Duration and locking of A's ALTER and of B's column add and NOT NULL step are unmeasured, engine unstated; may be near-instant or may rewrite/block (l3, c5, c7, m9) | Observed absence; consequence Inferred / Unreviewed | Medium | Unknown | P1 | Pending |
| F-04 | - | 1A | A's 30-minute window leaves about 1.2 of the 31.2 remaining budget minutes if maintenance counts against 99.9%; overrun or rollback breaches it (c4, m3, l3) | Arithmetic Observed; accounting Assumed / Unreviewed | High arithmetic, Low counting | Unknown | P1 | Pending |
| F-05 | - | 1A | Under B, Finance reads NULL or partial currency from column creation until backfill completes (l4, c9, m4) | Inferred / Unreviewed | High | Reachable unless gated | P1 | Pending |
| F-06 | - | 1A | Backfill derivation undefined: two key spellings, conflicts, missing/invalid values, bad JSON, how pilot rows are identified, "no key means USD" (l5, c8, m5) | Spellings Observed; bad data Assumed / Unreviewed | Medium | Unknown | P1 | Pending |
| F-07 | - | 1A | No single authority for the currency value: the derivation rule can be implemented several times, both code paths must be covered, and column and metadata can drift (l6, m6, m14, c2 unification) | Inferred / Unreviewed | Medium | Unknown | P1 | Pending |
| F-08 | - | 1A | "All non-pilot orders are USD" is A's premise and is not stated by the facts (l7) | Assumed / Unreviewed | Medium | Unknown | P1 | Pending |
| F-09 | - | 1A | The ALTER or backfill can push replica lag past 30s; replica reads go stale; no throttle or abort rule (l8, c6, m8) | Inferred / Unreviewed | Medium | Unknown | P1 | Pending |
| F-10 | - | 1A | A's rollback (drop column) breaks the new application unless code is reverted first, destroys captured currencies, and has unmeasured cost (l9, c3, m10) | Inferred / Unreviewed | High (Curlytron: Medium) | Reachable on rollback | P1 | Pending |
| F-11 | - | 1A | B's "revert that stage" is order-dependent: writer revert reintroduces NULLs or fails under NOT NULL; constraint must come off first; column drop breaks Finance (l10, c3, m11) | Inferred / Unreviewed | High | Reachable on rollback | P1 | Pending |
| F-12 | - | 1A | Batch job is another team's: its change, test, schedule and confirmation have no owner or date (l11, c12) | Observed / Unreviewed | High | Reachable | P1 | Pending |
| F-13 | - | 1A | Application reads must tolerate NULL until backfill and constraint complete; B does not gate reads (c10) | Inferred / Unreviewed | Medium | Depends on code | P2 | Pending |
| F-14 | - | 1A | Backfill may overwrite live-written values unless it updates only NULL rows idempotently; later metadata edits can leave the column stale (c11) | Inferred / Unreviewed | Medium | Unknown | P2 | Pending |
| F-15 | - | 1A | No rehearsal, go/no-go thresholds, monitoring, named operator or identity-level reconciliation (m12) | Observed no test; rest Inferred / Unreviewed | High | Not applicable | P1 | Pending |

Proposals raised in 1A that are architecturally consequential (assess with First Principles, SRP, DRY):
- P-1 (Curlytron): database-side insert/update rule (trigger or equivalent) deriving currency for all writers, with a removal condition.
- P-2 (Curlytron): backfill into a column name Finance does not read and expose orders.currency only when complete.
- P-3 (Curlytron): keep writing currency to metadata in one canonical spelling until the column is accepted, so rollback is "stop reading the column".


---
# Complete 1A contribution: larrynator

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


---
# Complete 1A contribution: curlytron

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


---
# Complete 1A contribution: moebot

# Moebot: Phase 1A (independent)

Hybrid anchoring. Nothing was executed. Priorities are suggestions.

**Direction:** take B's staged shape, not B as written, and do not take A.

## Expanded findings

### m1. A's `DEFAULT 'USD'` records wrong currency for pilot orders
Observed (statement and facts). Consequence Inferred. Confidence High. Reachability: high if A runs as written. Suggest P0 against A.

- **Anchor:** task.md:11, 13, 18, 21.
- **Failure:** the statement gives existing rows `USD`. About 3% (about 12M, if the share applies to stored rows) came from another currency. A has no step that reads `metadata`.
- **Also after the DDL:** old instances, the batch job, and any insert that omits the column keep receiving `USD`. New code does not fix old rows.
- **Blast radius:** Finance reads plausible but false values immediately. No NULL or error flags them. A rollback cannot recall reports already produced.

### m2. Writers that omit `currency` break, or are mislabelled, once it is required
Observed (writers exist). Failure Inferred. Confidence High that the dependency exists, Medium on the exact behaviour. Reachability: Unknown until the batch SQL is read. Suggest P1.

- **Anchor:** task.md:10, 12, 23.
- **Failure:** B deploys application code but names no change to the other team's batch job. A NOT NULL column with no default would be expected to reject its inserts, typically at night. Old application instances during a rollout, or after a revert, have the same problem.
- **Trap:** adding a default to stop the errors brings back m1.
- **Needed:** an inventory of all insert paths, the batch owner's committed change, and evidence over at least one full batch cycle that no new row is NULL, all before the constraint.

### m3. A's window nearly exhausts the error budget, and its duration is unknown
Arithmetic Observed; overrun risk Inferred. Confidence High on arithmetic, Low on duration. Reachability: Unknown. Suggest P1.

- **Anchor:** task.md:7, 9, 15, 25.
- **Arithmetic:** about 43.2 minus 12 leaves about 31.2 minutes. A 30-minute window leaves about 1.2 minutes, if announced maintenance counts against the target (not stated).
- **Failure:** nobody knows whether the statement takes seconds or hours, or what it locks. If it overruns, the operator must choose between waiting and cancelling, and cancel or rollback time is also unknown.
- **Blast radius:** SLO breach, a write outage on `orders`, and no budget left for another incident this month.

## Compact findings

| Alias | Finding | Basis | Conf. | Reachability |
|---|---|---|---|---|
| m4 | B exposes the column before it is filled, and Finance reads it at once (task.md:13, 23). Reports would see NULLs or a mix. Finance needs a gate or a view until the backfill is reconciled. | Inferred | High | High unless gated |
| m5 | The backfill source is incomplete as specified: two key spellings (task.md:11), and no rule for rows with neither key, both keys that disagree, invalid or non-ISO values, or bad JSON. "Missing means USD" must be an explicit, checked business rule, and a pilot row with a missing value must not fall through to it. | Observed (spellings); rest Assumed possible | High | Unknown |
| m6 | The two spellings come from two code paths. The new writer must cover both paths, or one keeps producing NULL or wrong rows. | Inferred | Medium | Unknown |
| m7 | Rows written by old instances after a backfill batch has passed stay NULL. Start the final sweep only after all writers are upgraded, and make the backfill idempotent and resumable. | Inferred | High | Likely (task.md:10, 12) |
| m8 | Backfilling 400M rows can push replica lag past 30s (task.md:8) and load the primary. B states no batch size, throttle, pause rule or abort threshold. If reads go to replicas, they are also stale. | Inferred | Medium | Unknown |
| m9 | The DDL in A, and both the column add and NOT NULL step in B, may lock or rewrite the table, or stall replicas. "Nullable" and "staged" do not prove either step is cheap on an unstated engine. Waiting for a lock behind a long transaction may also queue writes. | Assumed (engine unstated) | Medium | Unknown |
| m10 | A's rollback is unsafe. Dropping the column after the new application deploys breaks code that reads or writes it, unless the application is reverted first. It also discards currencies captured since release, and the drop itself has unknown cost (task.md:21). | Inferred | High | On any rollback |
| m11 | B's "revert that stage" hides ordering dependencies. Reverting writer code while NOT NULL remains breaks inserts. The constraint must come off first. Reverting a backfill is undefined (task.md:23). | Inferred | High | On rollback |
| m12 | Nothing has been rehearsed on a copy (task.md:25). There are no go/no-go thresholds, monitoring, named operator, or reconciliation check (row counts and per-currency counts against `metadata`, by row identity). | Observed (no test); rest Inferred | High | n/a |
| m13 | A writes `USD` for new pilot orders from old instances during the 20-minute overlap and permanently from the batch job if it ever carries non-USD orders. Whether it does is not stated. | Assumed | Low | Unknown |
| m14 | Neither proposal says which record is authoritative for currency going forward. If `metadata` and the column are both written, they can drift. One write-path owner should set the column, with `metadata` used only for historical backfill. | Inferred | Medium | Unknown |

## Recommended modified B
1. Rehearse on a full-size copy with replicas: measure duration, locks and lag for each step.
2. Settle the currency derivation rules with Finance, and list every writer.
3. Add the nullable column with no `USD` default. Keep Finance off it.
4. Upgrade all writers, including the batch job.
5. Backfill throttled on replica lag, then sweep and reconcile. Quarantine ambiguous rows instead of defaulting them.
6. Release to Finance, then enforce NOT NULL by a method proven in rehearsal.
