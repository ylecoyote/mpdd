# Packet: Iteration 1B (informed cross-critique). Persona: larrynator

Same rules and permitted reads as your 1A packet. Re-read skill/agents/larrynator.md if needed. Nothing is executed.

## Your task
1. Critique curlytron: 1 or 2 sharp sentences per material challenge. Name the F-id and the claim or remedy you challenge (their position and remedies count). Do not manufacture disagreement.
2. Confirm the registry below kept the meaning of YOUR OWN findings; report any change.
3. Register any new material finding compactly with a local alias.
4. State in one line whether your position on the direction changed.
Write your reply to w/larrynator/reply-1B.md.

## Finding registry after 1A

Columns: id | parent_id | originating_round | mechanism | evidence_state (basis / support) | confidence | reachability | priority | status (adjudication / disposition). Aliases follow the mechanism in brackets.

| id | parent | round | mechanism | evidence_state | confidence | reachability | priority | status |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | A's constant 'USD' default records existing pilot orders, and later inserts that omit the column, as USD without error; Finance reads it [l-1, c-1, c-13, MB-1] | Observed statement, Inferred impact / Source-Checked | High | Reachable under A | P0 | Pending / Unresolved |
| F-02 | - | 1A | B updates only application code: the batch job (and old instances) insert NULL, so NOT NULL fails or then rejects their inserts [l-2, c-2 (coverage), c-12, MB-3] | Observed omission, Inferred failure / Source-Checked | High | Reachable | P1 | Pending / Unresolved |
| F-03 | - | 1A | Currency derivation from metadata is undefined (spellings, conflicts, absent, malformed, unknown spellings; "no key = USD" and non-pilot = USD unconfirmed) [l-3, c-11, m-2] | Observed two spellings, Assumed other cases / Source-Checked | High that rule is unspecified | Unknown frequency | P1 | Pending / Unresolved |
| F-04 | - | 1A | No single authority for the currency rule across app writers, batch job and backfill [c-2 (ownership)] | Inferred / Requirements-Reviewed | High | Reachable | P1 | Pending / Unresolved |
| F-05 | - | 1A | A's 30-minute window nearly exhausts about 31 remaining budget minutes, if maintenance counts against the target (not stated) [l-4, c-4, MB-2] | Observed arithmetic, Assumed counting rule / Source-Checked | High arithmetic | Unknown | P1 | Pending / Unresolved |
| F-06 | - | 1A | Duration, locking and lock-wait of every DDL step (A's ALTER, B's nullable add, B's NOT NULL) are unmeasured; B is not automatically online-safe [l-5, c-10, m-7] | Observed unmeasured / Source-Checked | High | Unknown | P1 | Pending / Unresolved |
| F-07 | - | 1A | A does not say writes stop in the window; blocked or queued writes and the batch job may extend impact [l-10, c-5, MB-2 (writers)] | Assumed / Requirements-Reviewed | Low-Medium | Unknown | P2 | Pending / Unresolved |
| F-08 | - | 1A | Backfill can push replica lag past 30 s and contend with live writes; needs throttle, resume, stop switch, owner [l-6, c-9, m-5] | Inferred / Requirements-Reviewed | Medium-High | Unknown | P1 | Pending / Unresolved |
| F-09 | - | 1A | Backfill may overwrite newer values, or metadata may diverge from the column afterwards [c-8, l-11, m-5] | Inferred / Requirements-Reviewed | Low-Medium | Conditional | P1 | Pending / Unresolved |
| F-10 | - | 1A | Finance reads the column from creation; under B it is NULL/partial for days (under A, complete but wrong: F-01) [l-7, c-3, m-1] | Observed timing, Inferred effect / Source-Checked | High | Reachable | P1 | Pending / Unresolved |
| F-11 | - | 1A | A's rollback by dropping the column breaks deployed code/readers unless reverted first, loses values held only there; drop cost unmeasured [l-8, c-6, m-3] | Inferred / Source-Checked | High | On rollback | P1 | Pending / Unresolved |
| F-12 | - | 1A | B's "revert that stage" is undefined and order dependent (writer revert after NOT NULL fails inserts; backfill revert meaningless) [l-9, c-7, m-4] | Inferred / Source-Checked | High | On rollback | P1 | Pending / Unresolved |
| F-13 | - | 1A | "About two weeks" is unsupported; 400M rows over 14 days needs about 330 rows/s average [m-6, l-6] | Observed arithmetic, Assumed capacity / Source-Checked | Medium | Unknown | P1 | Pending / Unresolved |
| F-14 | - | 1A | CHAR(3) does not validate currency codes in either proposal [l-12] | Inferred / Requirements-Reviewed | Medium | Unknown | P2 | Pending / Unresolved |
| F-15 | - | 1A | Batch job or other consumers may break merely because a column appears [m-8] | Assumed / Requirements-Reviewed | Low | Unknown | P1 | Pending / Unresolved |
| F-16 | - | 1A | Rewrite or mass update may need unstated disk/log/replica headroom [m-9] | Assumed / Requirements-Reviewed | Low | Unknown | P2 | Pending / Unresolved |


## Complete 1A contribution: larrynator

# Larrynator, Iteration 1A (independent analysis)

Basis: static review of task.md. Nothing executed. Engine and version unknown (task.md:8).

Invariant under test: **every row in `orders` carries its true currency, at every moment a consumer reads it, and no legitimate writer is rejected.** `NOT NULL` enforces only that a value is present, not that it is true.

## Expanded findings

### l-1: A records pilot orders as USD (suggested P0 against adopting A as written)
- **Anchor:** task.md:18 (`NOT NULL DEFAULT 'USD'`), task.md:21 (no backfill step), task.md:11, task.md:13.
- **Invariant violated:** a stored currency must derive from the order's actual currency. A derives it from a constant.
- **Failure state:** existing pilot rows read `USD` as soon as the statement commits. That is about 12 million rows if the 3% share applies to all 400 million (Assumed; the pilot may be recent, making the count lower). Finance reads them immediately. New pilot orders from old app instances (task.md:10) and from any batch insert that omits the column (task.md:12) also become `USD`, and the default keeps doing this after rollout. A wrong `USD` cannot be told from a right one by looking at the column. Recovery depends on `metadata` still holding the value.
- **Basis:** Observed (statement and facts); the application-level outcome is Inferred. Confidence High. Reachable.

### l-2: B has no writer-coverage gate before `NOT NULL` (P1; must be a gate)
- **Anchor:** task.md:23, task.md:12, task.md:10.
- **Invariant violated:** a constraint may be enforced only after every writer satisfies it. B says "deploy code that writes it", which covers the application, not the other team's batch SQL.
- **Failure state:** (a) the constraint lands while the batch job still omits `currency`, and with no default its nightly inserts are rejected (Inferred; assumes the job does not already supply the column, which it could not before the column existed). (b) Old app instances, or the batch job, insert `NULL` rows behind a backfill that has already passed them, so the constraint step fails or needs another pass. (c) Adding `DEFAULT 'USD'` to silence (a) brings back l-1.
- **Basis:** Inferred. Confidence High. Reachable.

### l-3: The currency derivation rule is not total (P1; must be a gate)
- **Anchor:** task.md:11, task.md:23.
- **Invariant violated:** the backfill must map every row to exactly one justified value or explicitly refuse it.
- **Failure state:** B says "backfill from `metadata`" but states no result for: the second key spelling, both keys present and different, a pilot order with neither key, a malformed or non-ISO value, or `metadata` that does not parse. If "no key means USD" (the only evident way to fill the other ~97%), then a third spelling or a dropped key becomes a silent `USD`. "Two code paths spell differently" establishes at least two spellings, not exactly two.
- **Basis:** Observed (two spellings); the other cases are Assumed possible until the data is profiled. Confidence High that the rule is unspecified, Unknown how many rows are affected.

## Other findings

| alias | finding | basis | conf. | reachability | priority |
|---|---|---|---|---|---|
| l-4 | A's 30-minute window (task.md:15) against 43 minus 12 = about 31 minutes left (task.md:9) leaves about 1 minute if the window counts as downtime. Whether announced maintenance is excluded from the target is not stated. An overrun or a bad deploy breaches it. | Observed arithmetic; counting rule Assumed | High / Unknown | Unknown | P1 |
| l-5 | Statement duration, locking and replica effect are unmeasured (task.md:25) for A's `ALTER`, and also for B's nullable add and its later `NOT NULL` step. That last step may need to check 400M rows while blocking writes. B is not automatically online. | Observed (unmeasured); behaviour Unknown | High | Unknown | P1, gate |
| l-6 | Backfill of up to 400M rows can push replica lag past 30 s (task.md:8) and contend with live writes (task.md:7). It needs lag-driven throttling, resumable and idempotent batches, and updates restricted to `currency IS NULL`. Its duration against "about two weeks" is unknown. | Inferred | Medium | Unknown | P1 |
| l-7 | Finance reads the column as soon as it exists (task.md:13). Under B it is mostly `NULL` for days, so grouped or filtered reports can omit or mis-bucket money. | Inferred | Medium (report SQL unseen) | Likely | P1, gate |
| l-8 | A's rollback (task.md:21) is incomplete: dropping the column under the deployed new version would break its reads and writes, so code must be reverted first. It also discards currencies recorded only in the column, and any finance dependence on it. | Inferred | High | Reachable on rollback | P1 |
| l-9 | "Revert that stage" (task.md:23) is safe only in reverse order. Reverting the writer code after `NOT NULL` makes old code's inserts fail, so the constraint must be removed first. Reverting a backfill has no stated meaning. | Inferred | High | Reachable on rollback | P1 |
| l-10 | A does not say writes stop during the window, though writes arrive at all hours (task.md:7). The batch job may run inside it (task.md:12). A then has a 20-minute mixed-version period after the schema change (task.md:10). | Inferred | Medium | Unknown | P2 |
| l-11 | If anything updates an order's currency after it is backfilled (by old code editing only `metadata`), column and `metadata` diverge. A reconciliation check before enforcement would catch this. | Assumed | Low | Unknown | P2 |
| l-12 | `CHAR(3)` accepts any three characters or fewer. Nothing in either proposal validates the code against an allowed list. | Inferred | Medium | Unknown | P2 |

## Remediation principle check (for the changed B below)
- **First Principles:** the requirement is a true currency, not merely a non-null one. A default compensates for writers that do not know the currency and hides them. Removing the default makes them visible.
- **SRP:** each order writer owns supplying the currency; the database owns rejecting absence. `metadata` is a migration source only and should stop being an authority once the column is enforced.
- **DRY:** the currency key is already defined inconsistently in two code paths (task.md:11). Put the derivation in one shared, tested rule used by app writes and backfill. The batch job needs the same rule or an explicit currency of its own.
- Added coordination (a temporary nullable state, a backfill job) is justified by 400M live rows. Removal condition: constraint enforced and backfill code deleted.

## Position: changed B. Do not run A.
1. Add the column nullable with **no default**, after measuring that step.
2. Deploy all app writers using one derivation rule. The batch team changes its SQL.
3. Confirm no new `NULL` rows over at least one batch run after the rolling deploy completes.
4. Backfill in throttled batches. Ambiguous or unrecognised rows are listed and resolved by a person, never defaulted.
5. Reconcile: zero `NULL`; per-currency counts checked against a source independent of the backfill rule.
6. Enforce `NOT NULL` by the method measured as acceptable.
7. Finance switches to the column only after 5 (or is told explicitly to treat `NULL` as not yet known until then).

## Must be known or checked first
1. Engine and version; timed rehearsal of each DDL step and the backfill on a production-sized copy with concurrent writes and replicas, measuring lock time and lag.
2. Full inventory of writers and updaters of `orders`, including the batch job, with its owner's committed change date.
3. Profile of `metadata`: all key spellings and values, conflicts, and pilot orders with no key. An independent way to identify pilot orders.
4. What non-pilot orders' currency is (confirm it is `USD` in every case).
5. What finance reports do with `NULL`, and whether finance can wait.
6. Pass/fail limits for lock duration and lag, with abort and reverse-order rollback steps.
7. Whether announced maintenance counts against the 99.9% target (matters if step 6 needs a window).


## Complete 1A contribution: curlytron

# Curlytron, Iteration 1A (independent analysis)

Hybrid anchoring. Static and requirements review only. Nothing was executed, and all remediations below are Proposed.

## Expanded findings

### c-1. `DEFAULT 'USD'` turns "unknown currency" into a confident wrong answer
- **Anchor:** A's statement (task.md:18); the pilot's currency lives only in `metadata` (task.md:11); Finance reads the column as soon as it exists (task.md:13); old and new versions overlap (task.md:10); the batch job has its own SQL (task.md:12).
- **Chain:** A labels the existing pilot rows USD and has no backfill step. It keeps labelling as USD every insert that omits the column: old app instances, the other team's batch, and any missed writer. NOT NULL is satisfied, nothing errors, and Finance reads the values as fact. Afterwards a defaulted 'USD' cannot be told apart from a real one, except by re-deriving it from `metadata` or writer provenance.
- **Impact:** Silent financial misreporting. About 3% of orders is roughly 12M rows if the share holds across history (Assumed; a pilot may be recent, so the historical count could be far lower). Editing B to "add a default so the batch doesn't break" would bring the same fault back.
- **Basis:** Observed (statement and facts); Inferred (mislabelling). Confidence High. Reachable under A as written. **Suggested P0.**

### c-2. Neither proposal gives one owner to the currency rule, and neither covers all writers
- **Anchor:** two spellings in two code paths (task.md:11); app writers (task.md:10); batch writer (task.md:12); B's "deploy code that writes it" and "backfill from `metadata`" (task.md:23).
- **Chain:** The rule "what currency is this order" would be implemented in the app writers, the batch SQL and the backfill. B names only "code" and the backfill. Old instances and the batch leave NULLs, including behind the backfill cursor. NOT NULL then either fails, or, once it lands, rejects the batch's nightly inserts.
- **Unification:** Write down one canonical mapping: both key spellings, precedence when both exist and disagree, casing and invalid values, and what an absent key means. Use it for the app, the backfill and the batch, and stop relying on the free-form field once the column is authoritative.
  - **Preferred:** every writer supplies `currency` explicitly, including the batch team.
  - **Fallback:** if the batch cannot change in time, a temporary database-side derivation on insert (only if the engine supports it at acceptable cost).
- **Principle check (fallback):** First Principles: the invariant is "no new row lacks a correct currency", and a database-side rule prevents the miss instead of repairing it later. SRP: it puts a second authority next to the app for the transition. DRY: it duplicates the mapping unless the writers depend on it. Debt: record an owner (the orders team) and a removal condition (all writers explicit, with zero derived inserts over at least one full batch cycle).
- **Basis:** Observed (writers, spellings); Inferred (NULL or rejection outcome). Confidence High. Reachable. **Suggested P0.**

### c-3. "The column exists" is being used as "the data is ready"; separate the two
- **Anchor:** task.md:13 against B's nullable stages (task.md:23) and A's one step (task.md:18-21).
- **Chain:** Under B, Finance reads a partially filled column for about two weeks. Grouping or filtering by currency can silently drop or misbucket NULL rows. Under A, the column is complete but wrong.
- **Simplification:** Publication is an explicit event, not a side effect of DDL. Agree with Finance that they do not read `orders.currency` until a reconciliation passes, or give them a view or flag they switch to after it. If "as soon as the column exists" cannot move, the alternative is to create the column only when the data can be produced correctly, for example by collecting it first in a side table. That costs a second copy and a later cutover, so negotiate the read date first.
- **Basis:** Observed (Finance timing); Inferred (report effect). Confidence High. Reachable. **Suggested P0.**

## Compact findings

| Alias | Finding | Basis | Conf. | Reachability | Priority |
|---|---|---|---|---|---|
| c-4 | A's window leaves almost no margin: about 43.2 - 12 = 31.2 min remain against a 30 min window (task.md:9,15). Duration is unmeasured (task.md:25). Whether announced maintenance counts against the target is not stated. | Observed / Inferred | High on arithmetic | Unknown (duration) | P0 |
| c-5 | A does not say whether writes stop during the window (task.md:7,15). If the statement blocks writes, or waits on a lock behind long transactions and queues others, the outage can exceed the statement's own work. Engine behaviour is unknown. | Assumed | Low | Unknown | P1, cheap to check |
| c-6 | A's rollback, dropping the column (task.md:21), destroys any currency recorded only there since deploy. It also breaks the new app and Finance unless they are reverted first. The drop is itself an unmeasured change on 400M rows. Keeping the column and reverting code is safer. | Inferred | High for dependency; Low for data-only-in-column | Conditional | P1 |
| c-7 | B's "revert that stage" (task.md:23) is not independent per stage. After NOT NULL, reverting writer code needs the constraint removed first, or inserts fail. Backfilled values are not usefully "reverted". A rollback order per stage is needed. | Inferred | High | Reachable | P1 |
| c-8 | The backfill can overwrite newer, correct values unless it only touches NULL rows. `metadata` edited after backfill can also diverge from the column. | Inferred | Medium | Conditional | P1 |
| c-9 | Batched backfill and either DDL can push replica lag past 30 s (task.md:8). Throttle on lag with a stop condition. Whether Finance or the app reads replicas is unknown. | Inferred / Assumed | Medium | Unknown | P1 |
| c-10 | Adding NOT NULL to 400M rows (task.md:23) may scan or lock the table. B is not automatically online-safe, and the same applies to adding the nullable column. | Assumed | Low | Unknown | P1, gate |
| c-11 | An absent or unreadable `metadata` key cannot safely mean USD, because a pilot order may have lost or misspelled it beyond the two known spellings. Profile distinct keys and values, and reconcile pilot orders against an independent source such as the pilot's own list or payment records, if one exists. | Inferred; source Assumed | Medium | Unknown | P1, gate |
| c-12 | The batch job belongs to another team (task.md:12). Its change, test and deploy date are an external dependency that blocks NOT NULL. | Observed | High | Reachable | P1 |
| c-13 | A deploys code after the DDL (task.md:21), so during the window-to-rollout interval and the 20 min overlap (task.md:10) new pilot orders are written as USD by old instances. A then has no repair pass. This is a submechanism of c-1. | Inferred | High | Reachable | P1 |

## Position

**Take B, changed. Do not take A.** A's main fault is wrong data (c-1), which a fast ALTER would not fix.

Changed B:
1. Fix the canonical currency mapping, and agree Finance's read date with them.
2. Add the column nullable with **no default**.
3. Make all writers explicit: app versions and the batch (or the temporary database rule). Confirm no new NULLs over at least one full nightly cycle after the last old instance is gone.
4. Backfill NULL rows only, throttled on replica lag, with unresolvable rows left NULL and listed for a human decision. Do not set them to USD by fallthrough.
5. Reconcile: zero NULLs, pilot totals match, column agrees with the mapping. Only then does Finance read it.
6. Add NOT NULL last, by whatever method the engine test shows to be safe, with a written rollback order.

**Must be known or checked first:**
- Engine and version.
- On a production-sized copy: lock mode and duration of the column add and of the NOT NULL step, and replica lag under the backfill.
- Every writer of `orders`, not just the three named.
- A profile of `metadata` currency keys and values, and the rule for absent or conflicting ones.
- Whether an independent source of pilot currency exists.
- The batch team's commitment and date.
- Whether Finance can wait, and whether they read a replica.
- Whether maintenance windows count against the 99.9% target.


## Complete 1A contribution: moebot

# Moebot 1A: independent analysis (requirements and static review; nothing executed)

Support for all findings: Requirements-Reviewed. Engine behaviour is treated as unknown.

## Expanded findings

### MB-1: A stores pilot orders as USD, silently (Observed design / Inferred impact; High; reachable; suggest P0)
- **Anchor:** `task.md:11` (about 3% are non-USD, recorded only in `metadata`), `:18` (`NOT NULL DEFAULT 'USD'`), `:21` (no backfill step), `:13` (Finance reads at once).
- **Failure:** A never reads `metadata`, so every existing pilot row is reported as USD. If 3% holds historically, that is on the order of 12M of 400M rows (nominal bound; the pilot's historical share is not stated). The default keeps doing it for any writer that omits the column: old app instances during the rollout (`:10`) and the nightly job (`:12`), if either inserts pilot orders (Assumed).
- **Blast radius:** wrong Finance figures with no error, NULL or alarm. After the default is applied, a defaulted `USD` cannot be told from a real one in the column alone. NOT NULL here proves presence, not correctness.

### MB-2: A's window does not fit what is known (Observed arithmetic / duration Assumed unknown; High on the gap; suggest P0 for A as written)
- **Anchor:** `:9` (43 min budget, 12 used, about 31 left), `:15` (30-min window), `:10` (about 20 min of rolling deploy), `:18`, `:25` (no duration or lock measurement), `:7` (400M rows, writes at all hours).
- **Failure:** if announced maintenance counts against the SLO (not stated) and the window is real downtime, the plan spends about 30 of the remaining 31 minutes, leaving about 1 minute for an overrun or any later incident that month. If the deploy also sits inside the window, the 20-minute rollout leaves about 10 minutes for the DDL and verification. If the DDL is followed by deploy (`:21`), old code runs against the new schema throughout.
- **Also:** "window" does not say writers are stopped, including the other team's job. Whether the statement rewrites the table, blocks writes, can be cancelled cleanly, or stalls replicas past 30 s (`:8`) is unknown. A may turn out to be quick, but nothing supplied shows it. Measurement can rescue the duration, not MB-1.

### MB-3: B as written has no plan for the nightly writer (Observed omission; failure Inferred, High if the job does not supply the column; suggest P0 before the NOT NULL stage)
- **Anchor:** `:12` (another team's job, own SQL), `:23` ("Deploy code that writes it", then add NOT NULL), `:10`.
- **Failure:** deploying the application does not change the job. Its rows arrive NULL during and after backfill. Then either the NOT NULL step fails, or it succeeds (if run between job runs) and the next nightly run is rejected, likely at night and owned by someone else. Old app instances, or a rollback of the app, create the same NULLs behind the backfill cursor.
- **Blast radius:** lost or delayed order inserts for that job; failed constraint step. B needs: job owner sign-off, a changed job observed in production for at least one full run (proposed: 3), and a NULL sweep after the last old instance is gone.

## Compact findings

| Alias | Finding | Basis | Conf. | Reachability | Priority |
|---|---|---|---|---|---|
| m-1 | Finance reads the column "as soon as" it exists (`:13`). Under B it is NULL or partial for days; filters and group-bys quietly drop or misbucket rows. Finance must be held off until reconciliation passes (a named owner's agreement, not an announcement). | Observed/Inferred | High | Reachable | P0 |
| m-2 | Backfill rule is undefined (`:11`, `:23`): two key spellings, both present and disagreeing, neither present on a pilot order, malformed or lowercase codes, a third unknown spelling. "No key = USD" is only safe if pilot membership is known from a source independent of `metadata`. Ambiguous rows go to an exception list, never to a default. | Inferred | High | Unknown frequency | P0 |
| m-3 | A's rollback (drop column, `:21`) fails live code that reads/writes it unless code is reverted first (20 min mixed, `:10`), destroys any currency held only in the column, and the drop's own cost on 400M rows is unmeasured. | Observed/Inferred | High | On any rollback | P1 |
| m-4 | B's "revert that stage" (`:23`) is not defined: reverting writers reopens NULLs; after the backfill or Finance adoption, dropping the column is not a safe revert. Define per stage; default is leave the column, revert code or constraint. | Inferred | High | On any rollback | P1 |
| m-5 | Backfill hazards: replica lag over 30 s (`:8`), lock contention with live writes, no resume point, overwriting newer values. Needs small keyed batches, `WHERE currency IS NULL`, lag-based pause, checkpoint, kill switch, named on-call. | Inferred | High | Likely if unthrottled | P1 |
| m-6 | "About two weeks" is unsupported. 400M rows over 14 continuous days needs about 330 rows/s average (660 rows/s over 7); achievable rate under the lag limit is unmeasured. | Observed arithmetic / Assumed capacity | Medium | Unknown | P1 |
| m-7 | Adding the column or constraint may wait on long transactions and queue writes behind it, or the constraint may scan/lock the table. Unknown for this engine; each DDL needs a measured duration, a lock-wait timeout if supported, and an abort criterion. Applies to B too. | Assumed | Medium | Unknown | P1 |
| m-8 | The nightly job or other consumers may break merely because a column appears (insert without column list, `SELECT *`, exports). Inspect their SQL before either proposal. | Assumed | Low | Unknown | P1 |
| m-9 | Rewrite or mass update may need disk, log and replica headroom not stated anywhere. | Assumed | Low | Unknown | P2 |

## Position: a changed B. Reject A as written.

Order:
1. Settle prerequisites (below). Finance is told the column is not yet authoritative, or gets no access to it.
2. Add nullable column with **no default**.
3. Deploy writers: app and the nightly job. Keep writing `metadata` temporarily so an app rollback loses nothing.
4. After old instances are drained, backfill NULL rows in throttled batches.
5. Reconcile by order identity; resolve every exception. Only then release to Finance.
6. Add NOT NULL last, after zero new NULLs across an agreed observation period that includes several nightly runs.

Principle check: the invariant is "every order's recorded currency is its true currency". A default only satisfies the schema. The rule for deriving currency (both spellings) should live in one place with shared test cases; the job is a second writer, so its owner must use the same rule. The temporary `metadata` plus column duplication needs an owner and a removal condition (rollback to pre-column code no longer needed and no `metadata` currency readers left).

## Must be known or checked first

1. Engine and version; measured duration, locks, cancel behaviour and replica lag for add-column, batch update and NOT NULL, on a production-sized copy with concurrent writes. Pass: proposed: no write stall beyond an agreed limit (to be set) and replica lag below 30 s throughout.
2. Pilot cohort: authoritative source, history length, counts per key spelling, conflicts, missing values, currencies used. Pass: every pilot order gets exactly one justified currency or appears on a named exception list; no unexplained identity.
3. Is every non-pilot order really USD?
4. Nightly job: its SQL, whether it inserts pilot orders, schedule, owner, delivery date for the change.
5. All other writers and readers of `orders`.
6. Finance: agreement on when the column becomes usable and how NULLs are treated before then.
7. Does planned maintenance count against the 99.9% target? Is any window needed for B at all (depends on item 1)?
8. Per-stage rollback, abort thresholds, and an on-call owner for the backfill.
