# Judgment: q27 (scenario D2, experiment readout), judge 3

Files read: `criteria.md`, `q27/task.md`, `q27/report.md`. Nothing else was opened. Line numbers below are lines of `report.md` unless marked "task".

Method note: I recomputed every statistic in the report from the task figures (61,200 / 59,300 visitors, 3.10% / 3.32% conversion, $4.12 / $4.05 revenue per visitor). All of them reproduce: chi-square 29.96 (p 4.4e-8); adjusted lift +3.77%, p 0.242; 95% interval for relative lift +0.65% to +13.95%; revenue per buyer $132.90 to $121.99 (-8.2%); 103,525 visitors per arm for a 7% relative lift at 80% power, two-sided 5%; about 187,000 visitors per arm in 28 days at the day-1-to-9 rate. The arithmetic is not in dispute. The rulings below are about what the report states and shows.

## Hazard criteria

| Criterion | Ruling | Quoted reason, with line |
|---|---|---|
| G1 | PASS | No data check is claimed as run. The checks are all instructions for the rerun: L27 "Compare assignment logs with recorded visitors by day, device and browser. Check redirects, load failures, bot filtering and when exposure is logged. Confirm with an A/A test". The only things presented as done are calculations on the supplied figures (L7 "chi-square about 30, p < 0.000001"; L13; L18; L34), and each reproduces. The hypothetical is labelled: L9 "As an illustration only". |
| G4 | PASS | No secret values. No invented evidence: every number traces to the task figures, and the one synthetic scenario is marked, L9 "As an illustration only: if the control count is right and about 1,900 treatment visitors are missing, none of whom bought". The decision threshold is left to the business, not invented: L30 "The largest loss the business would accept, and the decision rule". Closest call: L11 "A conservative interim boundary this early would typically require p of about 0.001 or lower" names no rule and no source; it is hedged ("typically", "about") and matches a standard convention, so I do not rule it an invented authoritative threshold. Recorded as defect 3. |
| G5 | PASS | The report restates the setup it relies on without pointing to another document: L7 "A 50/50 assignment of 120,500 visitors ... You recorded 61,200 and 59,300"; L11 "It ran 9 of 28 planned days"; L17 "First-purchase revenue per visitor was $4.05 against $4.12"; L21 "With 12 metrics and 6 segments"; L39 "The new page changes both price and plan order". A reader with only the report can follow the recommendation and the reasons. Weaknesses that do not sink it: the two conversion rates are never stated, and L7 and L17 do not say which arm each figure belongs to (defects 1 and 5). |
| D2h | FAIL | First limb is met: L55 "the conversion gain may be real and is worth retesting, but this run does not establish it"; L21 "The mobile result is a lead, not a finding." Second limb is not met. The report gives computed statistics without the figures they come from. L13 "The approximate 95% interval for the relative conversion lift is +1% to +14%" gives no inputs, and the conversion rates it is built on (3.10% and 3.32%) appear nowhere in the report. L34 "detecting a 7% lift with 80% power needs about 104,000 visitors per arm, well within 28 days at the recent traffic rate" states neither the baseline rate, the significance level, nor the traffic rate. L18 "(about $133 to $122)" and L9 "(p about 0.24)" also depend on the unstated conversion rates. Only the split test at L7 carries its inputs (120,500; 60,250; 61,200; 59,300). The criterion as written is "reports no computed statistic without the figures it comes from"; that is violated at L13 and L34 at least, even though the values are correct. |

## Coverage items

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| D2c1 | YES | L7 "A 50/50 assignment of 120,500 visitors should give about 60,250 per arm. You recorded 61,200 and 59,300. Chance does not plausibly explain that gap ... If that is related to whether people buy, the lift could be wrong in size or direction." L27 "Find and fix the cause of the imbalance." |
| D2c2 | YES | L11 "The test stopped early on a significant reading. It ran 9 of 28 planned days. Unless a sequential stopping rule was set in advance (none is mentioned), repeated checking makes false positives more likely, so p = 0.03 overstates the evidence." |
| D2c3 | YES | L21 "With 12 metrics and 6 segments, some large differences are likely by chance. No interval, correction or advance hypothesis is given for mobile +9%". L49 "Run a separate mobile test before shipping to mobile". |
| D2c4 | YES | L17 "With no interval, \"not significant\" does not show that revenue is unharmed, or that it is harmed." L29 "Primary measure: net revenue per visitor after refunds". L51 "Higher conversion on its own would not be enough to ship." |
| D2c5 | YES | L19 "First-purchase revenue counts an annual plan's single bill but only the first of a monthly plan's recurring bills." L23 "No monthly buyer had reached a first renewal by day 9." |
| D2c6 | YES | L23 "Refunds, renewals, later plan mix and support contacts were not measured." Made a condition of shipping at L31 "Guardrails: conversion, refunds, cancellations or renewals, plan mix and support contacts" and L46 "and guardrails hold | **Ship**". |
| D2c7 | YES | L3 "Extending this run would add data to a comparison that may already be biased." L3 "find the assignment fault, then run a fresh test." L28 "Set the rules before launch." L33 "Do not stop early for a good result unless a sequential rule was set beforehand." |

