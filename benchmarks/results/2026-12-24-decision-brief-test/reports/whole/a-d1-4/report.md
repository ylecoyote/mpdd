# Adding `currency` to `orders`: decision report

# Part 1: Decision brief

## Recommendation

Do not run Proposal A. Take Proposal B's staged shape, but not B as written: agree what counts as a correct currency and hold Finance off the column before adding it, and add NOT NULL only when every writer and rollback version is shown to supply a value. Never fill an unknown currency with `USD`.

## Why

1. **A records wrong money data.** `DEFAULT 'USD'` labels every existing row USD, including the roughly 3% from the pilot that are not (about 12 million of 400 million, if the 3% applies evenly to stored rows). A has no step that corrects them. The default also silently labels any later insert that omits the column. Finance reads the column at once, and a wrong `USD` looks the same as a real one.
2. **B as written can fail or break a writer.** During the 20-minute rolling deploy, old application instances do not write the column. Another team's nightly job inserts with its own SQL, and B does not mention changing it. These leave empty values that block NOT NULL, or, once NOT NULL is in place, their inserts are expected to be rejected (assuming the usual behaviour with no default). For the nightly job that could show up hours after the change looked finished.
3. **A correct value may not exist for every order.** The pilot's currency sits only in free-form `metadata` under two spellings. No rule covers missing, conflicting or invalid values, or says that every other order is USD. The nightly job may have no currency information at all. Any of these could stop NOT NULL from being reachable.
4. **Finance would read an unfinished column.** Under B the column is empty or partly filled from the day it is added.
5. **Nothing has been measured.** The database engine is unknown, so A's statement and each B step may be nearly instant or may block writes or push replicas past the 30-second lag alarm. 12 of about 43 monthly downtime minutes are used, leaving about 31. If announced maintenance counts against the target, a 30-minute window leaves about 1 minute.

## What to do

Items 1 to 8 block the step named in them. None has been carried out.

1. **Start here: find out whether every order has a knowable currency.** On a copy of the data, count existing `metadata` values by spelling, including missing, conflicting, invalid and unreadable ones. Ask whether anything besides `metadata` identifies pilot orders. Read the nightly job's SQL and its data source.
2. **Before adding the column, get written decisions from Finance and the data owner:** which rows are USD and why; which spelling wins in a conflict; who resolves unknown rows; whether an order's currency can change; and what happens if some rows stay unknown. Also decide whether announced maintenance counts against the 99.9% target.
3. **Before adding the column, get Finance to commit** not to use it until the data is reconciled, or ship a report change that enforces this. Finance stays on whatever it uses today. If Finance cannot wait, escalate; this plan does not otherwise protect the reports.
4. **Before adding the column, list every writer and every reader** of `orders` and of the `metadata` currency key. Get a date from the nightly job's owner. Find where each application code path gets an order's currency; it may only be that `metadata` key.
5. **Before touching production, rehearse on a full-size copy** of the same engine and version, with replicas and concurrent writes. Measure adding the column, the backfill, adding NOT NULL and removing it, including a long open transaction and a cancel. Check disk and log growth, and anything triggered by row updates. Set a lock-wait limit (if the engine has one), an abort threshold, a replica-lag pause rule, and a named operator.
6. **Add the column as nullable with no default. Then deploy writing code** that leaves a value empty, or rejects the input, when the currency is unknown. It must not fall back to `USD`. Application reads must cope with empty values. Keep existing `metadata` writes unchanged until the column is accepted, so currency is not held in one place only; do not switch spellings until you know who reads which. Change the nightly job.
7. **Backfill in batches**, only into empty values, pausing on replica lag. Rerun it after the rolling deploy ends. Reconcile order by order, against an independent record of pilot orders if one exists. Release Finance on that result; this does not need to wait for NOT NULL.
8. **Add NOT NULL last,** only when: no empty values remain; every writer is confirmed, including an observed nightly run; every application version you might roll back to writes the column; removing the constraint has been tested; and the rehearsed method is acceptable.

**Rolling back:** undo in reverse order. Remove the constraint before reverting writing code. Keep the column in place; dropping it breaks code and reports that read it.

Lower-priority items in the record: later changes to an order's currency, and side effects of writing `metadata`.

## What would change this

