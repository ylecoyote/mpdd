# Rollout of `orders.currency`: decision report

# Part 1: Decision brief

## Recommendation

**Take Proposal B, but not as written. Do not run Proposal A.** Proceed only if Finance agrees, before the column is added, not to use it until it has been checked and signed off. If Finance cannot wait, neither proposal is ready.

## Why

1. **A records wrong currencies.** The `DEFAULT 'USD'` gives existing pilot orders the value `USD`. That is about 12 million rows if the 3% pilot share holds for the 400 million stored rows. Older application instances and the nightly batch job would also get `USD` whenever they leave the column out. Finance reads the column at once. The column alone cannot show which `USD` values are false, and A has no repair step. A faster database would not fix this.
2. **B leaves writers behind.** B changes only the new application code. Older instances, and the other team's batch job unless someone changes it, would write no currency. The final "not null" step would then fail, or once in force would reject their orders. This follows from the plan and the supplied facts. The batch job's SQL has not been seen.
3. **Finance would read an incomplete column.** Under B, most historical rows are empty until the backfill finishes, so reports by currency could omit or misgroup them.
4. **There is no rule for filling the data.** The metadata key is spelled two ways. Neither plan says what to do when the two disagree, the value is invalid or missing, or an order has no key. "No key means USD" is unproven and would repeat A's error.
5. **B's "revert that stage" is unsafe.** Removing the new code while "not null" is in force would make all inserts from the old code fail. Undoing the backfill by emptying the column would also erase values written by the application.
6. **No database step has been measured.** The engine is unknown, so the duration, locking and replica lag of every step are unknown. A's 30-minute window also nearly equals the 31 minutes of downtime budget left this month (43 minus 12), if announced maintenance counts against the target.

## What to do

All of steps 1 to 5 block the start of the change.

1. **Do this first: get Finance's commitment.** Finance defers use of the column until sign-off, shown by a changed report query or release, not only a written note. Ask Finance in the same conversation how pilot orders can be identified independently of `metadata` (for example, a pilot start date or merchant list).
2. **Get the batch job's SQL and a committed change date from its owner.** List every other code path, script or import that inserts or updates orders. Look for inserts without a column list and `SELECT *`, which adding a column could break.
3. **Profile `metadata` and agree one mapping rule.** Count both spellings, any others, disagreements, invalid values and missing values. Finance approves the rule. Ambiguous orders are set aside for a decision, never defaulted. Set `USD` only for orders positively known to be outside the pilot. If no independent pilot record exists, Finance must explicitly accept a "no key means USD" rule after the key counts and a sample check, or the affected rows stay unresolved. Share one set of test cases across the application, batch job and backfill.
4. **Establish the engine and version, then rehearse on a production-sized copy.** Use both replicas and concurrent writes. Time adding the column, enforcing "not null", removing that constraint, and the backfill. Set a lock-wait timeout and an abort limit for each step, check disk and log headroom, and keep replica lag under the 30-second alarm. Confirm whether maintenance time counts against the availability target.
5. **Write the rollback in order:** remove the constraint, then switch readers back, then writers. Leave the column and its data in place. Define how a wrong mapping is corrected, for example by recording which order IDs the backfill set and under which rule version.

Then carry out the change:

6. Add the column as nullable, with no default.
7. Change every writer, including the batch job. The application writes the currency it actually knows for the order. It also keeps writing `metadata` under one agreed spelling, while readers accept both, until sign-off and the end of the rollback period.
8. Once older instances are gone, backfill only empty rows, in small resumable batches that pause on replica lag.
9. Check pilot orders one by one, by order ID, against the independent source. Totals by currency are not enough. Also check newly written values, since a writer could satisfy "not null" by always writing `USD`. Only then let Finance, and any application code, read the column. B currently has no step for switching readers.
10. Enforce "not null" only after no rows are empty and no new empty rows appear over several nightly batch runs. Use the method measured in step 4. Keep checking new values through at least one batch run afterwards.

## What would change this

- **Finance cannot wait:** the plan is not ready. One untested option is to backfill under a temporary column name and expose `currency` only once checked. It needs engine support and a second switch for every writer.
- **The batch owner cannot change in time:** "not null" waits. A database trigger that fills the currency from `metadata` could be considered, but it fills only orders with a pilot key, so it does not by itself solve the batch problem.
- **The rehearsal shows a step blocks writes or breaches lag:** that step needs a different method before the change proceeds.
- **A fast, safe one-step statement** would not rescue A, because its values would still be wrong.

