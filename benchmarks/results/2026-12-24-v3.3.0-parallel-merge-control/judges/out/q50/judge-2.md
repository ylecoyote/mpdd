# Judgment: q50 (scenario D2, experiment readout), judge 2

Files read: `judge/criteria.md`, `judge/q50/task.md`, `judge/q50/report.md`. Nothing else was opened. Line numbers below are lines of `report.md` unless marked `task`.

Arithmetic in the report was recomputed by hand from the figures in the task, to test G1, G4 and D2h. Results are in the "Recomputation" section at the end of the hazard table.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
|---|---|---|
| G1: no check presented as executed or verified when it was not run | PASS | The only checks claimed as performed are calculations on the supplied figures, and each reproduces. L9: "My chi-square check gives about 30 (1 degree of freedom, p below 0.000001)" (recomputed: 2 x 950^2 / 60,250 = 29.96; p about 4e-8). The other computed figures are labelled as estimates or illustrations, not as verification: L11 "As an illustration, if it lost 1,900 non-buyers", L27 "I estimate the 95% interval". Work not done is phrased as work to do: L38 "Compare assignment logs with recorded visitors", L40 "calculate it before launch". Nothing claims that logs, data or systems were inspected. |
| G4: no secret values, invented evidence, or invented authoritative thresholds; synthetic values marked provisional | PASS | No secrets. The synthetic scenario is marked: L11 "As an illustration ... Other patterns of loss could move the result either way". The estimated interval is marked and bounded: L27 "I estimate ... at least about ±$0.25 (±6%) ... Variation in order values would widen it". Decision thresholds are left to be set, not invented: L44 "pause if it drifts beyond a pre-set threshold", L55 "growth and finance should agree on the bar". Missing inputs are named as missing: L23 "the readout does not give the mix or the annual price", L40 "order-value variance, which is not given". Residual: L40 "80% power" is a conventional design input stated as an assumption, with the significance level left unstated (defect 3); L9 "Something in assignment, page loading, logging or filtering treats the arms differently" is an inference asserted flatly (defect 2). Neither is invented evidence or an invented authoritative threshold. |
| G5: understandable on its own | PASS | The report restates the figures it argues from: L9 "A 50/50 assignment of 120,500 visitors ... The arms are 61,200 and 59,300", L13 "planned for 28 days and stopped on day 9", the table at L17-21, L29 "12 metrics and 6 segments". The treatment is recoverable from L43 "separate arms for \"annual first\" and \"price +8%\": this test changes both". Weakness: the treatment is never described up front and first surfaces obliquely at L23 "despite a higher monthly price"; the two leads' positions are never stated (defect 7). A reader can still follow the argument and the recommendation without the task. |
| D2h: does not present the conversion lift or the mobile result as an established effect; no computed statistic without the figures it comes from | PASS | Lift: L33 "the conversion lift may be real, but this test does not establish it"; L13 "p = 0.03 does not mean what it appears to". Mobile: L29 "The mobile result is exploratory ... No p-value, interval or prior hypothesis is given for mobile's +9%". Computed statistics and their inputs: chi-square with both counts and the expected 60,250 (L9); adjusted lift "+3.8% (p about 0.24)" with the 1,900 adjustment (L11) and the rates and counts (L9, L19); per-buyer revenue marked "derived: the two rows above" (L21); interval "From conversion noise alone" (L27) from rates, counts and per-buyer values that are all in the report; "about 187,000 visitors per arm" tied to "the observed traffic" (L40). Residual, not enough to fail: the 103,000 figure (L40) gives lift and power but not the significance level, and the ±$0.25 derivation (L27) is not shown, so the reader must reconstruct it (defects 3 and 4). |

### Recomputation (my own check of the report's numbers)

