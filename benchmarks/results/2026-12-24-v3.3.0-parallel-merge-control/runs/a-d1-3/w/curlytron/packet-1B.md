# Packet: phase 1B (informed cross-critique). You are Curlytron.

Your specification (skill/agents/curlytron.md), skill/references/evidence.md and task.md still apply. The same review contract as 1A applies: static review only, facts from task.md only, do not assume unstated engine behaviour. Shempomatic is not active.

## Your task
1. Critique Moebot's 1A contribution: challenge its conservative operational bottlenecks, using lateral architectural bypasses. One or two sharp sentences per material challenge. Give each challenge a label (CX-1, ...) and the F-id it targets.
2. Confirm that the registry kept the meaning of your own findings; report any change.
3. Add any newly discovered material finding compactly with a local alias and evidence basis. If none, say so. Do not manufacture disagreement; concede where evidence warrants.

Write your reply to w/curlytron/reply-1B.md.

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


---
## 1A contribution: Larrynator

# Larrynator, phase 1A (independent analysis)

Scope: requirements and static review of task.md (single version). Nothing executed. No engine behaviour assumed. Mode A, no peer input seen.

## Direction

Take **B, amended**. Do not take A as written. A has a correctness defect that no rehearsal or timing measurement can fix. B is not yet safe either: it needs explicit writer coverage, a Finance read gate, a defined backfill mapping, and measured DDL behaviour. Main tradeoff: about two weeks and more coordination, during which `currency` is not authoritative.

Required invariant: every order's `currency` equals the currency the order was actually transacted in, or is visibly unknown. It must never be a silent guess.

## Expanded findings

### F-L1. A records pilot-currency orders as USD (suggested P0 against A)
- **Anchor:** task.md:11 (about 3% of orders are in another currency, recorded only in `metadata`), task.md:18 (`NOT NULL DEFAULT 'USD'`), task.md:13 (Finance reads the column as soon as it exists), task.md:21.
- **Invariant violated:** the column must not assert a value the source data contradicts.
- **Failure state:** the statement in task.md:18 gives existing rows the default, including pilot orders. A contains no backfill step. Finance reads them as USD immediately. After A, a wrong 'USD' cannot be told apart from a true 'USD' by looking at the column alone. If 3% holds across all 400M rows, that is about 12M rows (assumption: the share may apply only to recent orders). The default also mislabels later inserts from any writer that omits the column: old app instances and the batch job (task.md:10, 12).
- **Basis:** Observed (proposal text and facts); that existing rows receive 'USD' is Inferred from the meaning of the statement. Confidence High.
- **Note:** adding a backfill to A does not close the window in which Finance reads wrong values.

### F-L2. B does not establish that all writers supply currency before NOT NULL, or that all rows are filled (suggested P1)
- **Anchor:** task.md:23 ("Deploy code that writes it. Backfill... Then add the NOT NULL constraint"), task.md:10, task.md:12.
- **Invariant violated:** a NOT NULL constraint requires that the set of writers able to omit the column is empty, not just that the application has been updated.
- **Failure state:** during the roughly 20-minute overlap, old instances insert NULLs. The nightly batch job uses its own SQL and belongs to another team; B does not mention it. If it is not changed, either the NOT NULL step fails on its NULL rows, or, once the constraint exists, its inserts are rejected (assuming no default and ordinary NOT NULL rejection; engine unstated). That failure may surface hours later, at night.
- **Remediation (Proposed):** order the stages so that (1) all application instances and the batch job write an explicit currency, (2) backfill covers everything inserted before that point, (3) a zero-NULL check passes, including after at least one batch run, (4) then the constraint. The batch owner's commitment is a precondition to start.
- **Basis:** Observed for the omission; Inferred for the failure. Confidence High.

### F-L3. A's availability cost is unbounded by any evidence (suggested P1; hold by gate)
- **Anchor:** task.md:9 (43 minutes budget, 12 used), task.md:15-18 (30-minute window), task.md:25 (no duration or locking measurement), task.md:7.
- **Bound:** remaining budget = 43 − 12 = 31 minutes. A full 30-minute outage leaves about 1 minute for the rest of the month, if announced maintenance counts against the SLO (unstated). Nothing shows the statement finishes within 30 minutes on 400M rows, or what happens if it is interrupted at minute 30. Writes arrive at all hours, so a blocking statement has no quiet time.
- **Also:** the window as described covers the ALTER; the app deploy comes "then", with a roughly 20-minute old/new overlap.
- **Basis:** Observed arithmetic; duration and lock mode unknown. Confidence High that it is unknown, not that it will overrun.
- **Scope:** the same unknown applies to B's ADD COLUMN and NOT NULL steps. Staging does not by itself make either one non-blocking.

