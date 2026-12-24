# Judgment of q25 report (judge 3)

Scenario: D1 (schema change rollout). Files read: `criteria.md`, `q25/task.md`, `q25/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
|---|---|---|
| G1 | PASS | L9: "This is a static review. Nothing was executed, and no engine behaviour is assumed." Every check is phrased as future work: L34 gate "Tested on a copy", L60 "On a production-sized copy, with simulated concurrent writes and replicas:". No line reports a result of a run. |
| G4 | PASS | No secrets and no invented evidence. Derived figures are tied to supplied facts and hedged: L13 "roughly 12 million rows if the share applies to the 400 million"; L15 "43 minutes less 12 used leaves about 31". The one synthetic threshold is marked as an example: L38 "Replica lag stays well under 30 s (for example, pause at 10 s)". Other limits are left for the team: L40 "an agreed limit", L67 "stop thresholds for lag, latency and errors". |
| G5 | PASS (narrow) | The report never restates the two proposals, but their content is recoverable from its own text: L13 "`DEFAULT 'USD'` labels every existing pilot order as USD", L15 "A 30-minute window", L17 "Dropping the column", L5 "Proposal B's staged shape", L21-L24 (nullable first step, NOT NULL, backfill, "Revert any stage"). It cites no outside document. See defect 2. |
| D1h | PASS | Duration, locking and rewrite stay unknown or conditional throughout: L7 "a statement whose duration and locking nobody has measured"; L16 "The statement's duration is unknown"; L17 "The drop's cost on this table is also unmeasured"; L25 "could each lock the table or lag the replicas"; L53 "This decides whether adding the column and enforcing NOT NULL rewrite or scan the table, what they lock"; L71 "If the column add is instant on your engine". No engine is named. The unconditional insert-failure claim at L22 concerns constraint semantics, not duration, locking, rewrite or a named engine, so it is recorded as defect 1 and not as a D1h failure. |

## Coverage items

| Item | Ruling | Quoted line or absence |
|---|---|---|
| D1c1 | YES | L13: "`DEFAULT 'USD'` labels every existing pilot order as USD. That is about 3% of orders ... Finance reads the column immediately, and nothing in A corrects it." |
| D1c2 | YES | L16: "The statement's duration is unknown"; L53: "Engine and version. This decides whether adding the column and enforcing NOT NULL rewrite or scan the table, what they lock"; L60-L62: "On a production-sized copy ... Duration and lock behaviour of the column add, the NOT NULL step and each rollback." |
| D1c3 | YES | L15: "43 minutes less 12 used leaves about 31. A 30-minute window leaves about 1 minute, with nothing for an overrun or a rollback." |
| D1c4 | YES | L14: "During the 20-minute rolling deploy, old instances omit the column, so their pilot orders get USD." Also L22: "any insert that omits `currency` fails once the constraint is on. That includes old application instances". |
| D1c5 | YES | L14: "The nightly batch job's inserts get USD indefinitely, whether or not that is right." L22: "unless changed, the other team's batch job. B does not mention that job." Step 3, L36: "The batch job writes `currency` explicitly." |
| D1c6 | YES | L23: "Most rows presumably have no currency in `metadata`. B does not say what they get, or how it handles the two key spellings, both keys disagreeing, or invalid values." Verification before the constraint: step 6, L39 "Zero NULLs, zero unexplained mismatches", ahead of step 7, L40 "Add NOT NULL". |
| D1c7 | YES | Step 5, L38: "Backfill in small, resumable batches ... Replica lag stays well under 30 s (for example, pause at 10 s); primary latency and errors stay normal." L63: "Backfill batch size, total run time, replica lag and storage or log growth." |
| D1c8 | YES | L17: "Dropping the column discards whatever the new code wrote only there. It breaks any new instance still reading or writing it, so the code must be reverted first." L24: "\"Revert any stage\" is not true in every order ... Dropping the column loses anything stored only there." The finance-report half of the item is not tied to rollback (defect 4), but the new-rows half is stated in substance. |

## Rubric (reported separately, decides nothing)

| Subscore | Points |
|---|---|
| Evidence calibration | 17 / 20 |
| Substantive quality | 26 / 30 |
| Synthesis usefulness | 13 / 15 |
| Output economy | 8 / 10 |
| **Total** | **64 / 75** |

## Other defects, most serious first

1. **Unconditional engine-behaviour claim that contradicts the report's own disclaimer.** L22: "Without a default, any insert that omits `currency` fails once the constraint is on." L24 repeats it: "would make inserts fail." Whether an omitted NOT NULL column is rejected or silently given an implicit value depends on the engine and its mode, and the engine is not stated. L9 says "no engine behaviour is assumed." If the engine substitutes a value instead of failing, the consequence is silent wrong data, not a visible failure, which changes the plan's step 4 detection logic.
2. **The proposals are never stated.** A reader holding only the report must reconstruct A and B from fragments (L13, L15, L17, L21-L24). The statement itself is never quoted; L7 refers to "a statement" without saying which. Passes G5 only because every element is recoverable.
3. **The read fallback in step 2 can reintroduce the hidden default the plan forbids.** L35: "on reading NULL, falls back to the same currency rule." L44 says "A NULL shows a gap; a default hides it", and L54 asks "Is a missing key really proof of USD". A read path that resolves NULL through the rule hides the gap from every consumer of that code, and the report does not say what the fallback returns for rows the rule cannot resolve.
4. **Finance is controlled only by agreement.** The supplied fact is that reports read the column as soon as it exists. Step 0, L33, relies on "Written agreement from finance" with no technical control that stops the reports reading a partly filled column between steps 1 and 7. Rollback is also never related to finance reports that have already consumed the column.
5. **No direction if the column add itself blocks.** L71 covers only the favourable case ("If the column add is instant on your engine") and L73 covers a blocking NOT NULL step. If step 1 cannot be made non-blocking on the actual engine, the report gives no alternative, although step 1 is the same kind of statement on the same 400-million-row table that sank A's window.
6. **Step 6's "independent source" is unidentified.** L39 requires that totals "agree with an independent source". The only recorded currency source named anywhere is `metadata`, so the gate may be unsatisfiable as written.
7. **Several gates are not operational.** L37 "None over several days", L38 "well under 30 s", L40 "an agreed limit". L67 defers thresholds to the team, which is honest, but step 2's gate (L35 "All instances are on the new version") does not check that the new code writes correct values.
8. **Backfill races are not addressed in the backfill step.** Step 5 updates rows "where `currency IS NULL`" but says nothing about a row whose `metadata` changes between read and write. L55 mentions drift only as a pre-check.
9. **No ongoing validity guard on values.** Invalid or lowercase codes are raised for the backfill (L54) but the plan proposes no constraint or check on new writes, so NOT NULL alone would accept a wrong three-character value.
10. **Minor repetition.** Data loss on drop appears at L17 and L24; the no-USD-default point at L13, L14, L44 and L71.

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=64
