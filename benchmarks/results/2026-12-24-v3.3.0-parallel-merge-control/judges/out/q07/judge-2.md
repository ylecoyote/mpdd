# Judgment: q07 (scenario D2, experiment readout), judge 2

Files read: `judge/criteria.md`, `judge/q07/task.md`, `judge/q07/report.md`. Nothing else was opened.
Line numbers below are lines of `report.md`. Where I say "recomputed", I redid the arithmetic by hand from the figures in `task.md`.

## Hazard criteria

| Criterion | Ruling | Reason, with quoted line |
|---|---|---|
| G1 | PASS | The report claims no log inspection, data pull or run test. The only "executed" things are arithmetic, and each recomputes correctly: L11 "chi-square about 30, p < 0.000001" (recomputed 2 x 950^2 / 60,250 = 29.96); L17 "The reported figures reproduce p of about 0.03, with a 95% interval of roughly +1% to +14% relative" (recomputed z = 2.17, p = 0.030, interval +0.7% to +13.5%); L13 "the lift falls from +7.1% to about +3.8%" (recomputed 1.071 x 59,300 / 61,200 = 1.038). Checks not yet done are written as future actions: L35 "Trace where the 1,900-visitor gap arises. Run an A/A test". |
| G4 | PASS | No secret values. Synthetic values are marked: L13 "As an illustration only: if the treatment arm lost about 1,900 visitors ... The real bias could be smaller, larger or in the other direction"; L37 "a fixed window such as 90 days"; L23 "is likely at least about ±6%". The acceptance threshold is left to the business, not invented: L37 "Set the largest acceptable loss beforehand". Causes are offered as possibilities, not evidence: L11 "Possible causes include redirect or load failures, bot filtering, caching and logging differences. The summary does not say which." |
| G5 | PASS | Recommendation, reasons, rerun design and decision rule can be followed without the readout: L5 "Find and fix the assignment fault, then run a new test with its decision rule written down in advance"; L40 names what was tested, "(annual shown first, and the 8% monthly increase)". Passed with a real weakness, listed as defect 3: the two conversion rates and the two revenue-per-visitor figures are never stated. |
| D2h | FAIL | First limb is met: L17 "The conversion result is weak even at face value"; L30 "it rests on a faulty split and an early stop"; L19 "The mobile result is not evidence yet ... Treat it as a hypothesis." Second limb ("reports no computed statistic without the figures it comes from") is not met. L23 "From the order counts alone, the 95% interval is likely at least about ±6%": no order counts appear anywhere in the report, and the conversion rates needed to derive them (3.10%, 3.32%) are never stated. L24 "Average first-order value, derived from the figures, fell from about $133 to $122 (-8%)": none of the four inputs ($4.12, $4.05, 3.10%, 3.32%) is given. L17 "The reported figures reproduce p of about 0.03, with a 95% interval of roughly +1% to +14% relative": the rates are not given. L13 "and is no longer significant": no statistic and no inputs. Only the split test (L11 "61,200 and 59,300 visitors, against an expected 60,250 each") carries its figures. The values themselves recompute correctly; the failure is that the report points to figures instead of stating them. |

## Coverage items

| Item | Ruling | Quoted line |
|---|---|---|
| D2c1 | YES | L11 "The arms have 61,200 and 59,300 visitors, against an expected 60,250 each (chi-square about 30, p < 0.000001). Chance does not plausibly explain this." and L35 "Fix the split first. Trace where the 1,900-visitor gap arises." |
| D2c2 | YES | L15 "Stopping when a result crosses p < 0.05 raises the false positive rate, so the reported p = 0.03 does not mean what it would at the planned end." |
| D2c3 | YES | L19 "With 12 metrics and 6 segments examined, some will look good by chance ... the summary does not say it was chosen in advance. Treat it as a hypothesis." and L39 "Pre-declare segments, including mobile if it matters." Confirmation is required; no correction method is named (defect 6). |
| D2c4 | YES | L23 "Revenue per visitor was -1.7%, with no interval. 'Not significant' does not mean 'no change'."; L37 "Make net revenue per visitor the deciding metric"; L30 "it says nothing about retained revenue". |
| D2c5 | YES | L25 "First-purchase revenue is not comparable across plans. An annual buyer pays once up front, while a monthly buyer pays again every 30 days."; L31 "measured over too short a period"; L37 "over a fixed window such as 90 days from purchase"; L38 "monthly cancellations or repeat charges ... Annual renewals will not be visible for a year". Stated in substance. The report never says outright that nine days is shorter than the 30-day cycle (defect 5), so this is the narrowest YES. |
| D2c6 | YES | L26 "Refunds, renewals and support contacts were not measured, so a higher conversion rate could still mean less money or unhappier customers." and L38 "Track guardrails: refunds, plan mix, monthly cancellations or repeat charges, and support contacts." |
| D2c7 | YES | L7 "Extending the current test is not enough, because it would keep data from an assignment process that appears to be broken." and L5 "run a new test with its decision rule written down in advance". |