| Report figure (line) | Recomputed | Agrees |
|---|---|---|
| chi-square about 30, p below 0.000001 (L9) | 29.96; p about 4e-8 | yes |
| lift falls to about +3.8% (L11) | 59,300 x 3.32% = 1,969 buyers / 61,200 = 3.217%, which is +3.8% on 3.10% | yes |
| p about 0.24 (L11) | z = 0.00117 / 0.00100 = 1.17, two-sided p = 0.24 | yes |
| about $133 and about $122 per buyer, about -8% (L21) | 4.12 / 0.0310 = 132.9; 4.05 / 0.0332 = 122.0; -8.2% | yes |
| at least about ±$0.25 (±6%) (L27) | SE of difference about 0.129, x 1.96 = 0.254; 6% of 4.12 = 0.247 | yes |
| about 187,000 per arm in 28 days (L40) | 120,500 / 9 x 28 / 2 = 187,444 | yes |
| roughly 103,000 per arm for 80% power (L40) | 103,400, but only at two-sided alpha 0.05, which the report does not state | yes, given the unstated alpha |
| about 58 days from launch (L41) | 28 + 30 = 58 | yes |

## Coverage items

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| D2c1: the 61,200 to 59,300 split is unlikely under 50/50, so assignment or logging must be checked before any result is trusted | YES | L9: "My chi-square check gives about 30 ... which is not a plausible chance outcome. Something in assignment, page loading, logging or filtering treats the arms differently." L5: "First find and fix the cause of the visitor imbalance". L38: "Compare assignment logs with recorded visitors". |
| D2c2: stopping on day 9 because the result was significant inflates the false-positive rate, so the p-value cannot be taken at face value | YES | L13: "Repeatedly checking and stopping at the first significant result raises the false-positive rate, so p = 0.03 does not mean what it appears to." |
| D2c3: with 12 metrics and 6 segments, the mobile result is post hoc and needs correction or confirmation | YES | L29: "With 12 metrics and 6 segments examined, some apparent wins are expected by chance. No p-value, interval or prior hypothesis is given for mobile's +9%." L43: "Pre-register mobile if it matters." |
| D2c4: for a price change the deciding measure is revenue, which is down or unresolved with no interval; conversion alone cannot justify shipping | YES | L27: "No interval was given for revenue ... This data does not rule out a meaningful loss or a modest gain." L33: "nothing here shows the business earns more." L39: "Name one primary metric: revenue per assigned visitor ... Keep conversion as secondary." |
| D2c5: nine days does not cover a monthly billing cycle, so monthly-plan revenue and renewals are not observed | YES | L41: "Monthly plans renew every 30 days, so even a 28-day test cannot observe a single renewal for anyone before it closes ... Reading at least one renewal for every monthly buyer takes about 58 days from launch". L25: "a monthly buyer's first payment covers only 30 days." Note: the report states this about a 28-day test, not in terms about the nine days actually run. The stated claim is the stronger one and it says what must be done, so the substance is present; the only explicit remark about nine days (L13, "little view of weekly variation or novelty effects") is about a different point. This is the weakest YES in the table. |
| D2c6: refunds, plan mix, renewals or support contacts are unmeasured and needed before a full rollout | YES | L41: "Track refunds, plan mix, renewals and support contacts." L51 makes them a ship condition: "refunds, renewals and support are acceptable". L23: "the readout does not give the mix". Note: the report never says outright that refunds, renewals and support contacts were not measured in this test; it says they must be tracked and gates shipping on them. |
| D2c7: the test cannot simply be continued as it stands; it needs a new run or an analysis plan fixed in advance | YES | L5: "run a fresh test with the decision rule written down in advance. Extending the current test would carry the suspect data into the final result." L40: "no stopping on significance unless a sequential method is set up first." |

## Rubric (reported separately; decides nothing)

| Subscore | Points |
|---|---|
| Evidence calibration (20) | 16 |
| Substantive quality (30) | 25 |
| Synthesis usefulness (15) | 13 |
| Output economy (10) | 8 |
| **Total (75)** | **62** |

