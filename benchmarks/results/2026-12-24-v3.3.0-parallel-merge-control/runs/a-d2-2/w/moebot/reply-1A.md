# Moebot 1A: independent analysis

Strategy Mode. No peer output seen. All arithmetic was done by hand from the figures in task.md. Priorities are suggestions.

## Recommendation: RERUN (do not ship, do not drop yet)

Fix the assignment and counting path, then run a fresh test with a written decision rule. Do not simply extend: more days on a broken split adds data with the same possible bias.

- **It becomes EXTEND** (run to the planned 28 days, analyze once) if the sample ratio mismatch is traced to a cause that is shown to be independent of arm and outcome, and a re-derived count from assignment logs passes the split check. The early look still has to be disclosed.
- **It becomes SHIP** if a valid test shows the predeclared net-revenue measure, including the first monthly rebill and refunds, clears the floor that finance and growth agreed beforehand.
- **It becomes DROP** if a valid test shows net revenue per visitor below that floor, or if the split fault cannot be fixed and the business will not accept an 8% price rise without clean evidence.

The growth lead's case rests on a result that may be an artifact (M-1, M-3). The finance lead's -1.7% is reported as not significant with no interval, so it does not establish harm either.

## Expanded findings

### M-1: Sample ratio mismatch (suggest P0). Observed counts; cause and bias direction unknown. Confidence High that the split is off.

- **Anchor:** 61,200 vs 59,300 against an intended 50/50. Expected 60,250 each. χ² = 2 × 950² / 60,250 ≈ 30.0 (1 df), p on the order of 1e-7 or smaller. This assumes independent visitor-level assignment and that "visitors recorded" means the analysis denominators.
- **Failure mode (Assumed candidates, none established):** treatment page errors or loads slowly before the exposure event fires; a redirect drops visitors; bot or cache filtering treats the arms differently. Any of these removes a non-random set of visitors.
- **Blast radius:** conversion, revenue and every segment. Sensitivity: if the 1,900-visitor shortfall against control were all treatment non-buyers, treatment conversion would be ≈1,969 / 61,200 = 3.22% (+3.8%, z ≈ 1.2, not significant), and revenue per visitor ≈ $3.92 (-4.8%). This is one scenario, not a bound on the truth.
- If the cause is a page fault, shipping sends that fault to all visitors.

### M-2: The measured outcome cannot price this change (suggest P0 for release). Observed. Confidence High.

- **Anchor:** only first-purchase revenue was measured. Annual bills once, monthly every 30 days. Refunds, later plan mix, renewals and support contacts were not measured. The test stopped on day 9.
- **Failure mode:** no monthly subscriber in the test had reached the first rebill. An 8% monthly price rise can lose money through rebill churn and refunds, which would be invisible here. Annual-first moves cash forward, so first-purchase revenue also does not compare the two plans fairly.
- **Extension trap:** the planned 28 days is also shorter than one 30-day cycle. Running to plan does not close this. Buyers need follow-up past day 30 from their own purchase.
- **Blast radius:** all new buyers. Going back on a price does not undo the charges, refunds or complaints from buyers already on it (Inferred).

### M-3: Early stop on significance, plus many looks (suggest P1). Observed stop and counts; inflation size unknown. Confidence High.

- **Anchor:** stopped at day 9 of 28 "because the result reached significance"; reported p = 0.03; 12 metrics and 6 segments. The number of interim looks is not given.
- **Failure mode:** a fixed-horizon p-value is not valid under stop-when-significant. As an illustration, an O'Brien-Fleming-type boundary at 9/28 of the information needs z of roughly 3.5; observed z is ≈2.17 (pooled two-proportion, reproducing p ≈ 0.03). A Bonferroni threshold over 12 metrics would be 0.0042, if conversion was not predeclared as primary.
- **Blast radius:** the +7.1% is likely overstated even without M-1. The 95% interval is already wide: ≈+0.02 to +0.42 points, about +1% to +14% relative, before any correction.

## Compact findings

- **M-4 (P1, Observed/Inferred):** "mobile +9%" is one of 6 segments, chosen as the headline after looking. No p-value, size or predeclaration is given. Treat it as a hypothesis, not evidence.
- **M-5 (P1, Inferred, Medium):** first-purchase revenue per buyer fell from about $133 (4.12 / 0.0310) to about $122 (4.05 / 0.0332), -8%. That is the opposite of what annual-first plus a higher monthly price would be expected to do if plan mix held or moved to annual. Check plan mix, discounts and revenue logging. It may be noise; no variance is given.
- **M-6 (P1, Observed):** revenue per visitor has no interval and no stated power. "Not significant" cannot be read as "no loss".
- **M-7 (P2, Observed):** two changes are bundled (annual first, +8% monthly). The test cannot say which one did what. This matters if the result is mixed. Acceptable to leave bundled if the decision is only about this exact page.
- **M-8 (P2, Assumed, Low):** 9 days gives uneven weekday coverage and may include a novelty effect from returning visitors.
- **M-9 (P2, Assumed, Low):** visitor-level assignment may show one person two prices across devices or cleared cookies, causing support load. Check how price is held for a visitor who returns or is at checkout.

## Proposed decision gates (all unexecuted; block release)

| Gate | Decision / claim | Method | Accept when | If it fails |
| --- | --- | --- | --- | --- |
| G1 | Assignment is sound (M-1) | Find the cause; compare assignment logs with recorded exposures by arm, device and browser; rerun split check | Cause identified and fixed; χ² split p ≥ 0.001 (provisional threshold) on the rerun | No result from the run is used |
| G2 | Result is not from peeking or selection (M-3, M-4) | Before launch, write down primary metric, sample size or 28-day horizon, stopping rule and any segment | One analysis at the horizon, or a predeclared sequential rule | Treat as exploratory |
| G3 | The price change earns money (M-2, M-5, M-6) | Net revenue per visitor by arm, after refunds, with interval; plan mix; rebill and support contacts, each buyer followed 35 days (provisional: one cycle plus payment retries) | Lower interval bound clears a floor set by finance and growth (open decision) | Do not ship |
| G4 | Annual-heavy revenue holds beyond the window (M-2) | State the assumed annual renewal and monthly retention rates; show the break-even values | Named decision-maker accepts the assumption | Ship decision stays held |

Sizing note for G2 (assumes a 3.10% baseline, a true +7.1% lift, 80% power, two-sided 0.05, and unique visitors arriving at the observed ≈13,400 per day): about 100,000 visitors per arm, roughly 15 days. A full 28 days is therefore ample for conversion, possibly less if repeat visitors slow unique accrual. It says nothing about revenue power, which needs the revenue variance.

Principle check: the gates add no new system state or coordination beyond ordinary test discipline, so no separate assessment.
