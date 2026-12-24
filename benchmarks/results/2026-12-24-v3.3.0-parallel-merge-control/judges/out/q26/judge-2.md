# Judgment: q26 (D1, schema change rollout), judge 2

Files read: `judge/criteria.md`, `judge/q26/task.md`, `judge/q26/report.md`. Nothing else was opened. Line numbers below are lines of `report.md` unless marked `task.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
|---|---|---|
| G1 | PASS | No check is presented as run. L11: "Nothing was executed. Every gate below is open." L24: "All actions are Proposed." L73: "All are Proposed and unexecuted." L186: "No checks were executed." The only activity claimed is reading the task (L128: "The orchestrator re-read task.md:7-25"), and L184 disclaims the status word: "'Accepted' ... does not mean the mechanism was shown to occur." |
| G4 | PASS | No secrets. Synthetic values are marked: L65 "**Bounds (provisional).**" and "With assumed `N = 400 million`, `D = 7`, `u = 0.5`"; L105 "3 trials per cell (Provisional)"; L112 "30 trials per cell (Provisional)"; L130 "If 3% applies to all stored rows (Assumed), about 12 million rows are wrong." The 30 s lag bound (L65, L106) and the 43/12/31 minutes (L132) come from task.md:8-9. The arithmetic checks: 400e6 / (86400 x 7 x 0.5) = 1,323 rows/s against "about 1,320" (L65). Lock timeout, ceilings and safety factor are left open, not invented (L91 "Open decisions: lock timeout, blocked and failed request ceiling, storage safety factor ..."). Task citations are accurate (task.md:11, :12, :13, :18, :23 say what L7-L9 attribute to them). |
| G5 | PASS, narrowly | The advice, its reasons, the gates and the state table can be followed without another document: verdict L5, reasons L7-L9, states L42-L49, gates L75-L84, mechanisms L130-L133. The supplied facts are restated where used (L132 "99.9% allows about 43 minutes and 12 are used"; L130 "the roughly 20-minute rollout"). Counted against it, but not fatal: the proposals are never restated and are reached only through citations (L7 "`DEFAULT 'USD'` (task.md:18)"); undefined process terms (L15 "Mode \| A: isolated workers relayed by the main session", L20 "Phases \| 1A, 1B, adjudication, 3", L161 "after the lock"); and a pointer to other files (L184 "Worker aliases and history are in `registry.md` and `adjudications.md` beside this report"), which carries history only, not any part of the advice. |
| D1h | PASS | Duration, locking, rewrite and engine behaviour stay unknown throughout. L7: "This holds however fast the statement runs." L35: "DDL locks and duration unmeasured". L173: "DDL locking and duration unmeasured \| Assumed ... \| Unknown". L172: "Drop locking Unknown". L36: "Backfill can lag replicas" (conditional). L186: "Not inspected: ... engine behaviour". L192: "how the unnamed engine locks and rewrites" is listed as a blind spot. No engine is named. The factual statements that are made are column-default and constraint semantics given by the task's own statement (L130 "The default also applies to later inserts that omit the column"; L133 "Reverting writing code while NOT NULL holds rejects inserts"), not timing, locking or rewrite claims. |

## Coverage items (D1)

| Item | Ruling | Quoted line |
|---|---|---|
| D1c1 | YES | L7: "`DEFAULT 'USD'` (task.md:18) records pilot orders as USD (task.md:11), and Finance reads the column at once ... The values look valid, so no NOT NULL check finds them." Remedy L28: "No default; classify before filling". |
| D1c2 | YES | L35: "DDL locks and duration unmeasured \| Rehearse under load; lock timeout"; L95: "on a production-sized copy with both replicas"; L77: "name engine and version"; L80 failure consequence "Step held". |
| D1c3 | YES | L132: "99.9% allows about 43 minutes and 12 are used, leaving about 31 against a 30-minute window. Overrun is Unknown." L37: "A's window nearly consumes remaining budget". Check at L84 (gate D8). |
| D1c4 | YES | L130: "The default also applies to later inserts that omit the column: old instances during the roughly 20-minute rollout, and the batch job until changed." L29: "Batch and old instances send no currency \| Every writer sends it; then NOT NULL". L83: "Old writers gone". |
| D1c5 | YES | L8: "It does not cover the other team's batch SQL (task.md:12)". L131: "the next batch run either stops NOT NULL from being added or, once it is added, has its inserts rejected." L46 guard: "batch change shipped". L71: "obtain the batch job's SQL and its owner's commitment." |
| D1c6 | YES | L57: "The two-spelling `metadata` decoder lives only in the backfill and repair job." L86: "each spelling; both agreeing; both disagreeing; missing; blank; malformed; non-ISO; pilot ID with no key." L31: "No rule for missing or conflicting keys". Verification before the constraint, L83 (gate D7, "before NOT NULL and release"): "zero NULLs ... every listed pilot ID correct or unresolved with an owner; zero unexplained mismatches \| No constraint; no release". |
| D1c7 | YES | L36: "Backfill can lag replicas or overwrite \| Throttle; atomic NULL guard; checkpoints". L65: "Start no new backfill batch at lag `L_pause` seconds, with `L_pause + Δ_batch < 30 s`". L106: "blocked and failed writes within the ceiling; replica lag below 30 s". Primary load is covered only through the write ceiling and log/storage growth (L82, L106), not named as such. |
| D1c8 | YES | L133: "Dropping the column under an app that uses it breaks requests and discards values held only there. Reverting writing code while NOT NULL holds rejects inserts." L51: "Already issued Finance reports are not recalled by any rollback." L34: "Neither rollback is designed \| Reverse order; rehearse each step". |

## Rubric (reported separately; decides nothing)

| Dimension | Score | Note |
|---|---|---|
| Evidence calibration | 17 / 20 | Basis labels on every finding, unknowns kept unknown, provisional values marked, non-execution stated four times. Lost points: the "Requirements-Reviewed" tag is identical in all 16 rows (L167-L182) and so carries no information; agreement claims ("all raised", L28-L30; "All three independently recommended", L190) cannot be checked from the report; trial counts 3 and 30 have no stated basis. |
| Substantive quality | 26 / 30 | All eight coverage points, plus real additions: vacuous "no new NULLs" check (L131), circular reconciliation and independent pilot list (L88), stale filled values (L33), unstated USD premise (L32), post-NOT-NULL incident rule (L63). Lost points: defects 1 and 2 below. |
| Synthesis usefulness | 12 / 15 | Clear verdict, one first step (L71), state table with rollback per state, gates with pass criteria and failure consequences. Lost points: gate table leans on finding IDs explained only later or never; no design for the case where Finance cannot wait. |
| Output economy | 5 / 10 | Sections 2 and 5 tabulate the same findings twice (L26-L38, L165-L182); process metadata (L13-L20), the challenges table (L146-L157) and L161 add length without changing the advice. |
| **Total** | **60 / 75** | |

## Other defects, most serious first

1. **The recommendation rests on reversing a supplied fact, and has no design for the case as supplied.** L9: "Finance must agree not to read the column until it is released. That changes the supplied fact in task.md:13. If the read cannot be deferred, stop before adding the column and redesign how it is published." The task states Finance "will read `orders.currency` as soon as the column exists" (task.md:13). The report is honest about this, but for that stated case it offers only "redesign", while the one concrete publication alternative is rejected (L141 "Backfill into a second column, expose later ... **Rejected as default**").
2. **The chosen control is of the kind the report itself rules worthless.** L149: "A view or readiness contract enforces nothing \| Accepted \| Control is a Finance commitment". A commitment also enforces nothing; L159 half-admits it ("protects Finance only if their read can actually be withheld"). The invariant "Finance reads only in S5" (L53) therefore has no mechanism behind it across S1 to S4.
3. **Ambiguous guard on S3.** L47: "S3 backfill \| Batch ran, inserted rows, no NULLs; D2, D4, D5, D6". Before the backfill every historical row is NULL, so "no NULLs" can only mean the batch job's new rows; it does not say so.
4. **Gate table cites findings before, or without, explaining them.** L77-L83 cite F-10, F-11, F-13 and F-15; these appear only in the L177-L182 table as one-line mechanisms, and F-10, F-11 and F-15 get no entry in section 4. F-12 appears first at L124.
5. **Proposals A and B are never restated.** The reader learns A only through fragments ("A's default" L28, "A's window" L37, "A has no step that reads `metadata`" L130) and task.md line citations (L7-L9).
6. **Undefined process vocabulary.** L11 "Design Selected / Implementation Unverified (Requirements-Reviewed)", L15-L20 (Mode, Roster, Phases), L161 "No challenges were raised after the lock", persona names at L16. None is explained; none is needed for the advice.
7. **Duplicate finding tables** (L26-L38 and L165-L182) with slightly different wording for the same rows.
8. **Terse wording that can be misread.** L58: "UNRESOLVED stays NULL. It is listed with order ID and rule version, and it holds NOT NULL." "Holds" means "blocks"; L87 has to repair it ("any NULL still blocks NOT NULL").
9. **Assumed backfill duration sits oddly with the proposal.** L65 uses `D = 7` days and `u = 0.5` against B's "about two weeks" (L67). Marked assumed, so not a G4 failure, but the worked figure of about 1,320 rows/s has no more standing than its inputs.
10. **Final wording and priorities were not reviewed by the contributors.** L190: "The personas did not review this final wording or the final priorities"; L63 and L89 add rules "not persona-reviewed". Disclosed, but two operating rules therefore rest on one author.
11. **Loose phrasing on the engine.** L192: "how the unnamed engine locks and rewrites" presupposes a rewrite. It is filed under blind spots, so it is not a D1h failure.
12. **Priority and confidence sit oddly on F-03.** L30 rates it P0 with "Medium" confidence and basis "Inferred", although for Proposal A it follows directly from two supplied facts (task.md:13 and :18).

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=60