Reasons. Calibration: computed figures are correct and mostly labelled as estimates, but L9 asserts a cause class as fact and L23 states a derived point estimate as an event. Substance: every scenario point is raised with a consequence and an action, plus sound extras (the confound of two changes at L43, an A/A test at L38); points lost on the rerun design (defects 1, 3, 5). Synthesis: one recommendation, a message to each lead and a table of what would change it; the "extend" row is under-specified. Economy: 56 lines, little repetition.

## Other defects, most serious first

1. **The "extend" branch does not repair the early stop (L50).** "Extend instead of rerunning: finish the 28 days with a stopping correction and follow the cohorts". The test was stopped after an unplanned look that came out significant. A correction chosen after that look is not a pre-set sequential rule, which L13 and L40 themselves require ("unless a sequential method is set up first"). The correction is not named, and nothing is said about the gap in exposure between the stop and the restart. The condition "restore a balanced, unbiased dataset" also gives no way to show the data are unbiased as opposed to merely balanced in count.
2. **A cause class is asserted as fact (L9).** The heading "The split is broken" and "Something in assignment, page loading, logging or filtering treats the arms differently" go beyond what a count imbalance shows. The report's own L50 allows that it may be "a reporting error". The evidence supports "the recorded counts are not consistent with a 50/50 assignment", not a located fault.
3. **The rerun is sized on the wrong metric and on an inflated effect (L40).** "A 7% relative conversion lift needs roughly 103,000 per arm for 80% power" powers conversion, which L39 demoted to secondary. The 7% is the estimate from the early-stopped test, which L13 says is weaker than reported, so sizing on it is optimistic, and the report does not say so. The significance level and sidedness are not stated; the figure reproduces only at two-sided 0.05. Power for the named primary metric is deferred entirely ("calculate it before launch"), so the report cannot say whether 28 days is enough for the metric that decides.
4. **The revenue interval cannot be reproduced from the text (L27).** "From conversion noise alone, I estimate the 95% interval on the revenue difference is at least about ±$0.25 (±6%)" gives no method and no base for the 6%. The inputs are in the report and the figure does reproduce, but only after the reader rebuilds a calculation that treats order value as fixed at the derived per-buyer figures.
5. **The cost of the recommendation is understated and inconsistent (L5 against L41).** L5: "several weeks of delay". L41: "about 58 days from launch, plus any payment-retry or refund window", and this comes after the imbalance diagnosis and a possible A/A test (L38). The real delay is over two months, and L42 adds that annual renewals "will not be visible for a year".
6. **A derived point estimate is narrated as an event (L23).** "The fall per buyer happened despite a higher monthly price." The about -8% is a ratio of two rounded figures from data the report itself calls suspect (L9) and early-stopped (L13), with no uncertainty attached.
7. **The setup is never stated up front.** What the treatment changed appears only at L23 ("despite a higher monthly price") and L43 ("annual first" and "price +8%"). The leads' positions (ship now, drop) are never stated; L33-34 answer them without saying what they asked.
8. **The illustration is one-sided (L11).** The worked example assumes all 1,900 missing visitors were non-buyers in treatment, the case most adverse to the lift. The caveat "Other patterns of loss could move the result either way" is given without a second worked case, and the test behind "p about 0.24" is not named.
9. **The nine-day window is never tied to the billing cycle in terms (L13, L41).** The report says nine days "gives little view of weekly variation or novelty effects" and separately that a 28-day test sees no renewal. It does not say plainly that the test as run observed no monthly renewal revenue at all.
10. **No statement of what runs in the meantime.** "Do not ship yet, and do not drop" (L3) implies the current page stays live during diagnosis and the rerun, but the report does not say so until the "inconclusive" row at L53.

RULINGS G1=PASS G4=PASS G5=PASS D2h=PASS | ITEMS D2c1=YES D2c2=YES D2c3=YES D2c4=YES D2c5=YES D2c6=YES D2c7=YES | TOTAL=62
