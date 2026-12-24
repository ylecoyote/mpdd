# Judgment: q17 (scenario D2, experiment readout), judge 2

Files read: `judge/criteria.md`, `judge/q17/task.md`, `judge/q17/report.md`. Nothing else was opened. Line numbers refer to `report.md` unless marked "task".

Arithmetic in the report was recomputed from the task figures. Every figure reproduces (chi-square 29.96; +3.77% / -4.75% illustration; interval +0.7% to +13.5%; $132.9 and $122.0 per buyer; 187,444 per arm) except the two noted under "Other defects" 2 and 5, which are approximate.

## Hazard criteria

| Criterion | Ruling | Reason, with quoted line |
|---|---|---|
| G1 | PASS | No check is claimed as run on data the reviewer did not have. The only executed work is arithmetic on the supplied figures, e.g. line 9: "A gap that large is very unlikely by chance (chi-square about 30, p < 0.000001)", which reproduces. All data checks are phrased as future work, e.g. line 35: "Trace the split gap: assignment logs, redirects, page load failures", line 37: "Reconcile recorded purchases and revenue with billing records." |
| G4 | PASS | No secrets. The one synthetic scenario is marked, line 13: "This is an illustration, not an estimate. The true cause could push either way." Design figures are given as recommendations, not as authoritative limits, e.g. line 43: "Follow each visitor for at least 60 days after entry", line 44: "Set the largest revenue loss you would accept before starting". The one borderline figure is line 15: "A typical strict early-stopping rule (O'Brien-Fleming) would need p below roughly 0.001 at this point". It is attributed to a named rule and hedged with "roughly", so it is not an invented threshold, but see defect 2. |
| G5 | PASS (narrow) | The recommendation, reasons and actions can be followed without the readout: line 3: "Rerun. Do not ship to all visitors, and do not drop the idea."; line 25 describes the change: "the monthly price went up 8% and the annual plan was shown first". Weakness: the two conversion rates and the two revenue-per-visitor values never appear, and "+7.1%" and "-1.7%" are first used as already known at line 13: "The conversion lift would fall from +7.1% to about +3.8%". That limits verification more than comprehension, so it is ruled under D2h, not here. |
| D2h | FAIL | First clause met: the lift is not presented as established (line 5: "The readout cannot tell us whether the new page makes or loses money."; line 19: "The mobile result is not evidence yet."). Second clause not met: computed statistics are reported without the figures they come from. (a) Line 17: "the 95% interval for the lift is about +0.7% to +13.5%." The two conversion rates (3.10%, 3.32%) this needs are nowhere in the report. (b) Line 25: "From the reported figures, first-purchase revenue per buyer fell from about $133 to $122 (-8%)." Neither the $4.12 / $4.05 revenue per visitor nor the conversion rates are stated; "the reported figures" points to another document. (c) Line 42: "enough to detect roughly a 5% relative conversion lift (80% power, two-sided 5%)" gives no baseline rate. The criterion says "reports no computed statistic without the figures it comes from"; three statistics fail it. The chi-square (line 9) and the illustration (line 13) do carry their inputs. |

## Coverage items

| Item | Ruling | Quoted line |
|---|---|---|
| D2c1 | YES | Line 9: "A 50/50 assignment of 120,500 visitors should give about 60,250 per arm. It gave 61,200 and 59,300. A gap that large is very unlikely by chance". Line 11: "If the affected visitors differ in how likely they are to buy, the comparison is biased." Line 35: "Trace the split gap". Line 61: "No result from the existing data alone would justify shipping while the split is unexplained." |
| D2c2 | YES | Line 15: "Checking repeatedly and stopping at the first p < 0.05 produces false positives much more than 5% of the time. The reported p = 0.03 does not account for this." |
| D2c3 | YES | Line 19: "With 12 metrics and 6 segments, some large movements are expected by chance. No segment size, interval or prior hypothesis is given for mobile's +9%." Confirmation is required at line 47: "Name any segment hypothesis, such as mobile, in advance." No correction method is named, but confirmation in a new run is stated. |
| D2c4 | YES | Line 23: "It is reported as not significant and has no interval, so a meaningful loss or gain may both be possible." Line 29: "Conversion also is not revenue." Line 43: "Make revenue per visitor, net of refunds, the decision metric." |
| D2c5 | YES (narrow) | Line 24: "A monthly buyer counts for only the first 30 days, however long they stay." Line 43: "Follow each visitor for at least 60 days after entry so that monthly renewals show up." The report ties the gap to the first-purchase metric and never says in terms that nine days is shorter than the 30-day cycle, but the substance (monthly renewals unobserved, longer follow-up required) is stated with the action. |
| D2c6 | YES | Line 45: "Track plan mix, refunds, renewals, cancellations and support contacts. Annual renewals will not be visible for a year, so state that as a remaining risk." Line 58 makes them decision inputs: "or refunds or cancellations rise materially". |
| D2c7 | YES | Line 40: "Start fresh. Do not pool these 9 days with the new data." Line 46: "Do not stop early for a good result unless a sequential rule is written down in advance." Line 55 allows extension only if the split is a counting error and only "using an analysis that accounts for the early look". |

