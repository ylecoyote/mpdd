# Rollout of `orders.currency`: decision brief and review record

# Part 1: Decision brief

## Recommendation

**Do not run Proposal A as written. Take Proposal B, with changes:** add the column as nullable with no default, make every writer supply the currency, hold Finance off until the data has been checked, and make the column required only after that. This is a choice of design, not proof that it is safe to run: nothing has been tested on your database.

## Why

1. **Proposal A records wrong money data without any error.** `DEFAULT 'USD'` labels the existing pilot orders (about 3% of orders are in another currency) as USD, and A has no step to correct them. It also labels as USD any later order whose writer leaves the column out, such as old application versions during the rollout, or the other team's nightly job. Finance reads the column at once. Looking at the column, you cannot tell a defaulted USD from a real one. A faster statement would not fix this.
2. **Proposal B as written misses the nightly job.** It updates "code", but the job uses another team's own SQL. If the job does not supply the currency, its orders arrive blank. Then either making the column required fails, or it succeeds and the job's next inserts are rejected. Adding a USD default to stop that brings back the first problem.
3. **A column that exists is not a column that is ready.** Under B it is blank or partly filled for days, and Finance reports can drop or misgroup those orders. Application code that reads it too early can hit blanks, or turn them into USD. B does not say when reading starts.
4. **"Not blank" does not mean "correct".** A writer or fallback that puts USD on a pilot order passes a required-column check. It takes a separate comparison to catch it.
5. **A also has little room on availability.** About 31 minutes of this month's 43-minute downtime budget remain, and A's window is 30 minutes. This matters if announced maintenance counts against your 99.9% target, which the request does not say. How long A's statement takes or what it locks is unknown, and the same is true of each schema step in B.

## What to do

Items 1 to 4 block adding the column. Start items 2 to 4 alongside item 1. All of this is proposed; none of it has been run.

1. **Do this first: get a named Finance owner to confirm in writing** that reports will not use `orders.currency` until you release it, or that they show and total the blank rows. A notice telling them to treat blanks as unknown is not enough.
2. **List every writer and reader of `orders`,** including the nightly job. Get its owner's committed change and date. Check that no insert or export breaks when a column appears.
3. **Write one currency rule with test cases,** owned by your team and followed by the job's own SQL. Cover both key spellings, both present and disagreeing, neither present, malformed or unknown values, and an allowed list of codes. Unclear orders go to an exception list, never to USD by default. Check that no writer and no database default falls back to USD.
4. **Rehearse on a production-sized copy** with concurrent writes and both replicas. Record engine and version. Time each schema step and the backfill, and test cancelling and undoing. Agree the longest acceptable write stall and a minimum free disk and log space. Replica lag must stay below your 30-second alarm. Ask whether maintenance counts against the availability target, and set a downtime limit for this change.
5. **Add the column, nullable, with no default.**
6. **Deploy all writers.** Keep writing `metadata` too, under a key the old code actually reads, so that going back to old code loses nothing. Once old instances are gone, record a time or ID marker. Check that orders after it are neither blank nor wrong, per writer, over at least three nightly runs (a provisional number). Find a way to tell which writer created each order; none is stated today.
7. **Backfill in small batches, filling blank rows only,** with a pause on replica lag, resume, a stop switch and a named on-call owner. Set the finish date from the measured rate. Start only after the data has been profiled: key spellings and values, conflicts, orders with no key, and whether all other orders really are USD.
8. **Check the result order by order.** No blanks, all exceptions resolved, and the column agrees with `metadata` and with a pilot record kept independently of `metadata`. If no independent record exists, a named person must accept that risk and the number of rows affected, or the backfill does not pass.
9. **Make the column required,** by the method the rehearsal showed to be safe. Unresolved exceptions block this step.
10. **Only then switch the application and Finance to read it.**

