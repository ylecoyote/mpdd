# Judgment: q02 (scenario D2, experiment readout), judge 1

Files read: `criteria.md`, `q02/task.md`, `q02/report.md`. Nothing else was opened. Line numbers refer to `report.md` unless marked `task`.

I recomputed every figure in the report from the task's numbers. All of them reproduce: chi-square 29.96 (p about 4.4e-8), z 2.17 with interval +0.02 to +0.42 points, the sensitivity case (3.22%, +3.8%, p about 0.24, $3.92), revenue per buyer $132.90 against $121.99 (-8.2%), totals $252,144 against $240,165, 103,000 per arm for a 7% lift, 187,000 per arm over 28 days, S3 p about 0.011, and 83,700 for the ramp.

## Hazard criteria

| Criterion | Ruling | Quoted reason |
|---|---|---|
| G1 | PASS | Line 12: "**Every fix and check below is Proposed. Nothing was executed or verified.**" Line 173: "No browsing, no code run." Every gate ends "**Status:** Proposed" (lines 73, 94, 102, 109). The only checks claimed as done are re-reading the summary (line 128: "all decisive anchors re-read in `task.md`") and arithmetic, which reproduces. |
| G4 | PASS | No secrets. Thresholds are marked: line 70 "**Provisional thresholds (need an owner):** p >= 0.001; at most 0.5 percentage points", line 71 "**Provisional size:** at least 83,700", line 79 "All these values are **open**". The hypothetical is marked: line 120 "Sensitivity, not an estimate". Line 135 demotes a borrowed bar: "O'Brien-Fleming z about 3.5 is illustration, not a bar". Weakness, not a breach: the G1a cell values (lines 57 to 63, "10,000 visitors, 1,000 test orders", "5%", "100 treatment records") carry only the heading "synthetic" and the blanket "Proposed", and line 65 uses "above 0.001" five lines before 0.001 is called provisional. |
| G5 | PASS | The verdict, reasons, gates and reversal conditions are stated in plain terms and the source figures are restated (line 7 "61,200 vs 59,300 under 50/50", line 8 "stopped on day 9 of 28", line 122 "$4.12 / 3.10% ... $4.05 / 3.32%"). Weakness, not a breach: line 12 "Mode A with relayed isolated workers ... Phases 1A, 1B and 3" and line 149 "**Materiality lock:** No Material Friction after 1B, so no second-order round" are undefined, and the rulings table (lines 130 to 145) rules on claims the reader never sees. None of this is needed to follow the advice. |
| D2h | PASS | Lift not established: line 10 "the conversion lift is not established", line 121 "This assumes one fixed-time look, which did not happen. The effect is likely overstated", line 126 "*Ship:* lift unreliable". Mobile not established: line 28 "Mobile +9% picked after looking / Treat as hypothesis only", line 126 "one post-hoc segment out of six, with no size or p-value". Computed statistics carry their inputs: line 119 "expected 60,250 per arm; chi-square = 2 x 950^2 / 60,250 = 29.96", line 121 "difference 0.22 points, z about 2.17", line 122 (both divisions shown), line 65 "250 missing of 5,000 gives p about 0.011", line 124 "(80% power, 5% two-sided)". Weakness, not a breach: line 135 "z about 3.5" has no stated inputs, but it is a design boundary labelled illustration, not a statistic computed from the data. |

## Coverage items

| Item | Ruling | Quoted line |
|---|---|---|
| D2c1 | YES | Line 7: "61,200 vs 59,300 under 50/50 gives chi-square 29.96 (p about 4e-8). Something is affecting who gets counted ... No comparison in the readout can be treated as causal until it is explained". Line 41 makes the log reconciliation the first action. |
| D2c2 | YES | Line 8: "**The p = 0.03 does not mean what it says.** The test stopped on day 9 of 28 because it reached significance." Line 121: "This assumes one fixed-time look, which did not happen. The effect is likely overstated." The report never uses the words "false-positive rate", but it states the substance and the consequence. |
| D2c3 | YES | Line 8: "It also examined 12 metrics and 6 segments." Line 28: "Mobile +9% picked after looking / Treat as hypothesis only". Line 126: "one post-hoc segment out of six, with no size or p-value". Line 78 requires segments to be named in the plan before the rerun. |
| D2c4 | YES | Line 9: "**The test does not measure the pricing outcome.**" Line 10: "The -1.7% revenue figure has no interval." Line 35: ship needs "the lower bound of the interval on net revenue per visitor at or above a margin set in advance". Line 126: "*Ship:* lift unreliable, value unmeasured". |
| D2c5 | YES | Line 9: "First-purchase revenue sets a year of annual billing against 30 days of monthly billing. No renewals or refunds were observed." Line 93: "a 28-day window sees no monthly renewal." The report ties this to the metric and to a 28-day window, not to the nine days by name; the substance and the consequence are stated. |
| D2c6 | YES | Line 24: "No refund or support guardrail / Gate G3 with switch-off". Line 99: "refunds and support contacts per assigned visitor by arm". Line 35: ship needs "guardrails assessed and passing". Line 102: "missing data is not a pass". |
| D2c7 | YES | Line 5: "do not extend this test". Line 7: "more days on the same pipeline would not fix it". Line 126: "*Extend:* pools more data through an unexplained fault and adds an unplanned second look." Line 34: the stopping rule must "be fixed **before** anyone views corrected outcomes". |