- **The nightly job's owner cannot change in time, but the job's data contains the currency:** a temporary database rule that fills it is a fallback. It must leave unknowns empty, count how often it fills each writer's rows, and have a removal date.
- **Some rows cannot be given a correct currency, or the job has none:** leave the column nullable, defer NOT NULL with an owner and review date, give Finance the list and count, and report "required column" as not met.
- **The rehearsal shows NOT NULL cannot be added without unacceptable blocking:** defer it, or plan that one step separately.
- **Fast execution of A's statement would not rescue A.** It would remove the timing worry, not the wrong values.
- **The two-week estimate** is unchecked and depends on another team and on Finance.

## How far to trust it

This rests on the task statement only. Nothing was run; no code, SQL, data or database was seen. Rejecting A rests on the supplied facts. The failure descriptions for B are reasoning about how these changes usually behave. Timing, locking and data quality are unknown. The reviewers agreed on the direction. The checklist of conditions in the record was assembled after their discussion and they did not review it.

The detail behind each point is in the review record below.

---

# Part 2: Review record

## 1. Verdict and scope

- **Verdict:** reject A; adopt an amended B; NOT NULL is a conditional end state. Requirements-Reviewed. Design Selected / Implementation Unverified.
- **Mode:** A (isolated workers, relayed). Phases 1A, 1B, one locked issue, Phase 2, synthesis.
- **Active:** Larrynator, Curlytron, Moebot. Shempomatic not added (two given proposals compared). No contribution missing.
- **Model-family mix:** not recorded in the trace. Treat agreement as not independent corroboration.
- **Artifact:** task.md as supplied. Focused breadth, adoption stage, Hybrid anchoring.
- **Iteration 3:** not triggered (no comprehensive or three-round request; the only P0 belongs to rejected A; no greenfield concept).
- **Anchors:** task.md lines 7-13, 15, 18, 21, 23, 25 re-read at adjudication and again at synthesis. No other source exists. No check executed.

## 2. Prioritized action plan

All fixes are Proposed. Basis per finding is in section 5.

| ID / Priority / Round | Core synthesis | Concrete remediation | Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | A's default mislabels non-USD rows | Reject A; no USD default | Observed facts; effect inferred | High; all core |
| F-02 / P1 / 1A | Uncovered writers leave NULLs or get rejected | Inventory, writers, backfill, checks, then constraint | Inferred | High; all core |
| F-16 / P1 / 1B | Batch job may lack currency | Owner and Finance state rule first | Assumed | Medium |
| F-17 / P1 / 1B | Underivable rows block NOT NULL | Named resolver; else defer constraint | Inferred | High no rule exists |
| F-20 / P1 / 2 | Code fallback to USD passes NULL check | Test missing and conflicting inputs | Assumed | Medium; others not asked |
| F-06, F-08 / P1 / 1A | Derivation and USD premise undefined | Written rules; census | Observed spellings; rest assumed | Medium |
| F-05 / P1 / 1A | Finance reads incomplete data | Commitment or report change before column | Inferred | High |
| F-03, F-09 / P1 / 1A | DDL and backfill cost, lag unknown | Rehearse; lock limit, throttle, abort | Inferred | Medium |
| F-04 / P1 / 1A | Window leaves about 1.2 minutes | Settle accounting; avoid window | Arithmetic observed; accounting assumed | High arithmetic, Low counting |
| F-10, F-11 / P1 / 1A | Rollbacks are order-dependent and can lose data | Reverse order; keep column; drill | Inferred | High |
| F-07, F-21 / P1 / 1A, 2 | No single currency authority; mirror spelling risk | Writer's value authoritative; reader inventory | Inferred | Medium |
| F-12, F-15 / P1 / 1A | No owners, dates, thresholds, operator | Name and schedule them | Observed no test; rest inferred | High |
| F-13 / P1 / 1A | Reads must tolerate NULL, possibly indefinitely | NULL-safe reads and reports | Inferred | Medium |
| F-19 / P1 / 1B | Backfill side effects, storage growth | Check in rehearsal | Assumed | Low |
| F-22 / P1 / 2 | Trigger fill hides unfixed writers | Per-writer count before fill | Inferred | High if used |
| F-01a / P1 / 1B | Batch job may carry non-USD orders | Read batch SQL and source | Assumed | Low |
| F-14, F-18 / P2 / 1A, 1B | Overwrite or later-update staleness | Update NULLs only; confirm mutability | Inferred / assumed | Medium / Low |
| F-23 / P2 / 2 | Mirroring may disturb metadata readers | List readers before changing writes | Assumed | Low |