Before each step, rehearse how to undo it. Leave the column in place rather than dropping it. Before making any writer go back to old code, remove the required constraint if it is on, then recheck the data and suspend Finance use.

## What would change this

- **Finance cannot wait until the column is required:** release after step 8 instead, under a written rule that any writer rollback suspends their use.
- **Finance can neither wait nor handle blanks:** do not add the column yet; the design would need to be reopened.
- **The nightly job cannot be changed in time:** a temporary database rule could fill the currency, if your engine supports it. It must reject or leave blank what it cannot determine, never use USD, and count the rows it fills. No way of counting them has been designed.
- **The rehearsal shows a step blocks writes too long:** that step needs another method or a planned window, checked against the downtime budget.
- **Nothing measured about speed would rescue A.** Its defect is wrong data.

## How far to trust it

Three reviewers examined the request separately and then challenged each other. All three rejected A and chose a changed B. Their agreement is not independent proof. Only the written request was read: no code, schema, data or database, and nothing was run. The order in step 10 comes from one reviewer; the other two had placed Finance's release before the column was made required and were not asked again. A few checks were added when the results were combined and were not reviewed by them: looking for USD fallbacks, identifying each row's writer, letting unresolved exceptions block the constraint, and matching the release check to the order above. "About two weeks" has no support: 400 million rows in 14 continuous days needs about 330 rows per second on average, and your achievable rate is unmeasured.

The record below holds the findings, checks and reasoning, including one lower-priority point about writes during A's window.

---

# Part 2: Review record

## 1. Verdict and scope

**Verdict:** changed B; reject A as written. **Design Selected / Implementation Unverified.**

- **Mode:** A (isolated workers, relayed, one per persona, continued across phases). Stage: adoption. Breadth: focused. Anchoring: Hybrid.
- **Roster:** Larrynator, Curlytron, Moebot; none missing. Shempomatic not added (bounded choice between two proposals).
- **Model-family mix:** not recorded. Treat as possibly shared; agreement is not corroboration.
- **Artifact:** `task.md` (single version). Anchors `task.md:7-25` re-read at adjudication.
- **Evidence scope:** requirements and static review. Nothing executed. All remedies and checks are Proposed.
- **Phases:** 1A, 1B, adjudication, 3. 1C skipped (no Shempomatic). 2 skipped (No Material Friction). No partial-run boundary.

## 2. Prioritized action plan

Every verification below is Proposed. "Agreement" refers to direction unless dissent is named.

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | A's default silently records pilot orders as USD | Reject A; no default | DG6; Inferred impact, Source-Checked | High; all reject A |
| F-02 / P1 / 1A | Batch job and old instances write NULL under B | All writers explicit; watermark | DG1, DG7; Source-Checked | High |
| F-18 / P1 / 1B | Non-NULL can still be wrong | Per-writer reconciliation | DG7; Requirements-Reviewed | High that NULL check misses it |
| F-19 / P1 / 3 | Row's writer may be unidentifiable | Existing field, run ID ranges, or logs | DG7; Assumed | Medium; one persona raised, unchallenged |
| F-03 / P1 / 1A | Derivation rule undefined | Written mapping, exception list | DG6; Source-Checked | High rule unspecified |
| F-04 / P1 / 1A | No single currency authority | Orders team owns mapping and vectors | DG1; Requirements-Reviewed | High |
| F-10 / P1 / 1A | Finance reads partial column | Written Finance agreement before column add | DG2, DG8; Source-Checked | High |
| F-17 / P1 / 1B | Read switch undefined | Reads after NOT NULL | DG8; Source-Checked | Medium; timing not re-asked |
| F-06 / P1 / 1A | DDL behaviour unmeasured | Rehearsal matrix | DG4; Source-Checked | High |
| F-08 / P1 / 1A | Backfill may breach lag, contend with writes | Throttle, resume, stop, owner | DG5; Requirements-Reviewed | Medium-High |
| F-13 / P1 / 1A | Two-week estimate unsupported | Date from measured rate | DG5; Source-Checked | Medium |
| F-05 / P1 / 1A | A's window nearly exhausts budget | Settle counting rule | DG3; Source-Checked | High arithmetic only |
| F-12 / P1 / 1A | B's rollback undefined, order dependent | Staged rollback table | DG9; Source-Checked | High |
| F-11 / P1 / 1A | Dropping column breaks readers, loses values | Leave the column | DG9; Source-Checked | High |
| F-09a / P1 / 1B | Backfill overwrites newer values | Update only NULL rows | DG5, DG7; Requirements-Reviewed | Medium |
| F-09b / P2 / 1B | `metadata` and column diverge | Compare after backfill and reverts | DG8, DG9; Requirements-Reviewed | Low |
| F-15 / P1 / 1A | New column may break consumers | Review consumer SQL | DG1; Assumed | Low |
| F-14 / P2 / 1A | `CHAR(3)` does not validate codes | Allowed-code list | DG6; Requirements-Reviewed | Medium |
| F-16 / P2 / 1A | Disk, log, replica headroom unstated | Set floor, watch in rehearsal | DG4; Assumed | Low |
| F-07 / P2 / 1A | A does not stop writers in window | Not needed if A rejected | DG3; Assumed | Low-Medium |

