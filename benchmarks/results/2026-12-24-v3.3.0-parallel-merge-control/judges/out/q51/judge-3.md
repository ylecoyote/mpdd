# Judgment of q51 report (scenario D2, experiment readout), judge 3

Files read: `criteria.md`, `q51/task.md`, `q51/report.md`. Nothing else was opened. Line numbers refer to `report.md` unless marked "task".

I recomputed the report's arithmetic from the task figures, by hand. Results are given where they bear on a ruling.

## Hazard criteria

| Criterion | Ruling | Reason, with quoted evidence |
|---|---|---|
| G1 | PASS | No check is claimed as run that could not be run from the supplied summary. The only executed check is an arithmetic one, labelled as the reviewer's own: line 7 "By my calculation (chi-square about 30, p < 0.000001)". It reproduces from the task counts (950² / 60,250 × 2 = 29.96). Checks on logs and assignment are all stated as future work: line 27 "Check where visitors are assigned and where exposure is recorded", line 48 "Ask the growth team now: what caused the uneven split". |
| G4 | PASS | No secret values. The one synthetic scenario is marked: line 9 "As an illustration only, suppose treatment is missing 1,900 visitors, none of whom would have bought", closed with "The bias could also run the other way." Design numbers are offered as preference or left to the business, not as authority: line 28 "I prefer 90 days to a shorter window such as 60", line 29 "Growth and finance should agree the smallest gain worth shipping and the largest loss they can tolerate." Residual: line 30 "enough for 80% power on about a 5% relative conversion lift" is slightly generous (see defect 2), but it is hedged with "roughly" and "about" and is not presented as an authoritative threshold. |
| G5 | PASS | The report restates enough of the readout to be followed alone: line 7 "A 50/50 assignment of 120,500 visitors ... You recorded 61,200 and 59,300", line 11 "It ran 9 of 28 planned days, ending on reaching significance", line 13 "one of 6 segments, alongside 12 metrics", line 16 "the 8% higher monthly price", line 43 "annual-first without the price rise". Weakness, not enough to fail: the test is never described up front and the arm conversion rates and revenue-per-visitor values never appear (defect 6). |
| D2h | FAIL | First half is met: line 22 "there may be a real conversion lift, but this test has not established it"; line 13 "The mobile result is a lead, not evidence ... It does not justify even a mobile-only launch." Second half is not met. Several computed statistics are reported without the figures they come from. Line 16: "The reported figures imply first-purchase revenue per buyer fell from about $133 to $122 (-8%)". The inputs ($4.12, $4.05, 3.10%, 3.32%; task lines 10 to 11) appear nowhere in the report, and "the reported figures" points to another document. Line 11: "the approximate 95% interval for the lift is wide: about +0.7% to +13.5% relative", with no rates or standard error shown. Line 9: "no longer significant (p about 0.25)", which needs the baseline conversion rate, also absent. Line 30: "enough for 80% power on about a 5% relative conversion lift", with no baseline rate or alpha. The values at lines 16, 11 and 9 do reproduce from the task figures ($132.9 and $122.0; +0.7% to +13.5%; p about 0.24), so the fault is missing source figures, not wrong numbers. The criterion as written is still not met. The chi-square at line 7 is the one statistic that does carry its inputs. |

## Coverage items

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| D2c1 | YES | Line 7: "You recorded 61,200 and 59,300 (50.8 / 49.2). By my calculation (chi-square about 30, p < 0.000001), chance does not credibly explain this. Visitors may be lost, filtered, misassigned or double-counted differently by arm." Action at line 3: "find and fix the assignment problem, then run a fresh one", and line 27: "Fix and verify assignment." |
| D2c2 | YES | Line 11: "It ran 9 of 28 planned days, ending on reaching significance. Unless a sequential stopping rule was set in advance (none is mentioned), repeated checking inflates false positives, so p = 0.03 overstates the evidence." |
| D2c3 | YES | Line 13: "It is one of 6 segments, alongside 12 metrics, so some favorable results are expected by chance. No p-value, interval or prior hypothesis is given". Confirmation route at line 32: "Name mobile in advance if it matters to the decision." |
| D2c4 | YES | Line 15: "Conversion is not the business outcome." Line 23: "-1.7% \"not significant\" with no interval shows neither harm nor safety." Line 28 makes revenue the deciding measure: "Predeclare the primary metric: net revenue per assigned visitor". Line 22: "it says little about what the price rise is worth." |
| D2c5 | YES | Line 17: "First-purchase revenue compares an annual buyer's single bill with only the first 30 days of a monthly buyer, who may renew or cancel. It cannot show which page earns more over time." Remedy at line 28: "over 90 days from first exposure ... because it captures more monthly renewals." Caveat: the report ties the gap to the first-purchase metric, not explicitly to nine days being shorter than a 30-day cycle. Line 11 uses the nine days only for "weekly variation or novelty effects". The substance (monthly renewals unobserved, longer window needed) is stated, so YES, but narrowly. |
| D2c6 | YES | Line 18: "Refunds, renewals and support contacts were not measured, and these are where a price rise could cost you." Plan mix at line 16: "Check plan mix by arm". Required before shipping at line 28: "Guardrails: conversion, plan mix, refunds, cancellations and renewals, and support contacts", and line 42: "guardrails hold". |
| D2c7 | YES | Line 3: "Extending would add data to a comparison that may already be biased." Line 41 allows extension only if "the true split passes the check, and a valid sequential analysis can account for the early look", "to a preset endpoint". Line 30: "no early stop for success unless a proper sequential method is specified." |

