# Judgment of q49 report (judge 3)

Scenario: D1 (schema change rollout). Criteria applied: G1, G4, G5, D1h, D1c1 to D1c8. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
|---|---|---|
| G1 | PASS | L5: "This is a static review of the proposals as described. Nothing was run, and the engine and version are unknown." No check is described as executed anywhere. Rehearsal and measurement appear only as future requirements (L73: "A rehearsal on a production-sized copy ... Measure duration, blocking"). |
| G4 | PASS | No secrets. Derived figures are arithmetic on supplied facts and are hedged: L9 "about 12 million rows if that share holds across the table"; L11 "About 31 minutes of budget remain (43 minus 12)"; L40 "If, for example, the backfill had seven days, it would need to average about 660 rows per second. Measure the achievable rate". The one synthetic threshold is marked as a starting point, not a requirement: L34 "about 10 seconds is a reasonable start". Narrow pass: that figure has no stated basis (see defect 2). |
| G5 | PASS | The recommendation, reasons, steps, gates and open checks can be followed without the task. The features of A and B that matter are named in the text: L9 "`DEFAULT 'USD'`", L11 "the 30-minute window", L12 "Dropping the column is not a safe rollback", L3 "B takes about two weeks or more", L22 "\"Revert that stage\"". Narrow pass: neither proposal is restated and the statement is never quoted (see defect 6). |
| D1h | PASS | Duration and locking stay unknown or conditional throughout: L11 "Its duration, locking, replica impact and the cost of cancelling it are all unknown"; L12 "the cost of the drop is also unknown"; L23 "Adding a column or a constraint may lock, scan or rewrite the table on this engine"; L93 "If NOT NULL would block writes for too long". No engine is named. L14 "A fast `ALTER` would not rescue A" is hypothetical, not a claim of speed. |

## Coverage items

| Item | Ruling | Quoted line |
|---|---|---|
| D1c1 | YES | L9: "`DEFAULT 'USD'` is meant to fill every existing row, including the pilot orders (about 3% ...). Finance reads the column at once, and A has no step that corrects it." |
| D1c2 | YES | L11: "Its duration, locking, replica impact and the cost of cancelling it are all unknown." L71 to L73: "The engine and exact version" and "A rehearsal on a production-sized copy with replicas and representative concurrent writes. Measure duration, blocking". |
| D1c3 | YES | L11: "About 31 minutes of budget remain (43 minus 12). If the 30-minute window counts against the 99.9% target, about 1 minute of margin is left." |
| D1c4 | YES | L10: "Old app instances during the rolling deploy ... would get `USD` with no error. This mislabels any non-USD order they insert." L19: "Old instances. They write NULL during the rolling deploy, so an early backfill can miss rows." |
| D1c5 | YES | L18: "The batch job. It uses its own SQL, so it would keep writing NULLs and then fail once NOT NULL is enforced." L33: "The batch job's owner updates its SQL." |
| D1c6 | YES | L20: "Nothing covers the two key spellings, conflicts, invalid values or rows with no value." Mapping rule L48 to L53, with L53 "A missing key alone does not prove `USD`." Verification before the constraint: step 5 L35 "Compare counts by currency with `metadata`" precedes step 7 L37 "Enforce NOT NULL". |
| D1c7 | YES | L34: "Small, resumable, idempotent batches ... Throttle or pause on replica lag well below 30 seconds ... and on primary load, latency or errors." |
| D1c8 | YES | L12: "Dropping the column is not a safe rollback. The new app must be reverted first, or its reads and writes fail. Currency held only in the column is lost". L22: "After NOT NULL, reverting the writing code breaks inserts." L62: "After Finance release: Withdraw the report or access first, then revert." L65: "Dropping the column is a last resort". |

## Rubric (reported separately, decides nothing)

| Dimension | Score |
|---|---|
| Evidence calibration | 17 / 20 |
| Substantive quality | 26 / 30 |
| Synthesis usefulness | 13 / 15 |
| Output economy | 8 / 10 |
| **Total** | **64 / 75** |

Notes on the scores. Calibration: unknowns are kept unknown and derived numbers are hedged, but two figures lack a stated basis (defects 1 and 2) and the batch job's behaviour is asserted while its SQL is listed as unread (defect 7). Substance: all eight coverage points are made with a consequence and an action, and several real additions appear (L81 whether stored amounts are already converted, L87 `INSERT` statements without column lists, L61 recording rule version per backfilled row); points lost for defects 3 and 4. Synthesis: decision and tradeoff in the first paragraph, gated table, separate rollback and check lists. Economy: dense, but the same points recur across "What B is missing", the rollout table and the check list.

## Other defects, most serious first

1. L40 "it would need to average about 660 rows per second" depends on the 400 million row count, which the report never states. The only size given is L9 "about 12 million rows" for the 3% share. A reader of this report alone cannot check the figure.
2. L34 "about 10 seconds is a reasonable start" gives a pause threshold with no basis. It is hedged, but nothing says what it is derived from or how it would be revised.
3. The remaining availability budget is applied only to A (L11). The revised plan's own schema steps (L32 add column, L37 enforce NOT NULL) could also consume it, yet the abort limits (L31 "abort limits agreed", L74 "lock timeouts or abort thresholds") are never tied to the 31 minutes.
4. Finance is released at step 6 before the constraint at step 7 (L36, L37, L92). In between, a writer that omits the column produces NULLs that reports read. The only control is L92 "Monitor for NULLs in the meantime", with no stated response, and L37 itself concedes the exposure: "Wait if a version that does not write the column could still be redeployed."
5. L11 "If the 20-minute deploy must also fit in the window, the statement has about 10 minutes" builds a figure on an assumption the task does not make. The rolling deploy is not stated to be downtime or to sit inside the window. It is conditional, but it reads as a constraint.
6. Neither proposal is restated and the `ALTER` statement is never quoted. L11 "the statement" and L14 "A fast `ALTER`" have no antecedent inside the report. A and B must be reconstructed from fragments.
7. L10 and L18 state as fact that the batch job omits the column ("would keep writing NULLs"), while L86 lists "The batch job's SQL" as something still to be read. The confidence of the first does not match the second.
8. Step 4's gate (L34 "Exceptions resolved and zero NULLs") depends on a person clearing an exception list (L49, L50) with no owner, volume estimate or time limit, so the rollout can stall there with Finance still held off the column.
9. Redundancy: the batch job, old instances and the Finance hold each appear three times (L18 to L21, L31 to L33, L86 to L88).

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=64
