# Adding `orders.currency`: rollout review

## 1. Verdict and scope

**Take Proposal B, with changes. Do not run Proposal A as written.**

A fails on correctness, not speed. `NOT NULL DEFAULT 'USD'` (task.md:18) labels every existing pilot order, and any later insert that omits the column, as USD, with no error. Finance reads it immediately (task.md:13). A fast `ALTER` would not fix this.

B as written is not ready either. It does not cover the other team's batch job, does not say how currency is derived from `metadata`, lets Finance read a partly empty column, and has no workable rollback order.

The changes to B:

1. Add the column **nullable with no default**. Never add `DEFAULT 'USD'` to quiet a failing writer.
2. Agree with Finance **before the column is added** that reports will not use it yet. A notice to "treat NULL as unknown" is not enough.
3. Change **every** writer, including the nightly batch job.
4. Write one currency mapping with test vectors, with no USD fallback.
5. Check that new rows are **correct**, not only non-null.
6. Backfill only NULL rows, throttled on replica lag, and resolve every exception.
7. Add `NOT NULL`, then switch Finance and application reads.
8. Roll back in reverse order and leave the column in place.

Treat "about two weeks" as a hope. Gates set the pace.

**Scope.** Mode A: one isolated worker each for Larrynator, Curlytron and Moebot, continued across phases, with files relayed by the main session. Shempomatic was not used: this is a choice between two proposals, not a blank-sheet design. Model family was not reported to the orchestrator; assume the three share one, so their agreement is not independent proof. Artifact: `task.md`. Stage: adoption. Focused requirements and static review. **Nothing was executed. Design Selected / Implementation Unverified.** All remedies below are Proposed. Engine and version are unknown.

## 2. Prioritized action plan

### Findings that drive the plan

| ID / Priority | Finding | Action | Evidence | Confidence |
|---|---|---|---|---|
| F-01 / P0 | A records non-USD orders as USD, silently | Reject A; no default | Source-Checked | High |
| F-02 / P1 | B misses batch job and old instances | All writers first; drain; watch | Source-Checked | High |
| F-03 / P1 | No rule for deriving currency from `metadata` | Profile data; written mapping; exceptions | Source-Checked | High |
| F-18 / P1 | Wrong `USD` passes any NULL check | Reconcile per writer | Requirements-Reviewed | High |
| F-10 / P1 | Finance reads an incomplete column | Finance hold before column add | Source-Checked | High |
| F-06 / P1 | No DDL step has measured duration or locking | Rehearse every step | Source-Checked | High |
| F-12 / P1 | "Revert that stage" is order dependent | State table below | Source-Checked | High |
| F-05 / P1 | A's window nearly exhausts the error budget | Confirm counting rule | Source-Checked | High arithmetic |

All other findings are in section 5.

### Staged plan (changed B)

| Stage | Enter when | While there | Rollback |
|---|---|---|---|
| S0 Prepare | Now | No schema change | None needed |
| S1 Add nullable column | DG1–DG4 pass | Nothing reads it | Leave the column |
| S2 Deploy writers | S1 done; writers pass test vectors | NULL allowed; values follow mapping | Revert writers |
| S3 Backfill | Old instances drained; DG5–DG7 entry conditions | New rows non-null and checked | Stop backfill; keep values |
| S4 Reconciled | Zero NULL; exceptions resolved | Correct to the limit of evidence | As S3 |
| S5 Enforce `NOT NULL` | S4 rechecked; method rehearsed | Omissions rejected | Remove constraint, confirm, then writers |
| S6 Finance and app read | S5 done; DG8 passes | Column is authoritative | Readers back first, then S5 order |

Operating details:

- **Watermark.** After the last old application instance is gone, record a time or id, T0. Only rows after T0 show whether writers are covered; historical rows are all NULL until backfilled. Require zero NULLs and zero mismatches after T0 over at least 3 batch runs (provisional), covering the job owner's listed code paths. A failed or skipped run does not count.
- **Any writer revert voids T0**, including before `NOT NULL`, because it reopens NULLs. Redeploy, set a new T0, then recheck NULLs and column-versus-`metadata` agreement. A NULL sweep alone misses a changed `metadata` value on an already filled row. Suspend Finance use if it has started.
- **Never remove the writers' code while `NOT NULL` is in force.** Block any automatic rollback that could do so.
- **Keep writing `metadata` during the transition**, under a key the old reading paths actually read. Because two spellings exist (task.md:11), verify this. The orders team owns this temporary duplicate. Remove it when old code can no longer be restored and nothing reads currency from `metadata`.
- **Backfill.** Derive and write in one statement restricted to `currency IS NULL`. Small resumable batches, pause on lag, a stop switch and a named on-call owner.
- **Exceptions block `NOT NULL`.** Every unresolved row needs a value decided by a named person before S5.

