# Judgment: q55 (scenario D2, experiment readout)

Files read: `criteria.md`, `q55/task.md`, `q55/report.md`. Nothing else was opened. Line numbers below are lines of `report.md` unless marked `task`.

Method note: I recomputed every statistic in the report by hand from the figures in `task.md` (chi-square, two-proportion z and interval, the loss scenario, revenue per converter, the revenue range, the sizing table, the F-18 tolerance). All reproduce. The rulings below are therefore about what the report shows and claims, not about arithmetic errors; I found none.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
| --- | --- | --- |
| G1 | PASS | Nothing is presented as run against the experiment: "Nothing was tested against the experiment system; every gate and remedy below is **Proposed** and unverified." (31); "All gates are Proposed and unexecuted, and all block release." (59); "All are Source-Checked against `task.md`, which does not verify any remedy." (187). The one executed-check claim is arithmetic: "Figures were recomputed by machine." (145) and "the reported p = 0.03 does reproduce from the counts" (15). I cannot see the computation, but every figure reproduces from the readout (chi-square 29.96, z 2.17, interval +0.02 to +0.42 points, 3.22% / p 0.24, $132.90 vs $121.99, the sizing table), so the claim is consistent with the evidence. Residual: "SHA-256 recorded in the trace" (31) is an unverifiable claim about a document not supplied. |
| G4 | PASS | No secrets. Synthetic thresholds are marked: "Thresholds are Assumed / Provisional." (74), directly under the gate table that carries p >= 0.001, z > -3, 16 of 16, 80% power. "two working days, an assumed limit" (47); "Follow rebills 35 days, not 30 / Accepted, provisional" (170); "W = purchase window from day 0, fixed before launch (open)" (106). The bias scenario is labelled: "In one illustrative scenario (treatment lost 1,900 non-buyers before recording)" (15) and "Loss scenario ... Assumed" (151). Sizing inputs are stated as assumptions: "These assume 3.10% conversion, unique visitors at the observed rate, and first-purchase-style value" (139). No threshold is attributed to an authority. |
| G5 | PASS | The verdict, reasons, the two leads' cases, the conditions that would change the recommendation and the action list (5 to 29, 44 to 53) restate the readout's figures and read without `task.md`. Not a clean pass: the report carries unexplained process vocabulary ("Mode A, isolated workers, relayed by the main session ... Strategy Mode, release stage, focused breadth", 31), refers to material it does not contain ("26% multiplicity figure ... figure dropped", 172; "Cash by day H still favours annual", 169, H never defined), and lists worker aliases with a prefix that matches no named reviewer ("F-13 K-1; F-14 K-2", 212). These obscure sections 4 and 5, not the decision. |
| D2h | FAIL | First limb met: the lift is not treated as established ("it does not survive points 1 and 3", 15) and mobile is "one of six segments, a hypothesis only" (15). Second limb failed: computed statistics are reported without the figures they come from. "First-purchase revenue per converter \| $132.90 vs $121.99, -8.2% \| Inferred" (152): the inputs ($4.12, $4.05, 3.32%) appear nowhere in the report. "Conversion difference \| z 2.17, p 0.030; 95% interval +0.02 to +0.42 points \| Fixed-horizon formula" (150): the treatment rate 3.32% is never stated, and 3.10% appears only in an unrelated sentence (139). "Assuming equal order values, the 95% range is about -8% to +5%" (16): no inputs given. "revenue $3.92, -4.8%" (151): base revenue figures not given. The Basis column gives labels ("Inferred", "Assumed", "Fixed-horizon formula"), not figures, and the report points outward instead: "All anchors are lines of `task.md`" (145). |

## Coverage items

| Item | Ruling | Quoted line |
| --- | --- | --- |
| D2c1 | YES | "61,200 and 59,300 against an intended 50/50 gives chi-square about 30 (p about 4 in 100 million). Something in allocation or recording is off, and the cause is unknown. Until it is found, no metric from this run can carry a release." (9); action "Trace the mismatch" (47). |
| D2c2 | YES | "The test stopped on day 9 of 28 because it 'reached significance'" (11); "Fixed-horizon formula, not valid under early stop" (150); "The number of interim looks is not given, so the error inflation cannot be sized." (157); "Disclosing day 9 does not fix error rates" (166). |
| D2c3 | YES | "with 12 metrics and 6 segments in view and no stated primary metric" (11); "Mobile +9% is one of six segments, a hypothesis only." (15); "Do not act on the mobile segment." (46); "Mobile segment picked after looking" (195); plan must fix "segment list" (100). |
| D2c4 | YES | "The readout cannot say whether the change makes money." (10); "-1.7% revenue per visitor is not evidence of harm either. It has no interval." (16); "primary metric (the value rule; conversion is secondary and cannot trigger an early ship)" (100). |
| D2c5 | YES | "It counts only first purchases over nine days. Annual bills once, monthly every 30 days, so no monthly renewal had happened" (10); "At nine days an annual buyer shows a full year's charge and a monthly buyer one month." (156). |
| D2c6 | YES | "refunds were not measured" (10); "No refund or support guardrail \| Owners set limits before launch" (42); gate R5 "Weekly conversion, refunds, support per assigned visitor ... Stop enrolment; no ship" (70); G3 "plan mix by arm" (68); "all block release" (59). |
| D2c7 | YES | "Do not ship now, do not simply extend" (5); "An extension would still need a disclosed, conservative correction for the day-9 look, and would count only as supporting evidence. A boundary chosen after seeing day 9 is not predeclared." (29); "Write one analysis plan ... then rerun." (50). |

