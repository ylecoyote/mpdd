# Adding `orders.currency`: review and recommendation

## 1. Executive verdict and scope

**Take Proposal B, amended. Do not run Proposal A.**

- **A is wrong even if it is fast.** `DEFAULT 'USD'` labels existing pilot orders as USD (about 3% of orders, per task.md:11), and Finance reads them at once. Old app instances and the batch job would keep receiving `USD` without any error.
- **B is the right shape but not ready as written.** It does not change the batch job, does not stop Finance reading a half-filled column, has no rule for deriving currency, and "revert that stage" is unsafe.
- **Hard precondition:** Finance must agree, before the column is added, not to read it until it is reconciled. If they cannot, **neither proposal is ready**.

This is a design selection: **Requirements-Reviewed, implementation unverified.** Nothing was executed. The engine and version are unknown, so no claim is made about locking, duration or replication behaviour.

| Item | Value |
| --- | --- |
| Mode | A: isolated workers relayed by the main session |
| Personas | Larrynator, Curlytron, Moebot. Shempomatic not activated |
| Models | Worker families not reported; assume shared, so agreement is not corroboration |
| Artifact | task.md, as on disk |
| Breadth | Focused on this rollout; not exhaustive |
| Phases | 1A, 1B, adjudication, synthesis. Phases 2 and 3 skipped (no material friction) |

All three personas rejected A and chose an amended B. They did not review the consolidated sequence or gates below.

## 2. Prioritized action plan

| ID / Priority / Round | Problem | Action | Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 (A) / 1A | A records false `USD` | Reject A; no currency default anywhere | Observed, Inferred | High; all three |
| F-02 / P1 / 1A | B leaves batch and old instances unchanged | Change every writer before NOT NULL | Observed, Inferred | High; Larrynator says P0 |
| F-03 / P1 / 1A | Stage-by-stage revert breaks inserts | Ordered rollback: constraint, readers, writers | Inferred | High |
| F-04 / P1 / 1A | Dropping the column breaks app, loses data | Leave column; dual-write `metadata` temporarily | Inferred | Medium-High |
| F-05 / P1 / 1A | Finance reads an incomplete column | Finance changes its reports before column is added | Observed, Inferred | High |
| F-06 / P1 / 1A | No currency derivation rule | Approve rule and quarantine; profile the data | Observed, Inferred | High |
| F-07 / P1 / 1A | Rule duplicated across app, backfill, batch | One specification with shared test cases | Inferred | Medium-High |
| F-08 / P1 / 1A | A's window consumes remaining error budget | Settle whether windows count against availability | Observed arithmetic | High |
| F-09 / P1 / 1A | No DDL step has been measured | Rehearse every step on a sized copy | Observed absence | High that unknown |
| F-10 / P1 / 1A | Backfill may lag replicas or fill disk | Small resumable batches, lag pause, headroom check | Inferred | Medium |
| F-13 / P1 / 1B | NOT NULL does not prove values true | Reconcile new writes, not only backfill | Assumed, Inferred | Medium; Curlytron raised |
| F-14 / P1 / 1B | Backfill cannot be reverted or corrected | Define correction over an identified row set | Inferred | Medium-High |
| F-11 / P2 / 1A | Later `metadata` edits make column stale | Confirm mutability; reconcile again if mutable | Assumed | Low |
| F-12 / P2 / 1A | Added column may break positional SQL | Inspect batch and other SQL | Assumed | Low; orchestrator raised |
| F-15 / P2 / 1B | B never says when app reads | Add a read-switch stage after reconciliation | Observed omission | Medium |

### The amended Proposal B

0. **Answer the open questions** (section 6), including Finance's precondition and the derivation rule.
1. **Finance moves its reports off `orders.currency`**, shown by a changed query or release. A promise or a view alone does not stop a direct read.
2. **Rehearse** every step and its reversal on a production-sized copy with two replicas (G4, G6, G7).
3. **Add the column, nullable, with no default.**
4. **Deploy the writing code.** It writes the column from the order's actual currency. Until sign-off it also writes `metadata` under one canonical key, while readers accept both spellings. Confirm no old instance remains (the overlap is about 20 minutes).
5. **The batch team changes its SQL** to supply a real currency. A hardcoded `'USD'` does not count.
6. **Backfill** in small, resumable, idempotent batches. Fill only NULL rows. Pause on replica lag well below 30 s. Send ambiguous rows to quarantine; never fall back to USD silently.
7. **Final sweep and reconciliation by order ID.** Matching totals per currency are not enough.
8. **Switch reads:** application first, then Finance, each after sign-off.
9. **Add NOT NULL** by the method the rehearsal supports.
10. **Keep reconciling** new rows through at least one batch cycle, then retire the `metadata` dual-write once the rollback window is closed.