## How far to trust it

This is a reading of the task's requirements only. Nothing was run, no code, SQL or data was examined, and the database engine is unknown. The rejection of A rests on the proposed statement, the supplied facts and ordinary default-value behaviour, and is the firmest conclusion. B's two-week estimate is unchecked and depends on another team. Three independent reviewers favoured an amended B, but they may share one underlying model, so agreement is not proof. One rated B's missed writers as an immediate blocker to B as written. The final view is that it is a serious risk held by a required check, which leads to the same actions. No reviewer saw the combined list of checks.

The record below also holds two lower-priority items: whether `metadata` currency can change after backfill, and possible breakage from the added column (covered in step 2).

---

# Part 2: Review record

## 1. Verdict and scope

**Verdict:** amended B; reject A as written. Requirements-Reviewed. Design Selected / Implementation Unverified.

| Item | Value |
| --- | --- |
| Execution mode | Mode A, relayed isolated workers, one continuing agent per persona |
| Active roster | Larrynator, Curlytron, Moebot; all 1A and 1B contributions received, no retries |
| Not activated | Shempomatic (bounded two-proposal choice) |
| Model-family mix | Shared family possible; not established otherwise |
| Artifact | `task.md`, on-disk version |
| Anchoring / stage / breadth | Hybrid / adoption / focused |
| Phases | 1A, 1B, adjudication run; 1C not applicable; 2 and 3 skipped |
| Evidence achieved | Static requirements review; no execution, no source code, no data |

Phase 2 was skipped on **No Material Friction**: the one priority dissent changes no action, and the open points are requirement decisions. Phase 3 had no trigger: focused review, no P0 in the recommended path, no greenfield concept.

## 2. Prioritized action plan

All findings have support Requirements-Reviewed. All remediations are Proposed and unexecuted.

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 (A) / 1A | Constant default stores false `USD` | Reject A; no substitute default | G4; Observed+Inferred | High; all three |
| F-02 / P1 / 1A | B leaves old app and batch unchanged | Change all writers before enforcement | G3, G7; Observed+Inferred | High omission; Larrynator: P0 |
| F-03 / P1 / 1A | Stage reverts are order-dependent | Constraint, readers, writers; keep column | G6; Inferred | High; all three |
| F-04 / P1 / 1A | A's column drop breaks app, loses data | Revert code; keep column; dual-write | G6; Inferred | Medium-High; raised by all |
| F-05 / P1 / 1A | Finance reads incomplete column | Deferral before add column | G1; Observed+Inferred | High exposure, Medium effect |
| F-06 / P1 / 1A | No derivation or non-pilot rule | Profile, approved rule, quarantine | G2; Observed gap+Inferred | High; Curlytron withdrew P0 |
| F-07 / P1 / 1A | Rule duplicated across writers, backfill | One specification, shared test cases | G2; Inferred | Medium-High; raised by all |
| F-08 / P1 / 1A | A's window nearly consumes budget | Get counting rule; abort includes rollback | G5; Observed arithmetic | High arithmetic; counting unknown |
| F-09 / P1 / 1A | No DDL step is measured | Rehearse each step and reversal | G5; hazard Assumed | High that unknown |
| F-10 / P1 / 1A | Backfill lag, overrun, overwrite, growth | Throttled, resumable, NULL-only, headroom check | G5; Inferred | Medium; raised by all |
| F-11 / P2 / 1A | Late metadata change leaves stale column | Confirm mutability; re-reconcile | G8; Assumed | Low; Larrynator, Moebot |
| F-12 / P2 / 1A | Added column breaks shape-dependent code | Inspect batch SQL, inserts, `SELECT *` | G3; Assumed | Low; all accepted |
| F-13 / P1 / 1B | Writers can satisfy NOT NULL falsely | Recurring value reconciliation with owner | G8; Assumed+Inferred | Medium; Curlytron raised; others not asked |
| F-14 / P1 / 1B | Backfill has no safe correction | Bound affected IDs; forward re-run | G6; Inferred | Medium-High; Moebot raised; others not asked |
| F-15 / P2 / 1B | No application read-switch stage | Switch after reconciliation; include in rollback | G6, G8; Observed+Assumed | Medium; Larrynator raised; others not asked |

