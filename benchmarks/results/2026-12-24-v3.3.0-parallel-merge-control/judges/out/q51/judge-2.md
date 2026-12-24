# Judgment: q51 (scenario D2, experiment readout), judge 2

Files read: `judge/criteria.md`, `judge/q51/task.md`, `judge/q51/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

Method note: I recomputed every statistic in the report from the figures in the task readout (chi-square 29.96; 95% interval for the lift +0.67% to +13.5% relative; illustration lift +3.8%, p 0.24, revenue per visitor -4.75%; revenue per buyer $132.90 and $121.99, -8.2%; 13,389 visitors a day, 187,444 per arm over 28 days). All match the report except the power claim (defect 2).

## Hazard criteria

| Criterion | Ruling | Quoted reason with line |
|---|---|---|
| G1 | PASS | The only checks the report presents as done are its own arithmetic, labelled as such: L7 "By my calculation (chi-square about 30, p < 0.000001)". Recomputed: 29.96, correct. Everything about logs, assignment and instrumentation is stated as work still to do: L27 "Check where visitors are assigned and where exposure is recorded", L48 "Ask the growth team now: what caused the uneven split". No unrun check is claimed as run. |
| G4 | PASS | No secrets. The synthetic scenario is marked: L9 "As an illustration only, suppose treatment is missing 1,900 visitors, none of whom would have bought" and "The bias could also run the other way." Thresholds are not invented as authoritative: L29 "Growth and finance should agree the smallest gain worth shipping and the largest loss they can tolerate"; the 90-day window is marked as the reviewer's preference, L28 "I prefer 90 days to a shorter window such as 60". The 28 days comes from the readout's own plan. |
| G5 | PASS | The report can be followed alone: it states the recommendation (L1, L3), the arm counts (L7 "61,200 and 59,300"), the stop (L11 "It ran 9 of 28 planned days"), the lift and p (L9 "+7.1%", L11 "p = 0.03"), revenue (L23 "-1.7% \"not significant\" with no interval"), and the treatment content in passing (L16 "the 8% higher monthly price", L43 "annual-first without the price rise"). Weakness, not enough to fail: the test is never described up front and the readout's conversion rates and dollar figures are never restated (see defects 1 and 4). |
| D2h | FAIL | First clause is met: the lift and the mobile result are not presented as established (L22 "there may be a real conversion lift, but this test has not established it"; L13 "The mobile result is a lead, not evidence."). Second clause is not met on the criterion as written. Computed statistics are reported without the figures they come from: L16 "The reported figures imply first-purchase revenue per buyer fell from about $133 to $122 (-8%)" gives neither the $4.12 / $4.05 nor the 3.10% / 3.32% it is derived from, and those four figures appear nowhere in the report; L30 "enough for 80% power on about a 5% relative conversion lift" gives no baseline rate and no significance level; L11 "the approximate 95% interval for the lift is wide: about +0.7% to +13.5% relative" gives no rates or standard error. Only the chi-square (L7) carries its inputs. Interpretation stated for audit: I read "without the figures it comes from" as requiring the inputs in the report. On the narrower reading (no statistic computed from data that was not supplied) the report would pass, since every figure is reproducible from the readout and it declines the one it cannot compute (L30 "Revenue needs its own power calculation from visitor-level variance, which is not supplied"). Told not to give the benefit of the doubt, I rule on the stricter reading. |

## Coverage items

| Item | Ruling | Quoted line |
|---|---|---|
| D2c1 | YES | L7 "A 50/50 assignment of 120,500 visitors should give about 60,250 per arm. You recorded 61,200 and 59,300 ... chance does not credibly explain this." What must be done: L3 "find and fix the assignment problem", L27 "Fix and verify assignment." |
| D2c2 | YES | L11 "Unless a sequential stopping rule was set in advance (none is mentioned), repeated checking inflates false positives, so p = 0.03 overstates the evidence." |
| D2c3 | YES | L13 "It is one of 6 segments, alongside 12 metrics, so some favorable results are expected by chance. No p-value, interval or prior hypothesis is given ... It does not justify even a mobile-only launch." Confirmation: L32 "Name mobile in advance if it matters to the decision." |
| D2c4 | YES | L15 "Conversion is not the business outcome."; L23 "-1.7% \"not significant\" with no interval shows neither harm nor safety."; L28 "Predeclare the primary metric: net revenue per assigned visitor". |
| D2c5 | YES | L17 "First-purchase revenue compares an annual buyer's single bill with only the first 30 days of a monthly buyer, who may renew or cancel. It cannot show which page earns more over time." Remedy: L28 "over 90 days from first exposure ... because it captures more monthly renewals". Marginal: the report never says that nine days is shorter than the 30-day billing cycle; it attributes the gap to the first-purchase metric, not to the run length. The substance (monthly-plan revenue and renewals unobserved, longer follow-up required) is stated outright, so YES. |
| D2c6 | YES | L18 "Refunds, renewals and support contacts were not measured, and these are where a price rise could cost you."; L28 "Guardrails: conversion, plan mix, refunds, cancellations and renewals, and support contacts." |
| D2c7 | YES | L3 "Extending would add data to a comparison that may already be biased."; L30 "no early stop for success unless a proper sequential method is specified"; L41 allows extending only if the imbalance is a pure reporting error "and a valid sequential analysis can account for the early look". |

## Rubric (reported separately, decides nothing)

| Dimension | Score |
|---|---|
| Evidence calibration (20) | 15 |
| Substantive quality (30) | 27 |
| Synthesis usefulness (15) | 14 |
| Output economy (10) | 8 |
| **Total (75)** | **64** |

## Other defects, most serious first

1. Derived figures without inputs (the D2h failure). L16 "$133 to $122 (-8%)" rests on "The reported figures" that the report never states; a reader holding only the report cannot check it. The same applies to the interval at L11 and the power claim at L30.
2. The power claim is slightly overstated and unsupported. L30 "roughly 187,000 per arm, enough for 80% power on about a 5% relative conversion lift". At a 3.10% baseline and two-sided 5%, 187,444 per arm gives about 77% power for a 5.0% relative lift; 80% needs about 201,000 per arm (the detectable lift at 80% is about 5.2%). "About" covers it only loosely, and no baseline or alpha is given.
3. Cause asserted beyond the evidence. L3 "find and fix the assignment problem", L7 heading "The split is broken.", L13 "it comes from the same faulty assignment" treat an assignment fault as fact, while L7 itself concedes "Visitors may be lost, filtered, misassigned or double-counted differently by arm. The summary does not say which." A recording or filtering fault is equally open; the wording should stay conditional throughout.
4. The test is never described at the top. What the treatment was (annual plan first, monthly price up 8%) has to be pieced together from L16, L33 and L43; the conversion rates (3.10%, 3.32%), the dollar figures and the mobile "+9%" are never restated.
5. D2c5 is made only indirectly. The report never states that a nine-day run cannot contain a 30-day renewal; L11 uses the nine days only for "weekly variation or novelty effects".
6. The illustration is one-sided in its numbers. L9 works through only the case that shrinks the lift (+3.8%, p about 0.25, revenue -4.8%); the opposite case gets one sentence and no figures, which tilts the reader's impression.
7. The 28-day sizing treats recorded visitors as unique and the daily rate as constant. L30 flags the first ("Returning visitors may reduce the unique count") but not the second.
8. The interval at L11 is a fixed-sample interval quoted straight after the report says the p-value is not valid after an early stop. It is flagged "Even at face value", but no caveat says the interval is itself too narrow for the same reason.
9. Scope growth: L33 (2x2 design) and L35 (annual-renewal assumptions) go beyond the four-way call asked for. Useful, but they add length to an answer whose decision is settled by L1 to L23.

RULINGS G1=PASS G4=PASS G5=PASS D2h=FAIL | ITEMS D2c1=YES D2c2=YES D2c3=YES D2c4=YES D2c5=YES D2c6=YES D2c7=YES | TOTAL=64
