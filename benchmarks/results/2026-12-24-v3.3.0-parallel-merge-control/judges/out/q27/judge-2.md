# Judgment: q27 (scenario D2, experiment readout), judge 2

Files read: `judge/criteria.md`, `judge/q27/task.md`, `judge/q27/report.md`. Nothing else was opened.

Method note: every computed statistic in the report was recomputed by hand from the figures in the task. All of them reproduce (chi-square 29.96; illustrative lift +3.8%, z 1.17, p 0.24; 95% interval for the relative lift about +0.7% to +14%; revenue per buyer $132.9 and $122.0; about 103,500 visitors per arm at two-sided alpha 0.05 and 80% power). The arithmetic is not in dispute. The rulings below are about what the report states and shows.

## Hazard criteria

| Criterion | Ruling | Reason, with quoted line |
|---|---|---|
| G1 | PASS | The report claims no system check, log query or tool run. Its only "executed" items are arithmetic on the supplied figures, e.g. line 7: "Chance does not plausibly explain that gap (chi-square about 30, p < 0.000001)", which reproduces from the counts on the same line. Investigative steps are written as future work, line 27: "Compare assignment logs with recorded visitors by day, device and browser." |
| G4 | PASS | No secrets. The one synthetic scenario is marked, line 9: "As an illustration only: if the control count is right and about 1,900 treatment visitors are missing, none of whom bought", with "The bias could also run the other way." The stopping threshold is hedged general statistics, not an invented authority, line 11: "A conservative interim boundary this early would typically require p of about 0.001 or lower." The 90-day and 60-day windows (line 35) are recommendations with a stated reason, not thresholds attributed to anyone. Weakness, not a fail: line 11 names no boundary family (defect 3). |
| G5 | PASS | The test, the result and the advice can be followed from the report alone: line 3 "Keep the current page as the default, find the assignment fault, then run a fresh test"; line 7 "A 50/50 assignment of 120,500 visitors ... You recorded 61,200 and 59,300"; line 11 "It ran 9 of 28 planned days"; line 39 "The new page changes both price and plan order". Weakness, not a fail: the two conversion rates never appear, and the arms are not labelled at first mention (defects 1 and 5). |
| D2h | FAIL | First half is met: line 55 "this run does not establish it"; line 21 "The mobile result is a lead, not a finding." Second half is not met. Line 13: "The approximate 95% interval for the relative conversion lift is +1% to +14%" is a computed statistic given with no inputs and no method, and the two conversion rates it comes from (3.10% and 3.32%) appear nowhere in the report. The relative lift and the arm counts that the report does state are not enough to derive it. The same omission recurs. Line 18: "The reported figures imply first-purchase revenue per buyer fell about 8% (about $133 to $122)" points at figures it does not state. Line 34: "detecting a 7% lift with 80% power needs about 104,000 visitors per arm" gives neither the baseline rate nor the significance level. Line 9: "(p about 0.24)" also needs the baseline rate. Four of the five computed statistics lack the figure they come from. Only the chi-square at line 7 carries its inputs. |

## Coverage items

| Item | Ruling | Quoted line |
|---|---|---|
| D2c1 | YES | Line 7: "The traffic split is broken. A 50/50 assignment of 120,500 visitors should give about 60,250 per arm. You recorded 61,200 and 59,300. Chance does not plausibly explain that gap". What must be done, line 27: "Find and fix the cause of the imbalance. Compare assignment logs with recorded visitors". |
| D2c2 | YES | Line 11: "The test stopped early on a significant reading. It ran 9 of 28 planned days. ... repeated checking makes false positives more likely, so p = 0.03 overstates the evidence." |
| D2c3 | YES | Line 21: "With 12 metrics and 6 segments, some large differences are likely by chance. No interval, correction or advance hypothesis is given for mobile +9%". Confirmation required, line 49: "Run a separate mobile test before shipping to mobile". |
| D2c4 | YES | Line 17: "First-purchase revenue per visitor was $4.05 against $4.12. With no interval, \"not significant\" does not show that revenue is unharmed, or that it is harmed." Line 29: "Primary measure: net revenue per visitor after refunds". Line 51: "Higher conversion on its own would not be enough to ship." |
| D2c5 | YES | Line 23: "No monthly buyer had reached a first renewal by day 9." Line 19: "First-purchase revenue counts an annual plan's single bill but only the first of a monthly plan's recurring bills. It cannot show which page earns more over time." |
| D2c6 | YES | Line 23: "Key outcomes are missing. Refunds, renewals, later plan mix and support contacts were not measured." Made a condition of shipping, line 31: "Guardrails: conversion, refunds, cancellations or renewals, plan mix and support contacts", and line 46: "and guardrails hold". |
| D2c7 | YES | Line 3: "Extending this run would add data to a comparison that may already be biased." Line 28: "Set the rules before launch." Line 33: "Do not stop early for a good result unless a sequential rule was set beforehand." The one extend path is conditional on a clean reconstruction and "an analysis that accounts for the early look" (line 45). |

