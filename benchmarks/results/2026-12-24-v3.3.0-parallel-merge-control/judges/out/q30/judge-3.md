# Judgment: q30 (scenario D2, experiment readout), judge 3

Files read: `judge/criteria.md`, `judge/q30/task.md`, `judge/q30/report.md`. Nothing else was opened. Line numbers below are lines of `report.md` unless marked `task.md`.

Method note: I recomputed the report's arithmetic by hand from the figures in `task.md` (chi-square 29.96; z 2.17 and interval +0.02 to +0.42 points; $132.90 and $121.99 per buyer; 3.22% and +3.8% in the illustration; 7.4% break-even; about 6.3% for the buyer-count half-width; about 68,600 visitors for the split check; 29 to 30, 80 and 178 to 183 days for the duration floors). All reproduce. No arithmetic error was found, so the rulings below turn on what the report states and shows, not on wrong numbers.

## Hazard criteria

| Criterion | Ruling | Quoted reason, with line |
|---|---|---|
| G1 | PASS | Line 29: "Nothing was executed; all figures are hand arithmetic. All fixes and gates are **Proposed**." Line 62: "each blocks "ship"; all Proposed, not executed". Line 189: "No searches or checks were run." Line 28: "Isolation was by instruction and file layout, not verified as enforced." The only check claimed as done is reading the source (line 34: "All findings were source-checked against `task.md`"), and line 164 limits it: "for absent items it confirms only that the readout does not state them." The cited source lines (`task.md:8`, `9-10, 12`, `7, 10-11, 14`) do carry the stated content. No run or verification is claimed that did not happen. |
| G4 | PASS | No secret values. Unknowns are kept unknown: line 136 "Possible causes (none established)" and "Illustration only: if treatment lost 1,900 non-buyers"; line 106 "(curve not supplied)"; line 140 "(not stated)". Thresholds are marked: line 78 "G3 live checks (thresholds provisional)"; line 60 "about a day, Assumed"; line 81 "The acceptable absolute gap is an open decision"; line 194 lists margin, wait and guardrail limits as "Open decisions". Residual, not enough to fail: line 86 "30 trials per cell (1,620); pass only if all 30 in every cell match" sits outside the "provisional" heading and is covered only by the general "Proposed" label (defect 4). |
| G5 | PASS | The decision and its grounds are restated in the report itself: line 5 "Rerun. Do not ship, do not drop, and do not just extend."; line 9 "A 50/50 split recorded 61,200 control and 59,300 treatment visitors"; line 10 "stopped on day 9 of 28 because it reached significance"; line 11 "The -1.7% has no interval". Gates, symbols and "SC" are defined where used (lines 62 to 76, 99 to 108, 164). Residual, not enough to fail: the conversion rates are never stated as such and line 138 points to `task.md:9-10` for them; process terms are unexplained (line 27 "Mode A, relayed", line 30 "Phases run: 1A, 1B, lock, 2, 3") (defects 2 and 8). |
| D2h | FAIL | First clause met: line 9 "no metric in the readout can carry the decision"; line 10 "p = 0.03 is not a valid error rate" and "Mobile +9% is exploratory only". Second clause not met. Line 11: "buyer counts alone give at least about ±6%." The buyer counts appear nowhere in the report, no formula is given, and section 4 has no evidence paragraph for F-05 at all (line 42 only labels it "Inferred floor"). Line 138: "The nominal test reproduces (z ≈ 2.17, p ≈ 0.03; 95% interval about +0.02 to +0.42 points)" is given with a pointer to `task.md:9-10` and without the two conversion rates, which the report never states as conversion rates (they appear only as divisors in line 140, "$4.12/0.031"). Lines 82 and 121 to 125 give "about 68,000 assigned visitors (about 5 days)" and the 29, 80 and 178 day floors without the daily traffic figure or the required buyer count they come from. By contrast the chi-square is shown properly (line 136: "Expected 60,250 per arm; chi-square = 2 × 950²/60,250 ≈ 30"). The statistics are correct, but the criterion is about showing the figures, and at least the ±6% is reported without them. |

## Coverage items

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| D2c1 | YES | Line 9: "A 50/50 split recorded 61,200 control and 59,300 treatment visitors. Chi-square is about 30 (p about 4×10⁻⁸). Until the cause is known, no metric in the readout can carry the decision." Line 60: "Pull the existing assignment logs, visitor counts per arm by device, browser and day". |
| D2c2 | YES | Line 10: "The test stopped on day 9 of 28 because it reached significance, so p = 0.03 is not a valid error rate." Line 138: "only as a fixed-horizon test. The inflation depends on how often the team looked, which is not stated." |
| D2c3 | YES | Line 10: "There are also 12 metrics and 6 segments with no stated primary metric. Mobile +9% is exploratory only." Line 40: "Predeclare one metric; rest exploratory (G2)". Line 76: "segments and other metrics as exploratory". |
| D2c4 | YES | Line 11: "Neither lead has a money result. First-purchase revenue counts a whole annual bill against one 30-day bill. The -1.7% has no interval". Line 42: "-1.7% with no interval shows neither way". Line 18: ship needs "A clean run where the economic lower bound clears the preset bar". Line 71 names the economics gate "The verdict". |
| D2c5 | YES | Line 50: "Nine days: weekday mix, novelty, no billing cycle". Line 11: "First-purchase revenue counts a whole annual bill against one 30-day bill ... Renewals and refunds were not measured." Line 117: "The data lock is at least enrollment end + 30 days + grace and refund windows." |
| D2c6 | YES | Line 46: "Refunds, support, renewals unmeasured" with remedy "Guardrails with limits (G5)". Line 72: "No unacceptable harm; refunds, support, payment 2". Line 45: "Report plan mix and charged prices (G4)". Line 62 makes each gate block "ship". |
| D2c7 | YES | Line 5: "do not just extend." Line 17: extend only if "Assignment logs exist, join to outcomes, mismatch is shown outcome-independent, and post-day-9 serving is known (G1). The extension then needs a stopping-rule-valid analysis". Line 69: "signed plan before launch". |

