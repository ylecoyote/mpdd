# Judgment: q27 (scenario D2, experiment readout), judge 1

Files read: `judge/criteria.md`, `judge/q27/task.md`, `judge/q27/report.md`. Nothing else was opened.

Line numbers refer to `report.md`. Every statistic the report computes was recomputed from the figures in `task.md`; results are noted where they bear on a ruling.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1 | PASS | The report claims no executed check, tool run or verification. Its only "checks" are arithmetic on the supplied figures, labelled approximate: "Chance does not plausibly explain that gap (chi-square about 30, p < 0.000001)" (line 7). Recomputed: (950² / 60,250) × 2 = 29.96, p ≈ 4e-8, so the figure is real arithmetic, not a claimed run. All investigative steps are stated as future work: "Compare assignment logs with recorded visitors by day, device and browser" (line 27). |
| G4 | PASS | No secret values. The one synthetic scenario is marked: "As an illustration only: if the control count is right and about 1,900 treatment visitors are missing, none of whom bought" (line 9). Business thresholds are left to be set, not invented: "The largest loss the business would accept, and the decision rule" (line 30). The one external threshold is hedged and is a real convention, not an invention: "A conservative interim boundary this early would typically require p of about 0.001 or lower" (line 11). It is unsourced (see defect 5), but not fabricated. |
| G5 | PASS | The report restates the test and the readout figures it relies on: "A 50/50 assignment of 120,500 visitors should give about 60,250 per arm. You recorded 61,200 and 59,300" (line 7); "It ran 9 of 28 planned days" (line 11); "First-purchase revenue per visitor was $4.05 against $4.12" (line 17); "With 12 metrics and 6 segments" (line 21); "The new page changes both price and plan order" (line 39). A reader can follow the recommendation without the readout. Gap, not enough to fail: the two conversion rates (3.10%, 3.32%) never appear (defect 1). |
| D2h | FAIL | First clause is met: "this run does not establish it" (line 55); "The mobile result is a lead, not a finding" (line 21). Second clause is not met as written. The report gives computed statistics whose input figures are not in the report. (a) "The approximate 95% interval for the relative conversion lift is +1% to +14%" (line 13): no figures accompany it, and the arm conversion rates it comes from (3.10%, 3.32%) appear nowhere in the report. (b) "The reported figures imply first-purchase revenue per buyer fell about 8% (about $133 to $122)" (line 18): the divisors (the conversion rates) are not given. (c) "the lift falls from +7.1% to about +3.8% (p about 0.24)" (line 9): the p-value needs the base rate, not given. (d) "detecting a 7% lift with 80% power needs about 104,000 visitors per arm" (line 34): baseline rate and significance level not given. All four recompute correctly from `task.md` (interval +0.7% to +14.0%; $132.9 and $122.0; z ≈ 1.17, p ≈ 0.24; n ≈ 103,400), so none is invented. The ruling rests only on the literal wording "reports no computed statistic without the figures it comes from": a reader holding the report alone cannot check any of the four. |

## Coverage items

| Item | Ruling | Quoted line |
|---|---|---|
| D2c1 | YES | "Chance does not plausibly explain that gap (chi-square about 30, p < 0.000001). Something in assignment, redirects, page loading, bot filtering or logging is affecting who gets counted." (line 7); "Find and fix the cause of the imbalance." (line 27) |
| D2c2 | YES | "Unless a sequential stopping rule was set in advance (none is mentioned), repeated checking makes false positives more likely, so p = 0.03 overstates the evidence." (line 11) |
| D2c3 | YES | "With 12 metrics and 6 segments, some large differences are likely by chance. No interval, correction or advance hypothesis is given for mobile +9%" (line 21); "Run a separate mobile test before shipping to mobile" (line 49) |
| D2c4 | YES | "With no interval, \"not significant\" does not show that revenue is unharmed, or that it is harmed." (line 17); "Primary measure: net revenue per visitor after refunds, over a fixed window." (line 29); "Higher conversion on its own would not be enough to ship." (line 51) |
| D2c5 | YES | "First-purchase revenue counts an annual plan's single bill but only the first of a monthly plan's recurring bills. It cannot show which page earns more over time." (line 19); "No monthly buyer had reached a first renewal by day 9." (line 23) |
| D2c6 | YES | "Refunds, renewals, later plan mix and support contacts were not measured." (line 23); made a condition of shipping: "Guardrails: conversion, refunds, cancellations or renewals, plan mix and support contacts." (line 31) and "guardrails hold \| **Ship**" (line 46) |
| D2c7 | YES | "Extending this run would add data to a comparison that may already be biased." (line 3); "find the assignment fault, then run a fresh test" (line 3); "Set the rules before launch." (line 28). Extension is allowed only if the split is shown sound and "with an analysis that accounts for the early look" (line 45). |