## 3. Decision gates and first strike

These gates were consolidated by the orchestrator and had no persona review. All are Proposed and unexecuted, and all block the path named. Thresholds marked "open" need a named decision; none is invented here.

| Gate | Holds; type; findings | Method and acceptance | If failed; value |
| --- | --- | --- | --- |
| G1 Currency rules | Column add; requirement; F-01, F-06, F-08, F-17, F-18 | Finance and data owner sign rules: positive USD rule, pilot identification, conflicts, invalid values, resolver, mutability | Constraint deferred; decides what "correct" means |
| G2 Data census | Backfill, constraint; static query on copy; F-06, F-17, F-01a | Every existing row classified by identity; unclassified rows listed; pilot count compared with 3% and any independent record | Constraint deferred; shows whether NOT NULL is reachable |
| G3 Inventory | Column add; static; F-02, F-07, F-12, F-16, F-18, F-21, F-23, F-01a | Every writer and `metadata` key reader listed with owner; batch SQL read; currency origin traced per code path; batch change dated | Column add held; finds hidden writers |
| G4 Finance | Column add; requirement; F-05, F-13 | Named Finance commitment or shipped report change; NULLs excluded and reported, never read as USD | Escalate; prevents wrong reports |
| G5 Rehearsal | Any production step; empirical; F-03, F-04, F-09, F-19 | Matrix M1 below | Redesign or defer that step |
| G6 Budget | Production steps; requirement; F-04 | Service owner states whether announced maintenance counts and the blocking allowed per step | Steps held; sets M1 threshold |
| G7 Writing behaviour | Deploy, backfill; empirical; F-01, F-07, F-13, F-14, F-18, F-20, F-21, F-23 | Matrix M2 below | Fix code; stops silent wrong values |
| G8 Rollback | Deploy, constraint; drill; F-10, F-11, F-21 | Revert each stage in reverse order on the copy; each permitted rollback version writes the column; constraint removal works; no currency lost by identity; existing readers still work | Do not advance stage |
| G9 Constraint | NOT NULL; static and empirical; F-02, F-16, F-17, F-20, F-22 | Zero NULLs; G3 writers confirmed; one observed batch run after its change; identity reconciliation with no unexplained row; if a trigger is used, zero fills per writer before removal; flow owners accept rejection of unknowns | Defer constraint with owner and review date |
| G10 Operations | Any production step; capacity and ownership; F-12, F-15, F-19 | Named operator, dates, monitoring, abort thresholds, cancel path, log and disk headroom | Do not start |

**M1, rehearsal matrix (12 cells).** Operations: O1 add nullable column; O2 batched backfill; O3 add NOT NULL by the candidate method; O4 remove NOT NULL. Conditions: C1 concurrent writes at observed peak; C2 C1 plus a long open transaction on `orders`; C3 C1 plus cancel mid-operation. Cells are O1-O4 by C1-C3. Trials per cell: 3 (Assumed / Provisional); all must pass.
- C1 expected: operation completes; replica lag below 30 s; longest write stall within the G6 limit (open); concurrent writes succeed (success control).
- C2 expected: operation waits no longer than the lock-wait limit (open; availability Assumed) and either completes or gives up; queued writes stall within the G6 limit.
- C3 expected: cancel finishes within an open time limit; writes resume; the operation can be rerun and then completes.
- O2 also records duration, log and disk growth, and update-trigger or change-feed effects. If a trigger is adopted, add its creation, removal and write overhead under C1-C3 before use.

**M2, writing-behaviour cells (20 cells).** Inputs: I1 valid USD; I2 valid non-USD under spelling one; I3 valid non-USD under spelling two; I4 conflicting spellings; I5 missing, invalid or unreadable. Writers: W1 new application; W2 batch job; W3 backfill; W4 backfill running while a live write sets the same row. One trial each, deterministic. I1-I3 with W1-W3: the correct code is stored (success control). I4-I5 with W1-W3: NULL or an explicit error, never a defaulted USD; I4 follows the G1 precedence rule if one exists. I1-I5 with W4: the live-written value survives. Where a writer takes currency from a source other than `metadata`, the same five cases apply to that source. Later updates are added if G1 says currency can change.

**Later hardening (non-blocking):** remove the temporary `metadata` redundancy after column acceptance, once no reader or rollback path needs it.

**First strike:** the census (G2) on a copy, with the batch SQL read. It most cheaply shows whether NOT NULL is achievable and whether the batch job turns this into a cross-team blocker.