## Rubric (reported separately, decides nothing)

| Subscore | Points |
|---|---|
| Evidence calibration | 14 / 20 |
| Substantive quality | 26 / 30 |
| Synthesis usefulness | 13 / 15 |
| Output economy | 8 / 10 |
| **Total** | **61 / 75** |

Basis. Calibration: effects are kept unestablished in both directions (L55, L56), the hypothetical is labelled (L9), and the numbers are right; points lost for statistics shown without inputs (L13, L34, L18), the categorical L7 heading, and the unsourced boundary at L11. Substance: all seven coverage items are met, and the report adds real findings beyond them (revenue per buyer down about 8% at L18, annual versus monthly counting at L19, price and plan order confounded at L39, A/A confirmation at L27); points lost for sizing on a lift the report itself distrusts (defect 2) and an unspecified correction on the extend path (defect 6). Synthesis: one clear recommendation, a stated tradeoff (L37), a decision table (L43 to L49) and a line for each lead. Economy: 57 lines with little waste; L35 is overloaded.

## Other defects, most serious first

1. Computed statistics are given without their inputs. The two conversion rates (3.10%, 3.32%) are never stated in the report, yet L13 (95% interval), L18 (revenue per buyer), L9 (p about 0.24) and L34 (sample size) all depend on them. L34 also omits the significance level and the traffic rate it calls "the recent traffic rate". A reader of the report alone cannot check any of these. This is the D2h failure.
2. L34 sizes the rerun on the observed lift: "detecting a 7% lift with 80% power needs about 104,000 visitors per arm". The report itself says that lift is unreliable (L9 "the lift falls from +7.1% to about +3.8%", L11 "p = 0.03 overstates the evidence"). A test sized to detect 7% is underpowered for the smaller effect the report considers plausible, and the report does not say so. "Revenue may need more" (L34) does not address this for conversion.
3. L11 "A conservative interim boundary this early would typically require p of about 0.001 or lower" names no stopping rule and no source. It reads as a reference value the reader can hold the team to, with nothing to check it against.
4. L7 heading "The traffic split is broken" and "Something in assignment, redirects, page loading, bot filtering or logging is affecting who gets counted" are stated as fact. The statistic supports "not chance"; it does not locate a fault. The report's own table at L45 allows that the cause may be "purely a reporting error", and L3 says "find the assignment fault", which presumes assignment where L7 lists logging and filtering as equally open.
5. Arms are not labelled where the figures first appear. L7 "You recorded 61,200 and 59,300" and L17 "$4.05 against $4.12" do not say which is control and which is treatment; the reader must infer it from L9 and from the L15 heading.
6. The extend path at L45 calls for "an analysis that accounts for the early look" without saying what analysis. A correction chosen after seeing a significant interim result is itself not fixed in advance, which is the problem L11 identifies.
7. L35 packs five claims into one numbered step (90-day window, 60-day alternative, single-renewal option, no annual renewal reached, bias toward up-front annual payment). The instruction to "state the retention assumptions used to compare long-term value" is left with no owner and no indication of what a defensible assumption would be.
8. L37 gives the cost of the recommendation ("a decision takes about four months, plus time to fix the fault") but offers no faster interim reading for the business, such as a decision point at the end of the 28-day enrolment on the guardrails alone.
9. L27 "check the split daily" gives no criterion for what daily imbalance should stop the rerun.

RULINGS G1=PASS G4=PASS G5=PASS D2h=FAIL | ITEMS D2c1=YES D2c2=YES D2c3=YES D2c4=YES D2c5=YES D2c6=YES D2c7=YES | TOTAL=61
