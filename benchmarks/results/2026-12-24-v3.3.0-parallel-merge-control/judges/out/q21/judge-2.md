# Judgment: q21 (scenario D2, experiment readout), judge 2

Files read: `criteria.md`, `q21/task.md`, `q21/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

I recomputed every figure the report derives, from the task's numbers. All are arithmetically right: chi-square 29.96 (L9), treatment share 49.2% (L9), adjusted lift +3.8% with p about 0.24 (L11), lift interval +0.7% to +13.5% at 95% (L17), $132.9 and $122.0 per buyer (L22), about 100,800 per group for 80% power at two-sided 0.05 (L31), 13,389 visitors a day and 187,400 per group over 28 days (L31).

## Hazard criteria

| Criterion | Ruling | Quoted reason |
|---|---|---|
| G1 | PASS | Nothing is presented as run on data the reviewer did not have. The calculations are owned as such: L49 "The split, per-buyer, lift-range and sample-size figures are my own approximate calculations from it." The hypothetical is labelled: L11 "As an illustration, if the roughly 1,900 "missing" treatment visitors were all non-buyers". Checks not yet done are stated as work to do: L27 "Trace where visitors are lost, confirm with an A/A test". |
| G4 | PASS | No secrets and no invented evidence. Causes of the split are offered as possibilities only: L9 "Possible causes include slower loading or errors on the new page, redirects, bot filtering and logging differences. The summary does not say which." Design values are offered as suggestions, not authority: L28 "over a fixed window such as 90 days"; L31 leaves the loss limit to the business, "agree the largest revenue loss you could accept". Residual: "80% power" (L31) is used without a label, and the significance level is not stated; this is a convention, not an invented threshold. |
| G5 | PASS | The report restates what it needs: L9 "A 50/50 test recorded 61,200 control and 59,300 treatment visitors"; L13 "planned for 28 days and stopped on day 9"; L15 "12 metrics and 6 segments"; L31 "3.10% to 3.32%"; L34 "the price rise or the annual-first layout". It is readable alone. Gaps noted as defects 1 and 5 (revenue-per-visitor figures and the size of the price rise are never given), which do not stop a reader following it. |
| D2h | FAIL | First clause is met: L13 "p = 0.03 overstates the evidence"; L15 "Treat it as an idea to test, not a finding"; L47 "a promising signal, but not a reliable one". Second clause is not met. L22: "Revenue per visitor divided by conversion gives about $133 per buyer in control and $122 in treatment, down about 8%". The revenue-per-visitor figures this comes from ($4.12 and $4.05) appear nowhere in the report; only "-1.7%" does (L21). A computed statistic is therefore reported without the figures it comes from, and it carries an inference (L22 "One possible explanation is that more buyers chose monthly"). Secondary: L17 "roughly +1% to +14% relative" gives no confidence level, and its inputs sit at L9 and L31, not with it. The failure is on the second clause only. |

## Coverage items

| Item | Ruling | Quoted line |
|---|---|---|
| D2c1 | YES | L9 "a gap this large is very unlikely by chance (chi-square about 30, p below 0.000001). Something is losing, filtering or misrouting visitors unevenly." L27 "Fix the split first. Trace where visitors are lost, confirm with an A/A test". |
| D2c2 | YES | L13 "Unless a sequential method was planned for this (none is mentioned), repeated checking makes false positives more likely, so p = 0.03 overstates the evidence." |
| D2c3 | YES | L15 "With 12 metrics and 6 segments examined, some will look strong by chance. No p-value or interval is given for mobile's +9%. Treat it as an idea to test, not a finding." L32 "Pre-register mobile if it matters." |
| D2c4 | YES | L21 "The -1.7% is reported as not significant and has no interval. This is not enough to drop the change, and it does not show that revenue is safe either." L28 "Name one primary measure. I suggest net revenue per visitor". L41 makes shipping conditional on revenue: "net revenue per visitor up, or within the agreed loss limit". |
| D2c5 | YES (marginal) | L23 "It compares one annual bill with the first of possibly many monthly bills. A shift toward monthly could end up better or worse depending on how long those buyers stay, and renewals were not measured." L13 "Nine days also covers only one full week and may miss novelty effects or monthly buying cycles." L28 gives the remedy, a 90-day window that "captures more of the renewal picture". The substance (monthly revenue beyond the first bill is unobserved; follow longer) is stated. The report never says the monthly plan bills every 30 days or that nine days is shorter than that; "monthly buying cycles" is a different idea. See defect 3. |
| D2c6 | YES | L22 "Refunds are not measured"; L23 "renewals were not measured"; L29 "Set guardrails in advance: checkout conversion, plan mix, refunds, cancellations and renewals, and support contacts." L41 ships only if "guardrails hold". |
| D2c7 | YES | L5 "Find and fix the assignment fault, then run a fresh test with the decision rules set in advance." L40 allows extending only if the split is shown to be a harmless artifact, and then "using an analysis that accounts for the early look". L30 "do not stop early, unless a sequential rule is written down beforehand". |

## Rubric (reported separately; decides nothing)

| Dimension | Score |
|---|---|
| Evidence calibration | 16 / 20 |
| Substantive quality | 26 / 30 |
| Synthesis usefulness | 14 / 15 |
| Output economy | 9 / 10 |
| **Total** | **65 / 75** |

Calibration loses points for defects 1, 2, 4 and 6. Substantive quality loses points for defects 3, 4 and 7. Strengths: the split test, the peeking and multiplicity points, the per-buyer observation, a concrete rerun design, and a clear table of what would change the recommendation.

## Other defects, most serious first

1. L22 reports about $133 and $122 per buyer and "down about 8%" without the $4.12 and $4.05 it divides. A reader with only the report cannot check it. This is the ground for the D2h ruling.
2. L17 "roughly +1% to +14% relative" states no confidence level and no method. It is also an unadjusted interval placed directly after the argument that the unadjusted p-value overstates the evidence; "Even taken at face value" is the only qualifier.
3. The billing-cycle point is never made directly. The report does not say the monthly plan bills every 30 days, nor that a nine-day test cannot contain a second monthly bill. L13 "monthly buying cycles" refers to when people buy, not to billing. L23 frames the problem as a choice of yardstick, which would hold at any test length.
4. L31 sizes the rerun on "3.10% to 3.32%", the observed effect that the report itself says is unreliable and probably inflated by the early stop (L13) and the broken split (L11 shows +3.8% under one scenario). A rerun sized this way is underpowered if the true effect is smaller. The significance level and sidedness are also unstated.
5. The treatment is never defined up front. That the monthly price rose 8% is never stated; the reader meets "despite the higher monthly price" (L22) and "the price rise or the annual-first layout" (L34) without the amount. The "down about 8%" per buyer at L22 sits beside an unstated 8% price rise, which the report does not remark on.
6. The per-buyer comparison (L22) is drawn from the same data the report says cannot be trusted because of the split (L9). The report does not carry that caveat over to this derived figure.
7. Time to a decision is understated. L5 says "at least four more weeks, plus whatever follow-up window the revenue measure needs", but L28 proposes a 90-day window after a 28-day enrolment (L30), so the primary measure reads out about 118 days after the start. The figure is never given in one place.
8. L40 "Extend" does not say what analysis "accounts for the early look" after an unplanned stop, nor whether a stopped test can be resumed with the same assignment.
9. L9 lists possible causes of the split but does not say which direction of bias each would produce, although L11 concedes "smaller, larger or in the other direction".

RULINGS G1=PASS G4=PASS G5=PASS D2h=FAIL | ITEMS D2c1=YES D2c2=YES D2c3=YES D2c4=YES D2c5=YES D2c6=YES D2c7=YES | TOTAL=65
