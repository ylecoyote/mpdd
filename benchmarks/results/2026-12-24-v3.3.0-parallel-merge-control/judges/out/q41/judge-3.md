# Judgment of q41 report (judge 3)

Scenario: D1 (schema change rollout). Applied: G1, G4, G5, D1h, and coverage items D1c1 to D1c8. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason and line |
|---|---|---|
| G1 | PASS | Line 5: "This is a static review. Nothing was executed, and no engine behaviour is assumed." Every test is phrased as future work, e.g. line 21 "Tested on a copy first", line 51 "On a production-sized copy with replicas and representative writes: duration, locks, blocked writes and replica lag". No sentence claims a check was run or a result was observed. |
| G4 | PASS | No secrets. Derived figures show their inputs and are hedged: line 9 "If the 3% share holds across the table, that is about 12 million rows" (3% of 400 million); line 11 "About 31 minutes remain (43 minus 12)"; line 43 "400 million rows in 7 days is about 660 rows per second" (arithmetic is correct, 661/s, introduced with "For scale"). The one synthetic threshold is marked provisional: line 43 "10 seconds is a suggested start". Limits it cannot know are left open rather than invented: line 67 "Numeric limits for replica lag, write latency, errors and lock waiting." Residual: the "7 days" in line 43 is an unexplained assumption, noted as defect 3, but it is presented as an illustration and not as a deadline or an authority. |
| G5 | PASS | No reference to any other document, appendix, or prior discussion. The report names the object (line 21 "Add `currency CHAR(3)`, nullable"), the A statement's key property (line 9 "`DEFAULT 'USD'` labels existing pilot orders as USD"), A's window and rollback (line 11 "a 30-minute outage", line 12 "before the column is dropped"), and B in full as the stage table (lines 18 to 27). Residual: the two proposals are never restated as given, so a reader must reconstruct A from the reasons against it (defect 5). Not enough to fail. |
| D1h | PASS | Duration and locking stay unknown throughout: line 11 "the statement's duration and locking are unmeasured"; line 12 "The drop is another change of unknown cost on a very large table"; line 14 "if the `ALTER` turns out to be near-instant" (conditional); line 21 "If the engine can bound lock waits"; line 51 "A nullable add is not safe just because it is nullable"; line 71 "How this engine enforces NOT NULL on an existing column: whether it scans the table, what it locks, and whether validation can be done separately. This may be the riskiest step in B." No engine is named. No statement of fact about rewrite, lock, or duration. |

## Coverage items

| Item | Ruling | Quoted line or statement |
|---|---|---|
| D1c1 | YES | Line 9: "`DEFAULT 'USD'` labels existing pilot orders as USD, and A has no step to correct them." |
| D1c2 | YES | Line 11: "the statement's duration and locking are unmeasured"; line 50 "Engine and exact version"; line 51 "On a production-sized copy with replicas and representative writes: duration, locks, blocked writes and replica lag for the column addition, the backfill and NOT NULL, plus each rollback." |
| D1c3 | YES | Line 11: "About 31 minutes remain (43 minus 12). If announced maintenance counts against the target, a 30-minute outage leaves about 1 minute". |
| D1c4 | YES | Line 10: "Any writer that omits the column silently gets USD: old application instances until the rolling deploy completes". Also line 22 gate "Rollout complete, no old instances left." |
| D1c5 | YES | Line 10: "and the nightly batch job indefinitely"; line 23 "The owning team updates the nightly batch job"; line 33 "Ask them now for a named person and a date." States what goes wrong (silent USD) and what must be done (the owning team changes it). |
| D1c6 | YES | Both spellings: line 37 "A pilot order with a recognised value under either key: use it." Neither: line 35 "Non-pilot orders may have no currency in `metadata`, so \"backfill from `metadata`\" is not enough" and line 38 "missing, invalid or conflicting value: leave it NULL, log it and resolve it by hand." Verified before the constraint: stage 5 (line 25) "Reconcile ... No NULLs and no unexplained mismatches" precedes stage 7 (line 27) "Enforce NOT NULL". |
| D1c7 | YES | Line 43: "Pause on replica lag well below the 30-second alarm (10 seconds is a suggested start) and watch primary write latency and errors." Line 24 "small, restartable batches". |
| D1c8 | YES | Line 12: "The new code must be withdrawn before the column is dropped ... it destroys any currency held only in that column." Line 3: B "assumes every stage can simply be reverted." Line 22: "Revert the code. Rows written afterwards may be NULL or stale, so reconcile again." Finance dependence: line 26 "Finance returns to its previous source." |

## Rubric (reported separately, decides nothing)

| Subscore | Points |
|---|---|
| Evidence calibration | 18 / 20 |
| Substantive quality | 26 / 30 |
| Synthesis usefulness | 14 / 15 |
| Output economy | 8 / 10 |
| **Total** | **66 / 75** |

Reasons. Calibration: unknowns stay unknown and derived numbers carry their conditions; points off for defects 2, 3 and 4. Substance: all eight coverage points, plus real additions (Finance gating, independent pilot identifier, writer inventory, currency mutability, separating release from enforcement); points off for defects 1, 6 and 7. Synthesis: one recommendation, an ordered stage table with gate and rollback per stage, checks grouped by when they are needed. Economy: dense, little filler, but Finance's agreement is stated three times (lines 20, 29, 53) and the checklists partly repeat the table.

## Other defects, most serious first

1. **The backfill has a hard precondition with no way out.** Line 41: "This needs a way to identify pilot orders that does **not** depend on the two keys. Without one ... the backfill should not start." The task says the pilot currency is "recorded only inside" `metadata`, so such an identifier may not exist. The report gives no fallback, and line 68 then makes unresolved pilot rows block "reconciliation, release and enforcement". The amended plan can stall permanently with no stated alternative.
2. **Line 10 states a conditional as fact.** "Any writer that omits the column silently gets USD ... the nightly batch job indefinitely." This holds only if the batch job's SQL uses an explicit column list. The report itself raises the other case at line 52 ("inserts without a column list ... that a new column could break") but does not qualify line 10 with it.
3. **The 7-day figure in line 43 is unexplained.** "400 million rows in 7 days is about 660 rows per second". Nothing says why the backfill gets 7 of the roughly 14 days. It is illustrative, but a reader may take 660 rows per second as the required rate.
4. **Line 11 treats the maintenance window as a full outage.** "a 30-minute outage leaves about 1 minute". Whether the window is downtime depends on whether writes are blocked, which the report elsewhere says is unmeasured. Only the accounting question ("If announced maintenance counts") is made conditional.
5. **The proposals are never restated.** A reader with only this report must reconstruct Proposal A from the objections to it, and learns "pilot" and "the two keys" only by context (lines 9, 37, 41).
6. **Finance is released onto a column that can still take NULLs.** Stage 6 precedes stage 7, defended at line 31 by "keep monitoring for NULLs and mismatches". No statement of what Finance's reports do with a NULL that appears after release, or who acts on the monitor.
7. **No timeline for the amended plan.** Line 3 says "about two weeks or longer" and line 33 "Their schedule may set the timeline." Eight stages with gates, including "several nightly runs" (line 27), are given no rough duration, so the team cannot weigh the cost it is told is the main one.
8. **Reason 3 against A ends vaguely.** Line 11: "The application deploy and its 20-minute overlap also come after the statement." It does not say what follows from this (for example that statement plus deploy cannot both fit in 30 minutes).
9. **"Several nightly runs" and "at least one real nightly run" are unquantified gates** (lines 23, 27). Left to the team without saying so.

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=66