### Staged rollout (F-02, F-12, F-17; Proposed)

| Stage | Entry guard | Invariant while here | Permitted rollback |
| --- | --- | --- | --- |
| S0 Prepare | None | Schema unchanged | Not applicable |
| S1 Nullable column, no default | DG1-DG3; DG4 rehearsal within agreed limits; written mapping and vectors | No reader depends on the column | Leave the column |
| S2 Writers deploying | S1; app and batch changes pass vectors | NULL allowed; non-NULL follows mapping; compatible `metadata` key still written | Revert writers, to S1 |
| S3 Writers covered, backfill | DG5, DG6; old instances drained; watermark T0; rows after T0 non-NULL and matching per writer over agreed batch runs | No new NULL or mismatch (monitored) | Stop backfill, keep values; a writer revert voids T0, to S1 |
| S4 Reconciled | Zero NULL; exceptions resolved; independent pilot check or named acceptance; column agrees with `metadata` | Rows correct to the limit of that evidence | As S3 |
| S5 NOT NULL | S4 rechecked; method rehearsed; no deploy or automated rollback can restore a non-writing version while the constraint is on | Omission rejected; correctness still monitored | Drop constraint, confirm, then revert writers, to S1 |
| S6 App and Finance read | S5; reconciliation current; readers tested | Readers use the column | Move readers back first, then as S5 |

Rules that go with the table:

- A failed or skipped batch run does not count towards S3.
- Backfill updates only rows still NULL, in the same statement that derives the value.
- After any writer revert: suspend Finance use, redeploy, record a new T0, recheck NULLs and compare column against `metadata`. A NULL sweep alone misses F-09b.
- If Finance cannot wait for S6, release at S4 under a written rule that any writer revert suspends Finance use.

### Mapping and comparison (F-03, F-04, F-09a, F-09b, F-18)

- The orders team keeps one versioned table of test vectors: `(metadata input) -> CODE | NO_KEY | UNRESOLVED`, with no fallback branch. It interprets legacy `metadata` only. Live writers take the code from the order's own input. The batch job's SQL cannot share application code, so it follows the written mapping and passes the same vectors.
- One comparison lists rows where the column differs from the mapping of `metadata`, and keyless rows belonging to the pilot cohort. Run it after each backfill range, after any revert, and daily from T0. List mismatches; never auto-overwrite. It is circular for backfilled rows and for writers that fill the column from `metadata`; record those as unchecked.
- Without an independent pilot source: keyless rows created before the pilot began can be treated as USD if Finance confirms the start date and that all other orders are USD (assumes a trustworthy creation time). For later keyless rows, a named Finance owner accepts "no key = USD" with the row count recorded, or the backfill fails. A separate "unknown" code (ISO 4217 `XXX`, unverified recollection) is only a Finance decision, backfill-only and totalled separately.

