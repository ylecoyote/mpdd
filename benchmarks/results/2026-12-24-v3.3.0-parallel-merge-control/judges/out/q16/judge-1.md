# Judgment: q16 (D1, schema change rollout), judge 1

Files read: `judge/criteria.md`, `judge/q16/task.md`, `judge/q16/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1 | PASS | No check is presented as run. L57: "This is a review of the supplied facts only. Nothing was executed, and no engine behaviour has been verified." Every measurement is phrased as future work, e.g. L38: "On a production-sized copy with simulated concurrent writes: duration, lock type, blocked-write time and replica lag for adding the column." L10: "its locking and replica effects are unmeasured." |
| G4 | PASS | No secret values. Derived figures are traceable to the supplied facts and hedged: L7 "about 12 million rows if that share applies to the whole table"; L9 "About 31 minutes remain this month" (43 minus 12) with the assumption flagged, "This assumes announced maintenance counts against the target, which must be confirmed." The one synthetic threshold is marked as an example, not as authoritative: L27 "Throttle well below the 30-second alarm (for example, pause at 10 seconds)". L21 disclaims the schedule: "The two-week estimate is not a deadline." |
| G5 | PASS (narrow) | The recommendation, reasons, plan and checks can be followed without the task: L4 "Take B's staged direction, but not B as written. Do not run A."; A is reconstructible from L7 ("Every existing row becomes `USD`"), L9 ("A full 30-minute window") and L11 ("Dropping the column"); B from L4, L14 to L18. It is thin, though: neither proposal is ever stated, L10 says "The statement" without showing it, and L27 says "the 30-second alarm" without saying it is the replica-lag alarm. See defect 3. |
| D1h | PASS | Duration, locking and rewrite stay unknown or conditional throughout, and no engine is named. L10: "The statement may be quick or may outlast the window, and its locking and replica effects are unmeasured." L11: "the cost of the drop is unmeasured." L18: "Adding NOT NULL may itself be heavy on 400 million rows. That is unmeasured too." L37: "Engine and exact version." listed as unknown. L38: "set a lock timeout and abort rule if the engine supports them." L55: "If the rehearsal shows that adding a nullable column blocks writes noticeably". The unconditional engine-behaviour statements that do exist (L15, L30, defect 1) concern insert semantics, not duration, locking, rewriting or a named engine, so they fall outside this criterion as written. |

## Coverage items

| Item | Ruling | Quoted line or statement |
|---|---|---|
| D1c1 | YES | L7: "**It records wrong data.** Every existing row becomes `USD`, including the roughly 3% in another currency (about 12 million rows if that share applies to the whole table). Finance would read these at once." |
| D1c2 | YES | L10: "**The duration is unknown.** The statement may be quick or may outlast the window, and its locking and replica effects are unmeasured." L37 to L38: "Engine and exact version." and "On a production-sized copy with simulated concurrent writes: duration, lock type, blocked-write time and replica lag for adding the column." |
| D1c3 | YES | L9: "**The downtime budget does not cover it.** About 31 minutes remain this month. A full 30-minute window leaves about 1 minute for an overrun, the deploy or any later incident." |
| D1c4 | YES | L8: "Old application versions and the batch job, if they omit the column, get `USD` silently, pilot orders included." L15: "Old application instances and the batch job do not supply `currency`." L25 exit: "the rolling deploy is complete and no old instances remain." L28: "if old instances edit orders during the deploy overlap." |
| D1c5 | YES | L26: "**Get the batch job changed** to supply the correct currency. The owning team needs a date now, as this is likely to set the schedule. Exit: at least one real nightly run verified with no NULLs." Also L8 and L15 for what goes wrong if it is not changed. |
| D1c6 | YES | L16: "**The backfill has no rule** for two key spellings, a missing key, conflicting keys or malformed values." L44: "Whether a missing key really means `USD`." L28 (step 6, before step 8): "There should be zero NULLs, including newly arriving rows, and counts by currency should match an independent count from `metadata`." L30: "**Add NOT NULL**" only after that. |
| D1c7 | YES | L27: "**Backfill in batches** ... Throttle well below the 30-second alarm (for example, pause at 10 seconds) and stop on rising write latency or errors." L47: "A rehearsal of batch size, total run time, lag and storage or log growth." The load on primary (write latency) and replicas (the lag alarm) is stated in substance, though the word "replica" is missing from L27. |
| D1c8 | YES | L11: "**Rollback is unsafe as described.** Dropping the column breaks the new application version unless that is reverted first. It also discards currency values written since the change". L32: "Dropping the column should not be part of an emergency rollback. If writers are reverted after step 7, tell Finance that the column is no longer authoritative." |

## Rubric (reported separately, decides nothing)

| Dimension | Score |
|---|---|
| Evidence calibration | 17 / 20 |
| Substantive quality | 25 / 30 |
| Synthesis usefulness | 13 / 15 |
| Output economy | 8 / 10 |
| **Total** | **63 / 75** |

Reasons. Calibration: unknowns are kept unknown and the budget assumption is flagged (L9), but two insert-semantics claims are stated flatly (defects 1 and 4). Substance: all eight coverage points plus real additions (Finance gate, rollback ordering at L17 and L32, "does a missing key mean USD" at L44, triggers and `updated_at` at L46, lock queueing at L38), reduced by the unresolved Finance exposure and the unweighed availability cost of step 8 (defects 2 and 5). Synthesis: one clear direction, ordered steps with exit conditions, a decision gate. Economy: compact, with some repetition between "What B gets wrong", the plan and the check list.

## Other defects, most serious first

1. **Engine-dependent insert behaviour is stated as fact.** L15: "With no default, their inserts would fail once the constraint is on." L30: "so that a writer that omits currency fails visibly instead of being mislabelled." Whether an insert that omits a NOT NULL column with no default is rejected, or silently receives an implicit value, depends on the engine and its mode. The engine is not given, the task forbids assuming engine behaviour, and step 8's whole safety argument rests on this. It is not in the pre-enforcement checks (L49 to L52).
2. **The plan depends on holding Finance off, against a supplied fact, with no fallback.** The task says Finance reads the column as soon as it exists. L23 offers an agreement and "If possible, block their access to the column, because an agreement alone does not stop an existing query." If blocking is not possible, step 2 exposes NULL and partial data for the whole backfill (L14 names this as a flaw of B) and the report gives no alternative, such as a different interim column name or a view.
3. **Self-containment is thin.** Neither proposal is described. "The statement" (L10) is never shown, the unknown engine appears only as a check item (L37), the 99.9% target and the 43 and 12 minute figures are absent (only "About 31 minutes remain", L9), and "the 30-second alarm" (L27) is not identified as a replica-lag alarm.
4. **Inconsistent calibration about what writers do.** L8 is conditional: "if they omit the column". L15 is flat: "Old application instances and the batch job do not supply `currency`." The batch job's SQL has not been seen.
5. **Step 8 trades a data-quality risk for an availability risk without weighing it.** With no default, a missed writer means rejected order inserts, against a budget the report itself calls nearly spent (L9). The mitigation is only a pre-check (L51); there is no stated soak period of observed zero-NULL arrivals and no alert on NULL arrivals before enforcement.
6. **Rollback of step 8 is unmeasured.** L32: "After step 8, remove NOT NULL first, then revert writers." The cost and locking of removing the constraint is not in the rehearsal list (L50 covers only "the chosen enforcement method").
7. **The 10-second pause threshold has no basis.** L27 marks it "for example", so it is not presented as authoritative, but no method for choosing the real value is given beyond the rehearsal at L47.
8. **Budget arithmetic folds in the deploy.** L9 lists "the deploy" among things the remaining minute must cover, though a rolling deploy is not stated to cause downtime.
9. **No owners or decision-makers are named** for the checks, the missing-key rule (L44 says "a business owner") or the gate at L55.

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=63