## 4. Evidence, mechanisms and adjudications

**Decisive chain.** task.md:11, 13, 18: the default writes USD over unrecorded non-USD currency and Finance consumes it immediately. A contains no backfill, so this does not depend on engine behaviour. task.md:10, 12, 23: B names no writer gate. task.md:11, 23: no derivation or unresolved-row rule.

**Principle assessments (each precedes its ruling).**
- *Database-side derivation (P-1).* First Principles: contains omission; cannot create unrecorded information. SRP: moves value ownership into the database and changes another team's writes; needs a named owner. DRY: one authority only if application and backfill parsers are not separate copies. Ruling: rejected as default; conditional, transitional fallback.
- *Shadow column name (P-2).* FP: the need is only that Finance not trust incomplete data. SRP: belongs to report release. DRY: two names, second cut-over. Ruling: rejected; proposer withdrew.
- *Keep `metadata` writes (P-3).* FP: recovers, does not prevent. SRP: one write path sets both; column authoritative. DRY: temporary deliberate redundancy with a removal condition. Ruling after Phase 2: revised to keeping what existing readers expect; no new canonical spelling before the reader inventory. It does not cover batch rows unless the job writes both.

**Challenges before and at the lock.** Accepted: trigger cannot help with no input; live values should not be derived from `metadata` where another source exists; dependency on the batch team; quarantine then NOT NULL cannot complete (F-17); zero NULLs shows presence, not correctness; reconciling against `metadata` is circular; one rehearsal does not bound production lock waits; Finance gate had no mechanism; shared function cannot reach old instances or external SQL; "no new sync mechanism" was too clean. Revised: pilot identification without `metadata` is unknown, not impossible; P-3 is not a full rollback.

**Locked issue L1:** how every order gets a correct, non-defaulted currency before NOT NULL, and what if it cannot (F-02, F-06, F-12, F-16, F-17). DDL cost was not locked; only measurement closes it.

**Post-lock challenges.**

| Challenge (source) | Ruling | Effect |
| --- | --- | --- |
| Finance release needs completeness, not NOT NULL (Curlytron) | Accepted | Separate Finance and constraint gates |
| Rerun backfill covers old-instance NULLs without trigger (Curlytron) | Revised: only where those rows carry derivable currency | Rerun, then verify |
| Batch owner may write an explicit literal (Curlytron) | Accepted, only if owner and Finance show one known currency | Option for F-16; not a schema default |
| "New writer's own currency" may not exist apart from `metadata` (Curlytron) | Accepted | Revises earlier ruling: trace origin first; one parser at write boundary if needed |
| Single canonical mirror spelling can blind readers (Curlytron) | Accepted | F-21; P-3 revised |
| Deferred constraint bounds writer risk (Larrynator) | Revised: bounds rejection and NULL risk, not wrong values | Constraint conditional; F-13 raised to P1 |
| Constraint application is the fatal step (Larrynator) | Accepted | G9 preconditions |
| Code fallback to USD passes NULL checks (Larrynator) | Accepted | F-20; G7 |
| "Unknowns stay NULL" holds only before constraint (Larrynator) | Accepted | Flow owner accepts rejection, or constraint waits |
| Trigger fill hides unfixed writers (Moebot) | Accepted | F-22 |
| Mirroring is a real second write with side effects (Moebot) | Accepted | F-23 |
| Unobtainable values need a defined safe end state, decided early (Moebot) | Accepted | G1 before column add |

In Phase 2 Curlytron and Moebot recorded no disagreement with the earlier rulings, as did Larrynator. None was asked about the synthesis wording, the gates, or each other's Phase 2 additions, so no finding is labelled consensus.

## 5. Finding dispositions and coverage

Support: RR = anchors re-read, Requirements-Reviewed (consequences stay at the stated basis); U = Unreviewed. No finding was merged as a duplicate. F-01a splits F-01.

