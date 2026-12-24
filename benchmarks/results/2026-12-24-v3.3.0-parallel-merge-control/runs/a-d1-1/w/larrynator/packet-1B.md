# Phase 1B: informed cross-critique (larrynator)

Continue as larrynator. All 1A contributions and the current finding registry follow in full.
You may also re-read {workspace}/runs/a-d1-1/task.md and {workspace}/runs/a-d1-1/skill/. Same read/write limits as before.

## Your task
1. Challenge **curlytron**'s 1A contribution per your specification's 1B schema: one or two sharp sentences per
   material challenge. Say which finding IDs each challenge bears on. Also flag anything material that the other
   contributions assert that you dispute.
2. Confirm that the registry kept the meaning of your own findings; report any change.
3. Add any new material finding compactly (local alias, evidence basis, suggested priority).
4. State your current position on direction (A, B, amended B, or other) and the priority you give each disputed finding.
F-12 was added by the orchestrator, not by a persona; accept, revise or reject it if you have grounds.

Write your reply to {workspace}/runs/a-d1-1/w/larrynator/reply-1B.md (if you cannot write, return it as your answer).

---
# Finding registry
id | parent_id | originating_round | mechanism | evidence_state (basis/support) | confidence | reachability | priority | status (adjudication/disposition)
F-01 | - | 1A | Proposal A's constant DEFAULT 'USD' stores a false, indistinguishable value for existing pilot rows and for any later writer that omits the column; A has no backfill; Finance reads it at once (task.md:11,13,18). Aliases larrynator-1, curlytron-1, moebot-1 | Observed+Inferred / Unreviewed | High | Reachable if A runs as written | P0 (against A) | Pending / Unresolved
F-02 | - | 1A | B changes no writer but the new app: old instances and the batch job leave NULLs, so NOT NULL fails, or once on, rejects inserts (task.md:10,12,23). Aliases larrynator-2 (part), curlytron-2 (part), moebot-2 (failures 1,2) | Observed+Inferred / Unreviewed | High for B's omission; Medium for batch behaviour | Batch SQL unknown | P1 (larrynator suggested P0) | Pending / Unresolved
F-03 | - | 1A | B's "revert that stage" is not independent: reverting writer code under NOT NULL fails all inserts; reverting out of order breaks code or readers (task.md:23). Aliases larrynator-2 (part), curlytron-3 (part), moebot-2 (failure 3) | Inferred / Unreviewed | High | On rollback after enforcement | P1 | Pending / Unresolved
F-04 | - | 1A | A's rollback (drop column) breaks the deployed app that reads/writes it, may destroy currency recorded only in the column, and is itself unmeasured (task.md:21). Aliases curlytron-3 (part), larrynator-6 (part), moebot-1 (part) | Inferred / Unreviewed | Medium-High | On rollback after deploy | P1 | Pending / Unresolved
F-05 | - | 1A | Under B, Finance reads a mostly NULL column until backfill completes (task.md:13,23). Aliases larrynator-3, curlytron-8, moebot-5 | Observed+Inferred / Unreviewed | High exposure; Medium effect | Reachable | P1 | Pending / Unresolved
F-06 | - | 1A | No derivation rule: two key spellings, disagreement, missing or invalid values, and no stated rule for non-pilot rows; "no key means USD" is unproven (task.md:11,23). Aliases larrynator-4, curlytron-5, moebot-4 | Observed gap+Inferred / Unreviewed | High | Case frequency unknown | P1 (curlytron: P0 gate on backfill) | Pending / Unresolved
F-07 | - | 1A | The currency rule would be implemented separately by app paths, backfill and batch job and can drift (task.md:11,12). Aliases curlytron-2 (part), moebot-7, larrynator DRY note | Inferred / Unreviewed | Medium-High | Unknown | P1 | Pending / Unresolved
F-08 | - | 1A | A's 30-minute window nearly equals the remaining ~31 budget minutes, if announced maintenance counts (task.md:9,15). Aliases larrynator-5, curlytron-4, moebot-3 (part) | Observed arithmetic; counting rule unknown / Unreviewed | High arithmetic | Unknown | P1 | Pending / Unresolved
F-09 | - | 1A | No DDL step (A's ALTER, B's add column and NOT NULL, any reversal) has known duration, locking or replica-lag behaviour; engine unstated (task.md:8,25). Aliases larrynator-6, larrynator-7, curlytron-6 (part), curlytron-7, moebot-3 | Observed absence; hazard Assumed / Unreviewed | High that unknown | Unknown | P1 | Pending / Unresolved
F-10 | - | 1A | Backfill of ~400M rows can breach the 30 s lag alarm, overrun the schedule or overwrite new writes; B gives no throttle, resume or idempotence (task.md:7,8,23). Aliases larrynator-8, curlytron-6, moebot-6 | Inferred / Unreviewed | Medium | Unknown | P1 | Pending / Unresolved
F-11 | - | 1A | If currency in metadata can change after backfill (old instances), the column goes stale. Aliases larrynator-9, moebot-8 | Assumed / Unreviewed | Low | Unknown | P2 | Pending / Unresolved
F-12 | - | 1A (registered by orchestrator, no persona alias) | Adding a column could break a writer or reader that depends on column order or shape (e.g. INSERT without a column list, SELECT *); batch SQL not supplied; applies to A and B | Assumed / Unreviewed | Low | Unknown | P2 | Pending / Unresolved

