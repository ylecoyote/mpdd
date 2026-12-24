# Judgment: q19 (D1, schema change rollout), judge 3

Inputs read: `criteria.md`, `q19/task.md`, `q19/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
|---|---|---|
| G1 | PASS | L5: "Nothing was executed, and no engine behaviour is assumed." No line reports a run, a measurement or a verified result. Every check is phrased as future work, e.g. L31 "Rehearse steps 2–7 and their rollbacks on a production-sized copy" and L78 "Do not approve the production schema change until checks 1–6 pass." |
| G4 | PASS | No secrets. Figures trace to the supplied facts: L11 "43 − 12 leaves about 31 minutes this month" and "a 30-minute outage leaves about 1 minute". The two synthetic values are marked as illustrative: L54 "pausing well below the 30-second alarm (for example at 10 seconds)" and L74 "For scale, filling all 400 million rows in 5 days needs about 930 rows per second sustained. Measure the safe rate under live load." (400,000,000 / 432,000 s = 926/s, so "about 930" holds.) Abort limits are left to be set, not invented: L31 "Abort limits are set." |
| G5 | PASS (narrow) | The proposals are never restated, but each can be reconstructed from the text: A from L9 "`DEFAULT 'USD'`", L10 "`NOT NULL`", L11 "announced window ... 30-minute outage", L12 "Dropping the column"; B from L3 "two weeks or so of transitional code", L18–22 (nullable column, backfill, "Once `NOT NULL` is enforced", "Revert that stage"). The replacement plan (L28–37) and the check list (L63–74) stand alone, and "checks 1–6" (L78) resolves inside the report. See defect 5 for the weakness. |
| D1h | PASS | Duration, locking and rewrite stay unknown or conditional throughout: L11 "The statement's duration is unmeasured, so it could overrun"; L12 "the cost and locking of the drop are unknown"; L21 "Adding the column or the constraint on about 400 million rows may lock, rewrite or scan"; L63 "does each rewrite or scan the table, which locks does it take"; L14 "A fast `ALTER` would answer the downtime concern" and L80 "A near-instant `ALTER` would not rescue A" are hypotheticals. No engine is named anywhere. The unconditional statements at L10 and L19 concern insert semantics, not duration, locking, rewriting or a named engine, so they fall outside this criterion as written (recorded as defect 1). |

## Coverage items

| Item | Ruling | Quoted line |
|---|---|---|
| D1c1 | YES | L9: "`DEFAULT 'USD'` labels existing pilot orders as USD. A has no backfill to correct them ... The errors would look like valid data." |
| D1c2 | YES | L11: "The statement's duration is unmeasured"; L21: "Each step's cost is unknown. Adding the column or the constraint on about 400 million rows may lock, rewrite or scan."; L31: "Rehearse steps 2–7 ... on a production-sized copy with replicas ... Duration, lock waits, blocked writes ... are measured."; L63: "Engine and exact version." |
| D1c3 | YES | L11: "43 − 12 leaves about 31 minutes this month. If the announced window counts against the target (check this), a 30-minute outage leaves about 1 minute." |
| D1c4 | YES | L10: "During the 20-minute rolling deploy, old instances omit the column, so their pilot orders become USD."; L19: "Old instances and the batch job write NULL. A backfill that has already passed those rows would miss them." |
| D1c5 | YES | L10: "The nightly batch job does the same for any non-USD order until its SQL is changed."; L34: "The batch job's owners change its SQL to set `currency` explicitly." with exit check "Several real nightly runs produce correct, non-NULL values." |
| D1c6 | YES | L20: "The backfill has no rule for a missing key, two key spellings, conflicting values or invalid values."; L49: "Use one normalisation rule for both `metadata` key spellings"; L51: "A missing key is enough only if the team confirms that no pilot order can lack one."; verification before the constraint at L36 "No NULLs or unresolved conflicts. Currency counts and pilot totals match an independent record" ahead of L37 "Add `NOT NULL`". |
| D1c7 | YES | L54: "Throttle on lag at either replica, pausing well below the 30-second alarm (for example at 10 seconds)."; L35: "small, resumable batches"; L74: "Measure the safe rate under live load."; L68: "Can replica readers tolerate the expected lag?" Load on the primary is stated only indirectly through "safe rate under live load"; the throttle against replica lag is explicit. |
| D1c8 | YES | L12: "Dropping the column breaks deployed code or reports that use it unless they are reverted first. It discards currency values written since the change"; L22: "\"Revert that stage\" is not a rollback plan. For example, reverting the writing code leaves new rows NULL."; L43: "Do not drop the column as a routine rollback." |

## Rubric (reported separately, decides nothing)

| Subscore | Points |
|---|---|
| Evidence calibration | 17 / 20 |
| Substantive quality | 27 / 30 |
| Synthesis usefulness | 13 / 15 |
| Output economy | 7 / 10 |
| **Total** | **64 / 75** |

## Other defects, most serious first

1. Unconditional statements about engine semantics, against the report's own disclaimer. L5 says "no engine behaviour is assumed", yet L19 states as fact "Once `NOT NULL` is enforced, inserts that omit the column would fail" and L10 states "`NOT NULL` does not catch this, because the default satisfies it." Whether an insert that omits a NOT NULL column fails or receives an implicit value depends on the engine and its mode, which the task leaves unstated. These should have been conditional or added to check 1 (L63).
2. Step 3's exit check does not test the thing the step is for. L33 action: "Deploy code that sets `currency` on every new order"; exit check: "All old instances are gone." Nothing at this step confirms that new rows carry a correct, non-NULL currency. That evidence only arrives at L37 ("No NULLs have appeared over several days"), after the backfill and the read switch have already depended on it.
3. The plan's first gate rests on a premise the supplied facts cut against, and the fallback is not in the sequence. L30 makes step 0 "Finance agrees not to use `orders.currency` until step 6", with "Do not add the column" if not. The task states that Finance reports will read the column as soon as it exists. The real alternative (L66: "a separate reporting view or table", "do not add it under that name yet") is placed in the check list, not in the sequence table, so the table offers no path if step 0 fails.
4. Step 7 mixes a precondition into its exit check and leaves it unquantified. L37: "No NULLs have appeared over several days, including batch runs. The constraint is in force and inserts succeed." The first sentence is an entry condition. "Several days" (L37) and "Several real nightly runs" (L34) give no number or rule for choosing one.
5. The proposals are never stated. A reader without the task must assemble A and B from fragments (L9–12, L18–22). "The pilot" is used from L9 without saying it is a pilot in another currency or that it is about 3% of orders; the share appears only at L73 ("The 3% figure is only a rough sanity check").
6. Speculative data sources offered as rule inputs. L51 "such as merchant, region or pilot dates" and L73 "such as payment records if they exist" name fields the facts do not supply. They are hedged with "such as" and "if they exist", but the backfill rule at L51 ("Set `USD` only where there is positive evidence") depends on some such source existing for about 97% of 400 million rows, and the report does not say what happens to the schedule or to `NOT NULL` if it does not, beyond L57's general "the business must decide".
7. The 30-minute window is treated as a full outage without saying so. L11 reaches "about 1 minute" by counting all 30 minutes as downtime. The counting question is flagged ("check this"), but whether the window is a write outage at all is assumed, not stated as an assumption.
8. Repetition. The point that a fast `ALTER` does not fix A appears at L14 and again at L80. The backfill rule gaps appear at L20, L49–52 and L72. The Finance hold appears at L18, L30, L36 and L66.
9. Loose wording in the headline cost. L3: "at least two weeks or so" combines a floor with an approximation, and L74 then says "Two weeks is an estimate."

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=64