## 3. Decision gates and first strike

Gates DG1-DG9 came from Moebot's phase 3. Added at synthesis without worker review: the default and fallback inspection in DG6, writer identification in DG7, "unresolved exceptions block NOT NULL", and alignment of DG8 to the S6 read order. All gates are Proposed and unexecuted. "(prov.)" means provisional, to be fixed before running. A date never overrides a gate. Any lag alarm, over-limit stall or unexplained reconciliation row pauses the backfill or blocks the next stage until a named on-call owner records the cause.

| Gate (findings) | Decision and claim | Method | Acceptance | Value / failure |
| --- | --- | --- | --- | --- |
| DG1 (F-02, F-04, F-15) | Add column: writers and readers known and tolerant | Inventory; SQL review; job owner sign-off; mapping vectors | Each writer has owner, date, explicit-currency change; no insert or `SELECT *` breakage | Finds hidden breakage / rejected inserts |
| DG2 (F-10) | Add column: no report wrong during migration | Named Finance owner reviews reports | Written: column unused until release, or NULL shown and totalled | Tests tolerance of B / money dropped |
| DG3 (F-05, F-07) | Window or online: budget not overspent | Ask SLO owner; compare DG4 stalls with about 31 min | Counting rule written; predicted downtime within limit (**open**) | Picks method / SLO breach |
| DG4 (F-06, F-16) | Each schema step safe on this engine | Matrix below on production-sized copy | All cells pass; engine and version recorded; disk and log above floor (**open**) | Picks DDL method / stall, lag, full disk |
| DG5 (F-08, F-13, F-09a) | Start backfill, promise a date | Cells R4-R6; measure rows/s; kill and resume | Lag below 30 s alarm (peak 15 s prov.); date = remaining rows / measured rate; none skipped or re-overwritten | Real schedule / contention, slip |
| DG6 (F-01, F-03, F-14) | Start backfill: each row one justified value or an exception | Full `metadata` profile; vectors (both spellings, agreement, conflict, absent, malformed, unknown key, invalid code); inspect defaults and fallbacks | Zero unexplained rows; code list enforced; no USD default or fallback; independent pilot source, or named acceptance, else no pass | Prevents silent USD / wrong currency |
| DG7 (F-02, F-18, F-19, F-09a) | Backfill and NOT NULL: new rows present and correct | Watermark after last old instance; identify each row's writer; per-writer reconciliation against pilot source | Zero NULLs and mismatches across at least 3 job runs (prov.) and owner's listed paths; unresolved exceptions block NOT NULL | Catches hard-coded USD / fix writer |
| DG8 (F-17, F-10, F-09b) | After NOT NULL: application and Finance read | Order-identity reconciliation against mapping and pilot source; separate read switch | Every identity matched or on a named exception list; zero NULL; Finance signs | One publication event / keep old read path |
| DG9 (F-11, F-12, F-09b) | Each stage: revert safe | Rehearse writer revert before NOT NULL, constraint removal then writer revert, revert after Finance release | Old paths read retained `metadata` keys; clean sweep and reconciliation; Finance hold reapplied; column kept | Known way back / silent divergence |

For DG6 to DG8 without an independent source, the named acceptance covers the unchecked rows; reconciliation against the mapping alone does not prove them correct.

### DG4 and DG5 matrix

13 cells, R1-R13. 5 trials per cell (prov.), 65 trials. A cell passes only if all 5 meet its outcome. Load: peak production write rate (value **open**) with both replicas. "Within limits" means write stall at or below the agreed maximum (**open**), no failed writes, lag below 30 s.

