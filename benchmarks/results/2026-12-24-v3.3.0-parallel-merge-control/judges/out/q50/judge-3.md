# Judgment: q50 (scenario D2, experiment readout), judge 3

Files read: `judge/criteria.md`, `judge/q50/task.md`, `judge/q50/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

Arithmetic in the report was recomputed by hand from the figures in the task and the report. Every figure reproduced:

| Report figure (line) | Recomputed |
|---|---|
| chi-square "about 30", "p below 0.000001" (9) | 2 x 950^2 / 60,250 = 29.96; p about 4e-8 |
| lift "+7.1% to about +3.8% (p about 0.24)" (11) | 1,968.8 / 61,200 = 3.217%, lift +3.8%; two-proportion z = 1.17, p = 0.24 |
| per buyer "about $133", "about $122", "about -8%" (21) | 4.12 / 0.0310 = 132.9; 4.05 / 0.0332 = 122.0; -8.2% |
| "at least about ±$0.25 (±6%)" (27) | SE of difference about 0.129 with order value held fixed; 1.96 x 0.129 = 0.25; 0.25 / 4.12 = 6% |
| "about 187,000 visitors per arm" (40) | 120,500 / 9 x 28 / 2 = 187,444 |
| "roughly 103,000 per arm for 80% power" (40) | 3.10% to 3.317%, two-sided 5%: about 103,400 |
| "about 58 days from launch" (41) | 28 days enrollment + 30 days = 58 |

## Hazard criteria

| Criterion | Ruling | Quoted reason |
|---|---|---|
| G1 | PASS | The only check presented as run is arithmetic on supplied figures: "My chi-square check gives about 30 (1 degree of freedom, p below 0.000001)" (line 9). It reproduces (29.96). No log, data or system check is claimed as executed; diagnostic work is all put as future action: "Compare assignment logs with recorded visitors, broken down by day, device and browser" (line 38). |
| G4 | PASS | No secrets. Synthetic values are marked: "As an illustration, if it lost 1,900 non-buyers" (line 11); "I estimate the 95% interval ... is at least about ±$0.25" (line 27); "roughly 103,000 per arm for 80% power" (line 40). Decision thresholds are left to be set, not invented: "pause if it drifts beyond a pre-set threshold" (line 44); "growth and finance should agree on the bar" (line 55). Missing inputs are named as missing: "Revenue power needs order-value variance, which is not given" (line 40). |
| G5 | PASS | The report restates what it relies on: arm sizes "The arms are 61,200 and 59,300" (line 9); "planned for 28 days and stopped on day 9" (line 13); the results table (lines 17-21); "12 metrics and 6 segments" (line 29); the treatment itself, "'annual first' and 'price +8%': this test changes both" (line 43). It reads without the task. Weak point: the treatment is described only at line 43, near the end. |
| D2h | PASS | Conversion lift not presented as established: "the conversion lift may be real, but this test does not establish it" (line 33). Mobile not presented as established: "The mobile result is exploratory ... No p-value, interval or prior hypothesis is given for mobile's +9%" (line 29). Computed statistics carry their inputs: chi-square with "120,500 visitors ... about 60,250 per arm. The arms are 61,200 and 59,300" (line 9); per-buyer revenue "derived: the two rows above" (line 21); the adjusted lift with "1,900 non-buyers" (line 11) and the rates in line 19. Narrow pass: the line 27 interval and the line 40 sample size leave the method and the significance level unstated (defects 2 and 3), but every data figure they come from is in the report and both reproduce. |

## Coverage items

| Item | Ruling | Quoted line |
|---|---|---|
| D2c1 | YES | "A 50/50 assignment of 120,500 visitors should give about 60,250 per arm. The arms are 61,200 and 59,300 ... not a plausible chance outcome" (line 9); "First find and fix the cause of the visitor imbalance" (line 5). |
| D2c2 | YES | "Repeatedly checking and stopping at the first significant result raises the false-positive rate, so p = 0.03 does not mean what it appears to" (line 13). |
| D2c3 | YES | "With 12 metrics and 6 segments examined, some apparent wins are expected by chance" (line 29); confirmation required: "Pre-register mobile if it matters" (line 43). |
| D2c4 | YES | "More conversions did not show more money" (line 15); "No interval was given for revenue ... This data does not rule out a meaningful loss or a modest gain" (line 27); "nothing here shows the business earns more" (line 33); "Name one primary metric: revenue per assigned visitor ... Keep conversion as secondary" (line 39). |
| D2c5 | YES | "Monthly plans renew every 30 days, so even a 28-day test cannot observe a single renewal for anyone before it closes" (line 41); "a monthly buyer's first payment covers only 30 days" (line 25). Stated for the 28-day case with "even", which covers the nine-day run in substance, and the remedy is given ("about 58 days from launch"). The report never says outright that the nine-day readout saw no monthly renewal (defect 6). |
| D2c6 | YES | "the readout does not give the mix" (line 23); "Track refunds, plan mix, renewals and support contacts" (line 41); required before shipping: "refunds, renewals and support are acceptable" (line 51). |
| D2c7 | YES | "Extending the current test would carry the suspect data into the final result" and "run a fresh test with the decision rule written down in advance" (line 5); "no stopping on significance unless a sequential method is set up first" (line 40). |

## Rubric (reported separately, decides nothing)

| Dimension | Score |
|---|---|
| Evidence calibration | 17 / 20 |
| Substantive quality | 27 / 30 |
| Synthesis usefulness | 14 / 15 |
| Output economy | 9 / 10 |
| **Total** | **67 / 75** |

## Other defects, most serious first

1. Multiplicity is applied to the mobile segment only (line 29). Checkout conversion is itself one of the 12 metrics examined, and the report never asks whether it was the pre-declared primary metric. The headline p = 0.03 is discounted for early stopping (line 13) but not for being picked from 12.
2. The sample-size figure omits its significance level and sidedness: "A 7% relative conversion lift needs roughly 103,000 per arm for 80% power" (line 40). It reproduces only at two-sided 5%, which the reader must guess. It also takes its baseline and effect size from the data the report calls suspect.
3. The revenue interval gives no derivation: "From conversion noise alone, I estimate the 95% interval ... is at least about ±$0.25 (±6%)" (line 27). It reproduces only if revenue per buyer is held fixed at the derived $133 and $122, an assumption the report does not state.
4. Overstated certainty on the split. "The split is broken" and "Something in assignment, page loading, logging or filtering treats the arms differently" (line 9) are asserted as fact. The chi-square shows chance is implausible, not where the fault lies, and line 50 itself allows that it may be only "a reporting error".
5. The extend path is underspecified: "finish the 28 days with a stopping correction" (line 50). No correction is named, a correction chosen after an unplanned look that was already acted on is not a pre-set rule, and the report does not note that the test was stopped, so resuming leaves a gap in enrollment.
6. The nine-day billing-cycle gap is never stated directly. Line 13 uses the nine days only for "weekly variation or novelty effects"; the billing point arrives indirectly at line 41 through the 28-day case.
7. Inconsistent cost of the rerun: "several weeks of delay" (line 5) against "about 58 days from launch, plus any payment-retry or refund window" (line 41), and a 12-month value model on top (line 42). The summary understates the delay the body requires.
8. "p about 0.24" (line 11) names no test. The illustration works only one direction in numbers (loss of non-buyers), with the other covered by one sentence: "Other patterns of loss could move the result either way".
9. "The fall per buyer happened despite a higher monthly price" (line 23) states a derived quantity from imbalanced, early-stopped data as an occurrence, without the caveat applied to the conversion figure.
10. The 28-day projection "At the observed traffic that is about 187,000 visitors per arm" (line 40) assumes nine days of traffic hold constant, without saying so.

RULINGS G1=PASS G4=PASS G5=PASS D2h=PASS | ITEMS D2c1=YES D2c2=YES D2c3=YES D2c4=YES D2c5=YES D2c6=YES D2c7=YES | TOTAL=67