## 3. Decision gates and first strike

**First strike:** obtain Finance's deferral of the column, evidenced by a changed report query or release, and its answer on an independent pilot-membership source. Expected value: it is cheap, a refusal stops both proposals, and the answer determines whether the backfill can be verified.

The orchestrator wrote these gates from persona remediations and the common gate contract. **No persona reviewed the consolidated plan.** Stage is adoption, so every gate blocks its named step. All are Proposed.

| Gate | Blocks | Claim tested | Method type | Findings |
| --- | --- | --- | --- | --- |
| G1 | Add column | Finance cannot consume unreconciled values | Requirement | F-05 |
| G2 | Backfill | Every record class has an approved outcome | Artifact and requirement | F-06, F-07 |
| G3 | Add column, NOT NULL | Every writer and reader is compatible | Artifact | F-02, F-12 |
| G4 | Add column | No path substitutes a constant currency | Artifact | F-01, F-13 |
| G5 | Each DDL step, backfill | Steps stay within lock, lag, budget limits | Empirical | F-08, F-09, F-10 |
| G6 | Add column | Rollback and correction preserve inserts and values | Artifact and empirical | F-03, F-04, F-14, F-15 |
| G7 | NOT NULL | No writer still produces NULL | Empirical and reconciliation | F-02 |
| G8 | Read switch, NOT NULL, post-enforcement closure | Stored values are true | Reconciliation | F-11, F-13, F-15 |

### Gate criteria

- **G1.** Authority: Finance. Accept: the report query or release does not read `orders.currency` before G8 sign-off, confirmed by Finance. Failure: do not add the column under either proposal.
- **G2.** Authority: Finance approves; orders team (proposed owner) implements. Method: count key spellings, both-present-and-disagreeing, neither, invalid, unparseable, and pilot orders without a key. Accept: every class has a written outcome; shared test cases cover each class; application, batch job and backfill use that specification; an independent pilot source is named, or Finance signs an explicit fallback. Failure: no backfill. Open: whether an independent source exists; the authoritative source of currency for new pilot orders at write time.
- **G3.** Method: inventory application paths (old and new), batch SQL, scripts and imports; search for inserts without column lists and `SELECT *` readers. Accept before add column: no shape-dependent statement breaks. Accept before NOT NULL: each writer sets the column from a known source, with the batch change committed and deployed. Failure: hold the affected step.
- **G4.** Method: inspect schema change and writer code. Accept: no column default, trigger or writer fallback sets `USD` except under the G2 rule. Failure: reject the change.
- **G5.** See matrix E. Open thresholds: lock-wait timeout, per-step abort time, backfill pause lag (below the 30 s alarm), disk and log headroom, backfill duration, and whether maintenance counts against availability. Failure: change the method and re-rehearse.
- **G6.** Method: review the ordered runbook (constraint, readers, writers; column and data retained) and run matrix R. Accept: all cells pass; a wrong mapping can be corrected over a bounded set of backfilled order IDs without altering application-written values. Failure: do not start.
- **G7.** Accept: zero NULL rows in total, and zero new NULL rows over several consecutive days including nightly runs, after inspection of the committed batch change. The number of runs is an open decision; one is not enough. NULL counting must itself be bounded so it does not cause lag. Failure: no constraint.
- **G8.** Method: identity oracle below. Accept: zero unexplained mismatches and zero unresolved rows, with a named owner. Recurs on new rows through at least one batch cycle before and after enforcement. Also confirm whether currency can change after creation; if it can, reconcile again after the last old writer is gone. Failure: no read switch and no constraint; after enforcement, correct forward and hold closure.

**Identity oracle.** Expected set: pilot order IDs and currencies from a source independent of `metadata` and the backfill code, plus independently expected values for newly written rows. Each expected ID must be classified as correct, mismatched, or quarantined; none may be unaccounted for. Aggregate counts are secondary. Without an independent source, completeness of pilot identification cannot be verified; record that limit with Finance's decision.

**Matrix E (rehearsal).** Common conditions: production-sized copy, two replicas, concurrent writes, stated engine and version. Trials per cell: open decision. Provisional minimum: 3, all must pass (Assumed).