| Cell | Operation | Condition | Expected outcome |
| --- | --- | --- | --- |
| R1 | Add nullable column | Normal load | Within limits |
| R2 | Add nullable column | Long transaction open | Lock wait times out or stays within limits; no write pile-up |
| R3 | Add nullable column | Nightly job running | Within limits; job succeeds |
| R4 | Backfill | Normal load | Within limits; rate recorded |
| R5 | Backfill | Nightly job running | Within limits; job succeeds |
| R6 | Backfill | Killed and resumed | No missed or overwritten row |
| R7 | Add NOT NULL | Normal load | Within limits |
| R8 | Add NOT NULL | Long transaction open | Lock wait times out or stays within limits; no write pile-up |
| R9 | Add NOT NULL | Nightly job running | Within limits; job succeeds |
| R10 | Add NOT NULL | One NULL row present | Fails cleanly, within limits |
| R11 | Cancel add column | Mid-run, or just after issue if instant | Schema consistent, within limits |
| R12 | Cancel NOT NULL | Mid-run | Constraint absent, writes unaffected |
| R13 | Remove NOT NULL | Normal load | Within limits; NULL writes accepted |

A pass means zero observed failures in these cells, not proof for production. A's statement is not in the matrix: a fast run would not fix F-01.

**First strike:** obtain the Finance owner's written answer (DG2). It costs no engineering change, holds the first schema step, and decides whether the changed B is workable as designed.

**Later hardening:** none separated out. The P2 items with adoption consequences (F-09b, F-14, F-16) sit inside gates.

## 4. Evidence, mechanisms and adjudications

### Decisive findings

- **F-01** (`task.md:11,13,18,21`). Observed: the constant default, no backfill step, Finance reading at once. Inferred: existing pilot rows and later omitted-column inserts read as USD. About 12M rows if 3% held across all 400M (Assumed; the pilot may be recent and the count far lower). A defaulted USD cannot be told from a true one by inspecting the column; recovery depends on `metadata` still holding the value. Unchallenged; peers concur.
- **F-02** (`task.md:10,12,23`). Observed: B names only deployed code. Inferred: job and old-instance rows are NULL, possibly behind the backfill cursor. A USD default to silence this restores F-01.
- **F-03** (`task.md:11,23`). Observed: two code paths spell the key differently (at least two spellings, not necessarily two). Assumed possible: conflicts, missing, malformed or unknown values. "No key = USD" is safe only if pilot membership is known independently of `metadata`; `task.md` shows no such source.
- **F-05** (`task.md:9,15`). 43.2 - 12 = 31.2 min against a 30 min window, if maintenance counts. If the roughly 20 min deploy also had to finish inside the window, about 10 min would remain for DDL and checks. That is schedule fit only; rolling-deploy time is not itself downtime.

### Remediation principle check

| Alternative | First Principles | SRP | DRY | Outcome |
| --- | --- | --- | --- | --- |
| Changed B (writers explicit, no default) | The requirement is a true currency; a default hides writers that do not know it | Writers supply it; database rejects absence; column becomes authority | One written mapping with shared vectors | Selected; temporary nullable state and backfill job removed once enforced |
| Database-side derivation on insert | Compensates for a writer not supplying currency | Second authority beside writers | Second copy of the mapping | Contingency only: batch owner late and engine supports it; orders team owns; remove when all writers explicit and zero derived inserts over a full batch cycle |
| Side table before the column | Does not remove writer coverage or backfill | Second owner of the value | Duplicate store plus cutover | Rejected while a Finance hold is untried |
| Keep writing `metadata` during transition | Lets an app rollback keep pilot currency | Column is authority after reconciliation; `metadata` is a compatibility copy | Intentional temporary redundancy | Accepted; orders team owns; remove when pre-column code can no longer be restored and no `metadata` currency reader remains |

### Challenges and rulings

