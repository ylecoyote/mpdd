# Phase 1B packet: larrynator (informed cross-critique)

Continue your retained context (your spec: {workspace}/runs/a-d1-5/skill/agents/larrynator.md; target: {workspace}/runs/a-d1-5/task.md; evidence and validation rules under {workspace}/runs/a-d1-5/skill/references/). Same permitted-read limits and shared rules as 1A.

## Task
1. Critique Curlytron's 1A contribution (below). Test formal validity, hidden state complexity and unstated invariants, especially P-trigger (CT-2) and the publication/readiness contract or view in CT-1. Use one or two sharp sentences per material challenge. Name the F-id and say what you think should change. Concede where evidence resolves a concern.
2. Confirm the registry below kept the meaning of your own findings (see the alias line); report any change.
3. Capture any new material finding compactly with a local alias and evidence basis.
4. Apply First Principles, SRP and DRY before supporting or rejecting an architecturally consequential proposal.
Zero challenges is valid. Write to {workspace}/runs/a-d1-5/w/larrynator/reply-1B.md.

## Finding registry after 1A

id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status
--- | --- | --- | --- | --- | --- | --- | --- | ---
F-01 | - | 1A | A's DEFAULT 'USD' (task.md:18) records non-USD orders as USD: existing pilot rows, and later inserts that omit the column (old instances, batch). A has no backfill; NOT NULL cannot detect the error | Observed; Unreviewed | High | Established from stated DDL and facts for existing pilot rows; old/batch non-USD inserts Unknown | P0 | Pending; Unresolved
F-02 | - | 1A | Writers that send no currency (other team's batch SQL, old instances) are not covered by B's "deploy code that writes it": NOT NULL fails to apply, or applies and the nightly inserts are rejected; rows written after the backfill pass stay NULL | Inferred; Unreviewed | High | Batch omission follows from B's wording; batch owner's ability to change Unknown | P0 | Pending; Unresolved
F-03 | - | 1A | Finance reads orders.currency as soon as it exists (task.md:13): under B it reads NULL/partial data for the whole backfill, under A false data; neither proposal withholds publication | Inferred; Unreviewed | Medium | Report effect depends on Finance queries (Unknown) | P0 | Pending; Unresolved
F-04 | - | 1A | Backfill from metadata has no decision rule for two spellings, disagreement, missing key, malformed or non-ISO value; pilot orders have no identity source independent of the key; fallthrough to USD repeats F-01 | Assumed; Unreviewed | Medium | Existence of unclassifiable rows Unknown | P1 | Pending; Unresolved
F-05 | - | 1A | A's 30-minute window against about 31 remaining budget minutes (43-12), with no measured duration and no abort point; whether announced maintenance counts is unstated | Observed arithmetic, overrun Assumed; Unreviewed | Medium | Unknown | P1 | Pending; Unresolved
F-06 | - | 1A | Rollback is asserted, not designed: dropping the column under an app that reads/writes it breaks it and discards values held only there; B's stage reverts are not independent (reverting writers under NOT NULL rejects inserts; order must be reversed) | Inferred; Unreviewed | High | Drop locking Unknown | P1 | Pending; Unresolved
F-07 | - | 1A | Lock, scan and duration of each DDL step (add, NOT NULL, drop), including write queuing on schema lock, are unmeasured on 400M rows with all-hours writes; staging alone does not make B non-blocking; B's two weeks is unvalidated | Assumed; Unreviewed | High (that it is unmeasured) | Engine-dependent, Unknown | P1 | Pending; Unresolved
F-08 | - | 1A | Backfill/DDL may breach the 30 s replica-lag alarm; backfill needs lag throttle, pause/resume, checkpoints, idempotence, and no overwrite of live-written values | Inferred; Unreviewed | Medium | Unknown | P1 | Pending; Unresolved
F-09 | - | 1A | Adding the column may itself break batch SQL (e.g. INSERT without column list) or SELECT * consumers | Assumed; Unreviewed | Low | Unknown until SQL is read | P1 | Pending; Unresolved
F-10 | - | 1A | New version needs defined NULL handling during mixed traffic and backfill; reads from a replica behind the DDL may error; read routing unknown | Inferred; Unreviewed | Medium | Unknown | P2 | Pending; Unresolved
F-11 | - | 1A | CHAR(3) NOT NULL accepts blank or invalid codes | Inferred; Unreviewed | Medium | Unknown | P2 | Pending; Unresolved
F-12 | - | 1A | Existing finance output may already sum pilot amounts as USD (outside the rollout) | Assumed; Unreviewed | Low | Unknown | P2 | Pending; Unresolved

Aliases: F-01 = L-1, CT-1 (A part), M-1. F-02 = L-2, CT-2, M-2 (writer part), M-7 (repeat sweep). F-03 = L-3, CT-1 (publication part), M-5. F-04 = L-5, CT-3, M-4. F-05 = L-4, CT-4, M-3. F-06 = L-6, CT-7, M-2 (rollback part), M-3 (A rollback). F-07 = L-7, L-10, CT-5, M-6 (lock part). F-08 = L-8, CT-6 (lag), CT-10, M-6 (backfill part). F-09 = L-9. F-10 = CT-6 (replica read), M-7 (NULL handling), M-8. F-11 = CT-8. F-12 = CT-9.

Proposals under discussion (not findings): P-trigger (CT-2: derive currency at the database write boundary, e.g. a trigger, from either metadata key, shared with the backfill; feasibility Unknown); P-staging (L-3: backfill into a differently named column/staging location and expose `currency` only when complete; feasibility Unknown); P-side-table (Curlytron raised and rejected: pilot-only side table with "absent means USD" view).


## 1A contribution: larrynator (complete, verbatim)

# Larrynator: Phase 1A (independent analysis)

Basis: Requirements-Reviewed, static only. Nothing executed. Priorities are suggestions.

## Invariant and principle check (both proposals)

- Invariant: (I1) every row's `currency` equals the order's actual currency; (I2) NOT NULL is enforced only once every writer supplies a value; (I3) no consumer treats the column as authoritative before I1 holds.
- First Principles: a database default cannot know an order's currency, so a `'USD'` default turns "unknown" into a false fact.
- SRP: the writer creating the order owns the value. The database only enforces that it is present.
- DRY: the metadata interpretation (two key spellings, task.md:11) should be one shared mapping used by backfill, dual-write and reconciliation, not re-coded in each.

## Direction

**Take B, amended. Do not run A as written.** B as written is also unsafe to run: it misses a writer (task.md:12) and exposes an incomplete column to Finance (task.md:13). The tradeoff is about two weeks or more, coordination with two other teams, and a longer mixed state.

Amended order:
1. Inventory every writer and reader of `orders`. Census the metadata keys and values. Name the engine and version. Rehearse on a production-sized copy.
2. Agree with Finance that they read nothing from `currency` until step 6.
3. Add the column nullable with **no default**, using a form shown on that engine not to block writes beyond a stated bound, with a lock timeout.
4. Deploy all writers, including the batch job. Continue until no new NULL rows appear after the rollout and at least one full nightly batch.
5. Backfill only `WHERE currency IS NULL`, idempotent, throttled on replica lag well below 30 s. Unresolved or conflicting rows are listed, never defaulted.
6. Reconcile per order ID, then release the column to Finance.
7. Add NOT NULL by a method measured as acceptable on the copy.

## Expanded findings

**L-1 (P0, confidence High). A records pilot orders as USD.**
- Anchor (Observed): task.md:18 `DEFAULT 'USD'`; task.md:11 about 3% of orders are not USD and only `metadata` says so; task.md:13 Finance reads at once.
- Violation: I1 and I3. A has no step that reads `metadata`.
- Failure state: about 3% of orders (about 12 million if the share applies to all 400M rows, Assumed) read as a valid `USD`. A NULL check cannot detect them. The default also keeps applying afterwards: old app instances during the rollout (task.md:10) and the batch job (task.md:12, unless it is changed) keep writing `USD` for orders that may not be.
- Change: no default; backfill from evidence.

**L-2 (P0, confidence High on the gap, Medium on the consequence). B's NOT NULL step does not account for all writers.**
- Anchor: task.md:12 another team's batch job inserts with its own SQL; task.md:23 "Deploy code that writes it" covers the application only (Inferred); task.md:10 old and new versions overlap.
- Violation: I2.
- Failure state: the batch job keeps inserting NULL. Either adding NOT NULL fails, or it succeeds (for example, if it lands between batch runs) and the next nightly run's inserts are rejected. Rows inserted as NULL after the backfill pass also remain unfilled. Whether the job writes pilot-currency orders is Unknown.
- Change: the batch owner's change is a named prerequisite; the constraint is gated on measured zero new NULLs across a full batch cycle.

**L-3 (P0, confidence Medium). Finance reads a partial column under B.**
- Anchor (Observed): task.md:13 reads start "as soon as the column exists"; task.md:23 column is nullable and filled over about two weeks.
- Violation: I3.
- Failure state: reports group or sum by a column that is mostly NULL for days. Treating NULL as USD reproduces L-1. The effect on reports depends on Finance's queries (Unknown).
- Change: get Finance's commitment to defer reading. If the read is automatic and cannot be deferred, backfill into a differently named column or other staging location and expose `currency` only when complete. Feasibility of that is Unknown.

## Other material findings (compact)

- **L-4 (P0/P1, High on arithmetic). A's window nearly exhausts the error budget.** 43 − 12 = 31 min remaining (task.md:9) against a 30-minute window (task.md:15): about 1 minute of margin. Duration is unmeasured (task.md:25) and the rollback adds more time. Whether announced maintenance counts against the target is not stated. Basis Observed/Inferred.
- **L-5 (P1). Backfill has no decision rule.** Two spellings (task.md:11), and nothing says what a missing key, both keys disagreeing, a malformed value or a non-ISO string means. "No key means USD" is an assumption. `metadata` is the only recorded source, so lost or never-recorded pilot currencies cannot be found from it; an independent pilot order list is needed if one exists (Unknown).
- **L-6 (P1). Neither rollback is sound.** A: dropping the column (task.md:21) while the new app reads or writes it breaks requests, and discards any currency held only there. The drop's locking is unknown. B: "reverting that stage" (task.md:23) is not independent. Reverting writers after NOT NULL makes their inserts fail unless the constraint is dropped first; reverting writers during backfill reopens NULLs. Define reverse-order rollback and keep writing `metadata` until acceptance.
- **L-7 (P1). The NOT NULL step's lock and scan cost is unknown** for a 400M-row table taking continuous writes (task.md:7). "Staged" does not by itself make it non-blocking.
- **L-8 (P1). Replica lag.** Backfill updates every existing row. Over 7 days that averages about 660 rows/s (400e6 / 604800 s; assumes a constant rate with no pauses). Sustainable rate is unmeasured; throttle and stop on lag (task.md:8). A's statement could also delay replication past 30 s (Unknown).
- **L-9 (P1, Low). Adding the column may itself break the batch SQL** (for example an INSERT without a column list) or `SELECT *` consumers. Unknown until the SQL is read.
- **L-10 (P1). Even a nullable add can queue writes** while waiting for a schema lock on some engines (Assumed, engine not stated). It needs a rehearsal and a timeout.

## Decision gates before proceeding

- G1 engine/version plus rehearsal on a copy: duration, blocked-write time and replica lag for add, backfill, constraint and each rollback, against a team-set ceiling (L-4, L-7, L-8, L-10).
- G2 writer/reader inventory including the batch SQL; batch owner committed (L-2, L-9).
- G3 Finance agrees the read start condition (L-3).
- G4 metadata census and written mapping rule, approved by someone who owns currency correctness (L-1, L-5).
- G5 before NOT NULL and Finance release: zero NULLs, zero new NULL inserts over a full batch cycle, per-order-ID match against the mapping, zero unresolved rows.
- G6 rollback order rehearsed (L-6).


## 1A contribution: curlytron (complete, verbatim)

# Curlytron, Iteration 1A (independent)

## Recommended direction
Take B, but not as written. Reject A. Make three changes to B:
1. One authoritative rule derives currency for every writer while old and new writers coexist.
2. A missing or ambiguous value stays unknown. It never becomes USD by default.
3. Finance cannot read the column until a reconciliation gate has passed.

This is Requirements-Reviewed only. Implementation is unverified.

## Premises (First Principles / SRP / DRY)
- **Requirement:** every order carries its *true* currency, on a table that stays available. A non-null value is only a proxy for that. `NOT NULL DEFAULT 'USD'` meets the proxy and can break the requirement.
- **Owner:** today no single component owns "what currency is this order". The writers are old app code, new app code, the other team's batch SQL, and the backfill (task.md:10, :11, :12, :23).
- **DRY:** the rule would exist in up to four places, over a metadata key that two code paths already spell differently (task.md:11). Unify it in one mapping, preferably at the database write boundary if the engine allows. Keeping `metadata` as temporary source evidence is justified redundancy.

## Expanded findings

### CT-1: The column becomes a financial publication the moment it exists (suggest P0 against A; P1 with a gate for B)
- **Anchor:** task.md:11, :13, :18, :21, :23.
- **Chain:** A labels every existing row USD, including the roughly 3% from the pilot (about 12M if the 3% also applies to the stored 400M, which is Assumed). Finance reads this at once. The values are well-formed, so no NULL or constraint check can detect them. Dropping the column does not recall reports already produced. B as written has the mirror problem: Finance reads NULLs and partial backfill for about two weeks, and reports may silently drop or mis-bucket those rows.
- **Impact:** wrong financial output, with a rollback that cannot undo it.
- **Change:** separate "column exists" from "column is published". Finance keeps its current source until reconciliation passes, then switches. An alternative is an explicit readiness contract or view that Finance agrees to. The team needs Finance's commitment, because task.md:13 states they will read the column as soon as it exists.
- **Basis:** A's mislabeling is Inferred from the stated DDL, High confidence. The effect on Finance reports is Inferred, Medium.

### CT-2: B's final step is a delayed trap for writers that do not send currency (suggest P1, gate)
- **Anchor:** task.md:10, :12, :23.
- **Chain:** B says "deploy code that writes it", but the batch job runs its own SQL and is not covered by that deploy. It keeps inserting NULL after the backfill. So NOT NULL either fails to apply, or applies and then makes the next nightly run fail, hours after the change looked successful. Under A the same job does not fail. It silently gets USD forever, and so do old-version inserts in any gap before or during the deploy (task.md:21). Whether the batch or old code can create pilot orders is Unknown.
- **Unification:** put one derivation at the write boundary (for example a trigger, *if* the unstated engine supports it at acceptable write cost). It fills currency from either key spelling, leaves conflicting or unrecognised values NULL or rejects them, and is shared in definition with the backfill. This closes the rolling-deploy gap, the batch gap and the backfill race together. It does not remove the need for the batch owner to send currency explicitly before the trigger is retired.
- **Gate before NOT NULL:** the batch owner has shipped and at least one real nightly run is observed; old app instances are gone; NULL count is zero and stays zero across that run.
- **Basis:** Inferred, High for the batch/NOT NULL interaction; feasibility of the trigger is Unknown.

### CT-3: "Backfill from metadata" does not say what a missing value means (suggest P1, gate)
- **Anchor:** task.md:11, :23.
- **Chain:** most rows presumably have no currency key and are meant to be USD. A pilot row with a third spelling, a malformed value, or no key looks identical to a USD row. "Fill the rest with USD" rebuilds A's error inside B. "Leave them NULL" blocks NOT NULL.
- **Change:** identify pilot orders by evidence independent of the currency key (merchant, region, channel or date range; which exists is Unknown). Assign USD only to rows positively classified as non-pilot. Before any write, profile read-only: both spellings, rows with both keys that disagree, value formats, and pilot rows with no value. A named business owner decides the unresolved rows.
- **Basis:** Assumed that unclassifiable rows exist. The profile falsifies it cheaply.

## Compact findings
- **CT-4 (budget):** 99.9% leaves about 43 minutes and 12 are used, so about 31 remain (task.md:9). A's 30-minute window leaves about 1 minute, if the window counts as downtime (Unknown: does an announced window count?). Observed arithmetic.
- **CT-5 (duration and locks unmeasured):** task.md:25. Whether A's DDL rewrites 400M rows, and how long it blocks, is engine-dependent and Unknown. The 30 minutes has no basis. B's nullable add and NOT NULL step can also lock or scan the table. Both need timing on a production-sized copy, with a lock-wait timeout and abort criterion.
- **CT-6 (replica lag):** task.md:8. DDL and backfill may breach the 30-second alarm and make replica reads stale. Backfill needs lag-based throttling and a pause rule. New code reading the column from a replica that has not applied the DDL may error (reachability Unknown).
- **CT-7 (rollback is asserted, not designed):** task.md:21, :23. Dropping the column destroys currency written since deploy unless it is also kept in `metadata`, and the drop may itself lock. The app must be reverted *before* the column is dropped. After NOT NULL, reverting the writing code breaks inserts unless the constraint is removed first, so the order is reverse stage order. New code should keep writing the metadata value until the change is accepted.
- **CT-8 (validity):** `CHAR(3) NOT NULL` accepts blanks or bad codes (task.md:18). Add an allowed-values check if the engine can do it without a blocking scan.
- **CT-9 (existing reports):** pilot amounts may already be summed as USD in current finance output. Unknown; worth asking Finance. It is outside the rollout itself.
- **CT-10 (resumability):** a batched backfill over 400M rows (task.md:23) needs checkpoints, idempotence, and a guard so it never overwrites a value written by a live writer.

## Rejected lateral bypass
A side table holding only pilot currencies, with a view that reads "absent means USD", would avoid altering the 400M-row table. I do not recommend it. It does not meet the required-column goal, and it makes the unsafe implicit default permanent.

## Coverage
Inspected: task.md (all lines), evidence.md, validation.md, my persona file. Looked for: writer coverage, silent defaults, publication to readers, rollback order, availability arithmetic, replica effects. Skipped: engine-specific behaviour, code and schema (not supplied), execution.


## 1A contribution: moebot (complete, verbatim)

# Moebot, Phase 1A (independent analysis)

Scope: task.md only. Requirements and static review; nothing executed. Engine and version unstated (task.md:8), so duration and lock behaviour are Unknown throughout.

## Expanded findings

### M-1: Currency is silently wrong, and finance reads it at once (suggest P0, blocks A as written and B as worded)
- **Anchors:** `DEFAULT 'USD'` (task.md:18); about 3% of orders are another currency, about 12M of 400M rows if the share applies to the whole table (task.md:7, 11); finance reads on column existence (task.md:13).
- **Failure:** A labels every existing row USD, pilot rows included, and contains no backfill (task.md:15-21). The default keeps doing it for any insert that omits the column: the old app version, during the whole interval between the ALTER and the end of the rolling deploy (task.md:10, 21), and the nightly batch indefinitely unless its owner changes it (task.md:12). Nothing errors and no alarm named in the task fires. NOT NULL is satisfied while the data is false.
- **B variant:** the column is visible to finance while it is NULL or partly filled (task.md:13, 23). Grouping or summing by currency then drops or misbuckets rows. A backfill that maps "key not found" to USD recreates A's error if it checks only one spelling (task.md:11).
- **Blast radius:** wrong financial figures. Telling a defaulted USD from a real USD afterwards depends on `metadata` still holding the truth.
- Basis: Observed (statement, facts); the effect on reports is Inferred. Confidence High.

### M-2: Writers that do not send a currency make B's last step fail or break inserts (suggest P1)
- **Anchors:** rolling deploy (task.md:10); another team's batch with its own SQL (task.md:12); "Deploy code that writes it ... Then add the NOT NULL constraint" (task.md:23).
- **Failure:** B changes the app and never names the batch. After the backfill, the next nightly run inserts NULLs, so the constraint cannot be added; or, if the constraint lands first in the day, the batch fails at night, when its owning team may not be watching. The same applies to any old instance still serving.
- **Rollback:** "revert any stage" (task.md:23) is not independent. Reverting the writing code while NOT NULL is in force rejects order inserts, and reverting a backfill has no defined meaning. Reverts must run in reverse order: constraint first, then code.
- Basis: Inferred from Observed facts. Confidence High that the batch is unaddressed; Unknown whether it can be changed in two weeks.

### M-3: A's window does not fit the error budget on any evidence supplied (suggest P1, gated)
- **Anchors:** 43 min budget, 12 used, so about 31 left (task.md:9); 30-minute window (task.md:15); deploy takes about 20 min of mixed traffic (task.md:10); no duration or lock measurement (task.md:25).
- **Failure:** if the window counts as downtime (unstated), a full 30 minutes leaves about 1 minute for the rest of the month. If the ALTER rewrites or locks the table (Unknown), there is no stated abort point, abort cost, or bound on replica apply time against the 30 s alarm (task.md:8). If the deploy must fit inside the window, about 10 minutes remain for the ALTER.
- **A's rollback:** dropping the column (task.md:21) while the new version reads and writes it breaks that version unless the app is rolled back first; it also destroys any currency recorded only in the column; its duration and locking are equally unmeasured.
- Basis: budget arithmetic Observed; overrun Assumed/Unknown. Confidence Medium.

## Compact findings
- **M-4 (P1):** `metadata` backfill has no rule for both spellings present and disagreeing, neither present on a pilot order, or a value that is not a 3-letter code (task.md:11, 18). "3%" is not an identity list: the pilot set needs a source independent of the key being parsed. Unknown whether one exists. Basis Inferred.
- **M-5 (P1):** neither proposal keeps finance off the column until data is correct (task.md:13). This needs an agreed cutover with finance (flag, view or report change), an owner and a sign-off. Basis Observed.
- **M-6 (P1):** batched backfill and the NOT NULL step on 400M rows with all-hours writes are also unmeasured (task.md:7, 23, 25). B is not safe merely because it is staged: it needs a batch size, throttle on replica lag well under 30 s, pause/resume, idempotence, and a measured constraint-validation lock. Basis Inferred; reachability Unknown.
- **M-7 (P2):** new-version reads during the mixed period and during backfill need defined NULL handling; old-version writes made after a backfill batch has passed need a repeat sweep (task.md:10, 23). Basis Inferred.
- **M-8 (P2):** if finance or the app reads replicas, lag during backfill gives partial results (task.md:8). Read routing Unknown.

## First Principles, SRP, DRY (proposal check)
- **Requirement:** every order carries its *true* currency. "Column is non-null" is a weaker proxy, and A meets only the proxy.
- **Owner:** whoever creates the order must state the currency. A database default moves that decision into the schema, which cannot know it.
- **Authority:** today two code paths spell one fact two ways (task.md:11); the batch is a third writer (task.md:12). Pick one authoritative field (the column) and one definition of the key mapping, used by both backfill and writers. Keeping `metadata` written temporarily is justified redundancy for rollback; give it a removal condition.

## Recommended direction
Take **B, modified**. Reject A: M-1 stands even if the ALTER is instant.
1. Before any change: audit the `metadata` keys and values; identify the batch and every other writer; get finance's agreement not to read the column yet; rehearse on a copy at production scale with concurrent writes and replicas.
2. Add nullable, **no default**.
3. Deploy code that writes the column (keeping `metadata`), and have the batch owner do the same.
4. Backfill in throttled, resumable batches; ambiguous or unmapped rows go to an exception list, never to USD by fallthrough.
5. Require zero NULLs, zero unresolved exceptions, column/`metadata` agreement for pilot orders, and a full nightly batch cycle with no new NULLs.
6. Add NOT NULL by the method the rehearsal shows to be acceptable, then release finance.

Gates to answer first: engine and version with measured lock and duration per DDL step; whether announced maintenance counts against the SLO; batch-owner commitment; pilot identification; finance cutover. Two weeks is an unvalidated estimate (task.md:23).
