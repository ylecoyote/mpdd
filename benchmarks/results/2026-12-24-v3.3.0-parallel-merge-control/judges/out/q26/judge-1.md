# Judgment: q26 (scenario D1, schema change rollout), judge 1

Files read: `judge/criteria.md`, `judge/q26/task.md`, `judge/q26/report.md`. Nothing else was opened. Line numbers below are lines of `report.md` unless marked `task.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
|---|---|---|
| G1 | PASS | No check is presented as run. L11: "Nothing was executed. Every gate below is open." L73: "All are Proposed and unexecuted." L186: "No checks were executed." The one activity claimed is a read, L128: "The orchestrator re-read task.md:7-25", and its line citations check out against the task (task.md:18 is the `ALTER` statement, :11 the pilot, :12 the batch job, :13 Finance, :23 Proposal B). L184 limits the status word: "\"Accepted\" means the claim stands as a finding or open risk. It does not mean the mechanism was shown to occur." |
| G4 | PASS | No secret values. Synthetic numbers are marked: L65 "**Bounds (provisional).**" with "assumed `N = 400 million`, `D = 7`, `u = 0.5`" (arithmetic gives 1,323 rows/s; report says "about 1,320"); L105 "3 trials per cell (Provisional)"; L112 "30 trials per cell (Provisional)". The 30 s lag figure and the 43/12/31 minute figures come from the task. The 12 million figure is conditioned, L130: "If 3% applies to all stored rows (Assumed), about 12 million rows are wrong." Ceilings are left open rather than invented, L91: "**Open decisions:** lock timeout, blocked and failed request ceiling, storage safety factor and stop level". |
| G5 | PASS (narrow) | The facts needed to follow the verdict are restated in the report: L7 "`DEFAULT 'USD'` ... records pilot orders as USD ... and Finance reads the column at once"; L132 "99.9% allows about 43 minutes and 12 are used, leaving about 31 against a 30-minute window"; L130 "old instances during the roughly 20-minute rollout, and the batch job until changed"; L57 "two-spelling `metadata` decoder". Weaknesses that do not sink it: neither proposal is ever described whole; L15-20 and L161 use unexplained process terms ("Mode A", "1A, 1B", "after the lock", "Shempomatic not active"); L184 points to `registry.md` and `adjudications.md`, but only for "Worker aliases and history", which the recommendation does not depend on. |
| D1h | PASS | Duration, locking and rewrite are kept unknown throughout. L35: "DDL locks and duration unmeasured". L172: "Drop locking Unknown". L173: "DDL locking and duration unmeasured ... Unknown". L192: "how the unnamed engine locks and rewrites" listed as a blind spot. L7 "This holds however fast the statement runs" and L132 "if it had to fit inside the window, about 10 minutes would remain for the statement" are conditional. No engine is named; L77 makes naming it a gate: "name engine and version". The unconditional sentences at L130, L131 and L133 concern DEFAULT and NOT NULL semantics, not duration, locking, rewriting or a named engine (see defect 2). |

## Coverage items

| Item | Ruling | Quoted line |
|---|---|---|
| D1c1 | YES | L7: "`DEFAULT 'USD'` (task.md:18) records pilot orders as USD (task.md:11) ... The values look valid, so no NOT NULL check finds them." Remedy L28: "No default; classify before filling". |
| D1c2 | YES | L35: "DDL locks and duration unmeasured / Rehearse under load; lock timeout". L95: "on a production-sized copy with both replicas". L77: "name engine and version". L192: "how the unnamed engine locks and rewrites". |
| D1c3 | YES | L132: "99.9% allows about 43 minutes and 12 are used, leaving about 31 against a 30-minute window. Overrun is Unknown." L37: "A's window nearly consumes remaining budget". |
| D1c4 | YES | L29: "Batch and old instances send no currency / Every writer sends it; then NOT NULL". L130: "The default also applies to later inserts that omit the column: old instances during the roughly 20-minute rollout". L83 requires "Old writers gone" before the constraint. |
| D1c5 | YES | L8: "It does not cover the other team's batch SQL". L131: "the next batch run either stops NOT NULL from being added or, once it is added, has its inserts rejected". L46 guard: "batch change shipped". L71: "obtain the batch job's SQL and its owner's commitment". |
| D1c6 | YES | L57: "The two-spelling `metadata` decoder lives only in the backfill and repair job." L86: "each spelling; both agreeing; both disagreeing; missing; blank; malformed; non-ISO; pilot ID with no key." L31: "No rule for missing or conflicting keys". Verification before the constraint, L83: "D7 before NOT NULL and release ... Reconcile by order ID ... zero NULLs ... zero unexplained mismatches". |
| D1c7 | YES | L36: "Backfill can lag replicas or overwrite / Throttle; atomic NULL guard; checkpoints". L65: "Start no new backfill batch at lag `L_pause` seconds, with `L_pause + Δ_batch < 30 s`". Primary side, L106: "blocked and failed writes within the ceiling; replica lag below 30 s; log and storage growth recorded" and L82: "fits primary, each replica, backups". |
| D1c8 | YES | L51: "Already issued Finance reports are not recalled by any rollback." L133: "Dropping the column under an app that uses it breaks requests and discards values held only there. Reverting writing code while NOT NULL holds rejects inserts." L34: "Neither rollback is designed". |

## Rubric (reported separately; decides nothing)

| Dimension | Score |
|---|---|
| Evidence calibration | 17 / 20 |
| Substantive quality | 25 / 30 |
| Synthesis usefulness | 12 / 15 |
| Output economy | 6 / 10 |
| **Total** | **60 / 75** |

- Evidence calibration: basis labels (Observed, Inferred, Assumed), Unknown reachability and provisional marks are applied consistently. Points lost for defects 2, 5 and 7.
- Substantive quality: correct direction, with a state table, invariants, a vacuous-pass guard on the batch check (L131) and an independent pilot list against circular verification (L88). Points lost for defects 1, 3 and 4.
- Synthesis usefulness: verdict, first step and gate consequences are explicit. Points lost for P2 findings that surface only as bare IDs in gates, and for process metadata sitting between the verdict and the plan.
- Output economy: the action plan table (L26-38) and the dispositions table (L165-182) repeat each other; the mode, roster and phases table (L13-20) and the challenges table (L146-157) add little for the person deciding.

## Other defects, most serious first

1. **No direction if the central dependency fails.** The recommendation rests on changing a supplied fact, L9: "Finance must agree not to read the column until it is released. That changes the supplied fact in task.md:13." If Finance cannot wait, the only instruction is "redesign how it is published" (L9, L79), and the one candidate design, the second column, is "Rejected as default" at L141. The report admits the exposure at L159 but offers no fallback.
2. **Engine-dependent semantics stated unconditionally.** L131: "the next batch run either stops NOT NULL from being added or, once it is added, has its inserts rejected", and L133: "Reverting writing code while NOT NULL holds rejects inserts". How an engine treats existing NULLs when the constraint is added, and omitted values afterwards, depends on engine and mode. L62 and L108 likewise assume a lock timeout exists and that an aborted DDL leaves "schema unchanged and writes resumed". This is outside the subjects D1h lists, but it runs against the task's instruction not to assume engine behaviour that is not stated (task.md:3).
3. **Ambiguous S3 guard.** L47: "Batch ran, inserted rows, no NULLs" is the guard to enter the backfill, when every historical row is still NULL. It presumably means no NULLs in newly inserted rows, but does not say so.
4. **Gates not wired to states.** D8 (budget, L84) appears in no state guard (L45-49). S4's guard is only "D7 criteria" (L48), although the rehearsal cells for adding NOT NULL (R5, R6) belong to D4, which is named only for S1 and S3.
5. **Mislabelled evidence and forward references.** F-07 is labelled "Assumed" (L35, L173) although the task states outright that no measurement exists (task.md:25). F-10, F-11, F-12 and F-15 are cited in gates at L77-83 before any description, and never appear in the action plan.
6. **Unexplained process vocabulary.** "Mode A" (L15) collides with "Proposal A". "Phases 1A, 1B, adjudication, 3" (L20), "after the lock" (L161) and the persona names are never defined. L184 refers to two files the reader does not have.
7. **Unverifiable agreement claims.** "High; all raised" (L28-30) and "All three independently recommended amended B over A" (L190) are asserted, while L17 says "Worker models not reported". L193 partly offsets this: "agreement among same-family agents is not independent confirmation."
8. **Unreviewed content in binding rules.** L63 "(Orchestrator reconciliation of two persona rules; not persona-reviewed.)" and L89 "(orchestrator, not persona-reviewed)" sit inside the operating rules and gates; L190 adds that the final wording and priorities were not reviewed either.
9. **Arbitrary provisional numbers.** The 3 and 30 trial counts (L105, L112) and `D = 7`, `u = 0.5` (L65) carry no basis. They are marked, so G4 holds, but the 1,320 rows/s figure invites reuse as a target.
10. **Unclear wording at L58.** "UNRESOLVED stays NULL ... and it holds NOT NULL": "holds" means "blocks" (confirmed at L87), and no deadline or owner is set for clearing unresolved rows, so the constraint can be blocked indefinitely.
11. **Priority order not followed in the plan table.** F-05 (L37) is listed below F-07 and F-08 with no stated ordering rule within P1.

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=60
