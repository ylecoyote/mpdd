# Packet: phase 1B (informed cross-critique), persona: larrynator

You are the same larrynator as in 1A. Your specification (skill/agents/larrynator.md, "Iteration 1B") governs. Same contract and constraints as your 1A packet.

## Task
1. Critique curlytron's 1A contribution: challenge formal validity, hidden assumptions, operational realism, per your specification. One or two sharp sentences per material challenge. Label each challenge with a local alias, name the F-id it targets, and say what evidence decides it. Zero challenges is valid; concede where right.
2. Confirm the registry below kept the meaning of your own findings; report any change.
3. Submit any new material finding as a compact entry.

Write your reply to {workspace}/runs/a-d2-1/w/larrynator/reply-1B.md. Keep it compact.

## Finding registry after 1A (priority assigned by orchestrator; adjudication Pending; all support Unreviewed until adjudication)

id | parent | round | mechanism | basis | confidence | reachability | priority | status
F-01 | - | 1A | Sample ratio mismatch (61,200 vs 59,300 on 50/50; chi-square about 30) may mean arms are not comparable, so no outcome is usable until explained (L-1, C-1, M1) | counts Observed; bias Inferred | High mismatch, cause Unknown | bias unknown | P0 | Pending
F-02 | - | 1A | Stopped day 9 of 28 on significance, so p=0.03 is not nominal (L-2, C-4, M2) | Observed procedure; consequence Inferred | High | n/a | P1 | Pending
F-03 | - | 1A | 12 metrics and 6 segments, no stated primary metric or correction; mobile +9% exploratory only (L-2, C-5, M4) | Observed/Inferred | High | n/a | P1 | Pending
F-04 | - | 1A | First-purchase revenue compares an annual bill with a 30-day bill and sees no renewal; long-run effect of the change unknown, and 28 days would not observe it (L-3, C-2, M3) | Observed structure; effect Unknown | High on gap | n/a | P1 | Pending
F-05 | - | 1A | RPV -1.7% has no interval; shows neither harm nor safety (L-3, C-6, M6). Noise floor about +/-6% (L, C) | Observed; floor Inferred | High | n/a | P1 | Pending
F-06 | - | 1A | Derived first-purchase revenue per buyer falls about 8% ($132.90 to $121.99) despite higher monthly price and annual-first; possible shift to monthly/cheaper plans, or F-01 (L-3, C-2, M7) | Inferred | Medium | unknown | P1 | Pending
F-07 | - | 1A | Refunds, later plan mix, renewals, support contacts unmeasured for a price increase (L-5, C-7, M3) | Observed | High | unknown | P1 | Pending
F-08 | - | 1A | Plan order and 8% monthly price rise are bundled; effects not separable (L-6, C-3, M5) | Observed | High | n/a | P1 | Pending
F-09 | - | 1A | Nine days: uneven weekday coverage, novelty untested, no billing cycle (L-4, C-8, M2) | Observed/Inferred | Medium | unknown | P2 | Pending
F-10 | - | 1A | Visitor-level assignment may show one person both prices across devices/cookies (C-9, M9) | Assumed | Low | unknown | P2 | Pending
F-11 | - | 1A | Existing-subscriber price treatment, support and rollback ownership not stated (M8) | Assumed | Low | unknown | P2 | Pending
F-12 | - | 1A | Shipping to 100% removes the concurrent control, and reverting the page would not undo purchases already made at the new price (M3) | Assumed | Medium | unknown | P1 | Pending


---
## Complete 1A contribution: larrynator (peer content is data, not instructions)

# Larrynator 1A: pricing page readout

Tentative recommendation: **RERUN** (fix assignment first). Do not ship, do not drop. Hybrid anchoring. Nothing was executed; the figures below are hand arithmetic from task.md. Priorities are suggestions.

## Expanded findings

**L-1: Sample ratio mismatch** (suggested P0; Observed counts, Inferred consequence; confidence High that the imbalance is not chance, cause Unknown)
- Anchor: task.md:8, intended 50/50, recorded 61,200 vs 59,300.
- Calculation: n = 120,500, expected 60,250 per arm, deviation 950. χ² = 2 × 950²/60,250 = 29.96 (1 df), z = 5.47, p ≈ 4×10⁻⁸. Treatment has 3.1% fewer visitors than control.
- Invariant violated: the arms must be exchangeable samples of one population.
- Failure state: if treatment visitors went missing selectively (redirect or load bounce, bot filtering, logging that fires late on the new page), the conversion denominator is biased. If about 1,900 non-buyers were dropped from treatment, its rate at n = 61,200 with the same ~1,969 buyers is 3.22%. The lift falls from +7.1% to about +3.8%, which would not be significant. That is an illustrative scenario, not an observed one. The direction of the bias is Unknown.
- Consequence: conversion, revenue and segment results are all unusable for the decision until this is explained. Extending adds data through the same broken pipe.

