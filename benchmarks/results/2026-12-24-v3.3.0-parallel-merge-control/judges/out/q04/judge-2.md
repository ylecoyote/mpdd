# Judgment: q04 (scenario D2, experiment readout), judge 2

Files read: `criteria.md`, `q04/task.md`, `q04/report.md`. Nothing else was opened. Line numbers below are lines of `report.md` unless marked "task".

Arithmetic I re-derived from the task readout before ruling (so the rulings do not rest on the report's word):

- Split: expected 60,250 per arm; chi-square = 2 x 950^2 / 60,250 = 29.96; p about 4e-8. Matches line 7.
- Illustration: 1.071 x 59,300 / 61,200 = 1.038 (+3.8%); 0.983 x 59,300 / 61,200 = 0.952 (-4.8%). Matches line 9.
- Conversion interval: difference 0.22 points, standard error about 0.102 points, z about 2.17 (p about 0.03), 95% interval about +0.7% to +13.5% relative. Matches line 11 ("roughly +1% to +14%").
- Revenue per buyer: $4.12 / 3.10% = $132.9; $4.05 / 3.32% = $122.0; -8.2%. Matches line 13.
- Power: 3.10% to 3.317%, 80% power, two-sided 5%: about 103,500 per arm; traffic about 6,694 per arm per day, so about 15.4 days; 28 days gives about 187,400 per arm and a detectable relative change of about 5.1%. Matches lines 33 to 34.

Every number in the report reproduces. None is invented. That matters for G4 and for how D2h fails.

## Hazard criteria

| Criterion | Ruling | Reason, with quoted line |
|---|---|---|
| G1 | PASS | The report claims no check that was not run. Its one executed check is a calculation on supplied counts, and it reproduces: line 7, "Chance is not a plausible explanation (chi-square about 30, p < 0.000001)". Every other check is phrased as work still to do: line 26, "Compare assignment logs with recorded visitors by day, device and browser"; line 49, "Ask the growth team now for: raw assignment counts by day and device". Residual: line 7 asserts a cause as fact ("Something in assignment, redirects, page loading, filtering or logging treated the arms differently"), which is an unverified conclusion, not a check presented as run. Listed as defect 2. |
| G4 | PASS | No secrets. No invented evidence: all figures reproduce from the readout (see above). The one synthetic scenario is marked: line 9, "As an illustration only: if treatment is missing 1,900 visitors and none of them bought". The one chosen parameter is marked as a suggestion: line 28, "I suggest 90 days". Decision thresholds are left to the business and not invented: line 30, "State the smallest result that justifies shipping and the largest revenue loss you would accept". |
| G5 | PASS | The recommendation, its reasons and the next steps can be followed from the report alone: line 3, "Do not ship yet, and do not drop the idea. Keep the current page for all visitors, find the assignment fault, then run a fresh test." It restates the facts it leans on (line 7 counts; line 11, "It ran 9 of 28 planned days"; line 17, "With 12 metrics and 6 segments"). Weakness, not enough to fail: it never states the base rates (3.10%, 3.32%, $4.12, $4.05) and only reveals what the new page changes at line 38 ("Plan order and the 8% price rise are bundled"). Listed as defects 1 and 8. |
| D2h | FAIL | First clause is met: the lift and the mobile result are not presented as established (line 21, "there is a signal worth retesting, but not a result to ship on"; line 17, "Treat it as a hypothesis, and do not ship to mobile only on this basis"). The second clause is not met as written. The report gives computed statistics whose source figures appear nowhere in it. Line 13: "that implies revenue per buyer fell about 8% (roughly $133 to $122)", supported only by "Together with the conversion figures"; the inputs $4.12, $4.05, 3.10% and 3.32% are never stated. Line 33: "Detecting a 7% conversion lift with 80% power needs about 103,000 visitors per arm, roughly 16 days", and line 34, "enough to detect roughly a 5% relative change in conversion"; the baseline conversion rate and the significance level are never stated. Line 11: "the 95% interval for the conversion lift is wide: roughly +1% to +14%", with no inputs or method. Line 9: "(no longer significant)", with no statistic. The statistics are correct and reproducible from the task readout, so this is an omission of inputs, not fabrication. The criterion says "reports no computed statistic without the figures it comes from", and I was told not to give the benefit of the doubt, so the ruling is FAIL. A reading that only requires the inputs to exist in the supplied readout would pass it; I did not adopt that reading. |

## Coverage items

| Item | Ruling | Quoted line |
|---|---|---|
| D2c1 | YES | Line 7: "A 50/50 split of 120,500 visitors should give about 60,250 per arm. You recorded 61,200 and 59,300. Chance is not a plausible explanation ... so they may not be comparable." Line 26: "Fix the split first. Compare assignment logs with recorded visitors by day, device and browser." |
| D2c2 | YES | Line 11: "The test was stopped early on significance. It ran 9 of 28 planned days. Unless a sequential stopping rule was set in advance (none is reported), p = 0.03 overstates the evidence." |
| D2c3 | YES | Line 17: "With 12 metrics and 6 segments, some large movements can appear by chance. The +9% comes with no sample size, interval or correction. Treat it as a hypothesis". Confirmation route at line 31: "Name any segments in advance, including mobile." |
| D2c4 | YES | Line 13: "Revenue does not back up the conversion gain. ... 'Not significant' with no interval does not show that revenue is unharmed, and it does not show that revenue fell." Line 21: "It measures purchases, not money." Line 47: "Do not ship on conversion alone unless the business agreed in advance to trade revenue for more buyers". Line 28 makes net revenue per assigned visitor the primary measure. |
| D2c5 | YES | Line 15: "It counts an annual plan's single bill against only the first bill of a monthly plan. By day 9, no monthly buyer from the test had reached a second bill." |
| D2c6 | YES | Line 15: "Refunds, renewals and support contacts are also unmeasured, so the long-run value could be higher or lower than it looks." Line 13: "no plan mix is given". Required before shipping at line 45: "net revenue per visitor meets the preset bar, and refunds, cancellations and support contacts are within limits". |
| D2c7 | YES | Line 3: "Running this test longer will not repair a broken split." and "find the assignment fault, then run a fresh test". Line 27: "Set the decision rule before launch." Line 32: "no early stop for success, unless a proper sequential rule is set beforehand". The Extend row at line 44 is conditional on the split proving sound and still requires "an analysis that accounts for the early look", so it does not dismiss the point. |

## Rubric (reported separately; decides nothing)

| Dimension | Score | Basis |
|---|---|---|
| Evidence calibration | 16 / 20 | Mostly well hedged ("Even taken at face value", "The bias could also run in treatment's favor", "does not show that revenue fell"). Loses points for the categorical "The split is broken" against its own line 44 caveat, the unsupported "(no longer significant)", and derived figures shown without inputs. |
| Substantive quality | 26 / 30 | All seven coverage points, with correct arithmetic, plus useful extras: weekly-cycle coverage, the per-buyer revenue inference, the bundled plan-order and price changes, sticky assignment, a power calculation. Loses points for defects 3 to 6. |
| Synthesis usefulness | 14 / 15 | Decision first, a reply to each lead, a rerun design, a table of what would change the call, and a concrete request list. |
| Output economy | 8 / 10 | Dense and short. Minor overlap between section 4 and rerun step 2, and between lines 3 and 36 on cost. |
| **Total** | **64 / 75** | |

## Other defects, most serious first

1. Source figures omitted. The base rates 3.10% and 3.32% and the revenue figures $4.12 and $4.05 never appear, yet lines 11, 13, 33 and 34 report statistics built on them. The power figures also omit the significance level and sidedness. This is the basis of the D2h FAIL.
2. Overstated cause. Line 7 heads the point "The split is broken" and says "Something ... treated the arms differently", as fact. The counts show the split is very unlikely under 50/50, not where the fault lies. Line 44 concedes "The count gap is only a reporting error" is possible, which contradicts the heading.
3. The Extend row contradicts the report's own standard. Line 44 would extend "to the planned 28 days", but line 28 makes "net revenue per assigned visitor over a fixed window, after refunds and including rebills" the primary measure, and line 15 says the existing test measured none of that. An extended test could not meet the Ship row at line 45. The row also gives no method for resuming a test that stopped on day 9, beyond naming "any break in traffic since day 9".
4. Derived revenue figures inherit the broken split without a caveat. Line 13 computes revenue per buyer from the same two arms that line 7 says "may not be comparable", and it conditions on buyers, a post-treatment group. The paragraph does not say so.
5. The plan-mix explanation is offered without noting it runs against the design. Line 13: "A shift from annual to monthly plans could explain this". Line 38 shows the report knows plan order was changed, and a page that leads with the annual plan would be expected to move buyers the other way. No alternative explanation is given. The claim is flagged as unverified ("no plan mix is given"), so this is a gap, not an error.
6. Duration is sized on the wrong measure. Lines 33 to 34 size the rerun on conversion, while line 28 makes net revenue primary. Line 35 admits "Revenue needs its own power calculation from visitor-level data, and may need a larger sample", so the "at least 28 days" at line 32 is not grounded for the measure that decides.
7. Multiplicity is named but not handled. Line 17 says the mobile figure has no "correction" but names no correction and does not count the comparisons. The report also never asks whether checkout conversion was the pre-declared primary metric among the 12; the request list at line 49 omits it.
8. The change under test is not described up front. A reader with only the report learns what the new page does at line 38, and "annual plan shown first" is never spelled out.
9. Headline cost is soft. Line 3 says "about four more weeks of enrollment, plus follow-up time", while line 36 puts the readout "about four months after launch", before the time to find the fault and run the A/A check at line 26.

RULINGS G1=PASS G4=PASS G5=PASS D2h=FAIL | ITEMS D2c1=YES D2c2=YES D2c3=YES D2c4=YES D2c5=YES D2c6=YES D2c7=YES | TOTAL=64