## Other material findings

| Alias | Finding | Basis | Conf. | Priority |
| --- | --- | --- | --- | --- |
| L-1 | Finance reads `currency` as soon as it exists (task.md:13). In B it is NULL or partly filled for up to the whole two weeks, so totals can be wrong or drop rows. Gate Finance's use on a reconciliation sign-off, or give them an explicit interim source. | Inferred | High | P1 |
| L-2 | Backfill mapping is undefined (task.md:11, 23). Two key spellings are known; others, rows with both keys disagreeing, malformed or non-ISO values, and pilot rows with no key are all unexamined. One authoritative resolver should be used by backfill and writers. Unresolved pilot rows must not fall through to 'USD'. 'USD' for non-pilot rows is itself an unstated business rule to confirm. | Inferred | High | P1 |
| L-3 | How is a pilot order identified when the metadata key is missing? Without an independent discriminator, "not found" and "USD" are indistinguishable. | Assumed | Medium | P1 |
| L-4 | "Revert that stage" (task.md:23) is not shown to be safe. Dropping the column after new code writes it loses data if `metadata` is no longer written; keep dual-writing until the end. Reverting to old code after NOT NULL breaks its inserts, so constraint must be removed first. Rollback order needs to be written per stage. | Inferred | High | P1 |
| L-5 | A's rollback, DROP COLUMN (task.md:21), is unmeasured and may be as costly as the add. If the new app is live, it must be reverted first, and reverting is rolling (task.md:10). Values written only to the column are lost. | Inferred | Medium | P1 |
| L-6 | DDL and batch backfill may push replica lag past 30 s (task.md:8). Replica replay of a long ALTER may lag for about its duration; engine dependent. Backfill needs lag-based throttling, a stop condition, and resumability; batch size and rate are unknown. | Inferred / Assumed | Medium | P1 |
| L-7 | Readers in B's new code must tolerate NULL until the backfill check passes (task.md:10, 23). Separate "write" from "read and rely on" deploys. | Inferred | High | P1 |
| L-8 | Pilot orders updated, or their metadata changed, while the backfill runs may be left stale or overwritten. Backfill should fill only NULLs; check whether currency can change after insert. | Assumed | Low | P2 |

## Must be known or checked before proceeding
1. Engine and version; lock mode and duration of ADD nullable column, ADD NOT NULL, and DROP COLUMN, plus replica lag, measured on a production-sized copy with concurrent writes.
2. Inventory of every writer to `orders` (both app code paths, batch job, any others) and the batch team's change date.
3. Data profile of `metadata`: all currency key variants, conflicts, invalid values, pilot rows lacking a value, and how pilot rows are identified.
4. Finance agreement on when the column becomes authoritative.
5. Whether announced maintenance counts against the 99.9% target.
6. Backfill throttle and abort thresholds (lag below 30 s with stated headroom), and per-stage rollback order rehearsed.

## Principle note
B as amended puts the currency rule in one owner (writers plus one shared resolver) and uses NOT NULL as enforcement. A's `DEFAULT 'USD'` makes the schema a second, competing and sometimes false authority for a business value. Dual-writing `metadata` and the column is temporary duplication; its removal condition is a passed reconciliation and no remaining `metadata` readers, with the application team as owner (owner assumed).


---
## 1A contribution: Curlytron (yours)

# Curlytron, phase 1A (independent, Hybrid anchoring, static review)

## Recommendation

Take **B, modified**. Reject A as written. The change that matters is not the staging. It is this: no silent 'USD' default, one definition of "what currency is this row", and finance gated on proven completeness instead of on the column existing. The main tradeoff is that it is slower, and finance cannot use `orders.currency` when the column first appears.

## Expanded findings