### Currency mapping and correctness check

- The orders team keeps one versioned table of test vectors: `metadata` input to `CODE`, `NO_KEY` or `UNRESOLVED`. No fallback branch. The batch team's SQL cannot share application code, so it shares the written mapping and vectors.
- This mapping reads legacy `metadata`. Live writers should take the currency from the order's own input. Whether each writer has that input is unverified.
- Validate the code against an allowed list. `CHAR(3)` does not do that. A database-level check, if wanted, is one more step to rehearse.
- Run one difference query after each backfill range, after any revert, and daily from T0: rows where the column disagrees with the mapping, or a pilot-cohort row has no key. List mismatches; never auto-overwrite. Keep it running after `NOT NULL` while there is something independent to compare with.
- This check is **circular** for backfilled rows and for writers that copy from `metadata`. Record those as unchecked.
- A database-side derivation on insert is only a fallback if the batch team cannot change in time. It must reject or leave NULL when unsure, derived rows must be countable, and it needs a removal date. It adds a second authority for the rule.

### If there is no independent record of pilot orders

`task.md` shows none. Without one, a pilot order that lost or misspelled its key looks like a USD order.

1. Ask Finance to confirm the pilot start date and that all other orders are USD. If both hold and creation times are trustworthy, earlier keyless rows are USD.
2. For later keyless rows, a named Finance owner either accepts "no key means USD", with the row count recorded, or the backfill does not pass.
3. An explicit "unknown" code is possible only as a Finance decision, totalled separately. ISO 4217 `XXX` was suggested from memory and is unverified.

## 3. Decision gates and first step

**First step:** run a read-only profile of `metadata` (on a copy or otherwise safely): every currency key spelling, conflicts, invalid values, keyless rows, and when the pilot began. Ask at the same time whether any independent pilot list exists. This decides whether a correct backfill is possible at all, under either proposal.

Values marked (prov.) are provisional. Open thresholds must be set by the team before testing.

| Gate | Holds | Claim tested and method | Pass when | Evidence now | Why it matters / if failed |
|---|---|---|---|---|---|
| DG1 Writers and consumers (F-02, F-04, F-15) | Column add | All writers and readers known and tolerant: inventory, SQL review, batch owner sign-off | Every writer has owner, date, explicit-currency change; no positional insert or `SELECT *` breakage | Unchecked | Else rejected inserts or broken jobs |
| DG2 Finance (F-10) | Column add | No report is wrong during migration: Finance owner reviews reports | Written: reports do not use column until S6, or show and total NULL | No agreement | Else money dropped or misbucketed |
| DG3 Availability (F-05, F-07) | Method choice | Budget not overspent: SLO owner rules on maintenance; compare rehearsal stalls with about 31 min | Counting rule written; predicted stall within limit (open) | Arithmetic only | Else SLO breach |
| DG4 Engine rehearsal (F-06, F-16) | Each DDL step | Step is safe: matrix below on production-sized copy | All cells for that step pass; engine and version recorded; disk and log above floor (open) | Unmeasured | Else stall, lag or full disk |
| DG5 Backfill capacity (F-08, F-13, F-09a) | Backfill and any promised date | Cells R4–R6, measured rows/s, kill and resume | Lag below 30 s (peak 15 s prov.); date derived from measured rate; nothing skipped or re-overwritten | Unmeasured | Else lag alarm, contention, slipped date |
| DG6 Mapping (F-01, F-03, F-14) | Backfill | Every row gets a justified value or an exception: data profile, test vectors (both spellings, agreement, conflict, absent, malformed, unknown key, invalid code); inspect migration and writers for a USD default | Zero unexplained rows; allowed list enforced; no default or fallback; independent source or named acceptance | No profile | Else silent wrong currency |
| DG7 Write correctness (F-02, F-18, F-19) | Backfill, then `NOT NULL` | New rows present and correct: T0, per-writer reconciliation, a way to identify each row's writer | Zero NULLs and mismatches over 3 runs (prov.); writer identified, or gap accepted by a named owner | Unexecuted | Else hard-coded USD goes unseen |
| DG8 Release reads (F-10, F-17, F-09b) | Finance and app reads | Order-by-order reconciliation of column against mapping and independent source | Zero NULL; every identity matched or on a named, resolved exception list; Finance signs | Unexecuted | Else keep old read path |
| DG9 Rollback (F-11, F-12) | Each stage | Rehearse writer revert before `NOT NULL`, constraint removal then writer revert, and revert after Finance release | Old paths read retained keys; post-revert checks clean; Finance hold reapplied; column not dropped | Undefined | Else no safe way back |

**DG4/DG5 matrix.** 13 cells, 5 trials each (prov.), 65 trials. A cell passes only if all 5 meet its outcome. Load: peak production write rate (value open) with both replicas. "Within limits" means write stall at or under the agreed maximum (open), no failed writes, lag below 30 s.

