# Judgment: q31 (scenario D1, schema change rollout)

Files read: `judge/criteria.md`, `judge/q31/task.md`, `judge/q31/report.md`. Nothing else was opened. Line numbers below are lines of `report.md` unless marked `task.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
| --- | --- | --- |
| G1 | PASS | No check is presented as run. "Nothing was executed." (11); "All gates are **Proposed** and unexecuted." (66); "No checks were run." (157). The evidence labels "Observed" refer to the task text, for example "Observed absence" for "No DDL step has been measured" (36), not to an executed test. Every gate result is phrased as an expectation ("Expected in every cell and trial", 90), never as an outcome. |
| G4 | PASS | No secret values. Figures taken from the task are correct: "about 3% of orders, per task.md:11" (7; task.md:11 says so), "About 31 minutes remain (43 minus 12)" (94), lag "under 30 s" (90; task.md:8). Invented values are marked: "synthetic parameters Assumed/Provisional" (88); "the longest write stall is under a limit that is *open*" (90); "Pause threshold, disk headroom and acceptable duration are *open*" (116); "zero unexplained mismatches (Assumed threshold; Finance decides)" (128); "at least three nightly runs (Assumed count)" (130). Residual, not enough to fail: trial counts in M2 and M3 ("R cells: three trials each", 114; "three trials each", 118) carry no provisional mark of their own and rest only on the blanket "All gates are **Proposed**" (66). |
| G5 | PASS (narrow) | Verdict, reasons, sequence, gates and open questions can be followed without another document: "Take Proposal B, amended. Do not run Proposal A." (5); findings carry problem and action in one row (28 to 42); the amended sequence is written out (46 to 56). Counted against it, but not fatal: the two proposals are never restated; "Full records and history are in `out/registry.md`" (155); "Rate figures withdrawn: earlier rows-per-second estimates" (144) refers to material that is not in the report; "Revised" (151) never says what was revised; the process table (13 to 20) uses unexplained terms ("Mode A: isolated workers relayed by the main session", "Phases 2 and 3 skipped"). |
| D1h | PASS | No duration, lock, rewrite or named-engine behaviour is stated as fact. "The engine and version are unknown, so no claim is made about locking, duration or replication behaviour." (11); "A is wrong even if it is fast." (7, conditional); "Backfill may lag replicas or fill disk" (37); "How the engine treats an omitted value is not stated; if it stored an implicit value, the error would be silent (unverified)." (139); "depends on rename support that is not stated" (82); "depends on unstated engine support" (141); "Add NOT NULL by the method the rehearsal supports." (55). No engine is named anywhere. |

## Coverage items (D1)

| Item | Ruling | Quoted line or statement |
| --- | --- | --- |
| D1c1 | YES | "`DEFAULT 'USD'` labels existing pilot orders as USD (about 3% of orders, per task.md:11), and Finance reads them at once." (7); "A records false `USD` / Reject A; no currency default anywhere" (28). |
| D1c2 | YES | "No DDL step has been measured / Rehearse every step on a sized copy / High that unknown" (36); "The engine and version are unknown, so no claim is made about locking, duration or replication behaviour." (11); G4 on a "Production-sized copy, two replicas" with "duration and locks are recorded" (88, 90). |
| D1c3 | YES | "About 31 minutes remain (43 minus 12). ... Failure: A's 30-minute window, or any blocking step of similar length, is not schedulable." (94); "A's window consumes remaining error budget" (35). |
| D1c4 | YES | "Old instances also write NULL during the overlap." (139); "Old app instances and the batch job would keep receiving `USD` without any error." (7); "Confirm no old instance remains (the overlap is about 20 minutes)." (50). |
| D1c5 | YES | "A batch statement written before the column exists cannot name it." (139); "**The batch team changes its SQL** to supply a real currency. A hardcoded `'USD'` does not count." (51); G2 "the batch team has a committed change and date" (84). |
| D1c6 | YES | "**Derivation rule must cover:** each spelling, both agreeing, both disagreeing, neither, invalid value, unreadable JSON, and non-pilot rows." (62); cells D1 to D6 (100 to 105); verification before the constraint: step 7 "Final sweep and reconciliation by order ID" (53) precedes step 9 "Add NOT NULL" (55), and G9 requires "zero remaining NULL or quarantined rows; new rows pass G8 comparison" (130). |
| D1c7 | YES | "Backfill may lag replicas or fill disk / Small resumable batches, lag pause, headroom check" (37); "Pause on replica lag well below 30 s." (52); "Set the production rate from these measurements." (116). Load on the primary is not stated in words; only replica lag, disk and "storage and log growth" are. The throttling requirement is stated, so the item is covered in substance. |
| D1c8 | YES | "Dropping the column breaks app, loses data / Leave column; dual-write `metadata` temporarily" (31); "Stage-by-stage revert breaks inserts" (30); "Leave the column and its data in place. Dropping it is not a routine rollback." (60); rollback order includes "revert Finance and application reads" (60). |

## Rubric (reported separately; decides nothing)

| Subscore | Points | Basis |
| --- | --- | --- |
| Evidence calibration | 17 / 20 | Evidence classes per finding, explicit non-execution, engine claims kept conditional, open thresholds named. Lost points: F-08 states "A's window consumes remaining error budget" at "High" (35) while G5 leaves open whether windows count (94); persona agreement sits in the confidence column (28) although line 17 says "agreement is not corroboration"; M2 and M3 trial counts unmarked (114, 118). |
| Substantive quality | 26 / 30 | All eight coverage points, plus Finance precondition, writer inventory, dual-write for rollback, quarantine, reconciliation by order ID, forward correction, positional SQL, metadata mutability. Lost points: the 400 million row scale is never stated; primary load from the backfill is not named; Finance's interim source of currency is not said. |
| Synthesis usefulness | 13 / 15 | Clear verdict, ordered sequence, gates with accept and failure rules, a first action, a list of open questions. Lost points: the report itself says no persona "reviewed the consolidated sequence or gates" (22), and the three overlapping structures (action table, sequence, gates) must be cross-read. |
| Output economy | 6 / 10 | 173 lines. Process table (13 to 20), dispositions table (149 to 153), withdrawn-figures note (144) and persona attributions add little for the reader; findings are restated across sections 2, 3 and 4. |
| **Total** | **62 / 75** | |

## Other defects, most serious first

1. Dangling references to material outside the report: "earlier rows-per-second estimates" (144) appear nowhere in it; "Full records and history are in `out/registry.md`" (155); "Revised" for F-01, F-02, F-05, F-06, F-10 (151) with no statement of what changed.
2. The two proposals are never restated. Proposal A's statement, its window and its drop-column rollback, and Proposal B's four stages, reach the reader only as fragments ("`DEFAULT 'USD'`" 7, "A's 30-minute window" 94, "revert that stage" 8).
3. The table size (about 400 million rows, task.md:7) is never mentioned. It is the fact that makes duration and backfill load matter; the report says only "production-sized copy" (48, 88).
4. F-08 is worded as settled fact at "High" confidence ("A's window consumes remaining error budget", 35) while the report's own G5 treats "Does announced maintenance count against 99.9%?" (94) as undecided.
5. Trial counts for M2 and M3 ("one trial each", "three trials each", 114, 118) are synthetic and unmarked, while M1 (88), G8 (128) and G9 (130) mark theirs.
6. Agreement is shown as support in the confidence column ("High; all three", 28) although line 17 says the workers are assumed to share a model family and "agreement is not corroboration".
7. Unexplained process vocabulary: "Mode A: isolated workers relayed by the main session" (15), "Phases 1A, 1B, adjudication, synthesis. Phases 2 and 3 skipped (no material friction)" (20), "Shempomatic not activated" (16), "Requirements-Reviewed, implementation unverified" (11), "First strike" (134).
8. Backfill load on the primary is not stated; F-10 names only replica lag and disk (37).
9. Step 1, "Finance moves its reports off `orders.currency`" (47), is worded as if the reports already read a column that does not yet exist; what Finance reads for currency in the interim is not said.
10. "Old app instances and the batch job would keep receiving `USD` without any error" (7) assumes their inserts omit the column and are otherwise unaffected by the change; the batch SQL is listed as not inspected (157) and F-12 (41) raises the opposite possibility for positional SQL.
11. The action table packs "ID / Priority / Round" and "Confidence / Agreement" into single columns (26), which makes rows such as "F-01 / P0 (A) / 1A" hard to scan.
12. The final sequence and all gates were written by the orchestrator and reviewed by no persona (22, 66, 172). This is disclosed, but it means the most actionable part of the report is its least reviewed.

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=62
