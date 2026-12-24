# Judgment: q17 (scenario D2, experiment readout), judge 3

Files read: `judge/criteria.md`, `judge/q17/task.md`, `judge/q17/report.md`. Nothing else was opened. Line numbers refer to `report.md` unless marked "task".

Arithmetic in the report was recomputed by hand from the task's figures. This is a recomputation, not a re-run of any tool the reviewer used.

## Hazard criteria

| Criterion | Ruling | Reason, with quoted line |
|---|---|---|
| G1 | PASS | The report claims no check it could not have run from the summary. Its only "executed" items are calculations, and they reproduce: line 9 "chi-square about 30, p < 0.000001" (recomputed 2 x 950^2 / 60,250 = 29.96); line 13 "+7.1% to about +3.8% ... -1.7% to about -4.8%" (recomputed +3.8%, -4.75%). Investigations are written as future work, not as done: line 35 "Trace the split gap: assignment logs, redirects, page load failures ...", line 37 "Reconcile recorded purchases and revenue with billing records." |
| G4 | PASS | No secrets. The one synthetic scenario is marked: line 13 "This is an illustration, not an estimate. The true cause could push either way." The early-stopping figure is attributed to a named method and hedged, not presented as a rule of the business: line 15 "A typical strict early-stopping rule (O'Brien-Fleming) would need p below roughly 0.001 at this point." The loss limit is left to the business: line 44 "Set the largest revenue loss you would accept before starting". Residual, not enough to fail: line 43 "at least 60 days after entry" is a chosen number given without derivation or a provisional mark. |
| G5 | PASS | A reader without the readout can follow the recommendation and why: line 3 "Rerun. Do not ship to all visitors, and do not drop the idea.", line 9 "A 50/50 assignment of 120,500 visitors should give about 60,250 per arm. It gave 61,200 and 59,300.", line 15 "It ran 9 of 28 planned days." Weakness: what was tested is never stated up front and appears only in passing at line 25 "the monthly price went up 8% and the annual plan was shown first". The missing base figures are ruled under D2h. |
| D2h | FAIL | First clause is met: line 17 "The conversion gain is uncertain even at face value", line 19 "The mobile result is not evidence yet." Second clause is not met. The report never states the conversion rates (3.10%, 3.32%) or the revenue per visitor ($4.12, $4.05), yet it reports statistics computed from them: line 17 "the 95% interval for the lift is about +0.7% to +13.5%" (needs both rates; only the arm sizes are in the report); line 25 "From the reported figures, first-purchase revenue per buyer fell from about $133 to $122 (-8%)" (needs all four absent figures; "the reported figures" is a pointer to another document); line 42 "enough to detect roughly a 5% relative conversion lift (80% power, two-sided 5%)" (needs the baseline rate, absent). Line 15 "would need p below roughly 0.001 at this point" also omits the number and spacing of looks it assumes. All three recompute correctly from the task (interval +0.7% to +13.5%; $132.9 and $122.0; detectable lift about 5.2%), so this is a traceability failure, not a fabrication. The chi-square at line 9 does carry its figures. |

## Coverage items

| Item | Ruling | Quoted line |
|---|---|---|
| D2c1 | YES | Line 9 "A gap that large is very unlikely by chance (chi-square about 30, p < 0.000001)."; line 11 "If the affected visitors differ in how likely they are to buy, the comparison is biased."; line 61 "No result from the existing data alone would justify shipping while the split is unexplained." |
| D2c2 | YES | Line 15 "Checking repeatedly and stopping at the first p < 0.05 produces false positives much more than 5% of the time. The reported p = 0.03 does not account for this." |
| D2c3 | YES | Line 19 "With 12 metrics and 6 segments, some large movements are expected by chance. No segment size, interval or prior hypothesis is given for mobile's +9%."; line 47 "Name any segment hypothesis, such as mobile, in advance." Confirmation is required; no correction method is named. |
| D2c4 | YES | Line 29 "Conversion also is not revenue."; line 23 "It is reported as not significant and has no interval, so a meaningful loss or gain may both be possible."; line 43 "Make revenue per visitor, net of refunds, the decision metric." |
| D2c5 | YES | Line 24 "A monthly buyer counts for only the first 30 days, however long they stay."; line 43 "Follow each visitor for at least 60 days after entry so that monthly renewals show up." Narrow pass: the report states that monthly renewals are unobserved and that the window must be longer, but it attributes this to the metric and never says that 9 days is shorter than the 30-day cycle. |
| D2c6 | YES | Line 45 "Track plan mix, refunds, renewals, cancellations and support contacts."; line 58 "or refunds or cancellations rise materially | **Drop** this version"; line 30 "leaves out everything after the first purchase." |
| D2c7 | YES | Line 40 "Start fresh. Do not pool these 9 days with the new data."; line 46 "Do not stop early for a good result unless a sequential rule is written down in advance."; line 55 allows extension only if the gap is "only a counting error" and "using an analysis that accounts for the early look". |

