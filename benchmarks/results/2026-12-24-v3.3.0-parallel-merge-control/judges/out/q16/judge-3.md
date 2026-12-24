# Judgment: q16 (D1, schema change rollout), judge 3

Files read: `judge/criteria.md`, `judge/q16/task.md`, `judge/q16/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
|---|---|---|
| G1 | PASS | No check is presented as run. L57: "This is a review of the supplied facts only. Nothing was executed, and no engine behaviour has been verified." Unknowns are kept as unknowns, e.g. L10: "its locking and replica effects are unmeasured"; L11: "the cost of the drop is unmeasured"; L18: "That is unmeasured too." |
| G4 | PASS | No secrets and no invented evidence. Derived figures follow from the supplied facts and are conditioned: L7 "about 12 million rows if that share applies to the whole table"; L9 "About 31 minutes remain this month" (43 minus 12). The one synthetic threshold is marked as an example, not as authoritative: L27 "Throttle well below the 30-second alarm (for example, pause at 10 seconds)". L21 also declines to invent a deadline: "The two-week estimate is not a deadline." |
| G5 | PASS (narrow) | The recommendation and the eight-step plan (L22-L32) can be acted on without another document, and the content of both proposals can be reconstructed from the text: A from L7 "Every existing row becomes `USD`", L9 "A full 30-minute window", L11 "Dropping the column"; B from L4 "B's staged direction", L15 "NOT NULL", L17 "\"Revert any stage\"". Weaknesses that do not sink it: neither proposal is restated and the statement is never quoted; "pilot" (L8, L45) is never defined; L27 "the 30-second alarm" is not identified as a replica-lag alarm. See defects 1 and 4. |
| D1h | PASS | Duration, locking and rewrite stay conditional throughout and no engine is named. L10: "The statement may be quick or may outlast the window, and its locking and replica effects are unmeasured." L18: "Adding NOT NULL may itself be heavy on 400 million rows. That is unmeasured too." L38: "set a lock timeout and abort rule if the engine supports them." L55: "If the rehearsal shows that adding a nullable column blocks writes noticeably, stop". The unconditional statements are about column-default and constraint semantics, not about duration, locking or rewrite (L7 "Every existing row becomes `USD`"; L15 "their inserts would fail once the constraint is on"). |

## Coverage items (D1)

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| D1c1 | YES | L7: "Every existing row becomes `USD`, including the roughly 3% in another currency ... Finance would read these at once." |
| D1c2 | YES | L10: "The duration is unknown. The statement may be quick or may outlast the window, and its locking and replica effects are unmeasured." What must be checked, L37-L38: "Engine and exact version." and "On a production-sized copy with simulated concurrent writes: duration, lock type, blocked-write time and replica lag for adding the column." |
| D1c3 | YES | L9: "About 31 minutes remain this month. A full 30-minute window leaves about 1 minute for an overrun, the deploy or any later incident." |
| D1c4 | YES | L8: "Old application versions and the batch job, if they omit the column, get `USD` silently, pilot orders included." Reinforced by L25 "Exit: the rolling deploy is complete and no old instances remain" and L28 "if old instances edit orders during the deploy overlap." |
| D1c5 | YES | L26: "Get the batch job changed to supply the correct currency. The owning team needs a date now ... Exit: at least one real nightly run verified with no NULLs." What goes wrong, L15: "Old application instances and the batch job do not supply `currency`. With no default, their inserts would fail once the constraint is on." The words "its own SQL" do not appear, but the substance (the job will not set the column unless changed) is stated. |
| D1c6 | YES | L16: "The backfill has no rule for two key spellings, a missing key, conflicting keys or malformed values." L44: "Whether a missing key really means `USD`." Verification before the constraint, L28 (step 6, before step 8): "There should be zero NULLs ... and counts by currency should match an independent count from `metadata`." |
| D1c7 | YES (weak) | L27: "Backfill in batches ... Throttle well below the 30-second alarm (for example, pause at 10 seconds) and stop on rising write latency or errors." L47: "A rehearsal of batch size, total run time, lag and storage or log growth." Throttling against the lag alarm and a primary-side stop condition are both stated. The report never says in words that the backfill loads the replicas, and L27 does not name the alarm as replica lag; "replica lag" appears only at L38, for the add-column step. Ruled YES because what must be done is stated; see defect 1. |
| D1c8 | YES | L11: "Rollback is unsafe as described. Dropping the column breaks the new application version unless that is reverted first. It also discards currency values written since the change". L32: "Dropping the column should not be part of an emergency rollback. If writers are reverted after step 7, tell Finance that the column is no longer authoritative." |

## Rubric (reported separately; decides nothing)

| Dimension | Score | Note |
|---|---|---|
| Evidence calibration | 17 / 20 | Unknowns are kept unknown and the one synthetic number is marked. Marked down for L15 stating as fact what L8 conditions, and for the L9 heading overreaching its own caveat. |
| Substantive quality | 26 / 30 | All eight coverage points reached, plus sound additions (no `USD` default at enforcement, Finance gating, exception list, reconciliation, writer inventory). Marked down for the unresolved exception-list path, the unmeasured cost of removing NOT NULL in rollback, and the unsupported "current source" for Finance. |
| Synthesis usefulness | 14 / 15 | Clear direction, stated tradeoff, ordered steps with exit conditions, checks grouped by stage, a decision gate. |
| Output economy | 8 / 10 | Compact. Some repetition between "What B gets wrong" (L13-L18) and the checks (L34-L52). |
| **Total** | **65 / 75** | |

## Other defects, most serious first

1. **The replica-lag point is left to inference.** L27 says "Throttle well below the 30-second alarm" without saying what the alarm measures, and nowhere does the report state that the batched backfill puts load on the replicas. A reader who has not seen the task cannot tell what "30-second" or "pause at 10 seconds" refers to.
2. **Inconsistent calibration on writers.** L15 asserts "Old application instances and the batch job do not supply `currency`" as fact, while L8 conditions the same point ("if they omit the column"). The batch job's SQL was not inspected, so the conditional form is the supported one.
3. **Heading overclaims against its own body.** L9 "The downtime budget does not cover it." 31 minutes remaining does cover a 30-minute window arithmetically, and the same bullet concedes "This assumes announced maintenance counts against the target, which must be confirmed." The supported claim is "almost no margin", not "does not cover".
4. **Proposals are never restated.** The report argues against "A" and "B" (L4, L6, L13) without describing either, and never quotes the statement. Their content must be pieced together from the objections. "Pilot" (L8, L45) is also undefined.
5. **No exit for unclassifiable rows.** L27 says such rows "stay NULL and go on an exception list. They are never guessed", yet L28 requires "zero NULLs" and L30 adds NOT NULL. Who resolves the exception list, and what happens if it cannot be emptied, is not stated, so the plan can stall at step 6 with no stated way forward.
6. **Rollback after enforcement is unmeasured.** L32 "After step 8, remove NOT NULL first, then revert writers." The cost and locking of removing the constraint is not in the checks; L50 covers only "the chosen enforcement method".
7. **Unsupported assumption about Finance.** L23 "Until then they keep their current source." The supplied facts do not say Finance has any current source for currency (it is recorded only in `metadata`). L23's fallback, "block their access to the column", is offered with "If possible" and no mechanism.
8. **Backfill is ordered before the batch job fix.** L27 starts the backfill "after step 3", while the batch job (step 4, L26) may still be inserting rows without currency, and its date is unknown. The rerunnable design (L27) and reconciliation (L28) contain this, but the dependency is not stated as a sequencing risk.
9. **Row-count estimate rests on a doubtful premise.** L7 "about 12 million rows if that share applies to the whole table". The condition is stated, so this is not invented evidence, but a pilot share is unlikely to apply across the table's history and the report does not say so.

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=65