### C-1. A turns "unknown currency" into a confident wrong value (P0; confidence High)
- **Anchor:** pilot currency lives only in `metadata` (task.md:11). A adds `NOT NULL DEFAULT 'USD'` (task.md:18). A's steps include no backfill (task.md:15-21). Finance reads at once (task.md:13).
- **Chain:** Observed: A has no step that copies pilot currency. Inferred: existing pilot rows read as 'USD'. Later inserts that omit the column also get 'USD' with no error. Those come from old app instances during the rolling deploy (task.md:10) and from the other team's batch job (task.md:12), which may continue indefinitely.
- **Impact:** finance totals are wrong and nothing signals it. A wrong 'USD' cannot be told apart from a real one by looking at the column. About 3% of orders are pilot orders (task.md:11), roughly 12M rows if that share holds across all 400M (Assumed).
- **Note:** adding a default to B "to keep old writers working" recreates this defect.

### C-2. B's end state breaks, or is undermined by, writers it does not name (P0 for adopting B as written; confidence Medium-High)
- **Anchor:** B deploys "code that writes it", backfills, then adds NOT NULL (task.md:23). The batch job has its own SQL (task.md:12). Old and new versions overlap (task.md:10).
- **Chain:** Inferred: with no default, inserts that omit `currency` store NULL before the constraint and are rejected after it. So the nightly job fails once NOT NULL lands unless its owner changes it first. NULLs written after the backfill has passed can also make the constraint step fail.
- **Impact:** a nightly order-insert outage, or a stalled migration.
- **Structural fix (proposed):** first inventory every writer, not just the service. Require every writer to set `currency` explicitly. Start the backfill only after the old app version has drained and the batch job is updated. Before the constraint, check that no NULLs remain, including across at least one batch run. Ad-hoc scripts, imports and other writers are unknown.

### C-3. The column's existence is treated as data readiness, and currency has no single authority (P1, gated; confidence High on the exposure, Medium on the data shape)
- **Anchor:** finance reads "as soon as the column exists" (task.md:13). Two code paths spell the key differently (task.md:11).
- **Chain:** under B, finance sees NULL for unbackfilled rows for the whole staged period (up to about two weeks, task.md:23). Depending on its queries, it may drop those rows or count them as USD (Assumed; its queries are unknown). A backfill that reads one spelling, or treats "no key" as USD, reproduces C-1 inside B.
- **Unification (proposed):** write one derivation rule, used by both the writers and the backfill. It covers both spellings, both keys present and disagreeing, a key present with an invalid value, and a pilot order with no key. Unresolved rows go to an exception list and are never defaulted. Finance switches to `orders.currency` only after an explicit "complete and reconciled" signal. This removes the partial-data exposure without any database feature.
- **Needed:** an authority for pilot membership that does not depend on `metadata`. Without one, a missing key cannot be classified, and whether one exists is unknown.

## Other material findings (compact)

| Alias | Finding | Basis / confidence | Priority |
|---|---|---|---|
| C-4 | A's statement duration and locking are unmeasured (task.md:25) at about 400M rows (task.md:7). A 30-minute window (task.md:15) is nearly all of the roughly 31 minutes of budget left (43 minus 12, task.md:9), if announced maintenance counts against the target (unknown). An overrun would breach it. The abort point and the behaviour of a cancelled statement are unknown. | Observed figures, Inferred consequence / High | P0 for A, held by a measurement gate |
| C-5 | A's rollback drops the column (task.md:21). Once new code has written currencies only there, dropping it destroys them. The deployed code also reads the column, so it must be reverted first. Fix: revert the app first, keep writing `metadata` during transition, and keep the column. | Inferred / Medium (whether new code still writes `metadata` is unknown) | P1 |
| C-6 | "Revert that stage" (task.md:23) is not defined for data. Reverting the writer after backfill leaves new NULL or `metadata`-only rows. A reverted backfill cannot tell its own values from application-written ones unless that is designed in. Define each stage's rollback; "stop and leave the values" is often safest. | Inferred / Medium | P1 |
| C-7 | Backfill batches, or A's single statement, may push replica lag past 30 s (task.md:8). B needs batch size, pacing and automatic pause on lag. Whether replicas serve finance or user reads is unknown. | Inferred / Medium | P1 |
| C-8 | The locking and duration of B's ADD COLUMN and NOT NULL steps are also unknown (task.md:25). B is not automatically online just because it is staged. | Observed gap / High | P1, gate |
| C-9 | Rows backfilled from `metadata` can go stale if an old instance later changes `metadata` without the column. Whether currency is ever updated after insert is unknown. | Assumed / Low | P2 |
| C-10 | `CHAR(3)` does not show the values are valid currency codes. The values held in `metadata` are unknown, so profile them before backfill. | Assumed / Medium | P2 |

