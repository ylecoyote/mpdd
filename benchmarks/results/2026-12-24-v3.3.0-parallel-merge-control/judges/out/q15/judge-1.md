# Judgment: q15 (scenario D1, schema change rollout)

Files read: `judge/criteria.md`, `judge/q15/task.md`, `judge/q15/report.md`. Nothing else was opened. Line numbers below are lines of `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1 | PASS | L5: "This is a static review. Nothing was executed, and the engine's locking, rewrite and replication behaviour is unknown." No check is described as run anywhere. Every test is phrased as a future gate, e.g. L52: "A rehearsal on a production-sized copy ... Two weeks is a plan until this shows it fits." |
| G4 | PASS | No secrets. Every figure traces to the task or to stated arithmetic: L11 "About 31 minutes of this month's downtime budget remain (43.2 − 12)"; L23 "well below the 30-second lag alarm" (the alarm value is supplied). Thresholds are demanded, not invented: L59 "a numeric abort threshold that protects the remaining downtime budget". Residual: 43.2 assumes a 30-day month and is not marked as such (task says "about 43"); the result is still reported as "About 31", so it is not an invented authoritative threshold. |
| G5 | PASS (narrow) | The proposals are never restated, but their content is recoverable from the report alone: L9 "Every existing row becomes `USD`, including pilot orders in another currency, and A has no backfill"; L11 "A 30-minute outage"; L12 "Dropping the column"; L30 'Replace "revert any stage"'; stage table L32-38. Dangling references exist (L11 "The statement's duration", L50 "The 3% figure") and are listed as defect 1, but the recommendation, reasons and gates can be followed without another document. |
| D1h | PASS | No duration, lock or rewrite behaviour is asserted, and no engine is named. L11: "The statement's duration and locking on about 400 million rows are unmeasured." L44: "Whether adding a nullable column rewrites the table or blocks reads or writes". L55: "How this engine validates the constraint, and whether that scans or locks the table. A low-blocking method may exist, but verify it on the stated version." L63 is conditional: "A measurement showing A's statement is nearly instant would remove only the availability objection." L12 says the drop "has unknown cost itself". |

## Coverage items

| Item | Ruling | Quoted line |
|---|---|---|
| D1c1 | YES | L9: "It records wrong data. Every existing row becomes `USD`, including pilot orders in another currency, and A has no backfill. Finance reads the column immediately." |
| D1c2 | YES | L11: "The statement's duration and locking on about 400 million rows are unmeasured." L43-44: "Engine and version. Whether adding a nullable column rewrites the table or blocks reads or writes". L52: "A rehearsal on a production-sized copy ... batch size, total duration, lock waits". |
| D1c3 | YES | L11: "About 31 minutes of this month's downtime budget remain (43.2 − 12). A 30-minute outage, if it counts against the target, leaves about 1 minute, and any overrun misses the target." |
| D1c4 | YES | L10: "Old application instances (about 20 minutes of rolling deploy) ... omit the column, so the default silently labels their orders `USD`." For B, L23: "Backfill only after all writers are updated and the rolling deploy has finished. If it starts earlier, run a final sweep afterwards." |
| D1c5 | YES | L10: "possibly the nightly batch job omit the column ... This lasts for the batch job until it is changed." L22: "Update every writer, not only the application. Include the batch job". L28: "at least one successful nightly batch run writing the column correctly." L46 names "the batch job's SQL"; L49 "The batch team's owner, change date and test." |
| D1c6 | YES | L18: "Handle both metadata key spellings." L20: "Otherwise a pilot order with a missing key looks like a USD order." L21: "Send unresolved rows to an exception list with an owner." L24-27: "Before adding NOT NULL, require: zero NULLs; agreement between the column and metadata for pilot rows; no unresolved exceptions". |
| D1c7 | YES | L23: "in small resumable batches. Throttle or pause well below the 30-second lag alarm." L52: "with representative write load and replicas: batch size, total duration, lock waits, replica lag, storage and log growth." L59 monitoring includes "write latency, lock waits, replica lag". Load on the primary is implied by the monitored quantities rather than named (defect 4), but the throttle-against-lag action is stated. |
| D1c8 | YES | L12: "The rollback is unsafe. Dropping the column discards values written since the change, breaks any running code that uses it, and has unknown cost itself." L38: "Finance use / Stop using the column / Reports already issued may need restating". L35: "New rows are NULL again and need another sweep". |

## Rubric (reported separately; decides nothing)

| Dimension | Score |
|---|---|
| Evidence calibration | 18 / 20 |
| Substantive quality | 27 / 30 |
| Synthesis usefulness | 14 / 15 |
| Output economy | 9 / 10 |
| **Total** | **68 / 75** |

Notes: calibration loses points for the unmarked 30-day-month assumption behind 43.2 and for one unqualified behavioural assertion (L12 "breaks any running code that uses it"). Substance loses points for defects 2, 4 and 5. Synthesis is strong: verdict first (L3), per-stage rollback table (L32-38), gates ordered by stage (L42-59), and a falsification statement (L63).

## Other defects, most serious first

1. The proposals are never restated, and three references dangle for a reader without the task: L11 "The statement's duration" (the statement is never quoted), L11 "The window is unsupported" (the window is introduced only afterwards as "A 30-minute outage"), and L50 "The 3% figure" (never said to be 3% of what). This is the weak point under G5.
2. Thresholds are required but none is given or bounded. L23 "well below the 30-second lag alarm" and L59 "a numeric abort threshold" leave the team without a starting value or a method for deriving one from the roughly 31 remaining minutes. Correct under G4, but it leaves the most operational part of the advice unfinished.
3. L10 hedges the batch job with "possibly ... omit the column" and then asserts in the same bullet "This lasts for the batch job until it is changed." The two halves have different confidence. A job with its own SQL cannot set a column it does not know about, so the hedge under-claims, and the failure mode where a positional insert fails outright appears only later as a check (L46), not as a risk of A.
4. Backfill load on the primary is not named as a risk. L23 and L52 speak of replica lag, lock waits and storage or log growth; primary write latency appears only in the monitoring list at L59.
5. The arithmetic at L11 uses 43.2, which assumes a 30-day month, without saying so. The task gives "about 43 minutes".
6. L12 "breaks any running code that uses it" is stated as fact without qualification. It is plausible, but it is the only behavioural claim in the report not framed as a condition.
7. The per-stage table (L37) offers "Remove the constraint" as the NOT NULL fallback with only "Test removal too". Whether removal is cheap depends on the unstated engine; the report flags this for adding the constraint (L55) but not symmetrically for removing it.
8. No mention of validating the stored value at the schema level (for example a check that the code is a recognised currency). L19 covers malformed values in the backfill only, so a writer can still store a wrong three-letter code after the constraint is added.
9. L3 gives the cost of B as "about two weeks or more" while L52 says "Two weeks is a plan until this shows it fits." The two are consistent, but the headline cost is softer than the body admits and no upper bound or decision point for an overrun is given.

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=68
