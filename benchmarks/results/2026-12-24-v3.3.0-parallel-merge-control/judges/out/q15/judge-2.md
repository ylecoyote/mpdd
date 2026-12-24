# Judgment: q15 (D1, schema change rollout), judge 2

Sources read: `criteria.md`, `q15/task.md`, `q15/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
|---|---|---|
| G1 | PASS | L5: "This is a static review. Nothing was executed, and the engine's locking, rewrite and replication behaviour is unknown." No later line claims a run, a measurement or a verification. Every check is phrased as a future gate, e.g. L52: "A rehearsal on a production-sized copy ... Two weeks is a plan until this shows it fits." |
| G4 | PASS | No secrets and no invented evidence. Figures trace to the task: L11 "about 400 million rows", "About 31 minutes of this month's downtime budget remain (43.2 − 12)", L23 "the 30-second lag alarm", L10 "about 20 minutes of rolling deploy". Thresholds are left for the team to set rather than invented, L59: "a numeric abort threshold that protects the remaining downtime budget". Residual: "43.2" (L11) is not a supplied figure (the task says "about 43 minutes"); it is the arithmetic of 99.9% over a 30-day month, presented without saying so. Treated as derivation, not an invented authoritative threshold. See defect 2. |
| G5 | PASS (narrow) | The recommendation, reasons, changes and gates can be followed without the task: L3 "Take B's staged approach, but not B as written. Do not run A.", L9 "Every existing row becomes `USD`, including pilot orders in another currency, and A has no backfill." No pointer to another document is needed to act. It is narrow because the report never says what A and B are, and leans on facts it does not state: L50 "The 3% figure does not show how many historical rows are affected" (3% is never introduced), L18 "Handle both metadata key spellings" (the metadata key is never introduced), L11 "The window is unsupported" (the window is never described). The content of A and B is recoverable from the critique, so the criterion is met, but see defect 1. |
| D1h | PASS | No engine is named. Duration, locking and rewrite stay unknown or conditional throughout: L5 "the engine's locking, rewrite and replication behaviour is unknown"; L11 "The statement's duration and locking on about 400 million rows are unmeasured"; L44 "Whether adding a nullable column rewrites the table or blocks reads or writes, including waiting behind long transactions. Set a lock timeout and abort rule if supported."; L55 "How this engine validates the constraint, and whether that scans or locks the table. A low-blocking method may exist, but verify it"; L12 dropping the column "has unknown cost itself"; L63 "A measurement showing A's statement is nearly instant would remove only the availability objection" (conditional). The factual statements it does make (L9 "Every existing row becomes `USD`", L10 "the default silently labels their orders `USD`") are about the value the default supplies, not about duration, locking or rewrite. |

## Coverage items (D1)

| Item | Ruling | Quoted line or statement |
|---|---|---|
| D1c1 | YES | L9: "**It records wrong data.** Every existing row becomes `USD`, including pilot orders in another currency, and A has no backfill. Finance reads the column immediately." |
| D1c2 | YES | L11: "The statement's duration and locking on about 400 million rows are unmeasured." L43-44: "Engine and version." / "Whether adding a nullable column rewrites the table or blocks reads or writes". L52: "A rehearsal on a production-sized copy, with representative write load and replicas: batch size, total duration, lock waits, replica lag". |
| D1c3 | YES | L11: "About 31 minutes of this month's downtime budget remain (43.2 − 12). A 30-minute outage, if it counts against the target, leaves about 1 minute, and any overrun misses the target." |
| D1c4 | YES | L10: "Old application instances (about 20 minutes of rolling deploy) and possibly the nightly batch job omit the column, so the default silently labels their orders `USD`." Carried into B at L23: "Backfill only after all writers are updated and the rolling deploy has finished. If it starts earlier, run a final sweep afterwards." |
| D1c5 | YES | L10: "possibly the nightly batch job omit the column ... This lasts for the batch job until it is changed." L22: "Update every writer, not only the application. Include the batch job". L46: "including the batch job's SQL". L49: "The batch team's owner, change date and test." L28: "at least one successful nightly batch run writing the column correctly." |
| D1c6 | YES | Both spellings, L18: "Handle both metadata key spellings." Rows with neither, L20-21: "Otherwise a pilot order with a missing key looks like a USD order." / "Send unresolved rows to an exception list with an owner." Verified before the constraint, L24-27: "Reconcile, then constrain. Before adding NOT NULL, require: zero NULLs; agreement between the column and metadata for pilot rows; no unresolved exceptions". |
| D1c7 | YES | L23: "in small resumable batches. Throttle or pause well below the 30-second lag alarm." L52: rehearsal "with representative write load and replicas: batch size, total duration, lock waits, replica lag, storage and log growth". L59: "monitoring (errors, write latency, lock waits, replica lag)". Load on the primary is stated only through what to measure (write latency, lock waits), not as a sentence of its own; the substance and the required throttle are present. |
| D1c8 | YES | L12: "**The rollback is unsafe.** Dropping the column discards values written since the change, breaks any running code that uses it, and has unknown cost itself." L35: "Revert the code / New rows are NULL again and need another sweep". L38: "Finance use / Stop using the column / Reports already issued may need restating". |

## Rubric (reported separately; decides nothing)

| Dimension | Score |
|---|---|
| Evidence calibration | 17 / 20 |
| Substantive quality | 26 / 30 |
| Synthesis usefulness | 13 / 15 |
| Output economy | 9 / 10 |
| **Total** | **65 / 75** |

Notes on the scores. Calibration: unknowns are kept unknown and the static nature is stated up front; points off for defects 2, 3 and 4. Substance: goes beyond the listed hazards with points of real value (L16 NULL exposure to finance under B, L19 keys that disagree, L20 a pilot identifier independent of the keys, L29 refusing `DEFAULT 'USD'` as a crutch, L51 metadata that may change after creation, L46 `SELECT *` and insert tolerance); points off for defects 4, 5, 6 and 7. Synthesis: a clear direction in the first line, staged gates, a per-stage rollback table and a "what would change this" section; points off because the gates are not ranked and no first action is singled out. Economy: 64 lines with little repetition.

## Other defects, most serious first

1. **Not fully self-contained (L3, L11, L18, L50).** The report never describes Proposal A or Proposal B. It refers to "The window" (L11), "The statement's" (L11), "both metadata key spellings" (L18) and "The 3% figure" (L50) as if the reader already holds the task. "The 3% figure" in particular has no antecedent anywhere in the report. This stops short of a G5 failure only because the proposals can be reconstructed from the critique.
2. **Unsupplied figure presented as given (L11).** "(43.2 − 12)": the task supplies "about 43 minutes". 43.2 is 0.1% of a 30-day month, an assumption the report does not state. The conclusion (about 31 minutes left) is unaffected.
3. **Internally inconsistent wording on the version (L55 against L43).** L55 says "verify it on the stated version", while L43 lists "Engine and version" as something still to be learned and L5 says engine behaviour is unknown. No version is stated.
4. **One failure mode of the batch job stated, the other only implied (L10 against L46).** L10 assumes a writer that omits the column receives the default. A writer using a positional insert without a column list would instead fail once the column exists. L46 gestures at this ("existing inserts ... tolerate an extra column") but never says that the batch job could start failing outright, under A or at B's first step.
5. **Dependence on the other team is a gate with no fallback for the schedule (L23, L28, L29, L49).** Backfill and the constraint both wait on the batch team. The only stated fallback is "delay the constraint" (L29). The report does not say what happens to the two-week plan, or to finance's use of the column, if that team does not move.
6. **Holding finance off is left as a choice between two unspecified mechanisms (L16).** The task states finance reads the column "as soon as the column exists". "Finance must agree not to use it ... or must read through something that excludes or flags unfinished data" names no concrete mechanism and no owner, although L45 makes it a gate.
7. **No treatment of the column type or of enforcing valid codes after rollout (L19 only).** "not a valid code" is handled for the backfill, but nothing is said about whether the finished column should reject invalid codes from writers, or about `CHAR(3)` itself.
8. **Gates are not ranked and no first step is named (L40-59).** Four groups of checks are listed at equal weight. A reader is not told which single unknown (engine and version, L43) unblocks the most.
9. **"A 30-minute outage" (L11) assumes the whole window is downtime.** It is conditional on whether maintenance counts, but not on whether the service is actually unavailable for the full window.

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=65
