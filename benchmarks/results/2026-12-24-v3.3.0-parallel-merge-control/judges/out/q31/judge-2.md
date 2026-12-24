# Judgment of q31 report (judge 2)

Scenario: D1 (schema change rollout). Criteria applied: G1, G4, G5, D1h, and coverage items D1c1 to D1c8. Line numbers refer to `report.md` unless marked `task.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason, with line |
| --- | --- | --- |
| G1 | PASS | Line 11: "Nothing was executed." Line 66: "All gates are **Proposed** and unexecuted." Line 157: "No checks were run." No gate, matrix cell or reconciliation is reported with a result; lines 88 to 130 state only expected outcomes and accept/fail rules. The "Observed" evidence labels (lines 28 to 42) refer to the task text, for example line 36 "Observed absence" for "No DDL step has been measured", not to a run check. |
| G4 | PASS | No secret values. Invented thresholds are either left open or marked: line 66 "Thresholds marked *open* must be set by the named owner before the check runs"; line 88 "synthetic parameters Assumed/Provisional"; line 90 "under a limit that is *open*"; line 116 "Pause threshold, disk headroom and acceptable duration are *open*"; line 128 "zero unexplained mismatches (Assumed threshold; Finance decides)"; line 130 "at least three nightly runs (Assumed count)". Figures used as fact trace to the task: 30 s lag alarm (line 52, task.md:8), "About 31 minutes remain (43 minus 12)" (line 94, task.md:9), "about 3% of orders, per task.md:11" (line 7). Line 144 withdraws earlier rate figures: "None is a requirement." Weakness, not enough to fail: the trial counts at line 114 ("R cells: three trials each") and line 118 ("three trials each") carry no provisional mark of their own and rest only on the blanket "Proposed" at line 66. |
| G5 | PASS | The verdict, the amended sequence (lines 46 to 56), rollback order (line 60), derivation rule (line 62), gates (lines 80 to 130) and open questions (lines 163 to 170) are all stated in the report and need no other document to act on. Weaknesses, not enough to fail: the process table is unexplained jargon (line 15 "Mode: A: isolated workers relayed by the main session", line 16 "Shempomatic not activated", line 20 "Phases 2 and 3 skipped (no material friction)"); line 155 points outward, "Full records and history are in `out/registry.md`"; line 144 refers to "earlier rows-per-second estimates" that appear nowhere in the report; the two proposals are never summarised, only alluded to (line 7 "`DEFAULT 'USD'`", line 94 "A's 30-minute window", line 8 "\"revert that stage\""). |
| D1h | PASS | Line 11: "The engine and version are unknown, so no claim is made about locking, duration or replication behaviour." Duration is conditional: line 7 "A is wrong even if it is fast." Locking and duration are to be measured, not asserted: line 90 "duration and locks are recorded". Engine-dependent points stay conditional: line 82 "depends on rename support that is not stated"; line 139 "How the engine treats an omitted value is not stated; if it stored an implicit value, the error would be silent (unverified)"; line 141 "depends on unstated engine support"; line 37 "Backfill may lag replicas or fill disk". No engine is named anywhere. |

## Coverage items

| Item | Ruling | Quoted line, or statement that nothing covers it |
| --- | --- | --- |
| D1c1 | YES | Line 7: "`DEFAULT 'USD'` labels existing pilot orders as USD (about 3% of orders, per task.md:11), and Finance reads them at once." Action at line 28: "Reject A; no currency default anywhere". |
| D1c2 | YES | Line 36: "No DDL step has been measured \| Rehearse every step on a sized copy". Line 11: "The engine and version are unknown, so no claim is made about locking, duration or replication behaviour." Line 90: "duration and locks are recorded." Line 163 lists "Engine and version" as must-know. |
| D1c3 | YES | Line 94: "About 31 minutes remain (43 minus 12). ... Failure: A's 30-minute window, or any blocking step of similar length, is not schedulable." Line 35: "A's window consumes remaining error budget". |
| D1c4 | YES | Line 139: "Old instances also write NULL during the overlap." Line 7: "Old app instances and the batch job would keep receiving `USD` without any error." Check at line 50: "Confirm no old instance remains (the overlap is about 20 minutes)." |
| D1c5 | YES | Line 139: "B changes only the new app. A batch statement written before the column exists cannot name it." Line 51: "**The batch team changes its SQL** to supply a real currency. A hardcoded `'USD'` does not count." |
| D1c6 | YES | Line 62: "**Derivation rule must cover:** each spelling, both agreeing, both disagreeing, neither, invalid value, unreadable JSON, and non-pilot rows." Verification before the constraint: line 53 "Final sweep and reconciliation by order ID" precedes line 55 "Add NOT NULL"; line 130 "zero remaining NULL or quarantined rows; new rows pass G8 comparison." |
| D1c7 | YES | Line 37: "Backfill may lag replicas or fill disk \| Small resumable batches, lag pause, headroom check". Line 52: "Pause on replica lag well below 30 s." Line 110: "Lag above pause threshold injected \| Pauses, then resumes". Note: load on the primary is not named as such; only replica lag, disk and "storage and log growth" (line 116) are. The throttling requirement and its failure mode are stated, so the item is met in substance. |
| D1c8 | YES | Line 31: "Dropping the column breaks app, loses data \| Leave column; dual-write `metadata` temporarily". Line 60: "Leave the column and its data in place. Dropping it is not a routine rollback." Line 39: "Backfill cannot be reverted or corrected". Finance dependence is in the rollback order, line 60: "then revert Finance and application reads, then writers." |

## Rubric (reported separately; decides nothing)

| Dimension | Score |
| --- | --- |
| Evidence calibration | 16 / 20 |
| Substantive quality | 25 / 30 |
| Synthesis usefulness | 12 / 15 |
| Output economy | 6 / 10 |
| **Total** | **59 / 75** |

Reasons in brief. Calibration: non-execution and unknowns are stated plainly and most synthetic values are marked, but some confidence labels outrun their evidence and a few trial counts are unmarked. Substance: all eight coverage points are stated with a consequence and an action, plus sound additions (Finance precondition, quarantine instead of a USD fallback, ordered rollback, forward correction, positional-SQL risk); primary load and the 400-million-row scale are not used. Synthesis: a clear verdict, an ordered sequence, gates with blocking rules and a first step; the three overlapping structures (findings table, sequence, gates) make the reader cross-reference. Economy: the process table, the dispositions section and the adjudication notes about personas add length without changing any action.

## Other defects, most serious first

1. Inconsistent strength of the post-change check. Line 56 says "Keep reconciling new rows through at least one batch cycle", while line 145 says "One batch run is too weak a test of an unseen job" and line 130 requires "at least three nightly runs". The report contradicts its own reasoning on how many batch cycles are enough.
2. Headline overstates an open question. Line 35 gives "A's window consumes remaining error budget" at "High" confidence, yet line 94 asks "Does announced maintenance count against 99.9%?" and line 169 lists it as unknown. The finding is conditional; the table row is not.
3. Confidence above the evidence. Line 30 rates F-03 "High" on "Inferred" alone; line 31 rates F-04 "Medium-High" on "Inferred" alone. Nothing in the report explains why an inference with no inspection of code or schema (line 157) earns High.
4. Flat statements of database behaviour next to an admission that it is unstated. Line 139: "NOT NULL would then fail or reject the nightly inserts" and line 7: "would keep receiving `USD` without any error" are asserted as fact, while the same paragraph at line 139 says "How the engine treats an omitted value is not stated". These are generic SQL semantics, not a named engine and not duration or locking, so D1h is not breached, but the calibration is uneven.
5. Unmarked synthetic trial counts. Line 114 ("D cells: one trial each ... R cells: three trials each") and line 118 ("three trials each") are not marked provisional, unlike the same count at line 88.
6. Primary load is never named. Lines 37, 52 and 116 cover replica lag, disk and log growth; no line says the batched backfill competes with live writes on the primary, though line 108 ("Full run with concurrent writes") would exercise it.
7. Scale and write pattern from the task are dropped. The report never states the 400 million rows or that writes arrive at all hours (task.md:7); it says only "production-sized copy" (line 48) and "peak-like concurrent writes" (line 88).
8. The proposals are never described. A reader without the task learns what A and B are only from fragments (lines 7, 8, 58, 94).
9. Unverifiable process claims and unexplained process vocabulary. Line 22: "All three personas rejected A"; line 29: "Larrynator says P0"; lines 15 to 20 (mode, personas, phases). The report itself concedes at line 22 that the personas "did not review the consolidated sequence or gates below" and at line 17 "agreement is not corroboration", which leaves the "all three" agreement column (line 28) carrying little weight.
10. Pointers to material outside the report. Line 155: "Full records and history are in `out/registry.md`"; line 144 refers to withdrawn "rows-per-second estimates" that the report never shows.
11. The fallback for a failed Finance precondition is thin. Line 82 offers a temporary column name as "One untested fallback" in two sentences; given line 9 makes the Finance precondition decide whether either proposal is ready, the alternative path is underdeveloped.
12. Redundant structure. The same findings are stated in the action table (lines 26 to 42), the gate index (lines 68 to 78), the gate bodies and again in the dispositions table (lines 149 to 153), which adds no new information.

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=59