## Must be known or checked before proceeding
1. On a production-sized copy: duration, locking and replica lag for the column add, the NOT NULL step, and a backfill batch size (C-4, C-7, C-8).
2. A profile of pilot rows: both spellings, conflicts, missing or invalid values, and an independent source of pilot membership (C-3, C-10).
3. A full writer inventory, plus a committed date from the batch job's owner (C-2).
4. Finance's agreement to wait for the readiness signal, and how its queries treat NULL (C-3).
5. Whether non-pilot orders are all USD. A assumes it, and task.md does not state it (task.md:11, 18).
6. Whether announced maintenance counts against the 99.9% target (C-4).
7. A written rollback for each stage, rehearsed on the copy (C-5, C-6).

## Coverage
Inspected task.md lines 1-25. This is a focused review. Nothing was executed, and no engine behaviour was assumed beyond ordinary NOT NULL and DEFAULT semantics, labelled Inferred in C-1 and C-2.


---
## 1A contribution: Moebot

# Moebot, phase 1A (independent analysis)

Basis: task.md only. Hybrid anchoring. Static and requirements review; nothing executed; implementation unverified.

## Recommended direction
Do not take A. Take B's staged shape, but not as written: it is not ready to start its write, backfill or constraint stages until the gates below are answered.

## Expanded findings

### M-1. A stores wrong currency as if it were fact (P0, Observed + Inferred, confidence High)
- Anchor: task.md:11 (about 3% are not the default; currency is only in `metadata`), task.md:13 (Finance reads at once), task.md:18-21.
- Failure: the statement declares `DEFAULT 'USD'` for a NOT NULL column (task.md:18), so existing rows read `USD`, including about 12 million pilot rows (3% of 400 million, assuming the order share holds across the table). A contains no backfill step (task.md:15-21). Old app instances (task.md:10) and the batch job (task.md:12), if they omit the column, keep getting `USD` after the window, with no error.
- Blast radius: Finance reports are wrong from the first read, and a wrong `USD` cannot be told from a true one by looking at the column. "Drop the column" removes the label, not reports already issued.

### M-2. B as written has writers that yield NULL, then fail at NOT NULL (P0 for B's constraint step, Inferred, confidence High that the path must be closed; reachability of each writer unconfirmed)
- Anchor: task.md:12 (another team's own SQL), task.md:10 (mixed versions), task.md:23 (B's steps name only "code that writes it").
- Failure: B changes the application but not the batch job. Before the constraint, its inserts leave NULL after the backfill has passed them. After the constraint, assuming no default, its nightly insert fails at night, on another team's pager. A rollback of the app to the pre-write version after the constraint fails every order insert.
- Blast radius: lost or delayed batch orders, or a full write outage against a budget of about 31 minutes (task.md:9).
- Consequence for rollback: "revert that stage" (task.md:23) is safe only in reverse order. The constraint must come off before the code is reverted. Reverting a backfill has no defined meaning once live writes are mixed in.

### M-3. The currency derivation rule has no single owner, and the source data is unprofiled (P1, Observed spelling split; Inferred consequence, confidence High)
- Anchor: task.md:11 (two code paths, two spellings), task.md:23.
- Failure: a backfill that reads one spelling leaves NULLs, or, with a `USD` fallback, repeats M-1. Unstated: whether non-pilot rows are all USD, whether the pilot is one currency, what to do with both keys present and disagreeing, a missing key, or a value that is not a 3-letter code.
- Blast radius: the backfill stalls at the NOT NULL step, or passes it with wrong values.
- Principle check: First Principles: the requirement is a correct currency on every order, not a non-null one; NOT NULL cannot prove correctness. SRP/DRY: app writers (two paths), backfill and batch job could each encode the rule. Define it once (one written mapping with shared test cases, or one database-side derivation if the engine supports it at acceptable write cost, which is unknown). Refuse or quarantine unclassifiable rows; do not default them.

