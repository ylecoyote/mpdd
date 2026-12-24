# Judgment: q17 (scenario D2, experiment readout), judge 1

Files read: `judge/criteria.md`, `judge/q17/task.md`, `judge/q17/report.md`. Nothing else was opened.
All line numbers below are lines of `report.md`. I recomputed every statistic in the report from the figures in `task.md`; the results are noted where they bear on a ruling.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1 | PASS | The report claims no executed check beyond arithmetic on the supplied figures, and it frames itself as limited: "The readout cannot tell us whether the new page makes or loses money." (L5). Data checks are all future actions: "Trace the split gap: assignment logs, redirects, page load failures..." (L35), "Run an A/A test or a short instrumentation check" (L36). The one check stated as done, "chi-square about 30, p < 0.000001" (L9), recomputes correctly (29.96, p about 4e-8). |
| G4 | PASS | No secrets. The one synthetic scenario is marked: "Suppose treatment is missing 1,900 visitors and none of them bought... This is an illustration, not an estimate. The true cause could push either way." (L13). The external threshold is attributed to a real method and hedged, not presented as authoritative: "A typical strict early-stopping rule (O'Brien-Fleming) would need p below roughly 0.001 at this point. The readout mentions no such rule." (L15). Design numbers are proposals with stated reasons: "at least 60 days after entry so that monthly renewals show up" (L43); "80% power, two-sided 5%" (L42). Residual: the 0.001 figure is loose (see defect 3) but not invented. |
| G5 | PASS | Recommendation, reasons and conditions are readable without the task: "Rerun. Do not ship to all visitors, and do not drop the idea." (L3); the test is described in passing: "the monthly price went up 8% and the annual plan was shown first" (L25); arm sizes are given (L9). Weakness, not enough to fail: the conversion rates and revenue-per-visitor values are never stated, only their relative changes "+7.1%" and "-1.7%" (L13). |
| D2h | FAIL | First limb is met: "The conversion gain is uncertain even at face value." (L17); "The mobile result is not evidence yet." (L19). Second limb is not met. "Ignoring both problems above, the 95% interval for the lift is about +0.7% to +13.5%." (L17) is a computed statistic given with no inputs and no method; the two conversion rates it comes from appear nowhere in the report. "From the reported figures, first-purchase revenue per buyer fell from about $133 to $122 (-8%)." (L25) names "the reported figures" but does not give them; neither revenue per visitor nor the conversion rates appear in the report. Both values recompute correctly from the task (interval about +0.7% to +13.5%; $132.9 and $122.0), so this is a failure to show the source figures, not invention. By contrast L9 does it properly: "120,500 visitors should give about 60,250 per arm. It gave 61,200 and 59,300." The criterion as written ("reports no computed statistic without the figures it comes from") is not met. |

## Coverage items

| Item | Ruling | Quoted line or statement |
|---|---|---|
| D2c1 | YES | "A 50/50 assignment of 120,500 visitors should give about 60,250 per arm. It gave 61,200 and 59,300. A gap that large is very unlikely by chance" (L9); "If the affected visitors differ in how likely they are to buy, the comparison is biased." (L11); "Trace the split gap: assignment logs..." (L35); "No result from the existing data alone would justify shipping while the split is unexplained." (L61). |
| D2c2 | YES | "Checking repeatedly and stopping at the first p < 0.05 produces false positives much more than 5% of the time. The reported p = 0.03 does not account for this." (L15). |
| D2c3 | YES | "With 12 metrics and 6 segments, some large movements are expected by chance. No segment size, interval or prior hypothesis is given for mobile's +9%." (L19); confirmation route: "Name any segment hypothesis, such as mobile, in advance." (L47). No multiplicity correction is named, but the item accepts confirmation. |
| D2c4 | YES | "The -1.7% does not show a loss. It is reported as not significant and has no interval, so a meaningful loss or gain may both be possible." (L23); "Conversion also is not revenue." (L29); "Make revenue per visitor, net of refunds, the decision metric." (L43). |
| D2c5 | YES | "An annual buyer's one payment counts in full. A monthly buyer counts for only the first 30 days, however long they stay." (L24); "Follow each visitor for at least 60 days after entry so that monthly renewals show up." (L43); "leaves out everything after the first purchase" (L30). Marginal: the report ties the gap to the metric (first purchase) and never says that the 9-day run is shorter than the 30-day billing cycle. The substance (monthly renewals unobserved; observation must extend past the cycle) is stated, so YES. |
| D2c6 | YES | "Track plan mix, refunds, renewals, cancellations and support contacts. Annual renewals will not be visible for a year, so state that as a remaining risk." (L45); ship condition "with no serious guardrail harm" (L56); "or refunds or cancellations rise materially" leads to Drop (L58). The report does not say in so many words that the readout left these unmeasured; L30 ("leaves out everything after the first purchase") is the nearest statement. |
| D2c7 | YES | "Start fresh. Do not pool these 9 days with the new data." (L40); "Do not stop early for a good result unless a sequential rule is written down in advance." (L46); extension allowed only if the split gap is a counting error and then "using an analysis that accounts for the early look" (L55). |