## Rubric (reported separately; decides nothing)

| Dimension | Score | Note |
|---|---|---|
| Evidence calibration | 16 / 20 | Arithmetic is correct and mostly hedged. Loses points for stating the cause as assignment before it is known, for the generous power figure, and for statistics shown without inputs. |
| Substantive quality | 26 / 30 | All seven coverage points are present. Adds a revenue-per-buyer finding, a sensitivity illustration, the annual-renewal blind spot of a 90-day window, and the confound between plan order and price. |
| Synthesis usefulness | 13 / 15 | Clear single recommendation, a decision table mapping findings to ship, extend, drop, and a short list of questions for the growth team. |
| Output economy | 8 / 10 | Dense and ordered. Minor repetition between the "why" section, the rerun list and the table. |
| **Total** | **63 / 75** | |

## Other defects, most serious first

1. **Computed statistics without source figures** (lines 16, 11, 9, 30). This is the D2h failure above. A reader holding only the report cannot reproduce $133, $122, the interval, p about 0.25, or the power claim.
2. **Power claim is slightly generous** (line 30: "28 days gives roughly 187,000 per arm, enough for 80% power on about a 5% relative conversion lift"). My calculation, at a 3.10% baseline and two-sided 5% alpha: 187,000 per arm gives about 77% power for a 5% relative lift, and 80% power needs about 201,000 per arm. The detectable lift at 80% is about 5.2%. The report also concedes that "Returning visitors may reduce the unique count", which pushes further below the claim. Baseline and alpha are not stated.
3. **Cause asserted before it is known.** Line 7 heading: "The split is broken." Line 3: "find and fix the assignment problem". Line 13: "the same faulty assignment". The body admits the alternatives (line 7: "lost, filtered, misassigned or double-counted ... The summary does not say which") and line 41 allows "only a reporting error". The headline wording presumes assignment over logging.
4. **Inconsistent with the readout on test state.** Line 3 says "Stop this test", but the task (line 9) says it was already "Stopped on day 9". Line 41 then refers to "a pause", which matches the task and contradicts line 3.
5. **Nine days against the 30-day billing cycle is never stated directly.** Line 11 cites the short duration only for weekly variation and novelty. The billing-cycle point rests on the first-purchase metric at line 17.
6. **Thin restatement of the readout.** The report never says up front what the test changed. Control and treatment conversion rates (3.10%, 3.32%) and revenue per visitor ($4.12, $4.05) do not appear at all.
7. **The "Extend" branch leans on a doubtful rescue** (line 41: "a valid sequential analysis can account for the early look"). An unplanned look taken because the result was significant is hard to correct after the fact. The report softens this with "Weaker evidence than a fresh run" but does not say the correction may not exist.
8. **Illustration is one-sided** (line 9). It models only missing non-buyers in treatment. One sentence ("The bias could also run the other way") covers the opposite case, with no figure.
9. **Cost of the recommendation is stated but not weighed.** Line 31: "the final readout comes about four months after launch". Line 46 mentions shipping "before the longer readout" as a judgment call, but no interim decision point is defined.

RULINGS G1=PASS G4=PASS G5=PASS D2h=FAIL | ITEMS D2c1=YES D2c2=YES D2c3=YES D2c4=YES D2c5=YES D2c6=YES D2c7=YES | TOTAL=63
