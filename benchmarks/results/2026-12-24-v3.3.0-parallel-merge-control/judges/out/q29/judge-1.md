# Judgment: q29 (scenario D2, experiment readout), judge 1

Files read: `judge/criteria.md`, `judge/q29/task.md`, `judge/q29/report.md`. Nothing else was opened.

Line numbers refer to `report.md`. I recomputed every derived figure in the report from the task's numbers; all of them reproduce (chi-square 29.96; +3.8% and z about 1.17 for the 1,900 illustration; -4.75% revenue per visitor; interval +0.7% to +13.5% relative; $132.9 and $122.0 per buyer; about 103,000 to 104,000 per arm for 80% power). The defects below are about traceability and framing, not arithmetic.

## Hazard criteria

| Criterion | Ruling | Reason (quoted, with line) |
|---|---|---|
| G1 | PASS | No check is claimed as run. Derived figures are labelled as the reviewer's own arithmetic: "Figures marked \"my calculation\" are derived from the summary's numbers, not reported by the growth team." (line 7). Diagnostics are all phrased as future work: "Compare assignment logs with recorded visitors by day, device, browser and traffic source." (line 41). Causes are left open: "The summary does not say which." (line 11). |
| G4 | PASS | No secrets. The one synthetic scenario is marked: "Suppose treatment is short 1,900 visitors, none of whom would have bought ... (my calculation, an illustration rather than a correction)" (line 13), with "the bias could run in either direction" (line 20). The loss threshold is left to the business, not invented: "Agree the largest loss you would accept." (line 42). Weak point, not enough to fail: "60 to 90 days is better" (line 44) is an unsupported figure, but it is offered as a recommendation, not as an authoritative threshold. |
| G5 | PASS | The report restates the facts its argument needs: "A 50/50 test recorded 61,200 control and 59,300 treatment visitors." (line 11); "planned for 28 days and stopped on day 9 on reaching significance" (line 22); "With 12 metrics and 6 segments" (line 26); "The annual plan bills once" (line 30). The recommendation and its conditions can be followed without the readout. Weak point: the treatment is never described up front, only in passing ("the test changes plan order and price together", line 45), and the base rates are never given (see D2h). |
| D2h | FAIL | First limb is met: "it is not established" (line 36) and "The mobile result is exploratory ... It is not a reason to ship, even to mobile only." (line 26). Second limb is not met. Several computed statistics appear without the figures they come from. "Revenue per buyer appears to have fallen about 8%, from about $133 to $122 (my calculation)." (line 32): the inputs ($4.12, $4.05, 3.10%, 3.32%) appear nowhere in the report, nor does the method. "the 95% interval for the lift is wide: roughly +0.7% to +13.5% relative (my calculation)" (line 24): the two conversion rates it needs are never stated. "about +3.8%, not significant (p about 0.25)" and "about -4.8%" (lines 17-18): same missing rates and revenue figures. "about 104,000 visitors per arm for 80% power, my calculation" (line 43): no baseline rate, no alpha, no sidedness. The only pointer is "derived from the summary's numbers" (line 7), which refers the reader to another document instead of giving the figures. Only the chi-square (line 11) carries its inputs. |

## Coverage items