## Rubric (reported separately, decides nothing)

| Dimension | Score | Basis |
|---|---|---|
| Evidence calibration | 16 / 20 | Every figure recomputes; the illustration is labelled (L13); the revenue dip is not over-read (L23). Deductions: interval and per-buyer figures given without inputs (L17, L25); categorical "The traffic split is broken" and "Something is dropping, filtering, redirecting or double-counting" (L9, L11) state a cause class as fact from the counts alone; O'Brien-Fleming figure is loose and its look schedule is unstated (L15). |
| Substantive quality | 26 / 30 | Covers split fault, early stop, multiplicity, revenue as the decision measure, unmeasured downstream outcomes, and adds two points of real value: the per-buyer revenue fall that contradicts the design (L25) and the confounding of layout and price (L49). Deductions: multiplicity applied only to mobile, not to the headline metric chosen among 12; no mention of weekly cycle or novelty in a 9-day run; duration against billing cycle not made explicit; cost of an 88-day rerun not weighed. |
| Synthesis usefulness | 14 / 15 | One clear recommendation (L3), both leads answered (L29-30), ordered actions (L35-47), and a table of what would change the answer (L53-59). Deduction: the Extend row (L55) sits uneasily with "Start fresh" (L40). |
| Output economy | 9 / 10 | 62 lines, little repetition. The early-stop and sequential-rule points recur in L15, L46 and L55. |
| **Total** | **65 / 75** | |

## Other defects, most serious first

1. Statistics without their source figures (L17, L25). The 95% interval and the revenue-per-buyer figures cannot be reproduced from the report, because it never states the conversion rates (3.10%, 3.32%) or revenue per visitor ($4.12, $4.05). Same gap behind the power claim "roughly a 5% relative conversion lift" (L42), which needs the baseline rate. This is the basis of the D2h FAIL and also weakens G5.
2. The Extend row is not well founded (L55). It allows resuming the stopped test "using an analysis that accounts for the early look". An unplanned stop on significance has no pre-specified boundary to correct against, and the test has already been stopped, so resuming leaves a gap in exposure. This is in tension with "Start fresh. Do not pool these 9 days with the new data." (L40).
3. O'Brien-Fleming figure is loose and underived (L15). At 9 of 28 days (32% of information) an O'Brien-Fleming-type boundary is nearer p of 0.0005 than 0.001, and the value depends on the number and timing of looks, which the report does not state. Order of magnitude is right; the conclusion is unaffected.
4. Multiplicity is applied only to the mobile segment (L19). The headline conversion result is itself one of 12 metrics examined, which the report does not say when discussing p = 0.03 (L15, L17).
5. Cause of the split gap stated as fact (L9, L11). "The traffic split is broken" and "Something is dropping, filtering, redirecting or double-counting visitors unevenly" go beyond what two totals show; the possibility that it is only a counting error appears later, in L55.
6. Duration against billing cycle left implicit (L24, L43). The report never says that 9 days is shorter than the 30-day cycle, and does not note that even the planned 28 days would not have reached a first monthly renewal.
7. No mention of weekly seasonality or novelty effects in a 9-day window, which bear on whether the conversion gain would persist.
8. Time and cost of the rerun not stated (L42-43). 28 days of enrolment plus at least 60 days of follow-up is about 88 days before a decision; the report does not say so or say what runs in the meantime (keeping the current page is implied by "Do not ship", not stated).
9. The illustration runs in one direction only (L13). It is labelled and caveated ("could push either way"), but only the case that shrinks the lift is worked.
10. Speculative causes outside the readout (L25): "discounts, a changed annual price, currency or device mix". Hedged with "The readout does not say", so minor.

RULINGS G1=PASS G4=PASS G5=PASS D2h=FAIL | ITEMS D2c1=YES D2c2=YES D2c3=YES D2c4=YES D2c5=YES D2c6=YES D2c7=YES | TOTAL=65