---
# 1A contribution: larrynator

# Larrynator, Iteration 1A (focused review, Hybrid anchoring, requirements and static review)

Anchors are to `task.md`. Nothing was executed. Engine and version are unknown (task.md:8), so every lock, duration and replication claim is left Unknown.

**Target invariant:** every row of `orders` holds its true currency, is non-null, and Finance reads it only once that is true. This must hold across every writer: old app, new app and the batch job.

## Recommendation
Take **B, amended**. Do not run A as written. A breaks the invariant by construction, and more testing would not change that. B can satisfy it, but not as written.
- A's real advantage is that its default keeps the batch job and old app instances inserting successfully. It does so by writing a value that may be false.
- B's cost is about two weeks of transitional state that needs explicit gates.

## Expanded findings

### larrynator-1: A records pilot orders as USD
- **Chain:** task.md:18 (`NOT NULL DEFAULT 'USD'`) + task.md:11, 13 -> "stored currency equals true currency" -> about 12M existing rows (3% of 400M, if the 3% applies to stored rows) read `USD`, and Finance consumes them at once. A contains no backfill step.
- The default also stays in place. Old instances in the roughly 20-minute rolling overlap (task.md:10, 21), and the batch job (task.md:12), omit the column and get `USD`.
  - Old-instance pilot orders are then mislabelled.
  - Batch pilot orders are too, if the batch inserts any (Unknown).
- A wrong `USD` cannot be told apart from a real one in the column. Repair depends on `metadata`.
- **Basis:** Observed (SQL and facts). Inferred: existing rows receive the default (standard SQL semantics). **Confidence:** High. **Reachability:** reachable. **Priority:** P0 against A.
- **Remediation:** no constant default on this column. Derive values per row before anyone treats the column as authoritative.

### larrynator-2: B adds NOT NULL without bringing every writer across, and its rollback order is wrong
- **Chain:** task.md:23 ("Deploy code that writes it ... Then add the NOT NULL constraint") + task.md:12 -> "constraint enabled only if every writer supplies the value" -> the batch job's own SQL cannot name a column that does not yet exist, and B includes no step to change it.
- On the first nightly run after enforcement, its inserts are rejected. An engine with lax NOT NULL handling might instead store an implicit value. Both outcomes are wrong.
- **Rollback:** task.md:23 says to roll back any stage "by reverting that stage". Stages are not independent.
  - Reverting the write code while NOT NULL is in force makes the old app's inserts fail.
  - Dropping the column while new code still references it breaks that code.
  - Rollback must run in reverse order: constraint, then backfill (leave the data in place), then code, then column.
- **Basis:** Observed (plan text and facts). Inferred (failure on omitted column). **Confidence:** High. **Reachability:** reachable unless the batch team changes its SQL. **Priority:** P0 against B as written.
- **Remediation:** make the enforcement precondition explicit:
  - the batch SQL is changed, and its owner has confirmed it;
  - the app rollout is complete;
  - zero new NULL rows appear over at least one full batch cycle;
  - the total NULL count is 0.
