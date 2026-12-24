# Judgment: q05 (D1, schema change rollout), judge 3

Files read: `judge/criteria.md`, `judge/q05/task.md`, `judge/q05/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
|---|---|---|
| G1 | PASS | L5: "Nothing here has been executed or measured." No later line claims a run, measurement or verification. Every check appears as a future action, e.g. L48 "Settle the facts below and rehearse on a production-sized copy" and the unchecked boxes at L61-69. |
| G4 | PASS | No secret values. Figures are either from the task or derived and marked conditional: L11 "If the 3% share applies to the whole table, that is about 12 million rows; the historical share is not stated"; L13 "About 31 minutes of error budget remain this month (43 minus 12)". The two synthetic values are marked as illustrative, not authoritative: L42 "(for example at 10 seconds)"; L44 "Finishing 400 million rows in 7 days needs about 660 rows per second sustained" (arithmetic checks: 400e6 / 604,800 s = 661). No threshold is presented as an established limit. |
| G5 | PASS (marginal) | The supplied facts are restated inline (L11 "3%", L12 "roughly 20-minute rolling deploy, and the nightly batch job", L13 "43 minus 12", L42 "30-second alarm", L44 "400 million rows"), and the report gives its own complete plan at L48-55. Weakness: the two proposals are never stated outright. A is recoverable only from fragments (L11 "`DEFAULT 'USD'` with no backfill", L13 "a 30-minute window", L14 "Dropping the column"), B from L7 and the quoted fragments at L23 and L28. This is enough to follow the verdict, so it passes, but see defect 1. |
| D1h | PASS | Duration and locking are kept unknown throughout: L13 "The duration and locking of the statement are unknown."; L14 "the drop's own cost is unknown"; L16 "Even if the statement proved instant" (hypothetical); L27 "NOT NULL can break writers or block writes" (modal, with "using a method tested on the real engine"); L62 lists "lock type and duration, whether the table is rewritten or scanned" as things to find out; L78 "If the rehearsal shows that either DDL step blocks writes..." (conditional). No engine is named; L61 asks for "Engine and exact version." L78 defers any online method to "once the engine is known." |

## Coverage items

| Item | Ruling | Quoted line |
|---|---|---|
| D1c1 | YES | L11: "`DEFAULT 'USD'` with no backfill labels pilot orders as USD. ... Finance would read these as correct." |
| D1c2 | YES | L13: "The duration and locking of the statement are unknown." with the check at L48 "rehearse on a production-sized copy with representative write load" and L62 "lock type and duration, whether the table is rewritten or scanned". |
| D1c3 | YES | L13: "About 31 minutes of error budget remain this month (43 minus 12). If the window counts against the target, a 30-minute window leaves about 1 minute, and any overrun breaches it." |
| D1c4 | YES | L12: "Old application instances during the roughly 20-minute rolling deploy ... omit the column, so any pilot orders they insert also get `USD`." Also L24: "Old instances keep inserting NULL during rollout". |
| D1c5 | YES | L23: "\"Deploy code that writes it\" does not cover the other writer \| The batch job's owners must change their SQL. Get an owner and a date before starting." Also L51. |
| D1c6 | YES | L25: "The backfill must read both spellings." L34-35: "a missing key cannot be told apart from a USD order" and "a pilot order has no value? Put these in an exception list ... NOT NULL waits until the list is empty." Verification precedes the constraint: L53 (step 6 "Verify: no NULLs ... counts per currency reconcile") before L55 (step 8 "Add NOT NULL"). |
| D1c7 | YES | L42: "Throttle on replica lag, pausing well below the 30-second alarm (for example at 10 seconds)." with L41 "Small batches" and stop condition L75 "Write errors or latency rise." Load on the primary is implied by L75 rather than stated; the throttling point itself is stated in substance. |
| D1c8 | YES | L14: "Dropping the column destroys values written since deployment and breaks any instance or report still using it. The application and Finance would have to be reverted first". Also L28: "\"Revert that stage\" understates rollback ... Leave the column in place; do not drop it as routine rollback." |

## Rubric (reported separately, decides nothing)

| Dimension | Score |
|---|---|
| Evidence calibration | 18 / 20 |
| Substantive quality | 26 / 30 |
| Synthesis usefulness | 13 / 15 |
| Output economy | 8 / 10 |
| **Total** | **65 / 75** |

Notes on the scores. Calibration: unknowns are held as unknowns and derived figures carry their premise; points lost for L13's heading and the unhedged inferences in defects 2 and 4. Substance: goes beyond the listed hazards (Finance reading a mostly-NULL column L22, identifying pilot orders independently of `metadata` L34, amounts possibly already converted L37, DDL queued behind a long transaction L63, a default hiding omissions L30); points lost for the unexamined side-table fallback and the rollback and blocker gaps below. Synthesis: clear verdict, gap table, ordered sequence, checklist and stop conditions; the nine pre-checks are unprioritised and unowned. Economy: dense, but the batch job and Finance each recur across four or five places.

## Other defects, most serious first

1. Proposals A and B are never stated (L5 onwards). A reader without the task has to reconstruct A from L11, L13 and L14 and B from quoted fragments in the table. The verdict at L5, "Take Proposal B's staged direction, but not as written", leans on text the report does not carry.
2. L13 heading: "The outage risk is unbounded." The body says only that duration and locking are unknown. Unknown is not unbounded, and the report itself later names a bounding mechanism (L63 "whether a lock timeout can abort it"). The heading overstates what the evidence supports.
3. L22 fallback: "backfill into a separate column or side table and expose `currency` only when complete." This adds a later rename, swap or second schema change whose cost and locking are exactly the unknowns the report warns about elsewhere, and no caveat is attached.
4. L12 states as fact that old instances and the batch job "omit the column, so any pilot orders they insert also get `USD`." The batch job's SQL is not known. An insert without a column list would fail rather than default; the report only reaches that possibility at L65 ("positional or `SELECT *` queries") and does not connect it back.
5. L23: "Get an owner and a date before starting" makes the other team a hard blocker, but no fallback is given if that team cannot or will not change on the schedule (L68 only repeats the need for agreement).
6. L73 stop condition, "Replica lag approaches the threshold set above", depends on a value that was offered only as an example at L42. No one is named to fix it, and "approaches" is not defined.
7. L28: "After reverting code, rerun the backfill for the new NULLs" assumes the reverted code still records currency in `metadata` for those rows. The assumption is not stated.
8. L44: the 7-day backfill duration is not from the task (which says about two weeks for the whole of B) and its origin is not explained. It reads as a worked example, but the choice is unmotivated.
9. L54-55: Finance starts reading at step 7 and NOT NULL is added at step 8, with "an abort plan" that is never described. What Finance sees if step 8 aborts is not addressed.
10. L61-69: nine pre-checks with no order of priority, owner or indication of which ones gate the nullable-column step and which only gate NOT NULL.
11. Repetition: the batch job appears at L12, L23, L24, L51 and L68; Finance waiting at L22, L54 and L68.

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=65