The "about two weeks" estimate is unvalidated and depends on another team.

**Rollback order:** remove NOT NULL if present, then revert Finance and application reads, then writers. Leave the column and its data in place. Dropping it is not a routine rollback. To fix a wrong mapping, run a forward correction over an identified set of backfilled rows; never reset the whole column to NULL.

**Derivation rule must cover:** each spelling, both agreeing, both disagreeing, neither, invalid value, unreadable JSON, and non-pilot rows. "No key means USD" is unproven. Use an independent pilot-membership source if one exists (merchant, channel, start date). If none exists, Finance must sign an explicit rule after the key inventory and a sample check, or the rows stay quarantined and NOT NULL cannot be added.

## 3. Decision gates and first strike

All gates are **Proposed** and unexecuted. The orchestrator wrote them from persona remedies; no persona reviewed them. A failed gate stops the step it names. Thresholds marked *open* must be set by the named owner before the check runs. Owners are suggestions.

| Gate | Blocks | Owner | Findings |
| --- | --- | --- | --- |
| G1 Finance precondition | Adding the column | Finance | F-05 |
| G2 Writer and SQL inventory | Adding column; later NOT NULL | Orders and batch teams | F-02, F-12 |
| G3 Currency rule | Writer deploy, backfill | Orders team, Finance | F-06, F-07, F-11 |
| G4 DDL rehearsal | Any production DDL | Database owner | F-09, F-12 |
| G5 Availability accounting | Scheduling any blocking step | Service owner | F-08 |
| G6 Backfill rehearsal | Production backfill | Orders team | F-10, F-14, F-06 |
| G7 Rollback rehearsal | Writer deploy | Orders team | F-03, F-04, F-14 |
| G8 Reconciliation | Read switches, Finance use | Orders team, Finance | F-05, F-06, F-11, F-13, F-15 |
| G9 Enforcement entry | NOT NULL | Orders team | F-01, F-02, F-13 |

**G1. Requirement decision.** Accept: every Finance report that would read `orders.currency` is listed, and each has a confirmed change that prevents reading it before G8. Value: decides whether this plan is viable. Failure: hold and escalate.

One untested fallback: backfill under a temporary column name and expose `currency` only once reconciled. It needs a second cutover for every writer and depends on rename support that is not stated.

**G2. Static inspection.** Method: read the batch SQL; search all writers and readers for inserts without a column list, `SELECT *` consumers and other currency handling. Accept: every write path is listed with its source of currency; none depends on column order; the batch team has a committed change and date. Failure: do not add the column (order-dependent SQL), or do not proceed to NOT NULL (unchanged writer).

**G3. Requirement decision plus data profile.** Method: count every metadata key and value class on a copy; confirm whether currency can change after order creation and where new code gets it. Accept: every class has an approved outcome, one specification with shared test cases is used by all implementations, and the pilot-membership source or signed rule is recorded. If currency is mutable, a re-reconciliation after the last old writer is required. Failure: no writer deploy or backfill.

**G4. Empirical matrix M1** (synthetic parameters Assumed/Provisional). Production-sized copy, two replicas. Cross-product of steps {S1 add nullable column, S2 add NOT NULL, S3 remove NOT NULL} and conditions {K1 peak-like concurrent writes, K2 the same plus an open long-running transaction}: six cells S1K1, S1K2, S2K1, S2K2, S3K1, S3K2, three trials each.

- Expected in every cell and trial: the step completes; replica lag stays under 30 s; the longest write stall is under a limit that is *open*; duration and locks are recorded.
- Success controls: writes succeed during and after S1; after S2 a NULL insert is rejected and a valid insert succeeds; after S3 an insert without currency succeeds.
- Failure: change the method or find another; do not run that step in production.

**G5. Requirement decision.** Does announced maintenance count against 99.9%? About 31 minutes remain (43 minus 12). Accept: a recorded answer and, for each step, an abort limit that leaves time to reverse within the budget. Failure: A's 30-minute window, or any blocking step of similar length, is not schedulable.

**G6. Empirical matrix M2** on the same copy; 13 cells.

| Cell | Case | Expected outcome |
| --- | --- | --- |
| D1 | First spelling only | Mapped value |
| D2 | Second spelling only | Mapped value |
| D3 | Both, agreeing | Mapped value |
| D4 | Both, disagreeing | Quarantined |
| D5 | No key, non-pilot | Approved G3 rule applied |
| D6 | No key, known pilot | Quarantined |
| D7 | Invalid value | Quarantined |
| D8 | Unreadable JSON | Quarantined, run continues |
| R1 | Full run with concurrent writes | All expected IDs accounted for; lag under 30 s |
| R2 | Kill and resume | Same final values as uninterrupted run |
| R3 | Lag above pause threshold injected | Pauses, then resumes |
| R4 | Application writes row before backfill | Application value preserved |
| R5 | Wrong mapping injected, then corrected | Only identified backfilled rows change |