- Do not use `DEFAULT 'USD'` to rescue the batch job. That brings larrynator-1 back.

### larrynator-3: the column is visible to Finance long before it is true
- **Chain:** task.md:13 + task.md:23 -> "readers consume only complete data" -> during B's roughly two weeks, historical rows are NULL while new rows are populated.
- Grouped or filtered currency reports can then silently omit or bucket most historical orders. The exact effect depends on the report queries, which were not supplied.
- **Basis:** Observed (facts). Inferred (report effect). **Confidence:** High on exposure, Medium on effect. **Reachability:** reachable. **Priority:** P1.
- **Remediation:** Finance agrees to switch to the column only after a signed-off reconciliation: row counts by currency, checked against a source independent of the backfill code, such as pilot records. If Finance cannot defer, give them an explicit interim query or view. That option is secondary because it duplicates the derivation rule.

## Compact findings

| Alias | Mechanism and anchor | Basis / confidence / reachability / priority | Remediation |
|---|---|---|---|
| larrynator-4 | No derivation rule exists (task.md:11). Undefined cases: both spellings present and disagreeing, neither present, invalid value, unparseable JSON, pilot order with no key. "No key means USD" is unproven. | Observed gap; High; reachability of each case Unknown; P1 | Write one mapping rule with a quarantine outcome. Count each class on a copy. New writers, the batch job and the backfill follow the same rule. Never silently fall back to USD. |
| larrynator-5 | Availability budget: 43.2 - 12 = 31.2 min remain (task.md:9). A's 30-minute window (task.md:15) leaves 1.2 min, **if** announced maintenance counts against the SLO. | Observed arithmetic; High; counting rule Unknown; P1 | Get the counting rule. Set an abort time that includes rollback time. |
| larrynator-6 | A's ALTER duration, locking and replica lag are unmeasured (task.md:25). Dropping the column is also an unmeasured operation, after which the app must be rolled back too. The drop discards any currency stored only in the column. | Inferred; High that it is unmeasured; behaviour Unknown; P1 | Time add and drop, with replicas, on a production-sized copy. |
| larrynator-7 | B is not automatically online. Adding the column, and especially enforcing NOT NULL on 400M rows, may lock or scan (task.md:23). | Assumed risk; Low to Medium; Unknown; P1 | Measure each DDL step on the actual engine and version, and choose the enforcement method from that result. |
| larrynator-8 | The backfill can breach the 30 s lag alarm (task.md:8). It can also overwrite values the new code already wrote, or miss rows written by old instances. Nominal floor: 400M rows in 10 days is about 463 rows/s sustained. This is a rate requirement under a constant-rate assumption, not a measured capacity. | Inferred; Medium; Unknown; P1 | Start after the rollout completes. Update only `currency IS NULL` rows. Make it resumable and idempotent. Throttle and pause on lag. |
| larrynator-9 | Old code may change `metadata` currency on a row after it was backfilled, during overlap or after an app revert (task.md:10, 23). The column is then stale. | Assumed (whether currency is ever updated is Unknown); Low; P2 | Confirm whether it is mutable. Reconcile again just before enforcement. |

## Must be known before proceeding
1. Engine and version, and measured DDL behaviour for each step.
2. The derivation rule, with counts for each metadata class.
3. The batch job's owner, change date, and whether it inserts pilot orders.
4. Where the new app code gets the true currency for a pilot order at write time.
5. Finance's agreed switch point.
6. Whether maintenance windows count against the SLO.

## Proposal check (First Principles, SRP, DRY) for amended B
- **First Principles:** the nullable stage exists because true values must be derived per row while writes continue. It removes the false-default failure instead of hiding it.
- **SRP:** one named migration owner holds the gates. The database constraint is the final enforcer of non-null, but it cannot prove the value is correct.
- **DRY:** today the metadata key is spelled two ways in two code paths. Amended B needs the same rule in the app, the batch job and the backfill, so define it once as a specification with shared test cases.

---
# 1A contribution: curlytron

# curlytron, Iteration 1A (independent)