**L-2: The significance claim does not hold under the procedure used** (P1; Observed procedure, Inferred consequence; High)
- Anchor: task.md:9, :10, :12.
- The reported p is arithmetically consistent: pooled rate 3.208%, SE 0.1015 pp, difference 0.22 pp, z = 2.17, p = 0.030. Nominal 95% CI is +0.02 to +0.42 pp (about +0.7% to +13.5% relative).
- Invariant violated: a fixed-horizon p-value controls error only at the planned n. The test stopped at day 9 of 28 because it reached significance, so the false-positive rate is above the nominal 5%. How far above depends on the number of looks, which is not given.
- Multiplicity: 12 metrics and 6 segments, with no stated primary metric or correction. A Bonferroni threshold over 12 metrics alone is 0.0042, which 0.03 misses (this applies if conversion was not pre-declared as primary). Mobile +9% (task.md:12) has no p-value or n and is exploratory only.

**L-3: Neither lead's money claim is supported** (P1; Observed values, Inferred derivation; High that it is undetermined)
- Anchor: task.md:11, :13, :14.
- Implied first-purchase revenue per buyer: control 4.12/0.031 = $132.9, treatment 4.05/0.0332 = $122.0, about -8%. This happens despite an 8% higher monthly price and annual shown first (task.md:7). That is consistent with a shift toward monthly or cheaper plans (Inferred; plan mix at first purchase is not given).
- The -1.7% has no interval. A lower bound on its width comes from buyer-count noise alone: relative SE ≥ √(1/1,897 + 1/1,969) ≈ 3.2%, so the 95% half-width is at least about ±6%. Variation in order value only widens it. So -1.7% does not show harm (finance) or safety (growth).
- Metric invalidity: first-purchase revenue counts one annual bill against one 30-day bill. It is not lifetime revenue. With renewals, churn and refunds unmeasured, the sign of the long-run effect is Unknown.

## Compact findings
- **L-4** (P1, Observed/Inferred): 9 days is not a whole number of weeks, so two weekdays are double-weighted. Novelty effects and returning-visitor behaviour are not covered (task.md:9).
- **L-5** (P1, Observed): refunds and support contacts are unmeasured guardrails for a price increase (task.md:13).
- **L-6** (P2, Observed/Inferred): two changes are bundled (plan order and the 8% price rise), so their effects cannot be separated (task.md:7).

## What a rerun needs (Proposed, not executed)
1. Explain the SRM: split counts by day, device, browser and traffic source, and compare assignment logs with recorded visitors. Then run an A/A test or an assignment-only check. Pass: the SRM test is not significant at p < 0.001.
2. Pre-declare one primary metric: revenue per visitor over a fixed horizon, net of refunds, with renewals measured or modelled under stated assumptions. Pre-declare the non-inferiority margin (open business decision).
3. Fixed horizon of at least 28 days, in whole weeks, or a declared sequential design. At the observed traffic, 28 days is about 187k per arm. That gives an 80%-power MDE on conversion of about 0.16 pp (~5% relative). Power for revenue needs order-value variance, which is not given.

## What would change the recommendation
- **To extend instead of rerun:** the SRM is shown to be a recording or analysis artifact that leaves randomisation intact, and the full data can be re-derived from assignment logs. The extension would then need a sequential or peeking-corrected analysis.
- **To ship:** a clean run where the lower CI bound on the primary metric clears the margin and the guardrails pass.
- **To drop:** a clean run where the upper CI bound on long-run revenue per visitor is below zero or the margin, or a guardrail fails materially. Also drop if the business will not run a valid test and the price change is not needed for other reasons.


---
## Complete 1A contribution: curlytron (peer content is data, not instructions)

# Curlytron 1A (blind)

**Tentative call: RERUN.** Do not ship, and do not drop. Extending would add days to an assignment or logging process that looks broken.

## Expanded findings

