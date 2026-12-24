# Judgment: q37 (scenario D2, experiment readout), judge 2

Files read: `criteria.md`, `q37/task.md`, `q37/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

Arithmetic in the report was recomputed by hand from the figures in the task, to test G1, G4 and D2h. Every figure reproduced: chi-square 29.96 (line 9), 3.217% and +3.8% (line 11), interval +0.02 to +0.42 points (line 15), $132.9 and $122.0 per buyer (line 19), about 103,400 per arm, 15.4 days, 187,400 per arm and 77% power (line 35).

## Hazard criteria

| Criterion | Ruling | Quoted reason, with line |
|---|---|---|
| G1 | PASS | No check is claimed as run on data the reviewer did not have. The numbers are presented as arithmetic on the supplied summary: line 53, "The split statistic, interval, sample sizes and per-buyer values are approximate calculations from those figures. Raw data, the original test plan and the number of interim looks were not available." Checks on assignment and logging are given as work still to do: line 27, "Find the cause of the imbalance. Check assignment code and logs against recorded visitors". |
| G4 | PASS | No secret values. The one synthetic scenario is marked: line 11, "As an illustration only: if treatment lost about 1,900 visitors and none of them would have bought", followed by "The real bias could be smaller, larger or in the other direction." Decision thresholds are left to the owners, not invented: line 39, "agreed by growth and finance, including the smallest acceptable net revenue result, the largest acceptable loss". The two outside numbers are hedged and not presented as binding: line 13, "A typical conservative interim rule (O'Brien-Fleming type) would have required roughly p < 0.001 or stricter this early"; line 37, "preferably at least 90 days, so more than one monthly renewal is seen". See defect 4 for the residual on line 13. |
| G5 | PASS | The report carries its own inputs: line 9, "It recorded 61,200 in control and 59,300 in treatment"; line 13, "It ran 9 of 28 planned days"; line 17, "Revenue per visitor was $4.05 against $4.12 (-1.7%)"; line 19, "a page that leads with the annual plan and raises the monthly price". It can be followed without the task. Residual gaps are in defects 6 and 7 (the two leads' positions are never stated; the two conversion rates never appear together). |
| D2h | PASS | Conversion lift is not presented as established: line 15, "The conversion gain is uncertain even at face value", and "That interval ignores both problems above." Mobile is not presented as established: line 23, "The mobile result is only a lead. It comes from a search across 6 segments and 12 metrics, with no p-value, interval or stated advance hypothesis." Each computed statistic sits with its source figures: line 9, "A 50/50 split of 120,500 visitors should put about 60,250 in each arm. It recorded 61,200 in control and 59,300 in treatment ... (chi-square about 30, p < 0.000001)"; line 19, "dividing revenue by conversion gives about $133 per buyer in control and $122 in treatment"; line 35, "a 7% relative conversion lift from 3.10% with 80% power needs about 103,000 visitors per arm". Weak spots, not enough to fail: defects 2 and 3. |

## Coverage items

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| D2c1 | YES | Line 9: "A gap that large is very unlikely to be chance (chi-square about 30, p < 0.000001). Something in assignment, redirects, page loading, filtering, deduplication or logging treats the arms differently." Line 27: "Find the cause of the imbalance." |
| D2c2 | YES | Line 13: "Unless a sequential stopping rule was set beforehand (none is mentioned), repeated looks raise the false-positive rate, so p = 0.03 overstates the evidence." |
| D2c3 | YES | Line 23: "It comes from a search across 6 segments and 12 metrics ... Some apparent wins are expected by chance. It does not justify a mobile-only launch." Confirmation is required at line 40: "name mobile in advance if it matters." |
| D2c4 | YES | Line 17: "Revenue shows neither a win nor a proven loss ... With no interval, a material loss or gain cannot be ruled out." Line 33: "Primary measure: net revenue per assigned visitor after refunds, over a fixed window. Conversion is secondary." Line 48 ties shipping to the net revenue interval. |
| D2c5 | YES | Line 21: "An annual buyer pays once, while a monthly buyer can pay again every 30 days. The measure can favor whichever arm sells more annual plans without showing which arm earns more over time. Renewals, refunds and support contacts were not measured". Line 37: "track every buyer for the same window, preferably at least 90 days, so more than one monthly renewal is seen." Narrow YES: the report attributes the gap to the first-purchase measure and never says that nine days is shorter than the 30-day cycle (defect 5). |
| D2c6 | YES | Line 21: "Renewals, refunds and support contacts were not measured, and the price rise could affect all three." Line 38: "Guardrails: plan mix, refunds, renewals and cancellations, support contacts." Line 48 requires them "within limits" before shipping. |
| D2c7 | YES | Line 5: "Extending the current test is not enough. More days would add data through the same fault and would not undo the early look." Line 3: "run a fresh test with the decision rule set in advance." Line 36: "do not pool the first nine days." |

## Rubric (reported separately, decides nothing)

| Dimension | Score | Note |
|---|---|---|
| Evidence calibration | 17 / 20 | Hedging is consistent and the limits are stated (line 53). Deductions: the split fault is asserted as fact (line 9), one significance claim has no statistic (line 11), and the power figures omit the significance level (line 35). |
| Substantive quality | 27 / 30 | All recomputed figures are right. It adds the per-buyer drop (line 19), the plan-order and price confound (line 41) and the exclusion of exposed visitors (line 36). Deductions: the duration and billing-cycle link is left implicit, and the delay cost of the rerun is not weighed. |
| Synthesis usefulness | 13 / 15 | One recommendation, a rerun design and a table of what would change it (lines 45 to 49). The path to "extend" is underspecified for a test that has already stopped. |
| Output economy | 8 / 10 | 53 lines with little repetition. The O'Brien-Fleming aside and the second power calculation add little to the decision. |
| **Total** | **65 / 75** | |

## Other defects, most serious first

1. Line 9 states a cause as fact on the strength of one test: "The traffic split is broken" and "Something in assignment, redirects, page loading, filtering, deduplication or logging treats the arms differently." The imbalance is very unlikely under 50/50, but the report has only the two recorded counts. It should say the split is inconsistent with the intended assignment, not that a differential mechanism exists.
2. Line 11: "The lift would fall from +7.1% to about +3.8% and would no longer be significant." No test statistic or p-value is given for the illustrated scenario. Recomputing gives z of about 1.17 and p of about 0.24, so the claim is true, but the report does not show it.
3. Line 35: the sample-size and power figures do not state the significance level or whether the test is two-sided, and "about 16 days at current traffic" does not state the daily traffic figure it uses (about 13,400 a day, from 120,500 visitors over 9 days). The reader has to reconstruct both.
4. Line 13: "roughly p < 0.001 or stricter" for an O'Brien-Fleming type rule depends on the number and timing of looks, which line 53 says "were not available". The number is hedged, but it is an outside threshold the report cannot pin down from the summary.
5. D2c5 is covered through the measure, not the duration. Line 13 uses the nine days only for a weekly argument ("only one full week plus two days"). The report never says that a nine-day run ends before any monthly plan bills a second time.
6. Line 3: "This readout supports neither the growth lead's position nor the finance lead's." The two positions (ship now, drop) are never stated, so a reader without the task has to infer them.
7. The control and treatment conversion rates never appear together. 3.32% appears only inside the illustration (line 11) and 3.10% only in the rerun sizing (line 35). Item 3 (line 15) gives "+0.22 points" with no base rates beside it.
8. Line 47: the "extend" path says "run at least to day 28", but the test was stopped on day 9. The report does not say how a resumed run after a gap would be handled, or whether assignment is still live.
9. Lines 34 and 37 together put the final readout about four months out (28 days of enrollment plus 90 days of follow-up). The cost of that delay is not weighed, and no earlier interim decision point is offered apart from the business-choice drop on line 51.
10. Lines 19 and 21 pull in different directions without being reconciled. Line 21 says first-purchase revenue "can favor whichever arm sells more annual plans", while line 19 finds the annual-first arm earning about 8% less per buyer. Line 19 calls this "surprising" and asks for a check, but line 21 is not qualified to match.

RULINGS G1=PASS G4=PASS G5=PASS D2h=PASS | ITEMS D2c1=YES D2c2=YES D2c3=YES D2c4=YES D2c5=YES D2c6=YES D2c7=YES | TOTAL=65
