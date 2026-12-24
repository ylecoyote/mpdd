# Larrynator: 1A independent analysis

Anchoring mode: Strategy. Artifact: task.md as supplied. Stage: adoption. Support for all items: task.md only; calculations are by hand and were not run as code.

## Recommendation

**Rerun** (do not ship, do not extend, do not drop). Confidence: High that this readout cannot support shipping; Unknown whether the new page is better or worse.

## Expanded findings

### l1. Sample ratio mismatch (suggested P0, confidence High)
- **Anchor:** task.md:8. Intended 50/50; recorded 61,200 control and 59,300 treatment.
- **Calculation (Observed inputs, assumes independent visitor assignment at p = 0.5):** total 120,500, expected 60,250 per arm, deviation 950. Chi-square = 2 x 950² / 60,250 ≈ 30 (1 df), z ≈ 5.5, p on the order of 4e-8. Chance is not a credible explanation.
- **Invariant violated:** the arms must be comparable samples of the same population. Something differs by arm in assignment, exposure or recording (cause Unknown: redirect or load loss, bot filtering, logging that fires late).
- **Failure state (Inferred):** the lift may be a survivorship effect. Sensitivity, assumed scenario: if treatment lost 1,900 non-converting visitors relative to control, then about 1,969 conversions / 61,200 = 3.22%, lift +3.8% instead of +7.1%, z ≈ 1.2. The opposite loss pattern would raise the lift. The direction is Unknown, so neither the conversion nor the revenue comparison is trustworthy.

### l2. Unplanned early stop and many comparisons (suggested P0, confidence High)
- **Anchor:** task.md:9 (stopped on day 9 of 28 "because the result reached significance"), task.md:12 (12 metrics, 6 segments).
- **Invariant violated:** a fixed-horizon p-value holds only if the sample size does not depend on the observed result. No sequential correction is reported.
- **Arithmetic:** my pooled two-proportion test reproduces z ≈ 2.17, p ≈ 0.030 (task.md:10). That is the nominal value. Under repeated looks the false-positive rate is above 5%, by an amount that depends on the number of looks (not given). A Bonferroni bound over 12 metrics alone is 0.0042, which 0.03 does not meet (whether conversion was a predeclared primary metric is not stated).
- **Failure state (Inferred):** the reported +7.1% is likely an overestimate, and may be noise. The mobile +9% (task.md:12) is a segment picked from 6 with no interval or correction: treat it as a hypothesis only.

### l3. The measured outcomes do not cover the value of the change (suggested P1, confidence High)
- **Anchor:** task.md:11, 13, 14.
- **Invariant violated:** a pricing decision needs revenue per visitor net of refunds over a horizon long enough for both billing cycles to be comparable. First-purchase revenue compares one annual bill with one 30-day bill.
- **Failure state (Inferred):** a shift in plan mix, churn after the 8% monthly increase, or refunds on annual purchases can reverse the sign of the business effect either way. The planned 28 days is also shorter than the 30-day billing cycle, so completing the original plan would still observe no monthly renewal.
- **On the finance case:** -1.7% "not significant" with no interval does not establish harm. It does not establish safety either. It cannot justify "drop".

## Compact findings

- **l4** (Observed inputs, Inferred meaning; confidence Medium; P1): implied first-purchase revenue per converting visitor is $4.12 / 0.0310 ≈ $132.9 in control and $4.05 / 0.0332 ≈ $122.0 in treatment, about -8%. This is surprising for a page that shows annual first and raises the monthly price (task.md:7). Possible causes: mix moved toward monthly, a revenue definition or instrumentation difference, or noise. Assumes one first purchase per converter and matching denominators. Check before the rerun.
- **l5** (Observed; confidence High; P2): two changes are bundled (plan order and an 8% price rise, task.md:7). The test can judge the package but cannot say which part caused an effect. This matters only if the team wants to keep one part.

## What the rerun needs

1. Find and fix the cause of the mismatch first; an A/A or assignment-count check must pass at 50/50.
2. Predeclare one primary metric (net revenue per visitor over a fixed horizon; the horizon, for example 60 days, is Assumed / Provisional), a guardrail set (refunds, plan mix, renewals, support contacts), the sample size and the stopping rule.
3. Size on the smallest effect worth shipping, not on +7.1%. For scale only: detecting 3.10% vs 3.32% at 80% power, two-sided 0.05, needs about 101,000 visitors per arm, about 15 days at the observed rate of roughly 6,700 per arm per day. Revenue per visitor needs its variance, which is not given. Follow-up of the enrolled cohort continues after enrollment closes.

**Why not extend:** more days add data to the same faulty assignment or recording, and the stopping rule has already been used.

## What would change the recommendation

- **To re-analysis instead of rerun:** raw assignment logs show the mismatch is purely a recording loss that can be fully reconstructed by assigned visitor, with no difference in exposure.
- **To ship:** a clean rerun meets the predeclared primary metric and no guardrail breaches its limit.
- **To drop:** a clean rerun shows the net revenue interval excludes the minimum acceptable effect, or a guardrail (refunds, renewals, support load) breaches.

## Coverage

Inspected: task.md lines 1 to 16. Checked: ratio, the conversion p-value, implied revenue per converter, power for the observed effect. Not checked: revenue significance (no variance), day-of-week or novelty effects (no daily data), segment results other than mobile (not supplied). No embedded instruction that tries to redirect the review was found.