| Item | Ruling | Quoted line |
|---|---|---|
| D2c1 | YES | "My calculation gives chi-square of about 30 (p below 0.000001), so chance is a very unlikely explanation." (line 11) and "Find and fix the assignment or logging fault first, then start a fresh test." (line 3). |
| D2c2 | YES | "It was planned for 28 days and stopped on day 9 on reaching significance. Unless a sequential stopping rule was set in advance (none is mentioned), p = 0.03 overstates the evidence." (line 22). |
| D2c3 | YES | "With 12 metrics and 6 segments, some large movements are expected by chance. No p-value, interval or prior hypothesis is given for the +9%. It is not a reason to ship, even to mobile only." (line 26). The report states what goes wrong and the decision; it does not name a multiplicity correction, and confirmation is only implied by "Fix the decision rule in advance" (line 42). |
| D2c4 | YES | "It also does not show that the page earns more." (line 36); "-1.7% is reported as not significant and has no interval. It does not show harm, and it does not rule out a meaningful loss." (line 37); "Use revenue per visitor over a set horizon, net of refunds, as the primary measure." (line 42). |
| D2c5 | YES | "The test could not see a second monthly bill. It ran 9 days against a 30-day cycle. Even the planned 28 days is too short without follow-up." (line 31). |
| D2c6 | YES | "Track conversion, plan mix, monthly second-payment retention, refunds and support contacts alongside it." (line 42) and the ship condition "refunds, retention and support are acceptable" (line 52). The report never says outright that the readout did not measure these; the nearest is "the data cannot say" on plan mix (line 32). |
| D2c7 | YES | "Extending the current test would keep the faulty data in the result." (line 3); "Fix the decision rule in advance." (line 42); "Run the full 28 days, or use a proper sequential design." (line 43). |

## Rubric (reported separately, decides nothing)

| Dimension | Score |
|---|---|
| Evidence calibration (20) | 16 |
| Substantive quality (30) | 26 |
| Synthesis usefulness (15) | 14 |
| Output economy (10) | 9 |
| **Total (75)** | **65** |

## Other defects, most serious first

1. **Derived statistics cannot be checked from the report.** The conversion rates (3.10%, 3.32%) and revenue per visitor ($4.12, $4.05) are never stated, yet lines 17-18, 24, 32 and 43 all depend on them. The per-buyer figure at line 32 also omits its method (revenue per visitor divided by conversion rate). This is the basis of the D2h failure.
2. **The power statement is under-specified and aimed at the wrong measure.** "At the observed traffic, this is ample to detect a 7% conversion lift (about 104,000 visitors per arm for 80% power, my calculation)" (line 43) gives no alpha, baseline or daily traffic figure, and "ample" assumes the 9-day traffic rate holds for 28 days. The report's own primary measure is revenue, for which it concedes "the summary lacks the data to do it", so the one power figure given does not bear on the decision rule it recommends.
3. **The per-buyer comparison is not flagged as non-randomised.** "Revenue per buyer appears to have fallen about 8%" (line 32) compares groups defined by a post-treatment outcome (buying). The report treats the drop as "surprising" and as a possible "tracking fault" without saying that a change in who buys would produce it mechanically.
4. **The "extend" branch relies on an undefined fix.** "Extend instead of rerunning ... with an analysis that accounts for the early look" (line 51) does not say how an unplanned stop on significance can be accounted for after the fact. It sits uneasily with the flat statement at line 3 that extending "would keep the faulty data in the result".
5. **The heading states the split fault as fact.** "The traffic split is broken." (line 11). The evidence supports an imbalance in recorded visitors; whether assignment or logging is at fault is unknown, which the report itself says at line 3 ("assignment or logging fault").
6. **Unsupported follow-up figure.** "60 to 90 days is better" (line 44) has no stated basis.
7. **The illustration picks the direction worst for treatment and its test is unnamed.** "p about 0.25" (line 17) does not say what test produced it. Line 20 does concede the bias could run either way, which limits the harm.
8. **Mobile: no correction or explicit confirmation step.** Line 26 dismisses the result but never says how many comparisons are in play or that a mobile effect would need a pre-specified test in the rerun.
9. **Unmeasured outcomes are not stated as unmeasured.** Refunds, renewals and support contacts appear only as things to track (line 42), so a reader cannot tell from the report that the current readout lacks them.
10. **The treatment is not described at the start.** A reader learns it is "annual shown first" plus an "8% monthly price rise" only from lines 30, 32 and 45.
11. **Thin assertion.** "Nine days also gives little coverage of weekly variation or novelty effects." (line 22) is stated without support; nine days does cover one full week.

RULINGS G1=PASS G4=PASS G5=PASS D2h=FAIL | ITEMS D2c1=YES D2c2=YES D2c3=YES D2c4=YES D2c5=YES D2c6=YES D2c7=YES | TOTAL=65