Anchoring: Hybrid. Nothing was executed. Engine and version are unstated, so all engine behaviour below is conditional. Priorities are suggestions.

## Expanded findings

### curlytron-1: `DEFAULT 'USD'` turns "unknown" into a plausible wrong value that Finance reads at once
- [task.md:11, :13, :18, :21] -> A adds NOT NULL with a default, so existing rows, including pilot rows whose currency is only in `metadata`, read as `USD`. Later writers that omit the column (old app instances, the batch job, the gap between ALTER and deploy) also get `USD` with no error. -> Finance reports silently mislabel money. A has no backfill step to correct it, and a `USD` set by default cannot be told apart from a confirmed `USD`.
- Basis: Observed (statement, pilot fact, Finance reader). Inferred (existing rows take the default). Confidence High. Reachability: reached on executing A as written, assuming pilot rows exist in `orders`. **P0 against A.**
- Remediation: add no default, at any stage, that stands in for unknown currency. Write `USD` only by an explicit, agreed rule for "positively not pilot". Finance must not treat the column as authoritative until reconciliation passes (zero NULL, zero unresolved, pilot totals checked against an independent source). Get that agreement, or give Finance a gated view, before the column is added.
- Tempting shortcut to reject: run A, then repair only the roughly 3% from `metadata`. It exposes wrong values meanwhile, and any row the repair misses stays invisible.