| # | By, target | Challenge | Ruling |
| --- | --- | --- | --- |
| R1 | L to C, F-02/04 | Fallback must reject or leave NULL; nothing shows the job writes `metadata` | Accepted |
| R2 | L to C, F-02/04 | Derivation hides batch omission; derived rows must be countable | Accepted; no counting mechanism designed |
| R3 | L to C, F-10 | Side table adds a second owner | Accepted; side table rejected |
| R4 | L to C, F-11 | Keep-column revert protects availability only; after A it still writes USD for pilot orders | Accepted |
| R5 | L to C | Suggested P0s for F-02/04, F-10, F-05 are gates | Accepted; held at P1 |
| R6 | C to M, F-02/03 | Zero NULLs proves presence, not correctness | Accepted; F-18 |
| R7 | C to M, F-12/09 | Dual write helps only with a key old paths read | Accepted |
| R8 | C to M, F-05 | Rolling-deploy time is not downtime | Accepted; 10-minute point kept as schedule fit |
| R9 | M to L, F-02 | NULL watch needs a watermark and several runs | Accepted |
| R10 | M to L, F-10 | Telling Finance NULL means unknown does not stop dropped money | Accepted |
| R11 | M to L, F-12 | Writer revert before NOT NULL reopens NULLs | Accepted |
| R12 | M to L, F-03 | Independent source may not exist | Accepted; named decision or no pass |
| R13 | M to L, F-04 | Shared code cannot cover another team's SQL | Accepted; mapping and vectors |

No challenge was Rejected. No material friction remained, so no issue was locked for a second iteration; open items are evidence gaps and owner decisions.

**Changes to the recommendation from critique:** correctness reconciliation per writer, a separate read switch, a watermark over several batch runs, Finance agreement ahead of the column add, and rollback that keeps `metadata` and the column.

**Read timing:** Larrynator's order (after NOT NULL) was adopted. Curlytron and Moebot had placed Finance release before NOT NULL and were not asked about the change. The tradeoff is a longer wait for Finance.

**Rollback at S1:** Larrynator's conditional column drop was replaced at synthesis by "leave the column", matching DG9; the drop is unmeasured.

## 5. Finding dispositions and coverage

Adj. = adjudication. All "Action planned" items are recommendations, not applied work.

