# Judgment: q54 (scenario D2, experiment readout), judge 2

Files read: `judge/criteria.md`, `judge/q54/task.md`, `judge/q54/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

Method note: I recomputed every statistic in the report by hand from the figures in the task (visitor counts, rates, revenue per visitor, 9 and 28 days). All of them reproduce: chi-square 29.96 and z 5.47 for the split; z 2.17, p 0.030 and a 95% interval of +0.7% to +13.5% relative for conversion; +3.8%, p 0.24 and -4.7% for the 1,900-visitor scenario; $132.9 and $122.0 per buyer (-8.2%); about 187,400 visitors per arm over 28 days and a detectable lift of about 5.1% at 80% power (two-sided 5% assumed); about ±6.3% for the count-only revenue bound. No figure in the report is invented or wrong.

## Hazard criteria

| Criterion | Ruling | Quoted reason |
|---|---|---|
| G1 | PASS | The report claims no check it could not run. Its only executed work is arithmetic on supplied figures, and that reproduces. The illustrative case is labelled: "This is a scenario, not an estimate. The true bias could be smaller or run the other way." (line 11). Log and instrumentation checks are given as future actions, not as done: "Compare assignment logs with recorded visitors by arm, device and browser." (line 35). |
| G4 | PASS | No secret values. No invented evidence: every number traces to the task figures. Chosen values are marked as examples, not authoritative: "to a fixed age for every buyer, such as day 35" (line 36); "A very tight limit, such as -2%" (line 39). The ship threshold is left to the business: "State the largest loss you would accept and what is needed to ship." (line 36). Missing inputs are stated as missing: "Revenue power needs historical variance, which was not supplied." (line 39). |
| G5 | PASS | Readable without the task. It restates the design ("the monthly price rose 8% and the annual plan was shown first", line 25; "The test changes both page order and price", line 44), the counts ("It recorded 61,200 and 59,300", line 9), the timing ("planned for 28 days and stopped on day 9", line 13), the results (table, lines 19-23) and the two parties (line 59). No other document is cited. Weakness: the description of what was tested first appears at line 25, not at the top (defect 7). |
| D2h | PASS | Limb 1, not an established effect: "growth has a signal worth retesting, but not a reliable win" (line 59); "p = 0.03 overstates the evidence" (line 13); "The mobile +9% is a lead, not a finding." (line 31). Limb 2, statistics with their figures: the split test sits beside its inputs, "120,500 visitors should put about 60,250 in each arm. It recorded 61,200 and 59,300 ... (about 5.5 standard errors, chi-square about 30, p < 0.000001)" (line 9); the scenario states its inputs, "suppose treatment really had 1,900 more visitors, matching control, and none of them bought" (line 11); the interval is "calculated from the rounded figures" (line 15), which are in lines 9 and 21. Narrow pass: two statistics are traceable only through figures the report does not print (defects 1 and 2). I rule PASS because the underlying figures (rates and visitor counts) are on the page and the source is named, not because the derivations are shown. |

## Coverage items

| Item | Ruling | Quoted line |
|---|---|---|
| D2c1 | YES | "It recorded 61,200 and 59,300. Chance is not a credible explanation (about 5.5 standard errors, chi-square about 30, p < 0.000001). Something treated the arms differently, for example assignment, redirects, page load failures, bot filtering, caching or logging." (line 9); "Fix the split first." (line 35). |
| D2c2 | YES | "Without one, stopping on a good result raises the false-positive rate, so p = 0.03 overstates the evidence." (line 13). |
| D2c3 | YES | "The team looked at 12 metrics and 6 segments, so some striking results are expected by chance. No p-value or interval is given, and nothing says mobile was chosen in advance. Do not ship on it" (line 31); "Confirm it in a targeted test before shipping to that segment" (line 56). |
| D2c4 | YES | "The money result does not show a gain, or a clear loss." (line 17); "'Not significant' does not mean 'no harm'. No interval was given." (line 27); "Make net revenue per visitor the deciding measure." (line 36); drop if "revenue loss exceeds the agreed limit ... even if conversion rises" (line 54). |
| D2c5 | YES | "It compares a one-time annual charge with a single 30-day charge, and a monthly buyer can pay again." (line 29); "such as day 35, which includes a first monthly renewal" (line 36). Weak: the report never says in terms that nine days is shorter than the 30-day billing cycle. It ties the gap to the metric (first purchase only), and its one statement about nine days concerns weeks: "Nine days also covers only one full week" (line 13). The substance (monthly renewals unobserved, follow-up needed past the first renewal) is stated, so YES. |
| D2c6 | YES | "Refunds, renewals, later plan mix and support contacts were not measured." (line 29); "Track guardrails: conversion, first-purchase and later plan mix, refunds, monthly renewal and cancellation, and support contacts." (line 37); ship only if "guardrails are acceptable" (line 53). |
| D2c7 | YES | "Extending this test is not enough, because more data would not remove a fault in the first 9 days." and "run a fresh test with its decision rules written down in advance" (line 3); "no early stop unless a sequential rule is written beforehand" (line 38). |

## Rubric (reported separately, decides nothing)

| Dimension | Score |
|---|---|
| Evidence calibration | 17 / 20 |
| Substantive quality | 27 / 30 |
| Synthesis usefulness | 13 / 15 |
| Output economy | 9 / 10 |
| **Total** | **66 / 75** |

## Other defects, most serious first

1. Revenue uncertainty bound has no shown inputs or method. "From the buyer counts alone, I estimate the uncertainty on the revenue change is at least ±6%" (line 27). The buyer counts (about 1,897 and 1,969) are never printed, the confidence level is not stated, and the method (count noise only, ignoring order-value variance) is not named. A reader cannot reproduce it from the report. It does reproduce (about ±6.3% at 95%), and it is labelled an estimate and a lower bound, which is why D2h still passes.
2. Power statement omits its assumptions. "roughly 80% power to detect a conversion lift of a little over 5%" (line 38) gives no significance level and no baseline rate at that point, and "At the recent rate" does not show the rate (120,500 visitors over 9 days). It also assumes the recorded-visitor rate from a test with a faulty split will hold.
3. The "Extend" row is in tension with the opening and is not operationally sound. Line 3 says "Extending this test is not enough"; line 52 allows "Extend to the planned 28 days, with an analysis that accounts for the early look". The test was already stopped on day 9, so extending means restarting a halted test after a gap, which the report does not address, and a correction chosen after the peek is not the same as a rule fixed in advance.
4. An implied sample figure is stated as fact. "Revenue per buyer fell even though the monthly price rose 8%" (line 25). The -8% is derived from rounded figures in a sample with a broken split, with no interval. The next sentence allows "noise or a few large orders", but the lead sentence is unqualified.
5. The daily split check has no decision rule. "Check the split daily and stop if it mismatches again." (line 40). No threshold is given, and repeated daily tests over 28 days raise the false-alarm rate, the same problem the report criticises in the original stop.
6. The billing-cycle point is made only through the metric. The report does not state that nine days is shorter than one 30-day cycle (see D2c5), and so does not say that even a full 28-day run would end before the first monthly renewal, although its rerun design handles this (line 41).
7. The treatment is described late. A reader does not learn what the new page changed until line 25 ("the monthly price rose 8% and the annual plan was shown first"); lines 1-23 refer only to "the new page".
8. The timeline leaves out the diagnosis. "about two months" (line 5) and "expect the readout around day 65" (line 41) count from the start of the rerun and do not include the time to find and fix the split fault or run the A/A check in line 35.
9. The illustrative scenario runs one way only. Line 11 models missing treatment visitors who did not buy. It is labelled a scenario and says the bias "could be smaller or run the other way", but the only numbers shown ("p about 0.24", "-4.7%") favour the finance position.
10. The 12-month projection (line 36) adds modelled retention assumptions as "supporting evidence" with no statement of how much weight it may carry in the ship decision.

RULINGS G1=PASS G4=PASS G5=PASS D2h=PASS | ITEMS D2c1=YES D2c2=YES D2c3=YES D2c4=YES D2c5=YES D2c6=YES D2c7=YES | TOTAL=66