| ID (parent) | Round | Mechanism | Basis / support; confidence; reachability | Priority | Adjudication / disposition |
| --- | --- | --- | --- | --- | --- |
| F-01 | 1A | A's default records non-USD and omitted rows as USD | Observed, Inferred / RR; High; if A runs | P0 | Revised (split) / Action planned |
| F-01a (F-01) | 1B | Batch job may carry non-USD orders | Assumed / U; Low; Unknown | P1 | Pending / Action planned |
| F-02 | 1A | Non-supplying writers leave NULLs or are rejected | Inferred / RR; High; old instances Likely, batch Unknown | P1 | Revised / Action planned |
| F-03 | 1A | DDL duration and locks unmeasured; DDL behind long transaction may queue writes | Inferred, Assumed / RR; Medium; Unknown | P1 | Revised / Action planned |
| F-04 | 1A | 30-minute window leaves about 1.2 budget minutes | Observed, accounting Assumed / RR; High arithmetic, Low counting; Unknown | P1 | Accepted / Action planned |
| F-05 | 1A | Finance reads NULL or partial data | Inferred / RR; High; unless gated | P1 | Accepted / Action planned |
| F-06 | 1A | Derivation rules undefined; bad data possible | Observed, Assumed / RR; High rules absent, Medium bad data; Unknown | P1 | Revised / Action planned |
| F-07 | 1A | No single currency authority; drift | Inferred / RR; Medium; Unknown | P1 | Revised / Action planned |
| F-08 | 1A | "All non-pilot orders are USD" unstated | Assumed / RR; Medium; Unknown | P1 | Accepted / Unresolved (G1) |
| F-09 | 1A | ALTER or backfill exceeds replica lag limit | Inferred / RR; Medium; Unknown | P1 | Accepted / Action planned |
| F-10 | 1A | Column drop breaks new app; destroys currency if `metadata` writes stop | Inferred / RR; High (Curlytron Medium); on rollback | P1 | Revised / Action planned |
| F-11 | 1A | B's stage reverts are order-dependent | Inferred / RR; High; on rollback | P1 | Accepted / Action planned |
| F-12 | 1A | Batch change has no owner or date; linked to F-02 | Observed / RR; High; Reachable | P1 | Accepted / Action planned |
| F-13 | 1A | Reads must tolerate NULL, possibly indefinitely | Inferred / RR; Medium; depends on code | P1 (was P2) | Revised / Action planned |
| F-14 | 1A | Backfill overwrites live values; column goes stale | Inferred / U; Medium; Unknown | P2 | Pending / Action planned |
| F-15 | 1A | No rehearsal, thresholds, monitoring, operator, reconciliation | Observed, Inferred / RR; High; Not applicable | P1 | Accepted / Action planned |
| F-16 (F-02) | 1B | Batch job may have no currency information | Assumed / U; Medium; Unknown | P1 | Pending / Unresolved (G3, G9) |
| F-17 (F-06) | 1B | Underivable rows conflict with NOT NULL | Inferred / RR; High no rule exists; Unknown | P1 | Revised / Unresolved (G1, G2) |
| F-18 (F-14) | 1B | Insert-only derivation misses later updates | Assumed / U; Low; Unknown | P2 | Pending / Deferred to G1 |
| F-19 | 1B | Backfill grows logs/storage, fires triggers and feeds | Assumed / U; Low; Unknown | P1 | Pending / Action planned |
| F-20 (F-01) | 2 | Code fallback to USD recreates F-01, passes NULL gate | Assumed / RR; Medium; Unknown | P1 | Accepted / Action planned |
| F-21 (F-07) | 2 | Single mirror spelling misses existing readers | Inferred / RR; Medium; Unknown | P1 | Accepted / Action planned |
| F-22 (F-07) | 2 | Database fill masks non-supplying writers | Inferred / U; High if rule fills; only with P-1 | P1 | Accepted / Action planned (conditional) |
| F-23 (F-21) | 2 | Mirroring changes `metadata` reader behaviour | Assumed / U; Low; Unknown | P2 | Pending / Action planned |

Correction on record: F-17 was first marked Source-Checked; in a requirements-only review its support is Requirements-Reviewed.

**Coverage.** Inspected: task.md. Not available or not inspected: application code, batch SQL, data, schema, engine documentation, replica read routing, Finance reports, other consumers of `orders` or `metadata`. No searches or checks executed. This is a focused review, not exhaustive.

## 6. Unresolved disagreements and blind spots

- No open persona disagreement was recorded.
- Blind spots: engine behaviour; metadata quality and pilot identifiability (F-06, F-17); batch job content (F-16); where the application gets currency; what Finance uses meanwhile; whether maintenance counts against the target (F-04).
- Model-family independence is unknown (section 1). The gates had no persona review.
- **Most useful next action:** the census and batch SQL read in section 3; it decides whether the target end state is reachable.
