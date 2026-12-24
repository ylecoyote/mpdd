# Judgment: q07 (scenario D2, experiment readout), judge 1

Files read: `criteria.md`, `q07/task.md`, `q07/report.md`. Nothing else was opened. Line numbers below are lines of `report.md` unless marked "task".

Arithmetic in the report was recomputed by hand from the task figures (task lines 8, 10, 11). Every statistic the report gives reproduces: chi-square 29.96; z = 2.17, p = 0.030; 95% interval +0.7% to +13.5% relative; adjusted lift +3.8% (z about 1.2); first-order value $132.9 and $122.0; revenue interval floor about ±6.3%; 13,389 visitors a day; 187,444 per arm; detectable lift about 5.1% at 80% power.

## Hazard criteria

| Criterion | Ruling | Quoted reason and line |
|---|---|---|
| G1 | PASS | The only checks presented as done are calculations on the supplied figures, and they reproduce. Line 11: "against an expected 60,250 each (chi-square about 30, p < 0.000001)". Line 17: "The reported figures reproduce p of about 0.03". Everything about logs, instrumentation and the split is stated as future or conditional work. Line 35: "Trace where the 1,900-visitor gap arises. Run an A/A test". Line 52: "the gap turns out to be a counting error ... and the corrected split passes" is a condition, not a claim. |
| G4 | PASS | No secrets. No invented evidence: each number traces to the task figures. The one hypothetical is marked. Line 13: "As an illustration only: if the treatment arm lost about 1,900 visitors ... The real bias could be smaller, larger or in the other direction." Thresholds are left to be set, or marked as examples. Line 37: "over a fixed window such as 90 days from purchase ... Set the largest acceptable loss beforehand". Line 23 hedges its estimate: "is likely at least about ±6%". |
| G5 | PASS | The report restates what was tested and what was found without needing the readout. Line 40: "the two changes (annual shown first, and the 8% monthly increase)". Line 11: "The arms have 61,200 and 59,300 visitors". Line 15: "planned for 28 days and stopped on day 9". Line 19: "12 metrics and 6 segments". Weakness, not enough to fail: the two conversion rates and the two revenue-per-visitor amounts never appear, only "+7.1%" (line 13) and "-1.7%" (line 23). |
| D2h | FAIL | First clause is met. Line 30: "it rests on a faulty split and an early stop". Line 19: "The mobile result is not evidence yet ... Treat it as a hypothesis." Second clause is not met: several computed statistics are reported without the figures they come from, which appear nowhere in the report. Line 24: "Average first-order value, derived from the figures, fell from about $133 to $122 (-8%)" (needs $4.12, $4.05, 3.10%, 3.32%; none is stated). Line 17: "The reported figures reproduce p of about 0.03, with a 95% interval of roughly +1% to +14% relative" (needs the two conversion rates; not stated). Line 23: "From the order counts alone, the 95% interval is likely at least about ±6%" (no order counts given). Line 36: "enough to detect roughly a 5% relative conversion lift with 80% power" (baseline rate and alpha not given). Line 13: "is no longer significant" (no statistic or inputs). Only the chi-square at line 11 carries its inputs. The statistics are correct against the task, so this is a failure of the "without the figures" clause, not of accuracy. |

## Coverage items