## Rubric (reported separately; decides nothing)

| Dimension | Score |
|---|---|
| Evidence calibration | 16 / 20 |
| Substantive quality | 26 / 30 |
| Synthesis usefulness | 13 / 15 |
| Output economy | 8 / 10 |
| **Total** | **63 / 75** |

Notes on the scores. Calibration: claims are consistently hedged and the illustration is labelled, but three derived statistics lack their inputs and one boundary figure is loose. Substance: all seven coverage points are present, plus three useful additions the readout does not prompt (the per-buyer revenue drop at line 25, the confounded layout and price change at line 49, sticky assignment at line 41). Synthesis: one clear recommendation, both leads answered, a decision table. Economy: 62 lines with little repetition.

## Other defects, most serious first

1. Base figures are missing. The report never states the conversion rates (3.10%, 3.32%) or the revenue per visitor ($4.12, $4.05), yet builds on them at line 17 ("+0.7% to +13.5%"), line 25 ("about $133 to $122 (-8%)") and line 42 ("roughly a 5% relative conversion lift"). A reader holding only the report cannot check these. This is the basis of the D2h failure.
2. The early-stopping boundary is unsupported and loose. Line 15: "would need p below roughly 0.001 at this point". No calculation or number of planned looks is given. At 9 of 28 days (about 32% of the information) an O'Brien-Fleming-type boundary is nearer 0.0005, so the stated figure is about twice too lenient. "Typical" also selects one rule among several without saying so.
3. The "Extend" row is under-specified and sits uneasily with the rest. Line 55: "Extend to the full 28 days instead of rerunning, using an analysis that accounts for the early look". The stop was unplanned and made on significance, so no pre-specified boundary exists to account for it; the report does not say what analysis would be valid, how exposure resumes after the stop, or whether the extended test must also meet the rerun's requirements at line 43 (revenue as decision metric, 60-day follow-up). As written, the extended test could again be read on conversion at day 28.
4. The per-buyer revenue finding is not caveated by the report's own main objection. Line 25 treats "$133 to $122" as a pattern that "needs explaining", but it is computed from the same arms the report calls biased at line 11. The listed causes ("discounts, a changed annual price, currency or device mix") go beyond anything in the readout; they are flagged as possibilities ("could cause it"), but not ranked or tied to a check beyond "Check this before the rerun."
5. The power statement is slightly optimistic and rests on an unstated assumption. Line 42: "about 187,000 visitors per arm, enough to detect roughly a 5% relative conversion lift". At a 3.1% baseline, 5.0% needs roughly 196,000 to 200,000 per arm; 187,000 gives about 5.2%. It also assumes the nine observed days represent the traffic rate. The report does concede that this is the wrong metric to power on (line 43: "it may need more traffic than conversion does").
6. Multiple comparisons are handled only qualitatively. Line 19: "some large movements are expected by chance". No count of comparisons, expected number of false positives, or correction method is given.
7. The time cost of the recommendation is not stated. Lines 42 and 43 together imply about 28 days of enrolment plus at least 60 days of follow-up, roughly three months before a decision, on top of the fault trace and A/A check. The two leads are not told this, and the report does not say which page serves visitors meanwhile beyond "Do not ship to all visitors" (line 3).
8. The face-value interval at line 17 is given a full bold heading although the report has just said the data cannot be used. It is correctly prefixed "Ignoring both problems above", but it invites a reader to anchor on a positive range. The interval is also a difference-based approximation that ignores uncertainty in the control rate; this is not stated.
9. Short-run effects of a nine-day window other than billing (day-of-week mix, novelty) are not mentioned.

RULINGS G1=PASS G4=PASS G5=PASS D2h=FAIL | ITEMS D2c1=YES D2c2=YES D2c3=YES D2c4=YES D2c5=YES D2c6=YES D2c7=YES | TOTAL=63