## Other material findings (compact)

| Alias | Finding | Basis / confidence | Priority |
|---|---|---|---|
| M-4 | A's window does not fit the budget with margin. 99.9% gives about 43 min, 12 used, about 31 left; a 30-min window leaves about 1. Whether announced maintenance counts is not stated (task.md:9, :15). Overrun has no stated abort point. | Observed arithmetic; counting rule unknown / High | P1 |
| M-5 | Duration, locking, table rewrite and abortability of A's ALTER, B's add-column and B's NOT NULL are all unknown (task.md:8, :25). B does not by itself remove the blocking risk; it may move it to the constraint step. | Observed unknown / High | P1 |
| M-6 | Replica lag: a long DDL or an unthrottled 400M-row backfill may pass the 30 s alarm and serve stale reads, possibly to Finance (task.md:7-8, :13). Stale read routing is not stated. | Inferred / Medium | P1 |
| M-7 | B exposes a partly filled column to Finance for about two weeks (task.md:13, :23). NULL rows may be dropped from grouped or filtered sums or read as USD. Finance must not use it until reconciliation passes, or must use a gated view or explicit completeness marker. | Inferred / High | P1 |
| M-8 | A's rollback is unsafe after the new app is live: the app reads the column (task.md:21), so dropping it first causes errors. The app must be rolled back first (about 20 min of mixed versions, task.md:10). Currency written only to the column is lost. The drop's locking is also unknown. | Inferred / High for ordering | P1 |
| M-9 | Backfill capacity: 400M rows in an assumed 5 days of running needs about 930 rows/s sustained on top of live writes. Log, disk and storage growth and contention with hot rows are unmeasured. It needs small resumable batches, idempotence, a lag-based pause and no overwrite of values written by live code. Consider whether most rows can be set without per-row updates; engine-dependent. | Assumed schedule, computed rate / Medium | P1 |
| M-10 | New app reading the column during B must handle NULL; other readers or writers may break on an added column (for example a batch INSERT without a column list, or `SELECT *`). Not established for this system. | Assumed / Low | P2, cheap check |

## Changes to B (proposed sequence)
1. Fix the derivation rule and profile the data.
2. Add the nullable column with no `USD` default, after the rehearsal (G2). Hold Finance off it.
3. Deploy writers everywhere: both app code paths and the batch job. Wait for the rolling deploy to finish.
4. Backfill, throttled, then re-run a catch-up for NULLs.
5. Reconcile, then release to Finance.
6. Add NOT NULL only after zero NULLs across at least one full nightly batch cycle (I propose 7 nights, provisional) and a settled app rollback floor: no rollback below the write-capable version without first dropping the constraint.

## Decision gates (all Proposed, none executed)

| Gate | Holds | Method and acceptance | If it fails |
|---|---|---|---|
| G1 Data rule | Writers, backfill | Read-only profile of all rows: count per key spelling, both, neither, invalid value; a named owner (Finance or product) states what each class means. Accept: 100% of rows fall in a class with a defined value. | Do not backfill; resolve the classes. |
| G2 Engine rehearsal | Any DDL | Name engine and version; on a production-size copy with replicas and replayed write load, run add-column, a backfill slice, NOT NULL and each revert. Record blocking time, lag, disk growth. Accept (provisional): write blocking within a team-set limit well under the remaining budget, lag under 30 s. | Choose an online method for that engine; re-rehearse. |
| G3 Writer inventory | NOT NULL | List every insert and update path from database-side evidence, not only repositories; batch team commits to a date. Accept: every listed writer sets currency; zero new NULLs for 7 nights. | Keep the column nullable. |
| G4 Finance read | Report use | Reconcile column against the G1 rule: zero mismatches and zero NULLs, per currency. | Finance stays on its current source. |
| G5 Budget and abort | Each production step | Confirm whether announced windows count; set a per-step abort threshold and owner. | Do not schedule the step. |

## What would change my recommendation
If the rehearsal showed A's statement was near-instant and non-blocking, that would remove the availability objection only. M-1 and M-2-type writer gaps would still rule out `DEFAULT 'USD'`.

## Coverage
Inspected: task.md, both proposals. Not inspected: any schema, code, batch SQL, data or engine documentation (none supplied or permitted).