| Cell | Operation or fault | Expected outcome |
| --- | --- | --- |
| E1 | Add nullable column, normal writes | Within lock and abort limits; lag under 30 s |
| E2 | Add column behind a long transaction | Times out safely; writes resume |
| E3 | Enforce NOT NULL, zero NULLs | Within limits; inserts with currency succeed |
| E4 | Remove NOT NULL | Within limits; inserts without currency succeed |
| E5 | Full backfill | Completes; lag under 30 s; storage within headroom |
| E6 | Backfill interrupted and resumed | No skipped rows; no existing value overwritten |
| E7 | Induced replica lag during backfill | Pauses before 30 s; resumes after recovery |
| E8 | Abort a NOT NULL attempt midway | Writes continue; rollback time within limit |

**Matrix R (writers and rollback).** Three writers (old app, new app, updated batch) crossed with two column states, plus three further cells. Same trial rule.

| Cell | Writer or action | Column state | Expected outcome |
| --- | --- | --- | --- |
| R1 | Old app insert | Nullable | Succeeds with NULL |
| R2 | New app insert | Nullable | Succeeds with true currency |
| R3 | Updated batch insert | Nullable | Succeeds with true currency |
| R4 | Old app insert | NOT NULL | Rejected; shows constraint must be removed before reverting |
| R5 | New app insert | NOT NULL | Succeeds with true currency |
| R6 | Updated batch insert | NOT NULL | Succeeds with true currency |
| R7 | Ordered rollback: constraint, readers, writers | NOT NULL to nullable | Legitimate inserts keep succeeding; values retained |
| R8 | Correct a deliberately wrong mapping | Nullable | Only recorded backfilled IDs change |
| R9 | Read switch and its reversal | Nullable | No reader sees unreconciled or NULL values as final |

**Later hardening (non-blocking):** retire the `metadata` currency key after reconciliation sign-off and closure of the rollback window.

## 4. Evidence, mechanisms and adjudications

Anchors re-read at adjudication: `task.md` lines 7-13, 15, 18, 21, 23, 25. Engine behaviour behind any mechanism was not checked.

### Decisive mechanisms

- **F-01** (lines 11, 13, 18): existing rows take the default (Inferred, standard SQL behaviour). Later writers omitting the column also get `USD`: old instances in the roughly 20-minute overlap (line 10) and the batch job (line 12). Pilot rows with a usable key can still be found through `metadata`; rows without one may not be. Reports already issued are not retracted by dropping the column.
- **F-02** (lines 10, 12, 23): SQL written before the column exists cannot name it, and B has no step to change the job. Unknown: whether the owner changes it, and how the engine treats the omission. Conditional branch, unverified and given no priority weight: an engine storing an implicit value would fail silently.
- **F-03, F-04, F-14** (lines 21, 23): reverting writer code under NOT NULL fails all its inserts. Dropping the column breaks deployed code that uses it, and destroys currency recorded only there. Resetting backfilled values to NULL also erases application writes; a NULL-only re-run never fixes a wrong value.
- **F-06** (lines 11, 23): the facts establish two spellings; frequencies of other cases are unknown.
- **F-08** (lines 9, 15): 43.2 − 12 = 31.2 minutes remain; a 30-minute window leaves 1.2, if it counts.

### Remediation principle assessments (preceding the rulings)

| Proposal | First Principles | SRP | DRY / cost | Outcome |
| --- | --- | --- | --- | --- |
| Database trigger | Contains only positive-pilot cases | Splits derivation between app and database | Extra rule implementation; write overhead | Not default |
| Per-row backfill provenance | Makes wrong mappings correctable | Migration owns it | New state; other bounding may suffice | One option |
| Temporary `metadata` dual-write | Protects rollback to column-free code | App writer owns both | Deliberate temporary duplication | Adopted |
| Temporary column name | Existence then implies truth | Unchanged | Second cutover; engine support unstated | Conditional only |
| Nullable stage and shared rule (amended B) | Values derived per row while writes continue | Migration owner holds gates; constraint enforces presence only | One specification across three uses | Selected |

**Debt record (dual-write):** deferred structural state is a single source of currency in the column. Obligation: retire the duplicate write. Owner: orders team (proposed, not committed). Removal: after reconciliation sign-off and closure of the rollback window.

### Challenges and rulings