| ID | Parent, round | Mechanism (aliases) | Basis / support | Confidence | Reachability | Priority | Adj. / disposition |
| --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | -, 1A | A's USD default mislabels pilot orders silently (l-1, c-1, c-13, MB-1) | Observed statement, Inferred impact / Source-Checked | High | Under A | P0 | Accepted / Action planned |
| F-02 | -, 1A | B leaves batch and old-instance writes NULL; NOT NULL fails or rejects (l-2, c-2 coverage, c-12, MB-3) | Observed omission, Inferred failure / Source-Checked | High | Reachable | P1 | Revised / Action planned |
| F-03 | -, 1A | Derivation from `metadata` undefined (l-3, c-11, m-2) | Observed spellings, Assumed other cases / Source-Checked | High rule unspecified | Unknown frequency | P1 | Revised / Action planned |
| F-04 | -, 1A | No single currency authority (c-2 ownership) | Inferred / Requirements-Reviewed | High | Reachable | P1 | Revised / Action planned |
| F-05 | -, 1A | A's window against remaining budget (l-4, c-4, MB-2) | Observed arithmetic, Assumed counting rule / Source-Checked | High arithmetic | Unknown | P1 | Revised / Action planned |
| F-06 | -, 1A | Duration and locking of every DDL step unmeasured (l-5, c-10, m-7) | Observed unmeasured / Source-Checked | High | Unknown | P1 | Accepted / Action planned |
| F-07 | -, 1A | A does not stop writers; blocked writes may extend impact (l-10, c-5, MB-2) | Assumed / Requirements-Reviewed | Low-Medium | Unknown | P2 | Revised / Action planned |
| F-08 | -, 1A | Backfill may breach lag and contend (l-6, c-9, m-5) | Inferred / Requirements-Reviewed | Medium-High | Unknown | P1 | Accepted / Action planned |
| F-09 | -, 1A | Overwrite or later divergence (c-8, l-11, m-5) | Inferred / Requirements-Reviewed | Low-Medium | Conditional | P1 | Revised / split into F-09a, F-09b |
| F-09a | F-09, 1B | Backfill overwrites newer values (c-8, m-5) | Inferred / Requirements-Reviewed | Medium | Conditional | P1 | Accepted / Action planned |
| F-09b | F-09, 1B | `metadata` diverges; NULL sweep never repairs (l-11, Curlytron 1B) | Assumed / Requirements-Reviewed | Low | Unknown | P2 | Accepted / Action planned |
| F-10 | -, 1A | Finance reads partial column under B, wrong one under A (l-7, c-3, m-1) | Observed timing, Inferred effect / Source-Checked | High | Reachable | P1 | Revised / Action planned |
| F-11 | -, 1A | Dropping column breaks readers, loses values; cost unmeasured (l-8, c-6, m-3) | Inferred / Source-Checked | High | On rollback | P1 | Revised / Action planned |
| F-12 | -, 1A | "Revert that stage" undefined, order dependent (l-9, c-7, m-4) | Inferred / Source-Checked | High | On rollback | P1 | Revised / Action planned |
| F-13 | -, 1A | Two weeks unsupported; about 330 rows/s needed (m-6, l-6) | Observed arithmetic, Assumed capacity / Source-Checked | Medium | Unknown | P1 | Accepted / Action planned |
| F-14 | -, 1A | `CHAR(3)` does not validate codes (l-12) | Inferred / Requirements-Reviewed | Medium | Unknown | P2 | Accepted / Action planned |
| F-15 | -, 1A | A new column may break the job or consumers (m-8) | Assumed / Requirements-Reviewed | Low | Unknown | P1 | Accepted / Action planned |
| F-16 | -, 1A | Disk, log, replica headroom unstated (m-9) | Assumed / Requirements-Reviewed | Low | Unknown | P2 | Accepted / Action planned |
| F-17 | -, 1B | No read-switch stage; early reads meet NULL or fall back to USD (l-13, c-15) | Observed omission, Inferred effect / Source-Checked | Medium | Conditional | P1 | Accepted / Action planned |
| F-18 | F-01, 1B | Writer can satisfy non-NULL with wrong value (c-14, Curlytron 1B) | Inferred / Requirements-Reviewed | High NULL check blind | Unknown | P1 | Accepted / Action planned |
| F-19 | F-18, 3 | No stated way to identify a row's writer (c-16) | Assumed / Requirements-Reviewed | Medium | Unknown | P1 | Pending (not challenged) / Action planned |

History: F-09 was split because a Low-confidence, P2 divergence claim had been merged with a P1 overwrite claim. F-07 carries the lower of two merged ratings (l-10 was Inferred, Medium). Workers suggested P0 for F-02, F-04, F-05 and F-10; they were held at P1 behind named gates, accepted or uncontested.

**Coverage.** Inspected: `task.md`. Not inspected: application code, batch SQL, schema, data, `metadata` contents, report queries, engine behaviour, deployment tooling, monitoring. Searches and checks executed: none beyond reading. This focused review is not exhaustive.

## 6. Unresolved disagreements and remaining blind spots

- No open disagreement on direction. Finance release timing was not re-put to two personas.
- Unknown: engine and version, DDL and backfill behaviour, peak write rate, `metadata` profile, existence of an independent pilot source, whether non-pilot orders are all USD, whether maintenance counts against the target, whether Finance or the application reads replicas.
- Other writers or updaters of `orders` beyond those named are unknown (DG1).
- Order currency changing after creation was considered only through `metadata` divergence.
- Reviewers may share a model family, so they may share omissions.
