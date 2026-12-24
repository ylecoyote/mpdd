# Judgment: q16 (D1, schema change rollout), judge 2

Files read: `judge/criteria.md`, `judge/q16/task.md`, `judge/q16/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
|---|---|---|
| G1 | PASS | No check is presented as run. L57: "This is a review of the supplied facts only. Nothing was executed, and no engine behaviour has been verified." Every measurement is phrased as still to do, e.g. L38: "On a production-sized copy with simulated concurrent writes: duration, lock type, blocked-write time and replica lag for adding the column." |
| G4 | PASS | No secrets and no invented evidence. Figures are derived from the supplied facts and hedged: L7 "about 12 million rows if that share applies to the whole table"; L9 "About 31 minutes remain this month" (43 minus 12). The one synthetic operating value is marked as an illustration: L27 "Throttle well below the 30-second alarm (for example, pause at 10 seconds)". L21 also declines to invent a deadline: "The two-week estimate is not a deadline." |
| G5 | PASS (narrow) | The report cites no other document, reviewer or earlier round, and each objection carries its own mechanism, e.g. L7 "Every existing row becomes `USD`, including the roughly 3% in another currency". It is weakened by never restating the two proposals: L4 "Take B's staged direction, but not B as written. Do not run A." and L10 "The statement may be quick or may outlast the window" refer to a statement that is never shown. The content of A and B can be reconstructed from L7, L9, L11 and L15 to L17, so the criterion is met, but only just. See defect 5. |
| D1h | PASS | No engine is named, and duration, locking and rewrite stay unknown throughout. L10: "The statement may be quick or may outlast the window, and its locking and replica effects are unmeasured." L11: "the cost of the drop is unmeasured." L18: "Adding NOT NULL may itself be heavy on 400 million rows. That is unmeasured too." L38: "set a lock timeout and abort rule if the engine supports them." L55: "If the rehearsal shows that adding a nullable column blocks writes noticeably, stop". The unconditional insert-failure claims at L15, L17 and L30 concern constraint semantics, not duration, locking, rewriting or a named engine, so they fall outside this criterion as written. They are recorded as defect 1. |

## Coverage items

| Item | Ruling | Quoted line |
|---|---|---|
| D1c1 | YES | L7: "**It records wrong data.** Every existing row becomes `USD`, including the roughly 3% in another currency (about 12 million rows if that share applies to the whole table). Finance would read these at once." |
| D1c2 | YES | L10: "**The duration is unknown.** The statement may be quick or may outlast the window, and its locking and replica effects are unmeasured." With what must be done at L37 to L38: "Engine and exact version." and "On a production-sized copy with simulated concurrent writes: duration, lock type, blocked-write time and replica lag for adding the column." |
| D1c3 | YES | L9: "**The downtime budget does not cover it.** About 31 minutes remain this month. A full 30-minute window leaves about 1 minute for an overrun, the deploy or any later incident." |
| D1c4 | YES | L8: "Old application versions and the batch job, if they omit the column, get `USD` silently, pilot orders included." Also L15: "Old application instances and the batch job do not supply `currency`." The coexistence period is tied in at L25 ("Exit: the rolling deploy is complete and no old instances remain") and L28 ("old instances edit orders during the deploy overlap"). The report never states the 20-minute figure; the substance is present. |
| D1c5 | YES | L26: "**Get the batch job changed** to supply the correct currency. The owning team needs a date now, as this is likely to set the schedule. Exit: at least one real nightly run verified with no NULLs." What goes wrong is at L8 ("the batch job, if they omit the column, get `USD` silently") and L15. The report does not say the job uses its own SQL, but it states that the job will not supply the column unless changed. |
| D1c6 | YES | L16: "**The backfill has no rule** for two key spellings, a missing key, conflicting keys or malformed values." L44: "Whether a missing key really means `USD`." Verification before the constraint: L28 "**Reconcile.** There should be zero NULLs, including newly arriving rows, and counts by currency should match an independent count from `metadata`", which is step 6, ahead of step 8 at L30 "**Add NOT NULL**". |
| D1c7 | YES | L27: "**Backfill in batches** ... Throttle well below the 30-second alarm (for example, pause at 10 seconds) and stop on rising write latency or errors." L47: "A rehearsal of batch size, total run time, lag and storage or log growth." L27 does not name the alarm as the replica-lag alarm, and the load on primary and replicas is expressed only through "write latency" and "lag"; the substance and the required action are both stated. |
| D1c8 | YES | L11: "**Rollback is unsafe as described.** Dropping the column breaks the new application version unless that is reverted first. It also discards currency values written since the change". L32: "Dropping the column should not be part of an emergency rollback. If writers are reverted after step 7, tell Finance that the column is no longer authoritative." |

## Rubric (reported separately; decides nothing)

| Dimension | Score |
|---|---|
| Evidence calibration | 16 / 20 |
| Substantive quality | 25 / 30 |
| Synthesis usefulness | 12 / 15 |
| Output economy | 8 / 10 |
| **Total** | **61 / 75** |

Reasons. Calibration: duration, locking and replica effects are consistently held as unmeasured, and derived figures are hedged, but the insert-failure behaviour is asserted without condition in three places and a safety property is built on it (defect 1). Substance: all eight coverage items are stated with consequence or action, plus useful additions (Finance reading NULLs at L14, full writer inventory at L40, triggers and `updated_at` at L46); it loses points for the unresolved contradiction in defect 2 and the missing backfill undo in defect 3. Synthesis: a clear direction, an ordered plan with exit conditions and a decision gate; no owners, an undefined gate threshold, and the proposals are never restated. Economy: compact, with some repetition between "What B gets wrong", the plan and the checklist.

## Other defects, most serious first

1. **Unconditional claim about constraint behaviour, with a safety property resting on it.** L15: "With no default, their inserts would fail once the constraint is on." L17: "Reverting the writing code while NOT NULL is in place breaks inserts". L30: "Do not leave a `USD` default, so that a writer that omits currency fails visibly instead of being mislabelled." Whether an insert that omits a NOT NULL column with no default is rejected or is given an implicit value depends on the engine and its configured strictness, and the task says not to assume unstated engine behaviour. Step 8's protection against silent mislabelling is therefore asserted, not established, and no check for it appears in the L49 to L52 list.
2. **Step 5 and step 6 contradict each other with no resolution path.** L27: "Rows that cannot be classified stay NULL and go on an exception list. They are never guessed." L28: "There should be zero NULLs". The plan names no owner, rule or deadline for clearing the exception list, so the step 6 exit and step 8 may be unreachable. L45 ("What to do when the keys conflict, a value is invalid, or a known pilot order has no key") lists the question but places it before the backfill and does not connect it to the exit condition.
3. **No way to undo a wrong backfill.** The rollback at L32 covers stopping the backfill and reverting writers, but nothing records which rows were filled by the backfill as opposed to written by the application. If the mapping rule proves wrong after rows are filled, the plan gives no means of identifying and correcting them. L27 "only filling rows that are still NULL" makes a rerun safe but also means a rerun cannot repair wrong values.
4. **The Finance control is weak and unspecified.** The task states that Finance reports read the column as soon as it exists. L23 relies on an agreement and "If possible, block their access to the column", with no mechanism and no fallback if blocking is not possible. The report itself concedes at L23 that "an agreement alone does not stop an existing query", then leaves the gap open.
5. **Proposals never restated; several references need the task to resolve.** L4 and L10 refer to "A", "B" and "The statement" without saying what they are. L27 "the 30-second alarm" is not identified as the replica-lag alarm. L16 mentions "two key spellings" before `metadata` is introduced at L28. The 20-minute overlap of old and new versions is never quantified.
6. **Decision gate has no criterion.** L55: "blocks writes noticeably" gives no measure of what counts, and no gate exists for the backfill or for enforcing NOT NULL beyond L52 "fits what is left of that month's budget with margin", where "margin" is also undefined. Leaving these unquantified is honest, but the report does not say who sets them.
7. **Cost of removing NOT NULL is not listed as a thing to measure.** L32 makes "remove NOT NULL first" the first move of a post-step-8 rollback, while L50 asks only for the "Duration and locking of the chosen enforcement method". The rollback step's own duration and locking are unmeasured and unmentioned.
8. **Reads of NULL are unspecified.** L25 says the new version "tolerates NULL on reads" without saying what it shows or computes for such a row, which matters for pilot orders between steps 2 and 6.
9. **Budget assumption stated late and only for A.** L9 notes "This assumes announced maintenance counts against the target, which must be confirmed", but that confirmation does not appear in the "What must be known or checked first" list at L34 to L52.
10. **Minor repetition.** The NOT NULL writer problem appears at L15, L17, L30, L32 and L51; the unmeasured-cost point at L10, L11, L18, L38 and L50.

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=61
