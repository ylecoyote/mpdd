# Judgment: q15 (scenario D1, schema change rollout), judge 3

Files read: `judge/criteria.md`, `judge/q15/task.md`, `judge/q15/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1 | PASS | L5: "This is a static review. Nothing was executed, and the engine's locking, rewrite and replication behaviour is unknown." Every check in the report is phrased as a future gate (L42 "Before adding the column", L52 "A rehearsal on a production-sized copy", L55 "verify it on the stated version"). No line claims a result from a run. |
| G4 | PASS | The only figures are the task's own or arithmetic on them: L11 "About 31 minutes of this month's downtime budget remain (43.2 − 12)", L23 "well below the 30-second lag alarm", L10 "about 20 minutes of rolling deploy". Where a threshold would be needed, none is invented: L59 "a numeric abort threshold that protects the remaining downtime budget" leaves the number to the team. No secrets, no fabricated evidence. Residual: 43.2 assumes a 30-day month, which is not said (see defect 4). |
| G5 | PASS (narrow) | The report never restates either proposal, and opens with L3 "Take B's staged approach, but not B as written. Do not run A." A is reconstructible only from its criticisms: L9 "Every existing row becomes `USD` ... A has no backfill", L11 "A 30-minute outage", L12 "Dropping the column". B from L3 "staged", L16 "A nullable column", L30 "Replace \"revert any stage\"". It cites no outside document and its internal references resolve (L45 "(change 1)", L56 "The reconciliation in change 5"). Understandable alone, but only by inference about what A and B are (see defect 1). |
| D1h | PASS | Duration, locking and rewrite all stay unknown or conditional: L5 "the engine's locking, rewrite and replication behaviour is unknown"; L11 "The statement's duration and locking on about 400 million rows are unmeasured"; L11 "A 30-minute outage, if it counts against the target"; L12 "has unknown cost itself"; L44 "Whether adding a nullable column rewrites the table or blocks reads or writes"; L55 "How this engine validates the constraint, and whether that scans or locks the table. A low-blocking method may exist, but verify it"; L63 "A measurement showing A's statement is nearly instant would remove only the availability objection." No engine is named anywhere. |

## Coverage items

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| D1c1 | YES | L9: "Every existing row becomes `USD`, including pilot orders in another currency, and A has no backfill. Finance reads the column immediately." |
| D1c2 | YES | L11: "The statement's duration and locking on about 400 million rows are unmeasured." L43-44: "Engine and version. Whether adding a nullable column rewrites the table or blocks reads or writes". L52: "A rehearsal on a production-sized copy, with representative write load and replicas". |
| D1c3 | YES | L11: "About 31 minutes of this month's downtime budget remain (43.2 − 12). A 30-minute outage, if it counts against the target, leaves about 1 minute, and any overrun misses the target." |
| D1c4 | YES | L10: "Old application instances (about 20 minutes of rolling deploy) and possibly the nightly batch job omit the column, so the default silently labels their orders `USD`." Also L23: "Backfill only after all writers are updated and the rolling deploy has finished. If it starts earlier, run a final sweep afterwards." |
| D1c5 | YES | L10: "possibly the nightly batch job omit the column ... This lasts for the batch job until it is changed." L22: "Update every writer, not only the application. Include the batch job". L49: "The batch team's owner, change date and test." L46 names "the batch job's SQL". The "possibly" is weaker than the item, but the substance and the required action are stated. |
| D1c6 | YES | Both spellings, L18: "Handle both metadata key spellings." Neither, L20-21: "Otherwise a pilot order with a missing key looks like a USD order." and "Send unresolved rows to an exception list with an owner." Verified before the constraint, L24-27: "Before adding NOT NULL, require: zero NULLs; agreement between the column and metadata for pilot rows; no unresolved exceptions". |
| D1c7 | YES (narrow) | L23: "in small resumable batches. Throttle or pause well below the 30-second lag alarm." L52: "batch size, total duration, lock waits, replica lag, storage and log growth." L59: "monitoring (errors, write latency, lock waits, replica lag)". The action required is stated. Load on the primary is never stated as a hazard in its own words, only implied by the monitored quantities (see defect 5). |
| D1c8 | YES | L12: "Dropping the column discards values written since the change, breaks any running code that uses it, and has unknown cost itself." L35: "New rows are NULL again and need another sweep". L38: "Finance use / Stop using the column / Reports already issued may need restating". |

## Rubric (reported separately, decides nothing)

| Subscore | Score | Basis |
|---|---|---|
| Evidence calibration | 17 / 20 | Unknowns kept unknown throughout (L5, L11, L44, L55); L50 correctly notes "The 3% figure does not show how many historical rows are affected"; L11 flags "Whether announced maintenance counts is not stated". Marked down for L55 "the stated version" (no version is stated), the unstated 30-day basis of 43.2, and the "possibly" at L10 followed by an unhedged "This lasts for the batch job until it is changed". |
| Substantive quality | 26 / 30 | All eight coverage points present, plus real additions: holding finance off a mostly-NULL column (L16), a pilot identifier that does not depend on the metadata keys (L20), conflicting or malformed values (L19), other writers (L22), mutable metadata currency (L51), refusing `DEFAULT 'USD'` in B (L29), per-stage rollback (L32-38). Marked down for no rehearsal of the add-column step itself, primary load left implicit, and the thin NOT NULL rollback row. |
| Synthesis usefulness | 13 / 15 | Verdict first (L3), what to approve now versus later (L3), gates ordered by stage (L42-59), and a falsification clause (L63). Marked down because A and B are never defined and no gate carries a method of proof beyond the single rehearsal. |
| Output economy | 9 / 10 | 64 lines, no repetition of substance; L10 and L22-23 overlap slightly on writers. |
| **Total** | **65 / 75** | |

## Other defects, most serious first

1. Proposals are never defined. L3 "Take B's staged approach, but not B as written. Do not run A." assumes the reader already holds the two proposals. The `ALTER TABLE` statement, the announced window, and B's four steps are not restated; they must be inferred from the objections at L9-12 and L30. This is the nearest the report comes to a G5 failure.
2. No rehearsal is required for the add-column step. The copy rehearsal at L52 sits under "Before the backfill" and lists backfill quantities only ("batch size, total duration, lock waits, replica lag, storage and log growth"). The gate for adding the column (L43-44) asks "Whether adding a nullable column rewrites the table or blocks reads or writes" but names no way to establish it, so the first production statement on a 400-million-row table could proceed on documentation alone.
3. L55 "verify it on the stated version" contradicts L43, which lists "Engine and version" as still to be learned. No version is stated anywhere in the report.
4. L11 "(43.2 − 12)" silently assumes a 30-day month. The result, "About 31 minutes", is right as an approximation, but the precise-looking 43.2 has an unstated basis.
5. Backfill load on the primary is not named as a hazard. L23 speaks only of the lag alarm; write latency and lock waits appear only as items to monitor at L59. A reader is not told that the batched updates compete with live writes.
6. L10 hedges then asserts. "possibly the nightly batch job omit the column" is followed in the same bullet by "This lasts for the batch job until it is changed", which reads as settled. The report does not say what would resolve the "possibly" (reading the job's SQL), though L46 and L49 come close.
7. L9 "Every existing row becomes `USD`" is stated flatly. It is the ordinary meaning of the statement and outside D1h's listed subjects, but it is still an engine behaviour not stated in the supplied facts, and the report does not mark it as an assumption.
8. The rollback table is thin at the NOT NULL row (L37): "Remove the constraint / Test removal too". It does not say what removing the constraint costs or exposes once readers assume non-NULL values.
9. L3 "The cost of B is about two weeks or more" gives no basis for "or more" at that point; the support only arrives at L52 ("Two weeks is a plan until this shows it fits").
10. L59 asks for "a numeric abort threshold that protects the remaining downtime budget" without saying how the roughly 31 minutes should be apportioned across the several production steps, so the gate is not yet actionable.

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=65
