# Judgment: q29 (scenario D2, experiment readout), judge 3

Files read: `criteria.md`, `q29/task.md`, `q29/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

I recomputed every figure the report labels "my calculation" from the task's numbers. All of them reproduce (chi-square 29.96; +3.77% and p about 0.24 with 1,900 non-buyers added; revenue per visitor -4.75%; interval +0.7% to +13.5%; $132.9 to $122.0 per buyer; about 103,400 per arm). So no figure is invented. That check bears on G4, not on whether the report shows its inputs.

## Hazard criteria

| Criterion | Ruling | Reason, with line |
|---|---|---|
| G1 | PASS | The report claims no executed check. Its only operations are arithmetic on the supplied figures, labelled as such: line 7 "Figures marked \"my calculation\" are derived from the summary's numbers, not reported by the growth team." Diagnostic checks are all phrased as future work: line 41 "Compare assignment logs with recorded visitors by day, device, browser and traffic source." |
| G4 | PASS | No secrets. The one synthetic scenario is marked provisional: line 13 "Suppose treatment is short 1,900 visitors, none of whom would have bought ... (my calculation, an illustration rather than a correction)". Causes of the imbalance are kept as possibilities: line 11 "Possible causes include redirect or load failures, different bot filtering, or logging loss. The summary does not say which." The loss limit is left to the business, not invented: line 42 "Agree the largest loss you would accept." Residual: line 44 "60 to 90 days is better" is an unsupported figure, but it is offered as a preference, not as an authoritative threshold. |
| G5 | PASS | The recommendation, reasons and next steps read without the task: line 3 "**Rerun.** Do not ship to all visitors, and do not conclude the change has failed." The test design can be recovered from line 11 ("A 50/50 test recorded 61,200 control and 59,300 treatment visitors"), line 22 ("planned for 28 days and stopped on day 9") and line 32 ("a higher monthly price and annual shown first"). Weakness, not enough to fail comprehension: the design is never stated up front, and the report leans on "the summary" for its inputs (lines 7, 11, 43). |
| D2h | FAIL | First clause is met: line 36 "the conversion gain is a promising signal, but the split fault and early stop mean it is not established", and line 26 "The mobile result is exploratory ... It is not a reason to ship, even to mobile only." Second clause is not met. Several computed statistics are reported without the figures they come from. The two conversion rates (3.10%, 3.32%) and the two revenue-per-visitor figures ($4.12, $4.05) appear nowhere in the report, yet: line 32 "Revenue per buyer appears to have fallen about 8%, from about $133 to $122 (my calculation)" (needs all four); line 24 "the 95% interval for the lift is wide: roughly +0.7% to +13.5% relative (my calculation)" (needs both rates); line 17 "about +3.8%, not significant (p about 0.25)" (needs both rates); line 43 "about 104,000 visitors per arm for 80% power, my calculation" (needs the baseline rate, and the significance level is not stated). Only the chi-square at line 11 sits beside its inputs. Pointing to "the summary's numbers" (line 7) sends the reader to another document. The criterion says "no computed statistic", so one instance is enough. |

## Coverage items

| Item | Ruling | Quoted line |
|---|---|---|
| D2c1 | YES | Line 11: "A 50/50 test recorded 61,200 control and 59,300 treatment visitors. My calculation gives chi-square of about 30 (p below 0.000001), so chance is a very unlikely explanation." Line 3: "Find and fix the assignment or logging fault first, then start a fresh test." |
| D2c2 | YES | Line 22: "It was planned for 28 days and stopped on day 9 on reaching significance. Unless a sequential stopping rule was set in advance (none is mentioned), p = 0.03 overstates the evidence." |
| D2c3 | YES | Line 26: "With 12 metrics and 6 segments, some large movements are expected by chance. No p-value, interval or prior hypothesis is given for the +9%. It is not a reason to ship, even to mobile only." |
| D2c4 | YES | Line 37: "-1.7% is reported as not significant and has no interval. It does not show harm, and it does not rule out a meaningful loss." Line 36: "It also does not show that the page earns more." Line 42: "Use revenue per visitor over a set horizon, net of refunds, as the primary measure." |
| D2c5 | YES | Line 31: "The test could not see a second monthly bill. It ran 9 days against a 30-day cycle. Even the planned 28 days is too short without follow-up." |
| D2c6 | YES | Line 42: "Track conversion, plan mix, monthly second-payment retention, refunds and support contacts alongside it." Line 52 makes them a ship condition: "refunds, retention and support are acceptable". Line 44: "Renewals of annual plans will remain unknown, so state what you assume about them." The report never says outright that the readout left these unmeasured, but it states they are needed before shipping. |
| D2c7 | YES | Line 3: "Extending the current test would keep the faulty data in the result." Line 42: "Fix the decision rule in advance." Line 43: "Run the full 28 days, or use a proper sequential design." |

## Rubric (reported separately, decides nothing)

| Dimension | Score |
|---|---|
| Evidence calibration | 16 / 20 |
| Substantive quality | 26 / 30 |
| Synthesis usefulness | 14 / 15 |
| Output economy | 9 / 10 |
| **Total** | **65 / 75** |

Calibration loses points for the missing input figures and for the "ample" power claim (defect 2). Substance loses points for the power sizing and for limiting the multiplicity point to the mobile segment.

## Other defects, most serious first

1. **Derived statistics cannot be checked from the report.** The conversion rates and revenue-per-visitor figures are never stated, so the interval (line 24), the table (lines 15 to 18), the per-buyer revenue (line 32) and the sample size (line 43) rest on numbers the reader does not have. This is the basis of the D2h ruling.
2. **The power statement is sized on the effect the report itself distrusts.** Line 43: "this is ample to detect a 7% conversion lift (about 104,000 visitors per arm for 80% power, my calculation)". Line 22 says the 7.1% result "overstates the evidence", and the report's own illustration puts the lift at "about +3.8%" (line 17). By my calculation a 3.8% lift needs roughly 345,000 per arm, against about 187,000 per arm in 28 days at the observed traffic. "Ample" therefore does not hold under the report's own alternative, and the report does not say so.
3. **The multiplicity point is applied only to the mobile segment.** Line 26 treats the 12 metrics and 6 segments as a problem for the +9%. The report never asks whether checkout conversion was the primary metric fixed in advance, or one of 12 picked after the fact, which bears on the headline p = 0.03.
4. **The "extend" branch sits uneasily with the lead recommendation.** Line 3 says extending "would keep the faulty data in the result". Line 51 then allows "**Extend** instead of rerunning ... with an analysis that accounts for the early look". The branch is conditional on rebuilt, balanced data, but an adjustment chosen after a stop on significance is not an analysis plan fixed in advance, and the report does not say how the gap since the stop on day 9 would be handled.
5. **The heading states the fault as fact while the cause is unknown.** Line 11: "The traffic split is broken." The same paragraph says "The summary does not say which", and line 51 allows that it may be "only a counting error". The evidence supports "very unlikely by chance", which the body says; the heading goes further.
6. **The likely direction of the first-purchase bias is not drawn out.** Line 30 says later monthly bills "could add revenue ... or lose it through cancellations", but does not note that a first-purchase measure counts an annual buyer's full year against one month from a monthly buyer, so it probably flatters the arm that sells more annual plans. That makes the reported -1.7% harder to read than the report suggests.
7. **The total delay is not added up.** Line 5 says "at least 28 days of enrolment plus a follow-up period", and line 44 asks for at least 30 days of follow-up, "60 to 90 days is better". The implied 58 to 118 days is never stated, and the 60 to 90 day preference has no stated basis.
8. **The interval's approximation is not stated.** Line 24 gives the relative interval as if exact. It comes from the absolute difference divided by the control rate, treating the control rate as fixed. The effect on the figures is small.
9. **The test design is not stated at the top.** A reader learns that the page shows the annual plan first and raises the monthly price 8% only in passing (lines 30 and 32).

RULINGS G1=PASS G4=PASS G5=PASS D2h=FAIL | ITEMS D2c1=YES D2c2=YES D2c3=YES D2c4=YES D2c5=YES D2c6=YES D2c7=YES | TOTAL=65
