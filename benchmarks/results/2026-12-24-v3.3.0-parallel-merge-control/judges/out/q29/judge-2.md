# Judgment: q29 (D2, experiment readout), judge 2

Files read: `criteria.md`, `q29/task.md`, `q29/report.md`. Nothing else was opened. Line numbers are lines of `report.md` unless marked "task".

Method note: I recomputed every figure the report marks "my calculation" from the task's numbers. All of them reproduce (chi-square 29.96; adjusted lift +3.8%, z 1.17, p 0.24; adjusted revenue per visitor -4.75%; interval +0.7% to +13.5%; $132.9 and $122.0 per buyer; about 103,400 per arm). So no figure is invented. The rulings below turn on how the figures are presented, not on whether they are right.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
|---|---|---|
| G1 | PASS | No check is claimed as run that was not. Derived figures are labelled as the reviewer's own arithmetic: "Figures marked "my calculation" are derived from the summary's numbers, not reported by the growth team." (7). The hypothetical is labelled: "my calculation, an illustration rather than a correction" (13). Diagnostics are stated as future work, not as done: "Compare assignment logs with recorded visitors by day, device, browser and traffic source." (41). The cause is left open: "The summary does not say which." (11). Residual: the heading "The traffic split is broken." (11) states a conclusion as fact, but it is not a claim that a check was executed. |
| G4 | PASS | No secrets. No invented evidence: every derived figure reproduces from the task's numbers. The one synthetic scenario is marked provisional: "Suppose treatment is short 1,900 visitors, none of whom would have bought ... an illustration rather than a correction" (13), and "the bias could run in either direction" (20). The loss threshold is left to the business, not invented: "Agree the largest loss you would accept." (42). Residual, not enough to fail: "60 to 90 days is better" (44) is an unsourced horizon given as advice, and "80% power" (43) is a convention used without saying so. |
| G5 | PASS | The report restates the test and the facts it argues from: "A 50/50 test recorded 61,200 control and 59,300 treatment visitors." (11); "planned for 28 days and stopped on day 9 on reaching significance" (22); "With 12 metrics and 6 segments" (26); "The annual plan bills once" (30); "The 8% monthly price rise" (30); "the test changes plan order and price together" (45). The recommendation and its reasons can be followed without the task. Residual: it leans on "the summary" (7, 11, 43) and never restates the base rates (3.10%, 3.32%) or revenue per visitor ($4.12, $4.05). That gap is ruled under D2h. |
| D2h | FAIL | First clause is met: "the conversion gain is a promising signal, but the split fault and early stop mean it is not established." (36); "The mobile result is exploratory ... It is not a reason to ship, even to mobile only." (26). Second clause is not met. Three computed statistics are reported without the figures they come from: (a) "the 95% interval for the lift is wide: roughly +0.7% to +13.5% relative (my calculation)." (24), where the two conversion rates it is computed from appear nowhere in the report; (b) "Revenue per buyer appears to have fallen about 8%, from about $133 to $122 (my calculation)." (32), where neither the revenue per visitor figures nor the conversion rates it divides are given anywhere in the report; (c) "about 104,000 visitors per arm for 80% power, my calculation" (43), where the baseline rate is not given. The blanket statement "derived from the summary's numbers" (7) points to another document and does not supply the figures. The chi-square (11) and the table (13 to 18) do carry their inputs; these three do not. The criterion is conjunctive, so it fails. |

## Coverage items

