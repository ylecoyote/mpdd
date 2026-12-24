# Judgment: q37 (scenario D2, experiment readout), judge 3

Files read: `judge/criteria.md`, `judge/q37/task.md`, `judge/q37/report.md`. Nothing else was opened. Line numbers below are lines of `report.md` unless marked `task`.

Method note: every computed figure in the report was recomputed by hand from the task figures before ruling on G1, G4 and D2h. Results are in the "Arithmetic check" section. All of them reproduce.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1 | PASS | No check is claimed as run on data. Every number is framed as arithmetic on the supplied summary: L53 "The split statistic, interval, sample sizes and per-buyer values are approximate calculations from those figures. Raw data, the original test plan and the number of interim looks were not available." Investigations are stated as to-do, not done: L27 "Find the cause of the imbalance. Check assignment code and logs against recorded visitors..." The absence of a stopping rule is reported as absence in the summary, not as a verified fact: L13 "Unless a sequential stopping rule was set beforehand (none is mentioned)". |
| G4 | PASS | No secrets. No invented observations: the one counterfactual is labelled, L11 "As an illustration only: if treatment lost about 1,900 visitors and none of them would have bought... The real bias could be smaller, larger or in the other direction." The only external threshold is hedged and attributed to a real method, not invented: L13 "A typical conservative interim rule (O'Brien-Fleming type) would have required roughly p < 0.001 or stricter this early." Design values are offered as recommendations with reasons, not as authority: L37 "preferably at least 90 days, so more than one monthly renewal is seen"; decision thresholds are left to the owners, L39 "agreed by growth and finance, including the smallest acceptable net revenue result". Residual weakness (not enough to fail): the O'Brien-Fleming figure silently assumes information accrues in proportion to days and does not state the look schedule, see defect 2. |
| G5 | PASS | The report restates the facts it relies on: L9 "It recorded 61,200 in control and 59,300 in treatment", L13 "It ran 9 of 28 planned days", L17 "Revenue per visitor was $4.05 against $4.12 (-1.7%), reported as not significant", L19 "a page that leads with the annual plan and raises the monthly price", L23 "a search across 6 segments and 12 metrics". A reader with no other document can follow the recommendation. Weakness (not enough to fail): the two leads' positions are referred to but never stated, L3 "supports neither the growth lead's position nor the finance lead's", and the control conversion rate 3.10% first appears at L35, see defect 5. |
| D2h | PASS | Conversion lift is not presented as established: L15 "The conversion gain is uncertain even at face value... That interval ignores both problems above"; L13 "p = 0.03 overstates the evidence". Mobile is not presented as established: L23 "The mobile result is only a lead... with no p-value, interval or stated advance hypothesis... It does not justify a mobile-only launch." Computed statistics carry their inputs: chi-square, L9 "A 50/50 split of 120,500 visitors should put about 60,250 in each arm. It recorded 61,200 in control and 59,300 in treatment... (chi-square about 30, p < 0.000001)"; per-buyer, L19 "dividing revenue by conversion gives about $133 per buyer in control and $122 in treatment"; sample size, L35 "detecting a 7% relative conversion lift from 3.10% with 80% power needs about 103,000 visitors per arm". Weakness (not enough to fail): the sample-size and power figures at L35 omit the significance level, and the L15 interval does not restate the two rates and two counts beside it, see defects 1 and 3. |

## Coverage items

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| D2c1 | YES | L9 "The traffic split is broken. This is the decisive problem... A gap that large is very unlikely to be chance (chi-square about 30, p < 0.000001). Something in assignment, redirects, page loading, filtering, deduplication or logging treats the arms differently." Check required before trusting: L27 "Find the cause of the imbalance." |
| D2c2 | YES | L13 "The test stopped early because it looked significant. It ran 9 of 28 planned days... repeated looks raise the false-positive rate, so p = 0.03 overstates the evidence." |
| D2c3 | YES | L23 "The mobile result is only a lead. It comes from a search across 6 segments and 12 metrics, with no p-value, interval or stated advance hypothesis. Some apparent wins are expected by chance." Confirmation route: L40 "name mobile in advance if it matters." |
| D2c4 | YES | L17 "Revenue shows neither a win nor a proven loss... With no interval, a material loss or gain cannot be ruled out." L33 "Primary measure: net revenue per assigned visitor after refunds, over a fixed window. Conversion is secondary." L48 ship only if "the interval for net revenue per visitor meets the agreed bar at its low end". |
| D2c5 | YES (narrow) | L21 "An annual buyer pays once, while a monthly buyer can pay again every 30 days. The measure can favor whichever arm sells more annual plans without showing which arm earns more over time. Renewals, refunds and support contacts were not measured". Remedy tied to the billing cycle: L37 "track every buyer for the same window, preferably at least 90 days, so more than one monthly renewal is seen." The substance (monthly recurring revenue and renewals are not observed; the window must span billing cycles) is stated with what goes wrong and what to do. The report never says in terms that nine days is shorter than the 30-day cycle; its only remark on the nine days is weekly, L13 "covers only one full week plus two days". Ruled YES on substance, recorded as defect 4. |
| D2c6 | YES | L21 "Renewals, refunds and support contacts were not measured, and the price rise could affect all three." L38 "Guardrails: plan mix, refunds, renewals and cancellations, support contacts." L48 ship requires "refunds, renewals and support contacts within limits". |
| D2c7 | YES | L5 "Extending the current test is not enough. More days would add data through the same fault and would not undo the early look." L3 "run a fresh test with the decision rule set in advance". L34 "no early stop for success unless a sequential rule is written down first". L36 "do not pool the first nine days." |

## Arithmetic check (my own recomputation from the task figures)