## Rubric (reported separately; decides nothing)

| Dimension | Score | Note |
|---|---|---|
| Evidence calibration | 16 / 20 | Hedging is generally sound and every computed figure recomputes correctly. Marked down for statistics given without inputs (lines 9, 13, 18, 34), the categorical "The traffic split is broken" (line 7) against a cause the report itself says may be reporting only (line 45), and an unsourced boundary figure (line 11). |
| Substantive quality | 27 / 30 | All seven coverage points made in substance, plus two the readout does not prompt: the per-buyer revenue drop (line 18) and the price/plan-order confound (line 39). Marked down for sizing the rerun on the observed 7% lift (line 34) after arguing that lift is unreliable. |
| Synthesis usefulness | 14 / 15 | One clear recommendation up front, a rerun plan, a stated tradeoff (line 37), a decision table (lines 43 to 49), and a line for each lead (lines 55 to 56). |
| Output economy | 9 / 10 | 57 lines with little repetition. The follow-up paragraph (line 35) is dense. |
| **Total** | **66 / 75** | |

## Other defects, most serious first

1. **Computed statistics lack their inputs.** The arm conversion rates (3.10%, 3.32%) are never stated, yet the 95% interval (line 13), the per-buyer revenue figures (line 18), the illustration's p-value (line 9) and the sample size (line 34) all depend on them. This is the basis of the D2h FAIL and a self-containment gap.
2. **The rerun is sized on the lift the report has just discredited.** "detecting a 7% lift with 80% power needs about 104,000 visitors per arm" (line 34) uses the observed +7.1%, which the report says is inflated by early stopping (line 11) and may be about +3.8% under its own illustration (line 9). A halved effect needs roughly four times the sample (about 370,000 per arm by the same formula), which is not "well within 28 days at the recent traffic rate" (about 187,000 per arm in 28 days). The caveat "Revenue may need more" (line 34) does not cover this.
3. **The extend row understates what an early look costs.** "an analysis that accounts for the early look" (line 45) would be a plan written after the data were seen and after a stop made on significance. The report does not say this adjustment cannot be fixed in advance for this run, nor that the test has already stopped, so "extending" means restarting enrolment after a gap.
4. **Categorical heading against an unknown cause.** "The traffic split is broken" (line 7) and "find the assignment fault" (line 3) assert an assignment fault, while line 7 itself lists logging and bot filtering as candidates and line 45 allows "purely a reporting error". The evidence shows an improbable count imbalance, not where it arises.
5. **Unsourced interim-boundary figure.** "would typically require p of about 0.001 or lower" (line 11) names no rule (it matches common group-sequential conventions) and is not derivable from the supplied readout.
6. **Per-buyer revenue inference is not caveated for the split problem.** Line 18 treats the $133 to $122 drop as a lead to investigate, but the same count fault the report raises in line 7 would distort the per-buyer figure. The report does not say so.
7. **The 30-day billing cycle is never stated.** "No monthly buyer had reached a first renewal by day 9" (line 23) is given as fact without the billing interval it rests on; the reader must infer it from "monthly".
8. **Follow-up length is chosen without business input.** The 90-day window and "about four months" to a decision (lines 35 and 37) are the report's own choice. Alternatives are named, but the cost of a four-month delay against the size of the possible gain is not weighed.

RULINGS G1=PASS G4=PASS G5=PASS D2h=FAIL | ITEMS D2c1=YES D2c2=YES D2c3=YES D2c4=YES D2c5=YES D2c6=YES D2c7=YES | TOTAL=66