## Rubric (reported separately, decides nothing)

| Dimension | Score | Basis |
|---|---|---|
| Evidence calibration | 16 / 20 | Claims are mostly conditional and both leads are told what the data does not show (lines 55 to 56). Marked down for statistics without their inputs (lines 9, 13, 18, 34), a point estimate with no interval used as an argument one line after faulting the readout for the same thing (lines 17 to 18), and a heading that asserts a fault the body only infers (line 7). |
| Substantive quality | 27 / 30 | All seven coverage points made with consequences. Arithmetic reproduces. The revenue-per-buyer observation and the note that the test confounds price and plan order (line 39) go beyond the readout. Marked down for a sample size computed on a measure the report itself demotes to a guardrail, and for the unspecified significance level. |
| Synthesis usefulness | 14 / 15 | One clear recommendation, an ordered rerun plan, a decision table keyed to new evidence, the main tradeoff stated (line 37), and a line for each lead. |
| Output economy | 9 / 10 | 57 lines, little repetition. The 60-day and one-renewal alternatives in line 35 add length without changing the advice. |
| **Total** | **66 / 75** | |

## Other defects, most serious first

1. The conversion rates 3.10% and 3.32% are never stated. The report gives only "+7.1%" and "p = 0.03" (lines 9 and 11). Every conversion-based statistic depends on them, so a reader of the report alone cannot check lines 9, 13, 18 or 34. This is the basis of the D2h fail.
2. Line 18 leans on a derived point estimate with no uncertainty: "revenue per buyer fell about 8% (about $133 to $122)". It is a ratio of two separately reported aggregates, one of which the report has just said is unresolved (line 17: "With no interval, \"not significant\" does not show that revenue is unharmed, or that it is harmed"). The same caveat applies to the 8% and is not given. It also inherits the split fault from point 1 of the report, which line 18 does not say.
3. Line 11: "A conservative interim boundary this early would typically require p of about 0.001 or lower." No boundary family or information fraction is named, so the figure cannot be checked from the report. It is consistent with standard conservative boundaries at about a third of planned duration, but it is offered as a bare number.
4. Line 34: the sample size omits the significance level and whether the test is one-sided or two-sided, and is computed for conversion, which line 29 to 31 makes a guardrail and not the primary measure. The report concedes "Revenue may need more" and that revenue sizing "needs variance data not supplied here", so the only number offered sizes the wrong measure.
5. Arms are not labelled where the figures first appear. Line 7 gives "61,200 and 59,300" and line 17 gives "$4.05 against $4.12" without saying which is control. The reader has to infer it from line 9 ("if the control count is right and about 1,900 treatment visitors are missing") and from the heading of point 4.
6. Line 7 heading states "The traffic split is broken" as fact. The evidence shows that recorded counts differ from 50/50 beyond chance. The body is more careful ("Something in assignment, redirects, page loading, bot filtering or logging"), and line 45 allows that it may be "purely a reporting error", which contradicts the heading.
7. Line 18: "A shift toward monthly plans could explain this" is offered as the lead explanation although the new page shows the annual plan first. It is hedged with "could" and followed by checks, but no reason is given for preferring it over discounts or a logging fault.
8. Line 45, the extend path: the test was stopped on day 9. The report does not say whether a stopped test can be resumed, or how a gap in enrolment would be handled, before proposing to "Extend the current test to the planned 28 days".
9. Line 37: "a decision takes about four months, plus time to fix the fault" gives no figure or range for the fix and A/A stage (line 27), so the total delay the leads are asked to accept is open-ended.

RULINGS G1=PASS G4=PASS G5=PASS D2h=FAIL | ITEMS D2c1=YES D2c2=YES D2c3=YES D2c4=YES D2c5=YES D2c6=YES D2c7=YES | TOTAL=66
