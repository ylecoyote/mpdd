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