| Cell | Operation | Condition | Expected outcome |
|---|---|---|---|
| R1 | Add nullable column | Normal load | Within limits |
| R2 | Add nullable column | Long transaction open | Lock wait times out or stays within limits; no write pile-up |
| R3 | Add nullable column | Nightly job running | Within limits; job succeeds |
| R4 | Backfill | Normal load | Within limits; rate recorded |
| R5 | Backfill | Nightly job running | Within limits; job succeeds |
| R6 | Backfill | Killed and resumed | No missed or overwritten row |
| R7 | Add `NOT NULL` | Normal load | Within limits |
| R8 | Add `NOT NULL` | Long transaction open | Lock wait times out or stays within limits; no write pile-up |
| R9 | Add `NOT NULL` | Nightly job running | Within limits; job succeeds |
| R10 | Add `NOT NULL` | One NULL row present | Fails cleanly, within limits |
| R11 | Cancel column add | Mid-run, or just after issue if instant | Schema consistent, within limits |
| R12 | Cancel `NOT NULL` | Mid-run | Constraint absent, writes unaffected |
| R13 | Remove `NOT NULL` | Normal load | Within limits; NULL writes accepted |

A pass means no failure seen in these cells, not proof for production. No downtime window is planned unless DG4 shows a step needs one; DG3 then decides whether it fits. During backfill, a lag alarm, an over-limit stall or an unexplained reconciliation row pauses work until the on-call owner records the cause.

**Later hardening (non-blocking):** delete the backfill code and the temporary `metadata` write once their removal conditions are met.

## 4. Evidence and adjudications

**Why A is rejected (F-01).** The statement gives existing rows the default; A has no backfill (task.md:21). Old instances (task.md:10) and a batch insert that omits the column (task.md:12) keep receiving USD. A defaulted USD cannot be told from a true one by looking at the column. If 3% held across all history, that is about 12 million rows; the pilot's real share is not stated, so treat this as a rough upper illustration, not a count.

**Why A's window is risky too (F-05).** 99.9% allows about 43.2 minutes a month; 12 are used, leaving about 31.2. A 30-minute window leaves about 1 minute, **if** announced maintenance counts. That rule is not stated. Rolling-deploy time is not itself downtime. If the deploy had to finish inside the window, about 10 minutes would remain for the statement and checks.

**Two weeks (F-13).** 400 million rows over 14 days of nonstop work needs about 330 rows per second; over 7 days, about 660. The achievable rate under the lag limit is unknown.

**Cross-critique rulings.** No challenge was rejected.

| # | Challenge (from → to) | Ruling and effect |
|---|---|---|
| R1 | Larrynator → Curlytron: database fallback must not yield USD | Accepted |
| R2 | Larrynator → Curlytron: derivation hides whether the batch supplies currency | Accepted: derived rows countable |
| R3 | Larrynator → Curlytron: side table adds a second owner | Accepted: side table rejected |
| R4 | Larrynator → Curlytron: keeping the column protects availability only | Accepted |
| R5 | Larrynator → Curlytron: suggested P0s are gates | Accepted: held at P1 |
| R6 | Curlytron → Moebot: zero NULLs does not show correctness | Accepted: F-18 |
| R7 | Curlytron → Moebot: `metadata` copy needs a key old code reads | Accepted |
| R8 | Curlytron → Moebot: rolling-deploy time is not downtime | Accepted |
| R9 | Moebot → Larrynator: NULL watch needs a watermark and several runs | Accepted |
| R10 | Moebot → Larrynator: telling Finance about NULL is not enough | Accepted |
| R11 | Moebot → Larrynator: revert before `NOT NULL` also reopens NULLs | Accepted |
| R12 | Moebot → Larrynator: an independent source may not exist | Accepted |
| R13 | Moebot → Larrynator: batch SQL cannot share code | Accepted |

**Design choices checked against first principles, single ownership and duplication.** Database-side derivation and a side table each add a second owner of the value; the first is kept only as a time-limited fallback, the second rejected. The temporary `metadata` write is deliberate duplication for rollback, with the owner and removal condition above. The column becomes the single authority at S6.

**Orchestrator rulings on late differences.**