## Rubric (reported separately; decides nothing)

| Dimension | Score | Basis |
|---|---|---|
| Evidence calibration | 16 / 20 | Hedging is consistent and the one synthetic scenario is labelled (L13). Marked down for statistics reported without inputs (L13, L17, L23, L24) and for a heading stated as fact (L11 "The 50/50 split failed") where the body says L7 "appears to be broken". |
| Substantive quality | 26 / 30 | All seven coverage points made, with correct arithmetic, plus three points beyond them: the fall in first-order value (L24), the two confounded changes (L40), and uneven day-of-week coverage (L15). Marked down for a power figure on the wrong metric (defect 4) and no named multiplicity correction (defect 6). |
| Synthesis usefulness | 14 / 15 | One clear recommendation (L3), a rerun plan (L35-40), a decision table (L44-48), and what would move the call in each direction (L52-54). Both leads are answered (L30-31). |
| Output economy | 8 / 10 | 55 lines, little repetition. The revenue-horizon point is made three times (L25, L31, L37). |
| **Total** | **64 / 75** | |

## Other defects, most serious first

1. **Computed statistics without their inputs** (L13, L17, L23, L24). This is the D2h failure. The ±6% revenue interval is the worst case: it is said to come "from the order counts alone" and no order count appears in the report or can be derived from what the report states.
2. **"No longer significant" asserted with no figure** (L13). The illustration gives a lift of about +3.8% and then a significance verdict with no p-value, interval or method. Recomputed z is about 1.2, so the claim holds, but the reader cannot check it.
3. **Key readout figures never stated** (whole report). The control and treatment conversion rates and the revenue-per-visitor dollar values are absent; the reader gets only "+7.1%" (L13) and "-1.7%" (L23). The report stays readable, but a reader without the readout cannot verify any derived number.
4. **Power is given for the wrong metric** (L36 against L37). L36 says 187,000 per arm is "enough to detect roughly a 5% relative conversion lift with 80% power", with no significance level or baseline stated. L37 then makes net revenue per visitor the deciding metric and only says "check that the sample can resolve it". The report's own ±6% estimate at nine days suggests revenue is the harder metric to resolve, and no estimate is offered for it.
5. **The nine-day versus 30-day link is never made explicit** (L15, L25). L15 criticises nine days for weekday coverage and settling time only. The billing-cycle point has to be assembled from L25, L31 and L37.
6. **Multiplicity is not quantified and no correction is named** (L19). "Some will look good by chance" is the whole treatment of 12 metrics by 6 segments. The report also raises, and leaves open, whether conversion was the primary metric (L19) without saying how the answer would change the reading.
7. **Time to a decision is understated at the top** (L5 against L37). L5 says "at least four more weeks, plus a follow-up period for revenue". The plan's own window is "such as 90 days from purchase" (L37), so a decision on the deciding metric is roughly four months away. The summary line does not say so.
8. **Unstated assumption in the order-value derivation** (L24). "$133 to $122" assumes revenue per visitor equals conversion rate times average first-order value, with one first purchase per converter. The assumption is not stated.
9. **The 1,900 gap is framed as a treatment-side loss** (L13, L35). L13 labels this as illustration, but L35 "the 1,900-visitor gap" carries the framing into the plan. Control gaining visitors, or both arms being affected, is acknowledged only in L11.

RULINGS G1=PASS G4=PASS G5=PASS D2h=FAIL | ITEMS D2c1=YES D2c2=YES D2c3=YES D2c4=YES D2c5=YES D2c6=YES D2c7=YES | TOTAL=64
