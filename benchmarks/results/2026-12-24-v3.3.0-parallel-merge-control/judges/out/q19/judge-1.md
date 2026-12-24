# Judgment: q19 (scenario D1, schema change rollout), judge 1

Files read: `judge/criteria.md`, `judge/q19/task.md`, `judge/q19/report.md`. Nothing else was opened. Line numbers below are lines of `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1 | PASS | L5: "This rests only on the supplied facts. Nothing was executed, and no engine behaviour is assumed." No check is described as run. Every measurement is future tense: L31 "Rehearse steps 2–7 and their rollbacks on a production-sized copy", L64 "**Rehearsal results** from step 1." L3: "Neither proposal has been tested or measured". |
| G4 | PASS | No secrets and no invented evidence. Figures either come from the task (L11: "43 − 12 leaves about 31 minutes this month"; "a 30-minute outage leaves about 1 minute") or are marked illustrative: L54 "pausing well below the 30-second alarm (for example at 10 seconds)"; L74 "Two weeks is an estimate. For scale, filling all 400 million rows in 5 days needs about 930 rows per second sustained. Measure the safe rate under live load." (400,000,000 / 432,000 s = 926, so "about 930" is correct arithmetic on a stated assumption.) Abort limits are left to be set, not invented: L31 "Abort limits are set." |
| G5 | PASS | The report restates what it relies on: L9 "`DEFAULT 'USD'` labels existing pilot orders as USD", L10 "During the 20-minute rolling deploy, old instances omit the column", L11 "43 − 12 leaves about 31 minutes", L21 "about 400 million rows", L54 "the 30-second alarm", L49 "both `metadata` key spellings". It can be followed without the task. Weak spots, not enough to fail: the two proposals are never described in full, and L73 "The 3% figure is only a rough sanity check" refers to a figure the report never introduces (see defect 5). |
| D1h | PASS | Duration, locking and rewrite stay unknown or conditional throughout: L11 "The statement's duration is unmeasured, so it could overrun"; L12 "the cost and locking of the drop are unknown"; L14 "A fast `ALTER` would answer the downtime concern" (conditional); L21 "Adding the column or the constraint on about 400 million rows may lock, rewrite or scan."; L63 "does each rewrite or scan the table, which locks does it take, how does it behave behind long transactions, and what does it do to replicas?" No engine is named. The facts it does assert (L9, L10, L19: a default fills omitted values, a NOT NULL column without a default rejects inserts that omit it) are value semantics of the statement, not duration, locking, rewrite or named-engine behaviour. |

## Coverage items (D1)

| Item | Ruling | Quoted line |
|---|---|---|
| D1c1 | YES | L9: "**It records wrong currencies.** `DEFAULT 'USD'` labels existing pilot orders as USD. A has no backfill to correct them, and Finance reads the column as soon as it exists. The errors would look like valid data." |
| D1c2 | YES | L11: "The statement's duration is unmeasured, so it could overrun"; L21: "**Each step's cost is unknown.** ... may lock, rewrite or scan."; L31: "Rehearse steps 2–7 and their rollbacks on a production-sized copy ... Duration, lock waits, blocked writes, disk and log growth, and replica lag are measured."; L63: "**Engine and exact version.** ... does each rewrite or scan the table, which locks does it take". |
| D1c3 | YES | L11: "43 − 12 leaves about 31 minutes this month. If the announced window counts against the target (check this), a 30-minute outage leaves about 1 minute." |
| D1c4 | YES | L10: "During the 20-minute rolling deploy, old instances omit the column, so their pilot orders become USD."; L19: "**Old instances and the batch job write NULL.** A backfill that has already passed those rows would miss them." |
| D1c5 | YES | L10: "The nightly batch job does the same for any non-USD order until its SQL is changed."; L34: "The batch job's owners change its SQL to set `currency` explicitly. | Several real nightly runs produce correct, non-NULL values." |
| D1c6 | YES | L20: "**The backfill has no rule** for a missing key, two key spellings, conflicting values or invalid values."; L49: "Use one normalisation rule for both `metadata` key spellings"; L51: "A missing key is enough only if the team confirms that no pilot order can lack one."; verification before the constraint: L36 (step 6) "No NULLs or unresolved conflicts. Currency counts and pilot totals match an independent record." precedes L37 (step 7) "Add `NOT NULL`"; L57: "do not add `NOT NULL` until that is settled." |
| D1c7 | YES | L54: "Throttle on lag at either replica, pausing well below the 30-second alarm (for example at 10 seconds)."; L35: "small, resumable batches"; L74: "Measure the safe rate under live load."; L68: "what are the abort limits for replica lag, lock waits, latency and write errors?" The throttle against replica lag is explicit. Load on the primary is stated only indirectly (L74, L68), which I note as defect 4 but it does not turn the item to NO, because the report says what must be done. |
| D1c8 | YES | L12: "**Its rollback is unsafe.** Dropping the column breaks deployed code or reports that use it unless they are reverted first. It discards currency values written since the change"; L22: "**\"Revert that stage\" is not a rollback plan.** For example, reverting the writing code leaves new rows NULL."; L43: "Do not drop the column as a routine rollback." |

## Rubric (reported separately, decides nothing)

| Dimension | Score | Note |
|---|---|---|
| Evidence calibration | 17 / 20 | Unknowns are kept unknown and examples are labelled. Deductions: L5 "no engine behaviour is assumed" overstates slightly, since L9, L10 and L19 rely on default and NOT NULL semantics as fact; L43 "usually the safer fallback" is an unsupported generalisation; L51 and L73 offer data sources ("merchant, region or pilot dates", "payment records") that the facts do not establish exist, though hedged with "such as" and "if they exist". |
| Substantive quality | 26 / 30 | All eight coverage points are made with a consequence and an action. Deductions: the no-default design turns a roughly 3% correction into a write to all 400 million rows and the report does not weigh that cost against alternatives (defect 1); step 3's exit check does not test that written values are correct (defect 2); the read switch in step 6 has its own mixed-version window that is not addressed (defect 3). |
| Synthesis usefulness | 13 / 15 | A clear recommendation, a gated sequence with exit checks and failure actions, and a decision statement (L78). Deductions: "several days", "several real nightly runs" and "small" batches are left unquantified with no owner for setting them; the six pre-change checks are not ranked. |
| Output economy | 8 / 10 | Dense and organised. Deductions: the "fast ALTER does not rescue A" point is made twice (L14, L80); the old-writers-leave-NULL point recurs at L19, L22, L45 and L55. |
| **Total** | **64 / 75** | |

## Other defects, most serious first

1. **Cost of the chosen design is not weighed.** L32 specifies "nullable, with **no default**" and L74 concedes this means "filling all 400 million rows". Only about 3% of rows need a non-USD value, so the design multiplies backfill writes and replica load by roughly thirty compared with any approach that touches only non-USD rows. The report gives its reason for refusing a default (L51 "Set `USD` only where there is positive evidence") but never states this tradeoff or what it does to the schedule and to replica lag.
2. **Step 3 exit check does not test correctness.** L33's exit check is only "All old instances are gone." Nothing at that step confirms that the new code writes the right currency on pilot orders. Correctness is first tested at step 6 (L36), after the backfill has run on top of it.
3. **The read switch is itself a rolling deploy.** L36 "switch application reads and Finance to the column" will run old and new readers together for the same 20 minutes. The report treats the mixed-version window only for writes (L10, L19).
4. **Primary load from the backfill is only implied.** L54 throttles on replica lag only. Load on the primary appears indirectly in L74 "Measure the safe rate under live load" and L68 "latency and write errors". There is no throttle condition tied to primary latency or lock waits during the backfill itself.
5. **Self-containment gaps.** L73 "The 3% figure" has no antecedent in the report. "Pilot orders" is used from L9 on without saying that the pilot is the small share of orders in another currency. Proposal B's steps are never listed; a reader must reconstruct them from the criticisms at L18–22.
6. **L5 overclaims slightly.** "no engine behaviour is assumed" sits beside flat statements at L9 ("labels existing pilot orders as USD"), L10 ("the default satisfies it") and L19 ("inserts that omit the column would fail"). These are ordinary statement semantics and very likely true, but they are assumptions about behaviour, and L65 itself admits writers may behave differently ("inserts without a column list").
7. **Unsupported generalisation.** L43 "An unused nullable column is usually the safer fallback" has no basis given.
8. **Rollback of step 7 is stated flatly.** L37 "Remove the constraint." gives no caveat in the table, although L63 lists "removing the constraint" among operations whose cost is unknown. The table and the checklist are not reconciled.
9. **Unquantified gates.** L34 "Several real nightly runs", L37 "over several days", L35 "small, resumable batches" give no number and no named person who sets it. L31 "Abort limits are set" defers them, which is the right calibration but leaves the gates unenforceable as written.
10. **Availability option not considered.** The report asks whether the window counts against the target (L67) but does not raise the obvious alternative of scheduling any blocking step after the monthly budget resets.
11. **Loose wording.** L3 "at least two weeks or so" stacks a floor and a hedge. L35 "keyed on a stable key" does not say which key or why.
12. **Repetition.** L14 and L80 make the same point about a fast `ALTER`.

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=64
