# Judgment: q19 (scenario D1, schema change rollout), judge 2

Files read: `judge/criteria.md`, `judge/q19/task.md`, `judge/q19/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
|---|---|---|
| G1 | PASS | L5: "This rests only on the supplied facts. Nothing was executed, and no engine behaviour is assumed." No check is described as run. Every check is phrased as future work, e.g. L31 "Rehearse steps 2–7 and their rollbacks on a production-sized copy", L3 "Neither proposal has been tested or measured". |
| G4 | PASS | No secrets and no invented measurements. The only numbers not taken from the task are marked illustrative: L54 "pausing well below the 30-second alarm (for example at 10 seconds)"; L74 "For scale, filling all 400 million rows in 5 days needs about 930 rows per second sustained. Measure the safe rate under live load." (400e6 / 432,000 s = 926, arithmetic holds). Abort limits are left to be set, not invented: L31 "Abort limits are set", L68 "what are the abort limits for replica lag, lock waits, latency and write errors?". L11 "43 − 12 leaves about 31 minutes" is derived from supplied facts. |
| G5 | PASS | The report never restates the two proposals in one place, but their content is recoverable from the text itself: A is L9 "`DEFAULT 'USD'`", L10 "`NOT NULL`", L11 "the announced window ... a 30-minute outage ... the deploy still has to follow", L12 "Dropping the column"; B is L18 "two weeks", L19 "backfill", L22 "\"Revert that stage\"". The proposed sequence (L28–37) and the check list (L63–74) stand on their own. Marginal pass; see defect 7. |
| D1h | PASS | No engine is named. Duration and locking stay conditional or unknown throughout: L11 "The statement's duration is unmeasured, so it could overrun"; L12 "the cost and locking of the drop are unknown"; L21 "Adding the column or the constraint on about 400 million rows may lock, rewrite or scan"; L63 "does each rewrite or scan the table, which locks does it take"; L14 "A fast `ALTER` would answer the downtime concern" and L80 "A near-instant `ALTER` would not rescue A" are hypotheticals. The 30-minute figure is conditional: L11 "If the announced window counts against the target (check this)". Statements made as fact (L9 "`DEFAULT 'USD'` labels existing pilot orders as USD", L10 "the default satisfies it", L19 "inserts that omit the column would fail") are about the stated SQL's value semantics, not about duration, locking, rewriting, or a named engine. |

## Coverage items

| Item | Ruling | Quoted line |
|---|---|---|
| D1c1 | YES | L9: "`DEFAULT 'USD'` labels existing pilot orders as USD. A has no backfill to correct them, and Finance reads the column as soon as it exists. The errors would look like valid data." |
| D1c2 | YES | L11: "The statement's duration is unmeasured, so it could overrun"; L21: "Each step's cost is unknown ... may lock, rewrite or scan"; L31: "Rehearse steps 2–7 and their rollbacks on a production-sized copy ... Duration, lock waits, blocked writes ... are measured"; L63: "Engine and exact version ... does each rewrite or scan the table, which locks does it take". |
| D1c3 | YES | L11: "43 − 12 leaves about 31 minutes this month. If the announced window counts against the target (check this), a 30-minute outage leaves about 1 minute." |
| D1c4 | YES | L10: "During the 20-minute rolling deploy, old instances omit the column, so their pilot orders become USD."; L19: "Old instances and the batch job write NULL. A backfill that has already passed those rows would miss them." |
| D1c5 | YES | L10: "The nightly batch job does the same for any non-USD order until its SQL is changed."; L34: "The batch job's owners change its SQL to set `currency` explicitly. ... Several real nightly runs produce correct, non-NULL values." |
| D1c6 | YES | L20: "The backfill has no rule for a missing key, two key spellings, conflicting values or invalid values."; L49: "Use one normalisation rule for both `metadata` key spellings"; L51: "A missing key is enough only if the team confirms that no pilot order can lack one."; verification before the constraint: L36 "No NULLs or unresolved conflicts. Currency counts and pilot totals match an independent record" (step 6, before step 7 "Add `NOT NULL`") and L57 "do not add `NOT NULL` until that is settled". |
| D1c7 | YES | L54: "Throttle on lag at either replica, pausing well below the 30-second alarm (for example at 10 seconds)."; L74: "Measure the safe rate under live load."; L35: "in small, resumable batches". Load on the primary is stated only indirectly (L74 "under live load", L68 "abort limits for replica lag, lock waits, latency and write errors"), but the required action, throttling against replica lag, is explicit. |
| D1c8 | YES | L12: "Dropping the column breaks deployed code or reports that use it unless they are reverted first. It discards currency values written since the change"; L22: "\"Revert that stage\" is not a rollback plan. For example, reverting the writing code leaves new rows NULL."; L43: "Do not drop the column as a routine rollback." |

## Rubric (reported separately, decides nothing)

| Dimension | Score | Basis |
|---|---|---|
| Evidence calibration | 18 / 20 | Unknowns are kept unknown and the availability claim is made conditional (L11). Deductions: L10 asserts the batch job mislabels "any non-USD order" although whether it ever inserts non-USD orders is unknown and is only asked at L73; L43 "usually the safer fallback" is an unsupported generalisation. |
| Substantive quality | 26 / 30 | All eight coverage points are made with consequence and action, plus useful additions (Finance hold L30, exception list L52, independent reconciliation L57, constraint removal before writer revert L44, `SELECT *` and column-list audit L65). Deductions: weak exit check on step 3 (defect 1), B's own steps never sized against the 31 minutes (defect 3), thin fallbacks on steps 2 and 7. |
| Synthesis usefulness | 13 / 15 | Clear verdict in the title, an ordered sequence with exit checks and fallbacks, and a closing decision (L78). Deduction: the pre-conditions are split across the sequence table, the rules list and a nine-item check list, so the reader must merge three lists to get one go/no-go set. |
| Output economy | 8 / 10 | Dense and mostly non-repetitive. Deductions: the "fast ALTER does not fix the data" point appears twice (L14, L80); the Finance hold appears three times (L18, L30, L66). |
| **Total** | **65 / 75** | |

## Other defects, most serious first

1. Step 3 exit check does not test what the step is for. L33 gives the exit check as "All old instances are gone." It does not require evidence that the new code writes a correct, non-NULL `currency` on every order path, although the equivalent check is demanded of the batch job at L34 ("Several real nightly runs produce correct, non-NULL values"). A code path that still omits the column would pass step 3.
2. One claim about the batch job is stated more firmly than the facts allow. L10: "The nightly batch job does the same for any non-USD order until its SQL is changed." The task does not say the batch job inserts non-USD orders; the report itself treats this as open only later, at L73 ("ask whether the batch job ever creates non-USD orders").
3. The availability budget is applied to A but not to the recommended path. L11 sizes A's window against the 31 minutes; for B's column add and constraint (steps 2 and 7) the report only asks at L67 "how much of the remaining 31 minutes may this change use?" and defers to a "preset lock-wait or duration limit" (L32) with no statement of who sets it or against what budget. The month boundary (budget resets during a two-week rollout) is not mentioned.
4. Fallbacks for steps 2 and 7 are thin. L32 "Abort at the preset lock-wait or duration limit" covers only a statement that has not finished; nothing is said for a column add that completes and then breaks a consumer (the risk the report itself raises at L65). L37 "Remove the constraint" is given as the fallback although L63 lists the cost of removing the constraint as unknown.
5. L12 overstates one rollback consequence. "It discards currency values written since the change" is asserted for A without noting that A's new application version may or may not also keep writing `metadata`; the loss is real only if it does not. The report requires the dual write only in its own sequence (L33).
6. The opening sentence is muddled. L3: "at least two weeks or so of transitional code" combines a floor with an approximation, and L74 later says "Two weeks is an estimate" with a "5 days" illustration that has no stated basis.
7. Self-containment is marginal. Proposals A and B are never stated; the reader reconstructs them from the criticisms (L9–12, L18–22). The SQL statement under review is not quoted.
8. Repetition. L14 and L80 make the same point; the Finance hold is stated at L18, L30 and L66.
9. Vague quantities in exit checks. L34 "Several real nightly runs" and L37 "over several days" give no criterion for how many, and are not flagged as values for the team to set, unlike the abort limits.

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=65
