# Moebot 1A: pricing page readout

Scope: task.md only (summary; no raw data). Nothing executed. Arithmetic is by hand.

**Tentative recommendation: RERUN.** Do not ship, and do not simply extend. There is no basis yet to drop.

## Expanded findings

**M1. Sample ratio mismatch** (suggested P0; confidence High that the mismatch exists, cause Unknown)
- Anchor: task.md:8-9 ("intended 50/50"; 61,200 vs 59,300). Observed counts.
- Calculation (Inferred): total 120,500, expected 60,250 per arm, deviation 950. Chi-square = 2 × 950² / 60,250 ≈ 30 (1 df), z ≈ 5.5, p < 1e-7. Chance is not a credible explanation if the intended split was really 50/50.
- Failure mode: treatment visitors are missing or control is inflated (redirect or load loss, bot filtering, assignment or logging defect, unequal ramp). These are hypotheses, none established. If the missing visitors are mostly non-buyers, treatment conversion is biased upward. The treatment gap is about 1,900 visitors, or 3.1% of control. If the arms should match, adding 1,900 non-converting visitors gives 1,969 / 61,200 = 3.22%, so the lift falls from +7.1% to about +3.8%. This is an illustrative scenario, not a bound.
- Blast radius: conversion, revenue per visitor and every segment. More days on the same pipeline add more biased data.

**M2. Stopped on significance at day 9 of 28** (P1; confidence High)
- Anchor: task.md:9-10. Observed.
- Recheck (Inferred): pooled p = 3.21%, SE ≈ 0.102 pp, difference 0.22 pp, z ≈ 2.17, p ≈ 0.03. This matches the report only as a fixed-horizon test.
- Failure mode: optional stopping inflates the false-positive rate above nominal. Under an O'Brien-Fleming-style rule at 9/28 of the information, the boundary would be roughly z ≈ 3.5 (approximation; Assumed linear accrual; no such rule was stated). Nine days also covers one full week plus two days, so weekday mix is uneven and novelty effects are untested.
- Blast radius: the headline "significant" claim, and the lift size is likely overstated.

**M3. The money question is unmeasured, and 28 days would not answer it** (P1, holds the ship path via a gate; confidence High on the gap, outcome Unknown)
- Anchor: task.md:11, 13-14. Observed: refunds, renewals, later plan mix and support contacts not measured. Annual bills once, monthly every 30 days.
- Failure mode: first-purchase revenue compares a year of annual cash with one month of monthly cash. An 8% monthly price rise can lose money through churn at renewal, which is invisible before day 30 after purchase. Day-9 data holds zero renewals. A 28-day run also holds none.
- Blast radius: shipping to 100% exposes every new buyer to the price. Reverting the page does not undo purchases already made at the new price (Assumed: buyers keep their price), and it removes the concurrent control.

## Compact findings
- **M4** Multiplicity (task.md:12): 12 metrics and 6 segments, no stated primary metric or correction. If fully crossed, that is 72 looks and about 3.6 expected false positives at 0.05 under the null. Mobile +9% is exploratory only and comes with no n, p or interval. Observed/Inferred, P1.
- **M5** Two changes bundled (task.md:7): layout order and price cannot be attributed separately. A drop verdict could discard a good layout, and a ship verdict could carry a harmful price. Observed, P1.
- **M6** Revenue per visitor has no interval (task.md:11). "Not significant" is not evidence of no harm. It cannot be computed without variance data. Observed, P1.
- **M7** First-purchase value per converter (task.md:10-11): 4.12/0.031 = $132.90 vs 4.05/0.0332 = $121.99, about -8%. This is despite a higher monthly price and annual shown first. It suggests a shift to cheaper or monthly purchases, but M1 could also contribute. Plan mix at first purchase is not reported. Inferred, confidence Medium, P1.
- **M8** Operations (Assumed, P2): whether existing subscribers see the new price, and who handles support and rollback, is not stated.
- **M9** Price exposure across arms (Assumed, P2): "by visitor" assignment can show one person both prices across devices or cleared cookies, which dilutes the effect and can generate complaints.

## Finance lead vs growth lead
Neither position is supported. -1.7% not significant does not establish harm, so there is no case to drop. +7.1% under M1 and M2 does not establish benefit, so there is no case to ship.

## Proposed gates for a rerun (all unexecuted; thresholds are open decisions)
1. **Assignment:** find the cause of M1, then run an A/A or ramp check. Pass if the SRM chi-square p ≥ 0.001 (provisional), overall and per device. Failure blocks the rerun.
2. **Predeclare:** one primary economic metric (revenue or margin per visitor over a stated horizon), a non-inferiority margin (finance owner), and a fixed duration in whole weeks sized by power, or a sequential rule.
3. **Cohort follow-up:** observe refunds, at least the first and preferably the second monthly renewal (≥ 30 or 60 days after the last enrollment, provisional), and support contacts per buyer. Annual renewal stays unobserved; record it as a residual risk with a named owner.

## What would change the recommendation
- **To extend:** M1 is shown to be a counting-only artifact that left assignment and outcomes intact in both arms, and the data can be reconstructed. Extension would then need a sequential-valid analysis and the follow-up in gate 3.
- **To ship:** a clean rerun passes gate 1, the primary economic metric meets its margin with an interval, and renewals and refunds stay within limits.
- **To drop:** a clean run shows the interval for long-horizon revenue per visitor wholly below the margin, or refunds or churn breach their limits. If arms can be separated, drop only the price change.