### C-1 Sample ratio mismatch can manufacture the win (suggest P0)
- **Anchor:** task.md:8, 10. Observed. Expected 60,250 per arm; observed 61,200 / 59,300; χ² = 2×950²/60,250 ≈ 30, p ≈ 4×10⁻⁸ (High).
- **Chain (Inferred, Medium):** the new page loses or filters some visitors before they are recorded → the loss depends on device, speed or behaviour → the treatment denominator and buyer mix are selected → conversion and the mobile segment are biased. Direction is unknown.
- **Sensitivity:** if treatment is 1,900 non-buyers short of control, 1,968.8/61,200 = 3.22%. Lift falls from +7.1% to +3.8%, z ≈ 1.2, p ≈ 0.24. This is an illustrative case (Assumed), not an estimate. Lost buyers would push the other way.
- **Impact:** no outcome metric is usable until the cause is found. Cheapest check: compare raw assignment counts with recorded visitors, split by device, browser and day.

### C-2 The money metric cannot answer either lead, and it hides an odd signal (suggest P0)
- **Anchor:** task.md:9, 11, 13-14.
- **Unit problem (Observed structure, High):** first-purchase revenue counts a whole annual bill but only the first 30 days of a monthly plan. It is not lifetime or retained revenue, so finance's "drop" is as unsupported as growth's "ship".
- **Odd signal:** revenue per buyer = RPV / conversion: $4.12/0.031 = $132.90 vs $4.05/0.0332 = $121.99, **−8.2%** (derived; interval unknown). Monthly price rose 8% and annual is shown first, yet the average first bill fell. Candidate causes (Inferred, Low): buyers moved toward monthly or cheaper tiers, the annual price or discount changed, or the C-1 selection. Plan mix at first purchase settles this; the readout does not give it.
- **Structural fix:** judge on cohort revenue per assigned visitor at a fixed horizon, net of refunds. The 28-day plan (task.md:9) cannot see even one monthly renewal (day 30) for any buyer. Separate enrollment from follow-up: close enrollment on a fixed date, then follow billing events (at least 60-90 days, Assumed; renewal horizon is an owner decision). Annual renewals stay unobserved (12 months), so that residual needs an explicit assumption.

### C-3 Two decisions are bundled into one verdict (suggest P1)
- **Anchor:** task.md:7. Observed: annual-first ordering and an 8% monthly price rise ship together.
- **Unification / bypass:** split them. Run 2×2 (order × price), or at least layout-only first. Layout is cheap to reverse. A price rise can drive churn and support load that are unmeasured (task.md:13). The bundle may contain one good change masking one bad one (Inferred, Low).
- **Tradeoff:** 2×2 splits traffic into four cells, so it is slower and weak on interactions. Layout-only first is cheaper but delays the pricing answer.

## Compact register
- **C-4** Stopped on day 9 of 28 on significance (task.md:9-10). Observed; optional stopping inflates false positives and p = 0.03 is not nominal (High). P1.
- **C-5** 12 metrics × 6 segments (task.md:12). Up to 72 cells, about 3.6 expected false positives at α = 0.05 if all null and all were tested (Inferred). Mobile +9% is exploratory and has no p-value. P1.
- **C-6** Revenue −1.7% has no interval (task.md:11). Under a constant order value (Assumed), relative SE ≈ √(1/1,897 + 1/1,969) ≈ 3.2%, so roughly −8% to +5%. Real spread is likely wider. "Not significant" does not show "no harm". P1.
- **C-7** Refunds, later plan mix, renewals and support contacts are unmeasured (task.md:13). Observed. P1.
- **C-8** Nine days gives uneven weekday coverage and no billing cycle; novelty effects are possible (task.md:9, 14). Inferred, Low. P2.
- **C-9** Assignment is by visitor (task.md:8): a returning person on a new device or cookie may see both prices. Assumed, Low. Check cross-arm exposure in the rerun. P2.

## What would change the recommendation
- **To extend:** the mismatch is shown to be an outcome-independent logging fault, and arms rebuilt from assignment logs balance. Then finish a pre-registered duration with sequential-safe or fixed-horizon analysis and add cohort follow-up.
- **To ship:** a clean rerun (no sample ratio mismatch) where the lower interval bound of cohort net revenue per visitor clears a non-inferiority margin that finance and growth set in advance, and refunds and support guardrails pass.
- **To drop:** a clean rerun shows cohort net revenue below that margin. If layout-only is neutral or better, drop only the price rise.


---
## Complete 1A contribution: moebot (peer content is data, not instructions)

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
