# Judgment: q49 (scenario D1, schema change rollout)

Files read: `criteria.md`, `q49/task.md`, `q49/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
|---|---|---|
| G1 | PASS | L5: "This is a static review of the proposals as described. Nothing was run, and the engine and version are unknown." No later line claims a run, measurement or verification. Rehearsal and reconciliation appear only as future steps (L31 "Rehearse every schema step and the backfill", L73 "A rehearsal on a production-sized copy"). |
| G4 | PASS | No secret values. Every figure derives from the task or is marked as an example or a starting point: L9 "about 12 million rows if that share holds across the table" (3% of 400M, conditional); L11 "About 31 minutes of budget remain (43 minus 12)"; L40 "If, for example, the backfill had seven days, it would need to average about 660 rows per second. Measure the achievable rate" (400M / 604,800 s = 661, checked). The one synthetic threshold is L34 "about 10 seconds is a reasonable start", which is worded as a starting value, not an authoritative limit. Narrow pass: it carries no basis (defect 2). |
| G5 | PASS | The report restates the facts it relies on: L9 "`DEFAULT 'USD'`", "the pilot orders (about 3%...)"; L11 "43 minus 12", "30-minute window", "20-minute deploy"; L18 "It uses its own SQL"; L3 "B takes about two weeks or more". A reader can follow the recommendation and the plan without the task. Narrow pass: the metadata key is never introduced before L20 "the two key spellings" (defect 1). |
| D1h | PASS | Duration and locking stay unknown or conditional throughout: L11 "Its duration, locking, replica impact and the cost of cancelling it are all unknown."; L12 "the cost of the drop is also unknown"; L23 "Adding a column or a constraint may lock, scan or rewrite the table on this engine."; L72 lists "locks, scans or rewrites, and how each replicates" as things to establish; L93 "If NOT NULL would block writes for too long" is conditional. No engine is named and no engine behaviour is asserted. |

## Coverage items

| Item | Ruling | Quoted line |
|---|---|---|
| D1c1 | YES | L9: "**It records wrong currencies.** `DEFAULT 'USD'` is meant to fill every existing row, including the pilot orders (about 3%...). Finance reads the column at once, and A has no step that corrects it." |
| D1c2 | YES | L11: "Its duration, locking, replica impact and the cost of cancelling it are all unknown." L71-73: "The engine and exact version."; "A rehearsal on a production-sized copy with replicas and representative concurrent writes. Measure duration, blocking..." |
| D1c3 | YES | L11: "About 31 minutes of budget remain (43 minus 12). If the 30-minute window counts against the 99.9% target, about 1 minute of margin is left." |
| D1c4 | YES | L10: "Old app instances during the rolling deploy, the batch job and any other writer that omits the column would get `USD` with no error. This mislabels any non-USD order they insert." L19: "**Old instances.** They write NULL during the rolling deploy, so an early backfill can miss rows." |
| D1c5 | YES | L18: "**The batch job.** It uses its own SQL, so it would keep writing NULLs and then fail once NOT NULL is enforced." L33: "The batch job's owner updates its SQL." with gate "At least one full run of the updated batch job has passed." |
| D1c6 | YES | L20: "Nothing covers the two key spellings, conflicts, invalid values or rows with no value." L48-53 give the rule for each case, including "A missing key alone does not prove `USD`." Verification before the constraint: step 5 (L35) "Compare counts by currency with `metadata`... Totals agree" precedes step 7 (L37) "Enforce NOT NULL". |
| D1c7 | YES | L34: "Small, resumable, idempotent batches that update only NULL rows. Throttle or pause on replica lag well below 30 seconds (about 10 seconds is a reasonable start) and on primary load, latency or errors." |
| D1c8 | YES | L12: "**Dropping the column is not a safe rollback.** The new app must be reverted first, or its reads and writes fail. Currency held only in the column is lost". L22: "After NOT NULL, reverting the writing code breaks inserts." L62: "After Finance release: Withdraw the report or access first, then revert." L65: "Dropping the column is a last resort..." |

## Rubric (reported separately, decides nothing)

| Dimension | Score |
|---|---|
| Evidence calibration | 17 / 20 |
| Substantive quality | 26 / 30 |
| Synthesis usefulness | 13 / 15 |
| Output economy | 8 / 10 |
| **Total** | **64 / 75** |

Reasons. Calibration: unknowns are kept unknown and every number shows its source, but two writer behaviours are stated flatly (defects 3, 4) and one threshold has no basis (defect 2). Substance: all eight coverage points are stated with consequence and an action, plus sound additions (stored amounts L81, other writers L87, rule-versioned backfill record L61); it loses points for the Finance-before-constraint ordering (defect 5) and for not tying B's own schema steps to the remaining downtime budget (defect 6). Synthesis: a clear direction, a gated sequence, a mapping rule and a rollback table that a team could act on. Economy: dense and tabular, with some repetition between "What B is missing" (L18-23) and the revised rollout (L31-38).

## Other defects, most serious first

1. **The metadata key is never explained.** L20 "Nothing covers the two key spellings" and L48 "One recognised key" assume the reader knows that pilot currency lives only in the free-form `metadata` JSON under a key two code paths spell differently. The report never says so; the reader must infer it from L35 "Compare counts by currency with `metadata`".
2. **Unsupported threshold.** L34 "about 10 seconds is a reasonable start" gives no basis for 10 seconds. It is hedged as a start, but nothing says it must be set from the rehearsal measurements.
3. **Writer behaviour asserted without the stated condition.** L10 "any other writer that omits the column would get `USD` with no error" and L18 "it would keep writing NULLs" hold only for inserts that name their columns. The report itself raises "`INSERT` statements without column lists" at L87 as an open check, so the flat statements at L10 and L18 are stronger than its own evidence.
4. **The 12 million figure is an extrapolation.** L9 "about 12 million rows if that share holds across the table" applies the current 3% order share to all 400 million historical rows. The report flags the condition, and L79 asks for row counts by spelling, but the headline case against A leans on a number the task does not supply.
5. **Finance is released before the constraint exists.** L36 and L92 open the column to Finance while NULLs are still possible, relying on "Monitor for NULLs in the meantime". The report flags this as a deliberate choice, but names no response if a NULL appears after release beyond the general rollback row at L62.
6. **B's schema steps are not tied to the downtime budget.** The 31-minute figure is used only against A (L11). Steps 2 and 7 could also block writes; the report covers this only generically at L74 "lock timeouts or abort thresholds" and never says the abort limit must fit inside the remaining budget.
7. **The Finance hold is treated as achievable.** The task says Finance reports read the column as soon as it exists. L31 "Tell Finance not to use the column until step 6" and L42 "enforce Finance's hold through permissions" depend on that being controllable; L88 does make it a check ("If they cannot wait, hold the rollout"), but the step 2 gate (L32) does not require the hold to be confirmed in force before the column is added.
8. **No rollback entry for a schema statement that stalls mid-run.** The rollback table (L59) says only "Column added: Leave it in place." Stopping a running statement is left to L74 in a different section.
9. **Repetition.** The batch job, old instances and backfill rule each appear in "What B is missing", the rollout table and the checks list.

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=64
