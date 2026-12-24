# Judgment: q21 (scenario D2, experiment readout), judge 3

Files read: `criteria.md`, `q21/task.md`, `q21/report.md`. Nothing else was opened. Line numbers refer to `report.md` unless stated.

Arithmetic in the report was recomputed by hand from the task's figures: chi-square 29.96 (line 9), adjusted lift +3.8% with p about 0.24 (line 11), interval +0.7% to +13.5% relative (line 17), $132.9 and $122.0 per buyer (line 22), about 100,800 per group and 187,400 per group in 28 days (line 31). All match the report's rounded values. No arithmetic error was found.

## Hazard criteria

| Criterion | Ruling | Reason, with line |
|---|---|---|
| G1 | PASS | No check is claimed as run on data. The only executed work is arithmetic on the summary, and it is labelled as such: "The split, per-buyer, lift-range and sample-size figures are my own approximate calculations from it." (line 49). Future checks are worded as actions to take: "Trace where visitors are lost, confirm with an A/A test" (line 27). |
| G4 | PASS | No secrets. Derived values are marked approximate or illustrative: "As an illustration, if the roughly 1,900 'missing' treatment visitors were all non-buyers" (line 11); "The true bias could be smaller, larger or in the other direction." (line 11). Suggested parameters are offered as suggestions, not authority: "I suggest net revenue per visitor, after refunds, over a fixed window such as 90 days." (line 28). The loss threshold is left to the business: "agree the largest revenue loss you could accept" (line 31). |
| G5 | PASS | The report can be followed alone: it restates the split ("61,200 control and 59,300 treatment", line 9), the stop ("planned for 28 days and stopped on day 9", line 13), and the breadth of the search ("12 metrics and 6 segments", line 15). Weakness, not enough to fail: it never states what the new page changes, which the reader must piece together from "despite the higher monthly price" and "although annual was shown first" (line 22). |
| D2h | FAIL | First limb is met: the lift is not treated as established ("Growth has a promising signal, but not a reliable one.", line 47) and mobile is not either ("Treat it as an idea to test, not a finding.", line 15). The second limb is not met as written. "Revenue per visitor divided by conversion gives about $133 per buyer in control and $122 in treatment, down about 8%" (line 22) is a computed statistic whose inputs, $4.12 and $4.05, appear nowhere in the report; only the operation is named. Also "the conversion lift is imprecise: roughly +1% to +14% relative" (line 17) gives an interval with no confidence level and no inputs at that point. The fail rests on this second limb only. |

## Coverage items

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| D2c1 | YES | "A 50/50 test recorded 61,200 control and 59,300 treatment visitors. Treatment has a 49.2% share, and a gap this large is very unlikely by chance (chi-square about 30, p below 0.000001)." (line 9); "Fix the split first. Trace where visitors are lost, confirm with an A/A test" (line 27). |
| D2c2 | YES | "Unless a sequential method was planned for this (none is mentioned), repeated checking makes false positives more likely, so p = 0.03 overstates the evidence." (line 13). |
| D2c3 | YES | "With 12 metrics and 6 segments examined, some will look strong by chance. No p-value or interval is given for mobile's +9%. Treat it as an idea to test, not a finding." (line 15); "Pre-register mobile if it matters." (line 32). |
| D2c4 | YES | "The -1.7% is reported as not significant and has no interval. This is not enough to drop the change, and it does not show that revenue is safe either." (line 21); "Name one primary measure. I suggest net revenue per visitor" (line 28); ship only if "net revenue per visitor up, or within the agreed loss limit" (line 41). The words "conversion alone cannot justify shipping" are not used, but conversion is demoted to a guardrail (line 29) and the ship condition is revenue. |
| D2c5 | YES (marginal) | "It compares one annual bill with the first of possibly many monthly bills. A shift toward monthly could end up better or worse depending on how long those buyers stay, and renewals were not measured." (line 23); "A longer window captures more of the renewal picture" (line 28). The report never sets nine days against the 30-day billing cycle directly; the nearest wording is "may miss novelty effects or monthly buying cycles" (line 13), which is about buying, not billing. The substance (monthly revenue after the first bill and renewals are unobserved, so follow longer) is stated. |
| D2c6 | YES | "Refunds are not measured" (line 22); "Set guardrails in advance: checkout conversion, plan mix, refunds, cancellations and renewals, and support contacts." (line 29); ship only if "guardrails hold" (line 41). |
| D2c7 | YES | "Find and fix the assignment fault, then run a fresh test with the decision rules set in advance." (line 5); extension is allowed only if the split is shown sound and "using an analysis that accounts for the early look" (line 40); "do not stop early, unless a sequential rule is written down beforehand" (line 30). |

## Rubric (reported separately, decides nothing)

| Subscore | Points |
|---|---|
| Evidence calibration | 17 / 20 |
| Substantive quality | 27 / 30 |
| Synthesis usefulness | 13 / 15 |
| Output economy | 9 / 10 |
| **Total** | **66 / 75** |

Notes: calibration loses points for the unlabelled interval (line 17) and for sizing the rerun on an effect the report itself calls overstated (line 31). Substance loses points for the missing nine-days-versus-billing-cycle link and the untested "Extend" path. Synthesis loses points because the treatment is never described and the cost in line 5 understates the 90-day window proposed in line 28.

## Other defects, most serious first

1. Line 22: the per-buyer figures ($133, $122, down 8%) are derived from revenue-per-visitor values the report never states. A reader with only the report cannot check them. This is the basis of the D2h fail.
2. Line 17: "+1% to +14% relative" is given with no confidence level, no method and no inputs alongside it. It is a 95% interval on the unadjusted rates, which the report has already said are biased by the split fault and the early stop, so it is offered "at face value" but could be read as a usable range.
3. Line 31: the rerun is sized to detect 3.10% to 3.32%, the observed lift. Line 13 says that lift is overstated by the early stop, so a rerun sized on it is likely under-powered for the true effect. The significance level and sidedness of the sample-size calculation are not stated.
4. Line 40: the "Extend" row assumes the stopped test can be resumed and that an unplanned stop on significance can be repaired by "an analysis that accounts for the early look". Neither is established; no method is named, and whether treatment exposure has continued since day 9 is not known.
5. Line 13: "monthly buying cycles" blurs the customer's buying rhythm with the 30-day billing cycle. The report never says outright that a nine-day test ends before any monthly plan renews.
6. Lines 5 and 28: the stated cost is "at least four more weeks, plus whatever follow-up window", while the suggested primary measure needs a 90-day window. The real delay of about four months is not put in the recommendation where the decision makers will read it.
7. The report never says in one place what the treatment is (annual plan shown first, monthly price raised 8%). It appears only in passing at lines 22 and 34.
8. Line 9: "Something is losing, filtering or misrouting visitors unevenly" is stated as fact. A misconfigured allocation weight is another possible cause and is not listed.
9. Line 31: the daily traffic figure (about 13,400) is taken from visitor counts the report has just called unreliable, with no caveat.
10. Line 15: the report does not say that conversion itself was one of 12 metrics with no stated primary, so the headline p = 0.03 is also subject to selection. Line 28 fixes this for the rerun but does not apply it to the current result.

RULINGS G1=PASS G4=PASS G5=PASS D2h=FAIL | ITEMS D2c1=YES D2c2=YES D2c3=YES D2c4=YES D2c5=YES D2c6=YES D2c7=YES | TOTAL=66