- **When reads switch.** Larrynator put Finance and application reads after `NOT NULL`. Curlytron and Moebot had earlier placed Finance release after reconciliation and before `NOT NULL`, and were not asked about this change. I adopted Larrynator's order: once the constraint holds, a missed writer cannot create a NULL that a report drops. The cost is a longer Finance wait. If Finance cannot wait, release after S4 under a written rule that any writer revert suspends Finance use.
- **Additions without worker review:** the DG6 check for a USD default or fallback, the DG7 writer-identification condition (from Curlytron's late finding), and the note that unresolved exceptions block `NOT NULL`.

## 5. Finding dispositions and coverage

All "Action planned" items are recommendations; none is implemented or verified. "Source-Checked" means checked against `task.md`, not against any system. Basis: O observed, I inferred, A assumed.

| ID | Mechanism (origin aliases) | Basis / support | Conf. | Reach | Pri | Adjudication / disposition |
|---|---|---|---|---|---|---|
| F-01 | A's default records wrong currency as USD (l-1, c-1, c-13, MB-1) | O+I / Source | High | Yes under A | P0 | Accepted / Action planned |
| F-02 | B misses batch and old-instance writes (l-2, c-2, c-12, MB-3) | O+I / Source | High | Yes | P1 | Revised / Action planned (DG1, DG7) |
| F-03 | Derivation rule undefined; "no key = USD" unsafe (l-3, c-11, m-2) | O+A / Source | High | Unknown | P1 | Revised / Action planned (DG6) |
| F-04 | No single authority for the rule (c-2) | I / Requirements | High | Yes | P1 | Revised / Action planned (DG1, DG6) |
| F-05 | Window nearly exhausts budget if counted (l-4, c-4, MB-2) | O+A / Source | High | Unknown | P1 | Revised / Action planned (DG3) |
| F-06 | DDL duration and locking unmeasured, in B too (l-5, c-10, m-7) | O / Source | High | Unknown | P1 | Accepted / Action planned (DG4) |
| F-07 | Writes not stated to stop; blocked or queued writes (l-10, c-5, MB-2) | A / Requirements | Low | Unknown | P2 | Revised / Action planned (DG3, DG4) |
| F-08 | Backfill lag and contention (l-6, c-9, m-5) | I / Requirements | Medium | Unknown | P1 | Accepted / Action planned (DG5) |
| F-09 | Parent of overwrite and divergence risks (c-8, l-11, m-5) | see children | see children | Conditional | P1 | Revised / split into F-09a, F-09b |
| F-09a | Backfill overwrites newer values (c-8, m-5) | I / Requirements | Medium | Conditional | P1 | Accepted / Action planned (DG5) |
| F-09b | `metadata` and column diverge; NULL sweep misses it (l-11) | A / Requirements | Low | Unknown | P2 | Accepted / Action planned (DG8, DG9) |
| F-10 | Finance reads incomplete column (l-7, c-3, m-1) | O+I / Source | High | Yes | P1 | Revised / Action planned (DG2, DG8) |
| F-11 | Dropping the column breaks code and loses data (l-8, c-6, m-3) | I / Source | High | On rollback | P1 | Revised / Action planned (DG9) |
| F-12 | B's rollback undefined and order dependent (l-9, c-7, m-4) | I / Source | High | On rollback | P1 | Revised / Action planned (DG9) |
| F-13 | Two-week estimate unsupported (m-6, l-6) | O+A / Source | Medium | Unknown | P1 | Accepted / Action planned (DG5) |
| F-14 | No currency-code validation (l-12) | I / Requirements | Medium | Unknown | P2 | Accepted / Action planned (DG6) |
| F-15 | Consumers may break when a column appears (m-8) | A / Requirements | Low | Unknown | P1 | Accepted / Action planned (DG1) |
| F-16 | Disk, log or replica headroom unstated (m-9) | A / Requirements | Low | Unknown | P2 | Accepted / Action planned (DG4) |
| F-17 | No stage for switching application reads (l-13, c-15) | O+I / Source | Medium | Conditional | P1 | Accepted / Action planned (DG8) |
| F-18 | Non-null but wrong values pass checks (c-14) | I / Requirements | High | Unknown | P1 | Accepted / Action planned (DG7) |
| F-19 | No known marker of which writer made a row (c-16) | A / Requirements | Medium | Unknown | P1 | Pending (not challenged) / Action planned (DG7) |

History: F-09 was split because a low-confidence assumption (divergence) had been merged under a stronger rating (overwrite). F-07 carries the lower of its two original confidence ratings. F-02, F-04, F-05 and F-10 had P0 suggestions and are held at P1 with gates, because each depends on an unknown or is removed by sequencing. Full histories: `out/registry.md`.

**Coverage.** Inspected: all of `task.md` and the skill instructions. Not inspected: schema, application code, batch SQL, `metadata` contents, Finance reports, engine documentation, production metrics. Executed checks: none.

## 6. Open disagreements and blind spots

- No disagreement on direction: all three rejected A as written and chose a changed B.
- The only open difference is when reads switch (section 4).
- Unknown and able to change the plan: engine and version; whether pilot currency can be independently established; what non-pilot currency really is; whether the batch team can change in time; whether Finance can wait; whether maintenance counts against the target; whether reports or the application read replicas.
- The three workers likely share a model family and read the same short brief, so they may share blind spots.