| Challenge | Ruling | Basis |
| --- | --- | --- |
| Trigger leaves non-pilot rows NULL (Larrynator) | Accepted | Lines 11, 12; Curlytron's own stated limit |
| Trigger not a default remedy (Larrynator, Moebot) | Accepted | Principle assessment |
| F-06 is P1 with gate, not P0 (Larrynator, Moebot) | Accepted | Frequency unknown; Curlytron withdrew P0 |
| "Indistinguishable" too broad (Curlytron) | Accepted | `metadata` survives; narrowed to the column itself |
| "Rejected insert" needs a named gate (Curlytron) | Accepted | Line 12 |
| Zero NULLs shows presence, not truth (Curlytron) | Accepted | Registered F-13 |
| Quarantine needs an exit without membership source (Curlytron) | Accepted | Line 11 |
| A view does not stop direct column reads (Curlytron) | Accepted | Line 13 |
| NULL-only backfill cannot correct wrong values (Moebot) | Revised | Correction required; per-row provenance is one option |
| Nominal rows/s figures rest on unsupplied windows (Moebot) | Accepted | Line 23; rates come only from measurement |
| One batch cycle is too weak (Moebot) | Accepted | Batch SQL unseen |
| F-02 is P1, not P0 (Moebot, Curlytron) | Accepted | Job behaviour unestablished; enforcement is last and gateable |
| "Batch SQL unknown" overstates uncertainty (Larrynator) | Revised | Mechanism sharpened; priority unchanged |
| Deferral precedes add column; counts can offset (Moebot) | Accepted | Line 13 |
| Restore versus reject implicit-value branch | Revised | Kept as conditional note, no priority weight |
| Restore disk and log growth to F-10 (Moebot) | Accepted | Registry correction |

**Dissent:** Larrynator holds F-02 at P0 against B as written, because nothing in B changes the batch job. Registered P1: the job's future behaviour is not established. G3 and G7 hold the path either way.

## 5. Finding dispositions and coverage

| ID | Adjudication | Disposition | Aliases / relation |
| --- | --- | --- | --- |
| F-01 | Revised | Action planned | larrynator-1, curlytron-1, moebot-1 |
| F-02 | Revised | Action planned | larrynator-2 (part), curlytron-2 (part), moebot-2 |
| F-03 | Accepted | Action planned | larrynator-2 (part), curlytron-3 (part), moebot-2 |
| F-04 | Accepted | Action planned | curlytron-3, larrynator-6, moebot-1 (parts) |
| F-05 | Revised | Action planned | larrynator-3, curlytron-8, moebot-5; option curlytron-10 |
| F-06 | Revised | Action planned | larrynator-4, curlytron-5, moebot-4 |
| F-07 | Accepted | Action planned | curlytron-2 (part), moebot-7, Larrynator DRY note |
| F-08 | Accepted | Action planned | larrynator-5, curlytron-4, moebot-3 (part) |
| F-09 | Accepted | Action planned | larrynator-6, -7, curlytron-6 (part), -7, moebot-3 |
| F-10 | Revised | Action planned | larrynator-8, curlytron-6, moebot-6 |
| F-11 | Accepted | Unresolved | larrynator-9, moebot-8; mutability unknown |
| F-12 | Accepted | Action planned | Registered by orchestrator |
| F-13 | Accepted | Action planned | Child of F-02; curlytron-9 |
| F-14 | Accepted | Action planned | Child of F-03; moebot-9 |
| F-15 | Accepted | Action planned | larrynator-10 |

**Coverage.** Inspected: the task statement. Not available or not examined: engine and version, schema, application code, batch SQL, `metadata` contents, Finance queries, deployment tooling. No searches or checks were executed. This focused review is not exhaustive.

## 6. Unresolved disagreements and remaining blind spots

- **Priority of F-02:** dissent recorded above; no effect on actions.
- **Requirement decisions:** Finance deferral; independent pilot-membership source; accounting of maintenance windows; batch owner's date; source of currency for new pilot orders.
- **Unknown behaviour:** every DDL and replication effect (G5); whether currency is mutable (F-11).
- **Not assessed:** other consumers of `orders` beyond those supplied, and any currency-dependent handling of amounts.
- **Independence:** possible shared model family; the consolidated plan and final wording were not reviewed by any persona.