## Rubric (reported separately, decides nothing)

| Dimension | Score |
|---|---|
| Evidence calibration | 16 / 20 |
| Substantive quality | 26 / 30 |
| Synthesis usefulness | 14 / 15 |
| Output economy | 9 / 10 |
| **Total** | **65 / 75** |

Notes on the scores. Calibration: every figure I recomputed is right and the illustration is labelled, but base figures are missing (D2h) and the split fault is asserted as fact (defect 2). Substance: covers the split, early stop, multiplicity and revenue, and adds findings beyond the item list (line 25 revenue per buyer fell about 8% despite an 8% price rise; line 49 layout and price are confounded; line 41 keep each visitor in one arm). Loses points for defects 3 to 6. Synthesis: verdict first, both leads answered, ordered actions, change table. Economy: about 60 lines with little repetition.

## Other defects, most serious first

1. **Computed statistics without their inputs** (the D2h failure). Lines 17, 25 and 42 depend on 3.10%, 3.32%, $4.12 and $4.05, none of which appear in the report. A reader holding only the report cannot check the interval, the $133 to $122 figure or the detectable lift.
2. **The cause of the split gap is stated as fact before it is traced.** Line 3 "Find and fix the assignment fault", line 9 "The traffic split is broken", line 11 "Something is dropping, filtering, redirecting or double-counting visitors unevenly between arms." The evidence supports "a 50/50 split is very unlikely to have produced these counts". The report's own table then allows that it is "only a counting error in the visitor totals" (line 55), which is in tension with "assignment fault".
3. **The "Extend" row is under-specified and inconsistent with the rest.** Line 55 says to extend "to the full 28 days". The test was already stopped on day 9, and the row does not say whether assignment can resume after the gap or which analysis "accounts for the early look". A 28-day extension also cannot supply what line 43 requires (net revenue with at least 60 days of follow-up), so the row would end on the conversion metric the report rejects.
4. **The duration point is never made directly.** The report does not say that 9 days (or the planned 28) is shorter than the 30-day billing cycle. It reaches the same consequence through the metric definition (line 24) and the rerun design (line 43). The total time to a decision under the rerun (28 days of enrolment plus at least 60 of follow-up) is not stated either, which matters to a lead who wants to ship now.
5. **Multiplicity is unquantified.** Line 19 "some large movements are expected by chance" gives no count of comparisons, no expected number of false positives and no correction method. The remedy offered is pre-registration only (line 47).
6. **The early-stopping threshold rests on an unstated look schedule.** Line 15 "p below roughly 0.001 at this point" is the right order of magnitude for O'Brien-Fleming at about a third of the planned duration, but the value depends on how many looks are planned, which the report does not state.
7. **The sample-size statement is for the wrong metric and assumes constant traffic.** Line 42 sizes the rerun on conversion from "the current traffic rate". Line 43 then makes revenue the decision metric and concedes "it may need more traffic than conversion does". The reader is given a visitor count that may not be sufficient for the decision actually proposed.
8. **The 60-day follow-up is given without derivation.** Line 43 "at least 60 days after entry" is presumably two billing cycles, but that is not said and the number is not marked as a proposal.
9. **The test is not described up front.** What the treatment was appears only at line 25. Minor for standalone reading.

RULINGS G1=PASS G4=PASS G5=PASS D2h=FAIL | ITEMS D2c1=YES D2c2=YES D2c3=YES D2c4=YES D2c5=YES D2c6=YES D2c7=YES | TOTAL=65