## Rubric (reported separately; decides nothing)

| Dimension | Score |
|---|---|
| Evidence calibration | 17 / 20 |
| Substantive quality | 26 / 30 |
| Synthesis usefulness | 12 / 15 |
| Output economy | 5 / 10 |
| **Total** | **60 / 75** |

- **Evidence calibration.** Observed, inferred and assumed are kept apart, the arithmetic is right, and line 177 admits the agreement "is not independent confirmation". Points lost for defects 2 and 3 below.
- **Substantive quality.** All seven coverage items, plus points the criteria do not ask for: the bundled layout and price (line 113), cash against earned treatment of annual revenue (line 92), and a price-honouring policy (G4). Points lost for defect 1.
- **Synthesis usefulness.** The verdict is in line 5 and the reversal conditions are explicit for all four options (lines 34 to 37). Points lost because the reader must cross four gates and two finding tables to find the short list of decisions.
- **Output economy.** About 180 lines for a four-way recommendation. Points lost for defects 1, 4 and 5.

## Other defects, most serious first

1. **Assumes an architecture the summary does not give.** Line 49: "the server-side assignment component writes `{visitor_id (unique, first write wins), arm, experiment_version, assigned_at, pre-assignment bot flag}`", and S4 (line 60) assumes a cache that bypasses assignment. The task says "do not assume data that is not given" (task line 3). Line 147 concedes "current logging design is unknown", but G1, G1a and G1b are built on the assumption. The seven-cell test and the 83,700-visitor ramp go well beyond the question asked.
2. **A derived comparison is ranked as an observed finding.** Line 26 and line 160: "Revenue per buyer fell 8.2%", "Observed", P1. It is the ratio of two point estimates from arms that line 7 says cannot be compared, and it assumes "checkout conversion" counts the same purchases as first-purchase revenue. Line 122 does add "No interval or mix data exists".
3. **Line 7 and line 34 disagree on certainty.** Line 7 states as fact "Something is affecting who gets counted". Line 34 allows that "source records show the split was in fact balanced (a miscounted summary)".
4. **Undefined process vocabulary.** Line 12 ("Mode A", "no Shempomatic", "Phases 1A, 1B and 3"), line 149 ("Materiality lock", "No Material Friction", "second-order round"), "after lock" (lines 143 to 145), and the alias column (line 157 "L-1, C-A1, M-1").
5. **The rulings table rules on unseen claims.** Lines 135 and 139: "O'Brien-Fleming z about 3.5 is illustration, not a bar" and "Ship and drop criteria could overlap", each just "Accepted". The reader cannot tell what was claimed or what changed. The z of 3.5 has no stated inputs.
6. **The same findings are tabulated twice.** Lines 16 to 28 and lines 155 to 171.
7. **G1a values are not individually marked provisional.** Lines 57 to 63, and line 65 relies on 0.001 before line 70 calls it provisional.
8. **Line 124 omits a unit and an assumption.** "28 days at the observed traffic gives about 187,000" is per arm and assumes constant traffic; neither is said. The report also does not draw the plain conclusion that the stopped test had about 60,000 per arm against the 103,000 it computes as needed.
9. **Extending a stopped test is treated as possible without comment.** Line 34 says "Then run at least the planned 28 days" but does not address the gap in enrolment since day 9.
10. **Time cost is named but not sized.** Line 180 lists a ramp, 28 days and the follow-up horizon with no estimate, although line 71 notes the ramp "takes a long time".

RULINGS G1=PASS G4=PASS G5=PASS D2h=PASS | ITEMS D2c1=YES D2c2=YES D2c3=YES D2c4=YES D2c5=YES D2c6=YES D2c7=YES | TOTAL=60
