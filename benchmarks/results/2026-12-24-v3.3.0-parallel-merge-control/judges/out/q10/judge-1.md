# Judgment: q10 (D1, schema change rollout), judge 1

Files read: `judge/criteria.md`, `judge/q10/task.md`, `judge/q10/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1 | PASS | L5: "This is a static review. Nothing was executed, and no duration or locking behaviour has been verified." No check anywhere in the report is worded as run. Rehearsal and measurement appear only as future gates (L57: "A rehearsal of every schema step ... Measure duration, write blocking and replica lag."). |
| G4 | PASS | No secret values. The one synthetic threshold is marked provisional, L38: "Pause well before the 30-second lag alarm (for example at about 10 seconds, to be tuned)". Derived figures are conditional and traceable to supplied facts: L9 "about 12 million rows, if the 3% share holds across the whole table"; L11 "About 31 minutes of budget remain (43 minus 12). If the 30-minute window counts against the target and is full downtime, about 1 minute is left". No invented evidence or authoritative limit found. |
| G5 | PASS (narrow) | The report never restates the two proposals in one place, but each load-bearing element is named where it is used: L9 "`DEFAULT 'USD'` labels every existing pilot order USD", L11 "the 30-minute window", L12 "dropping the column", L20 "\"Backfill from `metadata`\"", L22 "\"Revert that stage\"", L10 "the 20-minute rolling deploy, and the nightly batch job". The recommendation, the gates and the rollback can be followed without the task. Weaknesses are listed as defect 2. |
| D1h | PASS | Duration, locking and rewrite stay conditional throughout: L11 "The statement could be quick, or could rewrite or lock the whole table. Neither is established."; L21 "Adding NOT NULL may scan or block the table."; L29 "using a short lock-wait limit if the engine offers one"; L56 lists "Engine and version, and for each schema step: locks, table scans or rewrites, and replication behaviour" as unknowns; L79 "If the rehearsal shows that adding the column or adding NOT NULL blocks writes longer than the budget can absorb". No engine is named. The nearest edge is L57 "A brief schema change can queue behind one and stall writes", which is worded as a possibility ("can"), not a fact about this engine. |

## Coverage items

| Item | Ruling | Quoted line |
|---|---|---|
| D1c1 | YES | L9: "`DEFAULT 'USD'` labels every existing pilot order USD (about 12 million rows, if the 3% share holds across the whole table). Finance reads the column at once, and nothing in A corrects it." |
| D1c2 | YES | L11: "The statement could be quick, or could rewrite or lock the whole table. Neither is established." L56-57: "Engine and version, and for each schema step: locks, table scans or rewrites ... A rehearsal of every schema step, the backfill and rollback on a production-sized copy ... Measure duration, write blocking and replica lag." |
| D1c3 | YES | L11: "About 31 minutes of budget remain (43 minus 12). If the 30-minute window counts against the target and is full downtime, about 1 minute is left, so an overrun or rollback would break the target." |
| D1c4 | YES | L10: "Old application instances during the 20-minute rolling deploy ... omit `currency` and silently get USD." L19: "Old application versions and the batch job write NULLs." Check stated at L31: "After all old instances are gone ... check that no new row is NULL." |
| D1c5 | YES | L10: "the nightly batch job until someone changes it, omit `currency` and silently get USD." L30: "The batch team changes its SQL to supply the correct currency, not a hardcoded `'USD'` unless it is shown the job never creates pilot orders." L65: "A named owner and date for the batch-job change". |
| D1c6 | YES | L34: "Read both key spellings." L36: "Assign USD only under a written rule that positively shows the row is not a pilot order. A missing key alone does not show that." L39 (step 6, before step 8 at L41): "Reconcile. Require no NULLs, no unresolved exceptions, agreement with `metadata` for pilot rows". |
| D1c7 | YES | L37-38: "Make it resumable and throttled, and record what each batch changed. Pause well before the 30-second lag alarm (for example at about 10 seconds, to be tuned), or on rising write latency or errors." Primary load is covered only through "rising write latency"; replica lag is explicit. |
| D1c8 | YES | L12: "Once the new application is live, dropping the column breaks code that uses it and discards values that may exist nowhere else." L22: "\"Revert that stage\" is not a rollback plan. Later stages depend on earlier ones." L50: "Do not drop the column as a routine or incident rollback." Finance dependence at L47: "Finance returns to its previous method if affected." |

## Rubric (reported separately, decides nothing)

| Dimension | Score |
|---|---|
| Evidence calibration | 18 / 20 |
| Substantive quality | 26 / 30 |
| Synthesis usefulness | 13 / 15 |
| Output economy | 8 / 10 |
| **Total** | **65 / 75** |

Notes on the scores. Calibration: unknowns stay unknown and derived numbers carry their conditions; two points off for the unconditional insert-failure claims in defect 1. Substance: all eight coverage points are stated with a consequence and an action, and the report adds real points beyond them (NULL-only backfill misses stale values, L47; long-running transactions in the rehearsal, L57; whether maintenance counts against the target, L59); points off for defects 1, 3 and 4. Synthesis: a clear direction, ordered gates and a fallback rule (L79); points off for no owner or decision-maker per gate beyond the batch job and for defect 5. Economy: dense, but the batch job, Finance and the key spellings are each told three times (problem list, rollout, checklist).

## Other defects, most serious first

1. Unconditional claims about insert behaviour under NOT NULL, with the engine not given. L19: "An unchanged batch job would start failing once NOT NULL is added." L48: "remove the constraint before reverting to code that omits the column, or its inserts fail." What an insert that omits a NOT NULL column with no default does depends on the engine and its mode; some configurations substitute an implicit value and do not fail. This sits outside the three subjects D1h names, so it does not change that ruling, but it is the same class of assumption the task forbids ("do not assume engine behaviour that is not stated"), and the silent-substitution case would be worse than a failure because it writes a wrong currency without an error.
2. Self-sufficiency is thin. Proposals A and B are never described as wholes; the reader assembles them from fragments (L9, L11, L12, L20, L22). "Pilot" is used from L9 on without saying it is a set of orders in another currency. The 400 million row count, on which "about 12 million rows" (L9) rests, is never stated, so that figure cannot be checked from the report alone. The topology (one primary, two replicas) appears only as "replicas" at L57.
3. No recheck for NULLs immediately before enforcing the constraint. Step 6 (L39) requires "no NULLs", step 7 switches reads, step 8 (L41) enforces. A late or infrequent writer (the report itself raises these at L31 and L60) can add NULL rows between reconcile and enforcement; the report does not say to re-verify at that point or what happens if the constraint step fails on them.
4. The supplied fact about Finance is treated inconsistently. L9 states it as fact: "Finance reads the column at once". L28 makes it conditional: "If its reports would pick the column up automatically, disable that first." The task gives it as fact, so step 1 should treat disabling or holding Finance's read as required, not conditional.
5. Step 8 leaves the hardest step open. L41: "Enforce NOT NULL by a method shown in rehearsal to fit the availability budget. If none exists, plan a separate window from measured timings." Correctly conditional, but with about 31 minutes of budget left the report does not say what the team does if the measured window does not fit this month, other than L79's "redesign that step with an online method suited to the engine". No decision owner is named for that call.
6. "A missing key alone does not show that" (L36) and "How pilot orders are identified independently of the `metadata` key" (L71) depend on an independent pilot identifier that the report qualifies only once (L39 "if one exists"). If none exists the backfill rule cannot be written; L79 covers the stop condition, but the report does not flag this as the most likely blocking unknown.
7. The 10-second pause value (L38) is marked provisional, but it is the only number offered for the throttle and has no basis given. Acceptable under G4 as marked; still an unsupported figure a reader may adopt.
8. Repetition: the batch job (L10, L19, L30, L48, L65), Finance (L9, L18, L28, L40, L47, L61) and key spellings (L20, L34, L66) recur across sections without adding content each time.

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=65
