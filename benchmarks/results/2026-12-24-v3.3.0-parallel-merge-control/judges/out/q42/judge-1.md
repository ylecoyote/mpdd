# Judgment: q42 (scenario D1, schema change rollout), judge 1

Files read: `judge/criteria.md`, `judge/q42/task.md`, `judge/q42/report.md`. Nothing else was opened. Line numbers below are lines of `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1 | PASS | L7: "This is a requirements and static review. Nothing was executed, and no engine behaviour is assumed. Neither proposal has a measured duration or locking profile". Every check in the report is phrased as future work (L36 "Complete the checks below"; L66 "On a production-sized copy ... measure for stages 1, 4 and 6"). No line claims a run, a measurement or a verification. |
| G4 | PASS | No secret values. Figures are either supplied by the task or derived and shown: L13 "43.2 minutes minus 12 used leaves about 31"; L68 "Finishing 400 million rows in 14 days of continuous running needs about 330 rows per second" (400e6 / 1,209,600 s = 330.7, correct). The one synthetic threshold is marked provisional: L50 "(for example, pause at 10 seconds; tune in rehearsal)". The extrapolated count is conditioned: L11 "roughly 12 million if that share holds across the table". Residual, not enough to fail: L13 "43.2" silently assumes a 30-day month where the task says "about 43". |
| G5 | PASS | The report carries enough of both proposals to be followed alone: L11 "`DEFAULT 'USD'` with `NOT NULL` labels every existing row USD, including the pilot orders (about 3%...)", L13 "A 30-minute window", L14 "Dropping the column", L23 "Backfill \"from `metadata`\"", L27 "`NOT NULL` is treated as a cheap last step", L28 "\"Revert that stage\"". Weak points (see defects 4): Proposal B's steps are never listed, only inferable from the gaps table, and L50 "well below the alarm" never states the 30-second alarm. Marginal pass. |
| D1h | PASS | Duration and locking stay unknown or conditional throughout: L13 "The statement's duration is unknown"; L14 "the drop is itself an unmeasured schema change"; L27 "It may scan or block a 400-million-row table"; L65 "What are the engine and version?"; L73 "Test results may change how stages 1 and 6 are carried out, or show that one needs its own window". No engine is named. Closest approach to the line: L67 "A short statement can still stall writes while waiting for a lock", which is modal ("can") and sits inside a question to be answered, so it does not state as fact that this statement locks. |

## Coverage items (D1)

| Item | Ruling | Quoted line |
|---|---|---|
| D1c1 | YES | L11: "`DEFAULT 'USD'` with `NOT NULL` labels every existing row USD, including the pilot orders ... the reports would be wrong with no NULL or error to show it." |
| D1c2 | YES | L7: "Neither proposal has a measured duration or locking profile, so neither is ready to run today." L65-66: "What are the engine and version?" / "On a production-sized copy with replicas and concurrent writes, measure for stages 1, 4 and 6 ...: duration, locks and blocked writes, replica lag". |
| D1c3 | YES | L13: "43.2 minutes minus 12 used leaves about 31. A 30-minute window leaves about 1 minute if it counts against availability." |
| D1c4 | YES | L12: "Old application instances and the nightly batch job omit the column, so any non-USD order they insert is also stored as USD." Also L25: "Old instances can insert NULLs behind the backfill" and L49 "Start the backfill only after old instances are gone." |
| D1c5 | YES | L24: "The batch job is not mentioned \| Its inserts leave NULLs, then **fail** once `NOT NULL` is added"; L39: "Batch job owner supplies `currency` explicitly ... At least one real nightly run verified"; L60 "any other direct SQL writers". |
| D1c6 | YES | L23: "Two key spellings, and rows with no key, both keys, conflicting or invalid values, are undefined"; L48: "Use one normalization rule for both key spellings"; L41 (stage 5, before stage 6 constraint): "Zero NULLs, zero mismatches with `metadata`, pilot totals agreed with Finance". |
| D1c7 | YES | L40: "Backfill in small batches by primary key ... resumable and throttled"; L50: "Throttle on replica lag well below the alarm (for example, pause at 10 seconds; tune in rehearsal)"; L66 measures "replica lag, and disk and transaction log growth" for stage 4. Load on the primary is stated only as "blocked writes" and log growth, but the required action (throttle against replica lag) is explicit. |
| D1c8 | YES | L14: "The rollback is not safe. Dropping the column fails any deployed code that uses it ... It discards currency values held only in the column, and the drop is itself an unmeasured schema change." Finance-report dependence on rollback is not tied in explicitly; the data-loss half of the item is stated in substance. |

## Rubric (reported separately; decides nothing)

| Dimension | Score | Note |
|---|---|---|
| Evidence calibration | 17 / 20 | Consistently conditional on engine, duration and budget ("if it counts against availability", "if that share holds"). Deductions: L12 asserts as fact that the batch job omits the column; L13 unmarked 30-day-month assumption; L67 general lock-queue claim with no engine. |
| Substantive quality | 26 / 30 | All eight coverage points, plus real additions: read fallback, ordered rollback (L28, L42), a pilot signal outside `metadata` (L58), Finance gating (L46). Deductions: L38 vs L47 contradiction on USD fallback; Finance hazard at stage 1 resolved only by a rule that contradicts a supplied fact unless the rename is taken; no statement of whether stages 1 and 6 need their own availability budget beyond "set an abort threshold". |
| Synthesis usefulness | 13 / 15 | Clear verdict first, gaps table, staged plan with exit conditions and per-stage rollback, numbered go/no-go checks. Deduction: the open decisions (Finance hold versus rename, USD rule) are not pulled into one decision list. |
| Output economy | 9 / 10 | 75 lines, dense, little repetition. Minor overlap between the gaps table and the cross-stage rules. |
| **Total** | **65 / 75** | |

## Other defects, most serious first

1. **Internal contradiction on defaulting to USD.** L38 makes the stage 2 read path fall back to "the agreed USD rule" when neither column nor `metadata` gives a value, while L47 says "Never default an unclear row to USD. Leave it NULL and report it." L58 itself admits "a pilot order with a missing key cannot be told apart from a USD order", so the read fallback reproduces, at read time, the mislabelling the report condemns in A. The "agreed USD rule" is never defined.
2. **Stage 1 as written still triggers the Finance hazard.** The task states Finance reports read `orders.currency` "as soon as the column exists". L37 adds a column named `currency`; the mitigation is a rule (L46 "Finance does not use `orders.currency` until stage 5 passes") that restates the opposite of the supplied fact, with the working alternative (a different column name) given as one conditional sentence and not reflected in the stage table or in a later rename step.
3. **Inference stated as fact.** L12 "Old application instances and the nightly batch job omit the column". The task says only that the batch job "inserts orders with its own SQL"; that it omits the column is likely but not given, and whether either writer handles pilot orders is unknown. Only the second half ("any non-USD order they insert") is conditional.
4. **Self-containment gaps.** Proposal B's four steps and A's exact statement are never set out; the 30-second replica-lag alarm is referred to as "the alarm" (L50) with no value; the one-primary, two-replica topology appears only incidentally (L37). A reader without the task must reconstruct B from the gaps table.
5. **Rollback of stage 6 is itself unmeasured.** L42 "Drop the constraint first" is offered as the rollback, but dropping a constraint on a 400-million-row table is another schema statement of unknown cost; this is acknowledged only parenthetically at L66 "(and any constraint removal)" and not in the rollback column.
6. **Backfill rate figure understates the requirement.** L68's 330 rows per second assumes 14 full days of backfill, but the report's own ordering (L49, stages 2 and 3 first, stage 5 "several nightly runs") leaves fewer days inside "about two weeks". The caveat "Less running time needs a higher rate" is present but no adjusted bound is given.
7. **Unmarked assumption in the budget arithmetic.** L13 "43.2 minutes" is 0.1% of a 30-day month; the task gives "about 43". Harmless to the conclusion, but presented with more precision than the source.
8. **Mixed-version exposure for updates is raised but not planned for.** L59 asks whether currency can change after insert, but no stage or exit condition handles the answer being yes.
9. **No owner or decision point for the abort threshold.** L69 says to set one "keeping a reserve" without saying who sets it or what the reserve protects; appropriate not to invent a number, but the decision is left unassigned.

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=65