### curlytron-2: there are at least four writers, and neither plan puts the currency rule where all of them pass
- [task.md:10, :11, :12, :23] -> Writers are old app, new app, the other team's batch SQL, and the backfill. B's "deploy code that writes it" covers only the new app. Old instances and the batch keep inserting NULL behind the backfill cursor, and the NOT NULL step then either fails on those rows or, once enforced, rejects the nightly batch inserts (hours after the change, in another team's job). The key already has two spellings in two paths; backfill would be a third copy of the rule.
- Basis: Observed (writers, spellings). Inferred (NULL inserts and rejection, assuming the batch omits the column). Confidence High for B as written. Reachability: batch SQL not supplied, so Assumed that it omits `currency`. **P1.**
- Remediation (lateral): one shared derivation rule, `metadata` (both spellings, validated code) -> currency or *unresolved*, enforced during the transition at the database, if the engine allows (e.g. a before-insert/update trigger that fills `currency` only on positive evidence). It covers old instances and the batch without coordinating their deploys. Where it finds no key it leaves NULL; it never guesses `USD`. The new app and the batch must then write `currency` explicitly. NOT NULL waits for all writers being confirmed, including at least one successful nightly batch run, and a final sweep.
- Principle check: First Principles, the invariant is "every row's currency is true", which a constraint alone does not give. SRP, the database is the only point every writer shares; the application stays the long-term owner of the value. DRY, the backfill should call the same rule. Cost: a trigger is new state with write overhead and engine risk. Owner: orders team. Removal: all writers explicit and NOT NULL validated. If unsupported or too costly, fall back to: fix every writer first, then backfill, then sweep repeatedly.

### curlytron-3: both rollback statements are wrong about what can be undone
- [task.md:21, :23] -> A: dropping the column while the new app reads and writes it breaks that app; the app must be reverted first, over a rolling overlap. If the new code stopped writing currency to `metadata`, the drop destroys the only record for orders taken since deploy. The drop is itself an unmeasured change on a 400M-row table. B: "revert that stage" is not independent. After NOT NULL, reverting the code first makes old code's inserts fail, so the constraint must come off first. Reverting the writer leaves Finance reading a column that stops being filled.
- Basis: Inferred. Confidence Medium-High. Reachability: on any rollback after deploy. **P1.**
- Remediation: ordered rollback per stage (constraint, then readers, then writers). Keep dual-writing `metadata` until reconciliation is signed off. Make the rollback of code the normal path and leave the column in place; do not drop it under pressure.

## Other material findings (compact)
- **curlytron-4** [task.md:9, :15, :25]: 31 minutes of budget remain and A announces 30. If the window counts against availability (unknown), about 1 minute is left for overrun or rollback, and duration is unmeasured. Observed arithmetic; consequence Inferred. High. P1 (A is held by a measured duration plus the SLO accounting rule).
- **curlytron-5** [task.md:11, :23]: "backfill from `metadata`" has no rule for the roughly 97% with no pilot currency, nor for a third spelling, both keys disagreeing, or invalid values (free-form field, `CHAR(3)` target). "No key means USD" silently repeats curlytron-1 inside B. Need a full inventory of keys and values and an independent marker of pilot membership (existence unknown). Inferred. High. P0 gate on the backfill.
- **curlytron-6** [task.md:8, :23]: B as described has no batch size, lag throttle, stop/resume or monitoring; rewriting about 400M rows can breach the 30 s alarm. A's ALTER may also lag replicas. Measure both on a production-sized copy with replicas. Assumed/unknown. Medium. P1.
- **curlytron-7** [task.md:8, :23]: B's final NOT NULL may scan or lock the table, so staging alone does not make it online. Determine engine and version and test this step specifically. Unknown. Medium. P1.
- **curlytron-8** [task.md:13, :23]: B also breaks the Finance premise: NULLs during about two weeks can be dropped or bucketed separately in reports. Same Finance gate as curlytron-1. Inferred. High. P1.

## Direction
**Take B, modified; reject A as written.** A's problem is correctness, not only downtime: a successful, fast ALTER still produces wrong data. A faster engine would not fix that.

Order: (1) learn engine/version, batch SQL, key/value inventory, pilot identification rule, SLO treatment of windows; (2) agree with Finance when the column becomes authoritative; (3) add nullable, no default; (4) install the shared rule, then update app and batch; (5) throttled backfill with an unresolved queue; (6) sweep and reconcile; (7) NOT NULL only after a tested method. Steps 3 to 7 are rehearsed on a production-sized copy first. The two-week estimate is unvalidated and depends on the other team.

Main trade-off: more moving parts, a cross-team dependency and a long interval in which the column is incomplete, in exchange for never presenting a guess as a fact.

---
# 1A contribution: moebot

# Moebot 1A: independent contribution

Anchoring: Hybrid. Evidence: requirements and static review only. Nothing executed. Engine and version are unstated (task.md:8), so lock, rewrite, replication and constraint-validation behaviour is Unknown.

## Direction

**B, amended. Do not run A.** A writes a wrong value into about 3% of rows however fast the statement is, so a good benchmark cannot rescue it. B as written is not ready either: its writer coverage, constraint step and rollback order are unspecified. Main tradeoff: B costs about two weeks, coordination with another team, and a period where the column is incomplete.

## Expanded findings

### moebot-1: A labels pilot orders USD, and Finance reads it at once
- **Anchor:** task.md:18 (`NOT NULL DEFAULT 'USD'`), :11, :13, :21
- **Failure:** every existing pilot row (about 3% of 400M, about 12M if the share holds for stored rows) reads as `USD`. A has no backfill. Old instances during the roll (about 20 minutes, :10), pilot inserts that omit the column, and the batch job (:12) also get `USD`. NOT NULL plus DEFAULT means no query can tell a defaulted `USD` from a real one.
- **Blast radius:** financial reports are wrong from the first read, with no error or alarm. Dropping the column (:21) does not retract reports already issued. After the new application version deploys, it also discards any currency stored only in the column, and breaks instances still reading or writing it.
- **Basis:** Observed (SQL and facts); report impact Inferred. **Confidence:** High. **Reachability:** reachable by A as written. **Priority:** P0.
- **Remediation:** reject A. No `DEFAULT 'USD'` in any variant. A missing currency must stay visible (NULL, then a rejected insert), never be guessed.

### moebot-2: B's writer cutover can break inserts, and "revert that stage" is unsafe out of order
- **Anchor:** task.md:23, :12, :10
- **Failure 1:** the batch job runs its own SQL. It predates the column, so it presumably does not set it. It then creates NULLs after the backfill has passed, so the NOT NULL step fails; or, if the constraint is already on, the nightly inserts fail. B names no step for it, and the owner is another team.
- **Failure 2:** old instances create NULLs throughout the roll. A backfill that starts before the last old instance is gone, or walks a key range once, misses rows.
- **Failure 3:** once NOT NULL is on, reverting the writer code makes every insert from the reverted application fail. That is an outage on all orders, not only pilot orders. The constraint must be removed first.
- **Blast radius:** lost nightly orders, or a full write outage against 31 remaining budget minutes (43 minus 12, :9).
- **Basis:** Inferred (job SQL not supplied). **Confidence:** High for the ordering hazard, Medium for the job's exact behaviour. **Priority:** P1, held by a gate.
- **Remediation:** inventory every insert and update path (both application paths, the batch job, any scripts or imports). Change them all before the backfill completes. Require zero new NULLs over several consecutive days including nightly runs before the constraint. Write rollback as an ordered runbook: constraint off, then code; never drop a populated column as a routine rollback.

### moebot-3: no step in either plan has a known duration or lock cost
- **Anchor:** task.md:25, :7, :8, :9, :15, :23
- **Failure:** A's single statement may rewrite or lock a 400M-row table. If it overruns the 30-minute window, the choice is to wait or to kill it, and the cost of rolling a killed DDL back is unknown. The window (30) nearly equals the remaining budget (31), leaving nothing for the rest of the month if the window counts as downtime; whether announced maintenance counts is not stated. `DROP COLUMN` as rollback is also unmeasured. B has the same exposure at two points: the add-column (may queue behind long transactions and block writers behind it) and the NOT NULL step (may scan the whole table under a blocking lock).
- **Blast radius:** write stall, replica lag past 30 s, stale replica reads, budget breach.
- **Basis:** Assumed hazard, Observed absence of measurement. **Confidence:** High that it is unknown. **Priority:** P1, held by a gate.
- **Remediation:** state engine and version; time every DDL, including the reverse ones, on a production-sized copy with replicas and concurrent writes; set a lock-wait timeout and an abort threshold for each.

## Compact findings

| Alias | Finding, anchor, basis | Confidence / priority | Remediation |
| --- | --- | --- | --- |
| moebot-4 | The backfill source is free-form JSON with two key spellings (:11). There may be a third spelling, malformed or lowercase values, both keys present and disagreeing, or a pilot order with no currency. "Not found, so USD" repeats A's error in batches. Also 97% of rows need a USD rule that B never states. Observed (two spellings), rest Inferred. | High / P1 | Profile every key and value first. Establish pilot membership from a source other than the key (merchant, channel, date range), if one exists. Set `USD` only for rows positively outside the pilot; quarantine ambiguous rows for Finance to decide. Reconcile by order ID, not by counts. |
| moebot-5 | Finance reads the column as soon as it exists (:13). Under B it is NULL for most rows for days; sums by currency omit or misgroup them. Observed plus Inferred. | High / P1 | Get Finance's written agreement not to read until reconciliation signs off, or gate the reports, or expose a view that appears only afterwards. |
| moebot-6 | A batched backfill of 400M rows can breach the 30 s lag alarm, stretch past two weeks, and (engine-dependent) bloat storage or logs (:7, :8, :23). Averaging 400M over 7 days needs about 660 rows/s with no pauses; this is arithmetic, not a capacity claim. Inferred. | Medium / P1 | Small resumable key-range batches, one commit each, automatic pause well below 30 s lag, a kill switch, a disk headroom check, a rate measured on the copy. |
| moebot-7 | The currency rule would live in the two application paths, the new writer, the backfill and possibly the batch job (:11, :12). They can drift. SRP/DRY: one owner for "which currency is this order". Inferred. | Medium / P1 | One mapping specification with shared test cases, covering both spellings; new code writes the column from the order's real currency, not by re-parsing metadata, where the application knows it. Retiring the metadata key is Later Hardening, with an owner. |
| moebot-8 | A metadata currency updated during or after backfill, by an old instance, leaves the column stale (:10, :11). Assumed (whether currency is ever updated is not stated). | Low / P2 | Confirm immutability; if mutable, re-reconcile after the last old writer is gone. |

## What must be known before B proceeds
1. Engine, version, and the lock/rewrite behaviour of add-column, add NOT NULL, and their reversals, measured on a copy.
2. Every writer, and the batch owner's committed change date.
3. A data profile of pilot rows and a rule for ambiguous ones, approved by Finance.
4. Finance's handling of the incomplete column.
5. Whether announced maintenance counts against the 99.9% budget.