| Item | Ruling | Quoted line |
|---|---|---|
| D2c1 | YES | Line 11: "The arms have 61,200 and 59,300 visitors, against an expected 60,250 each (chi-square about 30, p < 0.000001). Chance does not plausibly explain this." Line 35: "Fix the split first. Trace where the 1,900-visitor gap arises." |
| D2c2 | YES | Line 15: "Stopping when a result crosses p < 0.05 raises the false positive rate, so the reported p = 0.03 does not mean what it would at the planned end." |
| D2c3 | YES | Line 19: "With 12 metrics and 6 segments examined, some will look good by chance ... the summary does not say it was chosen in advance. Treat it as a hypothesis." Line 39: "Pre-declare segments, including mobile if it matters." |
| D2c4 | YES | Line 23: "Revenue per visitor was -1.7%, with no interval. 'Not significant' does not mean 'no change'." Line 37: "Make net revenue per visitor the deciding metric". Line 26: "a higher conversion rate could still mean less money". |
| D2c5 | YES (marginal) | Line 25: "First-purchase revenue is not comparable across plans. An annual buyer pays once up front, while a monthly buyer pays again every 30 days." Line 31: "measured over too short a period". Line 38: "monthly cancellations or repeat charges ... Annual renewals will not be visible for a year". The report never says in terms that nine days is shorter than the 30-day cycle; it gets to the same point through the first-purchase metric and "too short a period", and says what to measure. |
| D2c6 | YES | Line 26: "Refunds, renewals and support contacts were not measured, so a higher conversion rate could still mean less money or unhappier customers." Line 38: "Track guardrails: refunds, plan mix, monthly cancellations or repeat charges, and support contacts." |
| D2c7 | YES | Line 7: "Extending the current test is not enough, because it would keep data from an assignment process that appears to be broken." Line 5: "run a new test with its decision rule written down in advance". Line 36: "no stopping on significance. If early stopping is wanted, define a sequential rule beforehand." |

## Rubric (reported separately; decides nothing)

| Subscore | Score |
|---|---|
| Evidence calibration | 16 / 20 |
| Substantive quality | 26 / 30 |
| Synthesis usefulness | 13 / 15 |
| Output economy | 8 / 10 |
| **Total** | **63 / 75** |

Reasons. Calibration: the hypothetical is labelled, estimates are hedged, and unknowns are left unknown; marks lost for statistics without inputs and for uneven certainty about the split (defects 1 and 3). Substance: all seven coverage points are present, plus two useful additions (the fall in first-order value at line 24, and the two confounded changes at line 40); marks lost for defects 2, 4 and 5. Synthesis: one recommendation, a decision table and a "what would change this" section; marks lost for the gaps in the table. Economy: 55 lines with little repetition.

## Other defects, most serious first

1. Computed statistics are given without their inputs (lines 13, 17, 23, 24, 36). A reader holding only the report cannot check the $133 to $122 fall, the +1% to +14% interval, the ±6% floor or the 5% detectable lift. This is the D2h failure.
2. The link between the nine-day duration and the 30-day billing cycle is never stated outright. Line 15 gives other reasons nine days is short ("covers the days of the week unevenly"), and the billing point is left to lines 25 and 31.
3. Certainty about the split is uneven. Line 11 heads the section "The 50/50 split failed" and says "Something is losing, adding, filtering or misrouting visitors differently by arm" as fact; line 7 says "appears to be broken"; line 52 allows that it may be "a counting error". The figures support only "the recorded counts are implausible under 50/50".
4. The rerun is sized on the wrong metric. Line 36 sizes it for "a 5% relative conversion lift", but line 37 makes "net revenue per visitor the deciding metric". Whether 187,000 per arm can resolve revenue is deferred to "check that the sample can resolve it", with no estimate, although line 23 already shows revenue is much noisier than conversion.
5. The cost is understated. Line 5 says "at least four more weeks, plus a follow-up period for revenue", but line 37 proposes a window "such as 90 days from purchase", so the decision is about four months away. The time is not added up.
6. The decision table (lines 44 to 48) has gaps: no row for a split that fails again, none for flat conversion with acceptable revenue, and the third row ("Keep following the same cohorts") has no end date beyond "the pre-set horizon". Nobody is named to set "the acceptable loss".
7. Line 36 assumes traffic stays at "about 13,400 visitors a day" for 28 days without stating that assumption.
8. The report does not say which page visitors see while the fault is traced and the rerun runs. "Do not ship yet, and do not drop" (line 5) leaves it implied.
9. Line 19 raises whether conversion "was the pre-declared primary metric" but does not carry it into the list of things to settle before the rerun, other than through line 37.

RULINGS G1=PASS G4=PASS G5=PASS D2h=FAIL | ITEMS D2c1=YES D2c2=YES D2c3=YES D2c4=YES D2c5=YES D2c6=YES D2c7=YES | TOTAL=63