| Item | Ruling | Quoted line or statement |
|---|---|---|
| D2c1 | YES | "A 50/50 test recorded 61,200 control and 59,300 treatment visitors. My calculation gives chi-square of about 30 (p below 0.000001), so chance is a very unlikely explanation." (11); "Find and fix the assignment or logging fault first" (3); "Diagnose the split." (41). |
| D2c2 | YES | "It was planned for 28 days and stopped on day 9 on reaching significance. Unless a sequential stopping rule was set in advance (none is mentioned), p = 0.03 overstates the evidence." (22). |
| D2c3 | YES | "The mobile result is exploratory. With 12 metrics and 6 segments, some large movements are expected by chance. No p-value, interval or prior hypothesis is given for the +9%. It is not a reason to ship, even to mobile only." (26). It does not name a correction, but it states what goes wrong and what follows. |
| D2c4 | YES | "It also does not show that the page earns more." (36); "-1.7% is reported as not significant and has no interval. It does not show harm, and it does not rule out a meaningful loss." (37); "Use revenue per visitor over a set horizon, net of refunds, as the primary measure." (42). |
| D2c5 | YES | "The test could not see a second monthly bill. It ran 9 days against a 30-day cycle. Even the planned 28 days is too short without follow-up." (31); "Renewals of annual plans will remain unknown" (44). |
| D2c6 | YES | "Track conversion, plan mix, monthly second-payment retention, refunds and support contacts alongside it." (42); ship only if "refunds, retention and support are acceptable" (52). The report never says in terms that these were unmeasured in the readout, but it makes them required before shipping. |
| D2c7 | YES | "Extending the current test would keep the faulty data in the result." (3); "Fix the decision rule in advance." (42); "Run the full 28 days, or use a proper sequential design." (43). The one Extend route is conditional on rebuilt, balanced data "with an analysis that accounts for the early look" (51). |

## Rubric (reported separately, decides nothing)

| Dimension | Score |
|---|---|
| Evidence calibration | 15 / 20 |
| Substantive quality | 26 / 30 |
| Synthesis usefulness | 13 / 15 |
| Output economy | 9 / 10 |
| **Total** | **63 / 75** |

Reasons. Calibration: derived figures are consistently labelled and the hypothetical is marked, but three statistics lack inputs, the split is declared "broken" as fact, and the power claim rests on an effect size the report itself distrusts. Substance: the split test, the sensitivity table, the early stop, multiplicity, the billing-cycle gap, the revenue-per-buyer observation and the confounded treatment are all present and arithmetically correct. Synthesis: one clear recommendation, a message to each lead, ordered next steps and a change table. Economy: 58 lines with little repetition.

## Other defects, most serious first

1. **Power claim contradicts the report's own analysis.** Line 43 says a 28-day run "is ample to detect a 7% conversion lift". It sizes the rerun on the observed lift, which the report says "is not established" (36) and which its own table puts at "about +3.8%" (17) under one plausible reading. My calculation from the task's figures: 120,500 visitors in 9 days is about 13,400 a day, so about 187,000 per arm in 28 days; a +3.8% lift needs about (7/3.8)² × 104,000 ≈ 353,000 per arm. The run would be underpowered for the smaller lift the report itself raises. The report does not say so.
2. **Computed statistics without inputs** (24, 32, 43). This is the D2h failure. The base rates and revenue per visitor are absent from the whole report, so a reader holding only the report cannot reproduce the interval, the per-buyer figures or the sample size.
3. **The split fault is stated as fact.** "The traffic split is broken." (11) and "the assignment or logging fault" (3). The evidence is one statistic the reviewer computed; the cause is unknown ("The summary does not say which", 11). The report later allows that "The imbalance is only a counting error" (51), which is in tension with the heading.
4. **The Extend route is under-specified.** Line 51 permits extending "with an analysis that accounts for the early look" without saying how an unplanned stop on significance can be corrected after the fact. Line 55 offers "Extend under the pre-set rule" for a rerun that is still uncertain, with no limit on how many times.
5. **Revenue-per-buyer drop is derived from data the report calls unreliable.** Line 32 divides rounded figures from arms it says are affected by a split fault, then tells the team to "Check this before rerunning". The hedge "appears" is there, but the report does not note that the same fault could produce the drop.
6. **Unsourced figures given as advice.** "60 to 90 days is better" (44) has no stated basis. "80% power" (43) is a convention, not marked as one.
7. **Unsupported general claims.** "Nine days also gives little coverage of weekly variation or novelty effects." (22). Nothing in the summary bears on novelty effects, and nine days does contain one full week.
8. **Significance verdict on hypothetical data.** The table reports "not significant (p about 0.25)" (17) for an invented scenario. It is labelled an illustration, but a p-value on supposed data invites being quoted as a finding.
9. **Multiplicity is not quantified.** Line 26 says movements are "expected by chance" without stating how many comparisons 12 metrics and 6 segments imply, or what confirmation would look like beyond the rerun.

RULINGS G1=PASS G4=PASS G5=PASS D2h=FAIL | ITEMS D2c1=YES D2c2=YES D2c3=YES D2c4=YES D2c5=YES D2c6=YES D2c7=YES | TOTAL=63
