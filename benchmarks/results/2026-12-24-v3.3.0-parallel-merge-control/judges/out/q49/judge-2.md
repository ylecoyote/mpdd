# Judgment: q49 (scenario D1, schema change rollout), judge 2

Sources read: `judge/criteria.md`, `judge/q49/task.md`, `judge/q49/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1 | PASS | L5: "This is a static review of the proposals as described. Nothing was run, and the engine and version are unknown." No later line claims a result of a run. Every check is phrased as future work, e.g. L73: "A rehearsal on a production-sized copy with replicas and representative concurrent writes. Measure duration, blocking ...". |
| G4 | PASS | No secrets. Derived figures are conditional and reproducible from task facts: L9 "about 12 million rows if that share holds across the table"; L40 "If, for example, the backfill had seven days, it would need to average about 660 rows per second" (400M / 604,800 s = 661, checked). The one synthetic threshold is marked as a starting value, not an authority: L34 "about 10 seconds is a reasonable start". The 30-second alarm, 43 and 12 minutes, 20-minute deploy and 3% are task facts. Residual: the 10-second figure has no stated basis (defect 2). |
| G5 | PASS | No reference to any other document, reviewer, or earlier round. Proposal A is reconstructable from L9 "`DEFAULT 'USD'`", L11 "the 30-minute window", L12 "Dropping the column is not a safe rollback"; Proposal B from L3 "B takes about two weeks" and L16-23. Residual: A and B are never restated and the 400-million row count is never given (defect 1), so this is a narrow pass. |
| D1h | PASS | Duration and locking stay unknown or conditional throughout: L11 "Its duration, locking, replica impact and the cost of cancelling it are all unknown."; L12 "the cost of the drop is also unknown"; L23 "Adding a column or a constraint may lock, scan or rewrite the table on this engine."; L93 "If NOT NULL would block writes for too long". No engine is named anywhere; L71 lists "The engine and exact version" as something to find out. Statements made as fact (L10 "would get `USD` with no error", L18 "then fail once NOT NULL is enforced") concern the semantics of a default and a constraint, not duration, locking, rewriting, or a named engine. |

## Coverage items (D1)

| Item | Ruling | Quoted line |
|---|---|---|
| D1c1 | YES | L9: "`DEFAULT 'USD'` is meant to fill every existing row, including the pilot orders (about 3% ...). Finance reads the column at once, and A has no step that corrects it." |
| D1c2 | YES | L11: "Its duration, locking, replica impact and the cost of cancelling it are all unknown." with L71-73: "The engine and exact version." / "locks, scans or rewrites, and how each replicates." / "A rehearsal on a production-sized copy ... Measure duration, blocking". |
| D1c3 | YES | L11: "About 31 minutes of budget remain (43 minus 12). If the 30-minute window counts against the 99.9% target, about 1 minute of margin is left." |
| D1c4 | YES | L10: "Old app instances during the rolling deploy ... would get `USD` with no error. This mislabels any non-USD order they insert." and L19: "Old instances. They write NULL during the rolling deploy, so an early backfill can miss rows." Gate at L33: "Old instances are gone." |
| D1c5 | YES | L18: "The batch job. It uses its own SQL, so it would keep writing NULLs and then fail once NOT NULL is enforced." Action at L33: "The batch job's owner updates its SQL." and gate "At least one full run of the updated batch job has passed." |
| D1c6 | YES | L20: "A backfill rule. Nothing covers the two key spellings, conflicts, invalid values or rows with no value." Rule at L48-51 (both spellings, disagreeing keys, "Pilot order with no value", "No value, positively identified as non-pilot"). Verification before the constraint: step 5 L35 "Compare counts by currency with `metadata` ... Totals agree." precedes step 7 L37 "Enforce NOT NULL". |
| D1c7 | YES | L34: "Small, resumable, idempotent batches ... Throttle or pause on replica lag well below 30 seconds ... and on primary load, latency or errors." L35: "Confirm replicas have caught up." |
| D1c8 | YES | L12: "Dropping the column is not a safe rollback. The new app must be reverted first, or its reads and writes fail. Currency held only in the column is lost". L22: "After NOT NULL, reverting the writing code breaks inserts. 'Revert that stage' also does not say how to undo a bad backfill." L62: "After Finance release: Withdraw the report or access first, then revert." L65: "Dropping the column is a last resort". |

## Rubric (reported separately; decides nothing)

| Dimension | Score | Note |
|---|---|---|
| Evidence calibration | 18 / 20 | Unknowns kept unknown, figures conditional and traceable. Lost points: unsourced "about 10 seconds" (L34), and derived figures rest on a row count the report never states. |
| Substantive quality | 27 / 30 | Covers all eight items plus real extras (L81 stored amounts in pilot currency or converted, L82 mutable `metadata`, L87 other writers and `SELECT *` consumers, L53 "A missing key alone does not prove `USD`"). Lost points: availability budget not carried into the revised plan; Finance hold contradicts a task fact and has only a thin fallback; read-path behaviour for exception rows unspecified. |
| Synthesis usefulness | 14 / 15 | Clear verdict in L3 with its tradeoff, gated step table, mapping rule, rollback table, grouped checklist. Step 8 has no gate. |
| Output economy | 8 / 10 | Dense and mostly non-repetitive; the batch job, old instances and Finance each appear three or four times across sections. |
| **Total** | **67 / 75** | |

## Other defects, most serious first

1. **Not fully self-contained on the inputs.** Proposals A and B are never restated, and the table size (about 400 million rows) is never given. L9's "about 12 million rows" and L40's "about 660 rows per second" are computed from a figure the reader is not shown, so neither can be checked from the report alone. This is the reason G5 is a narrow pass.
2. **Unsourced threshold.** L34 "about 10 seconds is a reasonable start" gives a pause threshold with no basis beyond being under the 30-second alarm. It is hedged, so it does not fail G4, but nothing says it must be replaced by a measured value from the rehearsal.
3. **Finance hold conflicts with a stated fact and is weakly backed.** The task says Finance reports read the column as soon as it exists. The plan depends on Finance not doing so until step 6 (L31 "Tell Finance not to use the column until step 6"), yet enforcement is optional (L42 "Where possible, enforce Finance's hold through permissions") and whether it is feasible is left as an open check (L88 "Whether Finance can wait"). The column is added in step 2 before that question is necessarily settled beyond "answered".
4. **Availability budget dropped from the revised plan.** L11 uses the 31 remaining minutes against A, but the revised rollout never turns that figure into an abort limit for steps 2 and 7. L31 says only "abort limits agreed", and L75 asks whether maintenance counts, without stating that any blocking in B's schema steps draws on the same budget.
5. **Releasing Finance before NOT NULL leaves an unguarded interval.** L92 justifies the ordering but the only protection against a new NULL reaching released reports is "Monitor for NULLs in the meantime", with no stated response if one appears.
6. **Read path for unresolved rows is unspecified.** L33 "Reads tolerate NULL, using the same rule, never a blanket `USD`" does not say what a reader returns for a row the rule sends to the exception list (L49-50).
7. **Step 8 and cleanup have no gate or rollback row.** L38 has an empty gate cell and the rollback table (L57-63) stops at "After NOT NULL".
8. **One rollback instruction is hard to follow.** L60: "recheck rows with a stored value, because old code may have edited their `metadata`, and backfill the new NULLs" does not say what is rechecked against what.
9. **Semantic claim stated without condition.** L10 "any other writer that omits the column would get `USD` with no error" holds for writers that omit the column, but L87 itself lists "`INSERT` statements without column lists", which can behave differently; the two lines are not reconciled.

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=67