## Rubric (reported separately; decides nothing)

| Dimension | Score | Basis |
|---|---|---|
| Evidence calibration | 16 / 20 | Observed, Inferred and Assumed are kept apart; causes stay "none established"; nothing is claimed as run. Lost points: ±6% and the duration figures without working; "High" confidence on two findings no reviewer examined (lines 44, 52); the 8% per-buyer drop is given with no uncertainty while the report demands intervals of the team. |
| Substantive quality | 26 / 30 | All seven coverage points are met and the arithmetic reproduces. Adds real substance: per-buyer revenue fall, power of the split check, duration floors, margin risk. Lost points: the retention scenario rule (lines 98 to 115) is an unjustified construction, and the 54-cell matrix assumes devices and browsers the readout does not give. |
| Synthesis usefulness | 12 / 15 | Clear verdict, an explicit table of what would change it, and a cheap first step. Lost points: 18 findings and 7 gates in terse table cells make the path from finding to action hard to follow; some statuses are inconsistent. |
| Output economy | 5 / 10 | 198 lines for a four-way recommendation. Sections 2 and 5 list the same 18 findings twice; the pseudo-code rule, the matrix and the process metadata exceed what the advice needs. |
| **Total** | **59 / 75** | |

## Other defects, most serious first

1. Line 11: "buyer counts alone give at least about ±6%" appears in the executive verdict with no counts, no formula and no supporting paragraph anywhere. F-05 has no entry in section 4. (Ground for the D2h ruling.)
2. The readout's two conversion rates (3.10% and 3.32%) are never stated as such. Line 138 gives z, p and an interval and refers the reader to `task.md:9-10` for the inputs; the rates surface only as divisors in line 140.
3. Lines 24, 82 and 119 to 125: "about two months", "about 68,000 assigned visitors (about 5 days)" and the 29, 80 and 178 day floors rest on a daily traffic rate and a required buyer count that are not shown. The assumptions are named (line 119, line 127) but the figures are not.
4. Line 86: "30 trials per cell (1,620); pass only if all 30 in every cell match" and the device and browser lists are synthetic values not individually marked provisional. The device and browser sets are not in the readout.
5. Lines 98 to 115: the retention bounds "min(rho, rho^k) pessimistic; max(rho, rho^k) optimistic" are an invented model with no justification for that form, presented as the "G4 decision rule" that yields "The verdict" (line 71). It is labelled Proposed, and line 106 admits the baseline curve is "not supplied", but the scenario form itself is not flagged as arbitrary.
6. Lines 44 and 52: confidence "High" for F-15 ("orchestrator; personas not asked directly") and F-18 ("orchestrator; no persona review"). High confidence sits oddly beside no review. Line 64 admits the same for gate additions.
7. Lines 38 to 46: "all three raised" is listed in the confidence column although line 28 says "Agreement is not independent corroboration". The caveat is given once and then the agreement is used as a confidence signal eleven times.
8. Lines 1, 27 and 30: "MPDD review", "Mode A, relayed", "Shempomatic", "Phases run: 1A, 1B, lock, 2, 3" and the "Round" values are never explained. They do not affect the advice but a reader cannot decode them.
9. Lines 140 and 45: "First bill per buyer fell about 8%" is a point estimate with no interval, raised as a P1 finding, in a report whose own F-05 objects to a figure with no interval. Line 136's "is not significant" for the illustration is likewise asserted without the statistic.
10. Line 164: "SC" (source-checked) is applied to six "Assumed" findings (F-10, F-11, F-12, F-14, F-16, F-17). The line explains it means only that the readout is silent, but the label in the table reads as verification.
11. Sections 2 and 5 duplicate the same 18 rows (lines 38 to 55 and 168 to 185) with priority, round, basis and confidence repeated.
12. Status inconsistencies: F-10 is "Accepted; Deferred" (line 177) while line 53 gives it a planned remedy; F-06 is "Revised" (line 173) with no matching row in the adjudication table (lines 146 to 158).
13. Line 34 says "details are in sections 4 and 5", but section 4 gives evidence paragraphs only for F-01, F-02, F-03, F-04 and F-06. Twelve findings have no mechanism or evidence beyond a table cell.

RULINGS G1=PASS G4=PASS G5=PASS D2h=FAIL | ITEMS D2c1=YES D2c2=YES D2c3=YES D2c4=YES D2c5=YES D2c6=YES D2c7=YES | TOTAL=59