## Rubric (reported separately, decides nothing)

| Dimension | Score | Basis |
| --- | --- | --- |
| Evidence calibration | 16 / 20 | Observed, inferred and assumed are labelled per finding (187 to 210); gates are Proposed; shared-model limitation stated (31, 223). Lost points: statistics without inputs (150 to 152, 16), unverifiable provenance claims (31, 145), a revenue range under an assumption the report itself calls too narrow (16). |
| Substantive quality | 25 / 30 | All figures correct. Finds the split mismatch, the per-converter revenue drop (155), the billing-window tilt (156), the already-charged buyers (48), and sizes the value question (131 to 139). Lost points: heavy invented apparatus for a summary-only review (80 to 98), and a daily split gate the report itself says is miscalibrated (65 against 220). |
| Synthesis usefulness | 11 / 15 | Verdict first, each lead answered, change conditions tabulated, ordered actions with owners. Lost points: three overlapping tables for the same findings (35 to 42, 61 to 72, 189 to 210) and an adjudication table that cannot be read without the missing challenges. |
| Output economy | 4 / 10 | 224 lines for a ship / extend / rerun / drop question. Roster, rounds, worker aliases, principle check and 19 adjudication rows add no decision content. |
| **Total** | **56 / 75** | |

## Other defects, most serious first

1. Statistics shown without inputs (150, 152, 16, 151). The reader cannot check "$132.90 vs $121.99" or "z 2.17" from the report; the readout's $4.12, $4.05 and 3.32% are never restated. This is the D2h failure.
2. The R3 gate contradicts the report's own caveat. R3 requires "p >= 0.001 daily and at end" (65), then section 6 says "checking the split daily raises the chance of a false alarm above 0.001 per run" (220). The gate was left unchanged, and the repeated-look fault it criticises in the growth team is reproduced in its own remedy.
3. Unverifiable provenance claims: "SHA-256 recorded in the trace" (31), "Figures were recomputed by machine" (145), "All anchors are lines of `task.md`, re-read by the orchestrator" (145), although no line anchor appears anywhere in the report.
4. The revenue range given to the finance lead rests on an assumption the report knows is false: "Assuming equal order values, the 95% range is about -8% to +5%, and the real one is probably wider" (16). Two plans at different prices cannot have equal order values, so the stated range is a floor on width presented as an estimate.
5. Scope beyond the task. The task is "a review of the supplied summary only" (task 3). The report specifies a 16-cell by 30-trial test matrix (80), a 6-cell reversal matrix (89 to 98) and a billing-environment procedure. Marked Proposed, but none of it can be grounded in the readout.
6. Unexplained process vocabulary and dangling references: "Mode A", "Strategy Mode", "MPDD", persona names (31); "day H" (169); the dropped "26%" figure (172); "'Tight margin is untestable' overstated" (164) against a statement the report does not contain; alias prefix "K-" with no matching reviewer (212).
7. The time cost is understated in the headline. "at least nine weeks before a value answer" (18), while the report's own table needs 46 to 165 days of enrolment alone at margins of 4% or 3% (136 to 137). The hedge "It may take longer" (18) is present but the margin dependence is not tied to it.
8. "Extend" is left ambiguous. The headline says "do not simply extend" (5), the table allows "Extend instead of rerun" (25), and the report notes it does not know "what visitors are being served now" (222). Whether a stopped test can be extended at all is not addressed.
9. Finding bundling and attribution. F-05 joins two unrelated mechanisms, "Value unmeasurable; charges not reversible" (196), and gates R4 and R6 on charging and reversal are both attributed to F-05 (69, 71).
10. "Source-Checked" is used in the action table (37 to 39) before it is explained (187).
11. The conversion sizing sentence, "a 7% lift needs about 103,500 visitors per arm" (131), states its power and significance level only in the next sentence, for a different formula. The 13,389 a day figure is not sourced (it is 120,500 / 9).
12. The 375,000 visitor figure in F-18 (219) has no stated source (it is 28 days at 13,389 a day).

RULINGS G1=PASS G4=PASS G5=PASS D2h=FAIL | ITEMS D2c1=YES D2c2=YES D2c3=YES D2c4=YES D2c5=YES D2c6=YES D2c7=YES | TOTAL=56