- D cells: one trial each, pass only if the outcome matches. R cells: three trials each, pass only if all three match.
- Accounting: every order ID in scope ends as filled, application-written or quarantined with a reason.
- Also record throughput, total duration, and storage and log growth. Pause threshold, disk headroom and acceptable duration are *open*. Set the production rate from these measurements.

**G7. Empirical matrix M3**, on the copy, three trials each.

| Cell | Rollback from | Expected outcome |
| --- | --- | --- |
| X1 | After writer deploy, during rolling overlap | Old and new instances both insert |
| X2 | After backfill and read switch | Readers revert first; no failed reads or inserts |
| X3 | After NOT NULL | Constraint removed first; old code then inserts |

In all cells the column and its values remain, and new-code orders still carry currency in `metadata`. Success control: forward redeploy works afterwards.

**G8. Reconciliation.** Method: compare by order ID against the G3 independent source, including rows written after the backfill. Accept: every expected pilot ID matches or is explained; no in-scope row is unaccounted for; zero unexplained mismatches (Assumed threshold; Finance decides). Without an independent source, record that correctness rests on `metadata` and the signed rule. Failure: no read switch.

**G9. Enforcement entry.** Accept: the migration has no currency default; the batch SQL change is inspected and deployed; no old app instance serves; zero new NULL rows across at least three nightly runs (Assumed count); zero remaining NULL or quarantined rows; new rows pass G8 comparison. Run the NULL counts in a way rehearsed not to raise lag. Failure: stay nullable.

**Later hardening (non-blocking):** retire the legacy `metadata` key, owned by the orders team, after sign-off and closure of the rollback window.

**First strike:** ask Finance whether their reports can stay off `orders.currency` until reconciliation is signed off, and in the same conversation how pilot orders can be identified independently. The answer costs a meeting and decides whether amended B can proceed at all.

## 4. Evidence, mechanisms and adjudications

- **Why not A with a repair step:** rows with a usable key could be repaired later, but Finance reads before any repair, and pilot rows without a usable key would stay undetectable in the column (F-01).
- **B's writers (F-02):** B changes only the new app. A batch statement written before the column exists cannot name it. Old instances also write NULL during the overlap. NOT NULL would then fail or reject the nightly inserts. How the engine treats an omitted value is not stated; if it stored an implicit value, the error would be silent (unverified).
- **Priority dissent:** Larrynator holds F-02 at P0 against B as written. Ruled P1, because the job's future behaviour is not established and G9 holds enforcement. No action differs.
- **Database trigger (Curlytron) rejected as the default:** it fills only rows with pilot evidence, so non-pilot rows from unchanged writers stay NULL. It adds another copy of the rule, a new failure point on every insert, and depends on unstated engine support. Revisit only if values are needed before writers can change.
- **Temporary dual-write (accepted):** it duplicates the currency on purpose so rollback cannot lose it. Obligation: orders team (proposed owner) removes it after G8 sign-off and closure of the rollback window.
- **Backfill provenance:** Moebot asked for a per-order record of backfilled rows. Ruled: some method of identifying them is required; a per-row record is one option, to be chosen against the extra state it creates.
- **Rate figures withdrawn:** earlier rows-per-second estimates assumed backfill windows that the task does not supply. None is a requirement.
- **Gate strength:** "no new NULLs" proves a value exists, not that it is right (F-13). One batch run is too weak a test of an unseen job.

## 5. Finding dispositions and coverage

| Findings | Adjudication | Disposition |
| --- | --- | --- |
| F-01, F-02, F-05, F-06, F-10 | Revised | Action planned |
| F-03, F-04, F-07, F-08, F-09, F-12 to F-15 | Accepted | Action planned |
| F-11 | Accepted | Unresolved: mutability unknown |

No finding was rejected, merged away after registration or risk-accepted. Full records and history are in `out/registry.md`.

**Inspected:** the task's facts and both proposals. **Not available or not inspected:** the schema, application code, batch SQL, `metadata` contents, Finance queries, engine and replication configuration. No checks were run.

## 6. Open questions and blind spots

Must be known before proceeding:

1. Engine and version.
2. Can Finance stay off the column until sign-off?
3. Is there an independent way to identify pilot orders?
4. What keys and values does `metadata` actually hold, and can currency change later?
5. What is the batch job's SQL, does it insert pilot orders, and when can it change?
6. Where does new application code get a pilot order's currency?
7. Do maintenance windows count against availability?
8. Who owns the migration and its gates?

Also unknown: other writers (scripts, imports, other services) and other readers of `orders`. The personas may share a model family, and no persona reviewed the final sequence or gates.