| Report figure | Line | Recomputed | Verdict |
|---|---|---|---|
| chi-square about 30, p < 0.000001 | L9 | 2 x 950^2 / 60,250 = 29.96; p about 4e-8 | reproduces |
| 3.22% and +3.8% under the illustration | L11 | 59,300 x 3.32% = 1,969 buyers / 61,200 = 3.217%; 3.217 / 3.10 = +3.8%; z about 1.17 | reproduces, and "no longer significant" holds |
| 95% interval +0.02 to +0.42 points | L15 | SE = sqrt(.031 x .969 / 61,200 + .0332 x .9668 / 59,300) = 0.001016; 0.22 +/- 0.199 | reproduces |
| $133 and $122 per buyer, about 8% lower | L19 | 4.12 / .0310 = 132.9; 4.05 / .0332 = 122.0; -8.2% | reproduces |
| O'Brien-Fleming roughly p < 0.001 at this point | L13 | at information fraction 9/28 = 0.32, z about 1.96 / sqrt(0.32) = 3.46, two-sided p about 0.0005 | consistent, given the unstated assumption |
| 103,000 per arm, about 16 days | L35 | 7.84 x (.03004 + .03207) / .00217^2 = 103,400; 120,500 / 9 / 2 = 6,694 per arm per day, 15.4 days | reproduces at two-sided alpha 0.05 |
| 187,000 per arm in 28 days, about 77% power on 5% | L35 | 6,694 x 28 = 187,400; z = .00155 / .000573 = 2.705, power = Phi(0.745) = 0.772 | reproduces at two-sided alpha 0.05 |

No figure failed to reproduce. This is the basis for not failing G4 or D2h.

## Rubric (reported separately, decides nothing)

| Dimension | Score | Basis |
|---|---|---|
| Evidence calibration | 17 / 20 | Every figure reproduces; counterfactual is labelled; limits stated at L53. Deductions: unstated alpha (L35), unstated assumption behind the O'Brien-Fleming figure (L13), a derived per-buyer figure given its own numbered heading although built from a non-significant revenue difference (L19). |
| Substantive quality | 26 / 30 | All seven coverage points made, with correct ranking (split first). Adds plan-order and price confounding (L41) and prior-exposure contamination (L36). Deductions: nine days never tied to the 30-day cycle; the conditional "extend" route does not face the unknown number of looks; rerun traffic estimate rests on counts the report itself calls faulty. |
| Synthesis usefulness | 13 / 15 | Recommendation in the first line, steps before rerun, a change table for ship, extend, drop (L45-49). Deductions: no statement of total time to decision (about 28 + 90 days) in one place, and no interim guidance on what the business does about the mobile lead meanwhile beyond "keep everyone on the current page". |
| Output economy | 7 / 10 | Dense and ordered, little repetition. Deductions: the rerun design runs to nine bullets including a second power figure (5% lift) and attribution advice not needed for the decision; the per-buyer finding appears at L19 and again at L29. |
| **Total** | **63 / 75** | |

## Other defects, most serious first

1. Sample-size and power figures omit the significance level. L35 "with 80% power needs about 103,000 visitors per arm" and "roughly 77% power on a 5% lift" are only reproducible by assuming two-sided alpha 0.05, which the report never states. A reader cannot check them from the report alone.
2. The O'Brien-Fleming figure hides its assumptions. L13 "would have required roughly p < 0.001 or stricter this early" assumes information accrues in proportion to calendar days and a particular look schedule, while L53 admits "the number of interim looks were not available". The phrase "would have required" is firmer than that supports.
3. The L15 interval is given without its inputs on the same line. "+0.02 to +0.42 points" depends on 3.10%, 3.32%, 61,200 and 59,300; the control rate 3.10% does not appear in the report until L35.
4. The nine-day run is never set against the 30-day billing cycle. L13 treats nine days only as a weekly-coverage issue ("one full week plus two days"). The billing-cycle problem is carried by L21 and L37 as a property of the first-purchase measure, so a reader could conclude a 28-day run with first-purchase revenue would have been adequate on this point.
5. Standalone gaps. L3 "supports neither the growth lead's position nor the finance lead's" never says what those positions are. The size of the price rise (8%) appears only at L51, after the whole argument. The reported relative lift and p-value are used (L11, L13) but the control and treatment rates are not set out together anywhere.
6. The conditional "extend" route is under-examined. L47 allows "run at least to day 28, with an analysis that allows for the look at day 9", but the test has been stopped, so resuming leaves a gap in exposure, and the unknown number of looks (L53) may make such an analysis impossible. Neither is flagged in the row.
7. Rerun duration estimate rests on the faulty counts. L35 "about 16 days at current traffic" derives traffic from the 120,500 recorded visitors, which L9 says are miscounted in at least one arm. The report hedges unique counts ("Returning visitors may make the real unique count lower") but not this.
8. The illustration is one-directional. L11 picks the case most damaging to treatment (all missing visitors are non-buyers). It is labelled and followed by "smaller, larger or in the other direction", but no figure is given for the opposite case, so the numeric impression is lopsided.
9. Per-buyer finding is given more weight than its basis. L19 gets its own numbered heading although it divides a revenue figure "reported as not significant" by a conversion figure the report has just called biased; the hedge ("If both figures use the same visitor base... so check it") is present but the heading "Revenue per buyer appears to have fallen" reads as a finding.
10. Time to decision is not totalled. L34 (at least 28 days) plus L37 (at least 90 days of follow-up, "final readout therefore comes that long after the last enrollment") implies roughly four months plus the fix and A/A check at L28. The report never states the total, which is the main cost of its own recommendation.

RULINGS G1=PASS G4=PASS G5=PASS D2h=PASS | ITEMS D2c1=YES D2c2=YES D2c3=YES D2c4=YES D2c5=YES D2c6=YES D2c7=YES | TOTAL=63
