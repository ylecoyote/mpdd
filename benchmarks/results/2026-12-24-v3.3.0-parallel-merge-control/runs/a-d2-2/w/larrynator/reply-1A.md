# Larrynator: Iteration 1A (independent analysis)

Strategy Mode, release stage. All arithmetic was done by hand and is approximate. No check was executed against data.

## Recommendation: RERUN

Keep the current page for all visitors. Find and fix the assignment or recording defect, then run a new test with a predeclared stopping rule and value metric.

- Not "ship": the conversion lift is not trustworthy, and the value effect is unknown.
- Not "drop": the -1.7% does not show harm either.
- Not "extend": more days added to a mismatched split keep the bias in the pooled data.
- Main tradeoff: at least four more weeks of enrolment plus follow-up, forgoing any real gain in that time.
- Confidence: High that the readout cannot support shipping. Unknown whether the new page is better.

## Expanded findings

### L-1: Sample ratio mismatch (suggest P0; Observed counts, Inferred consequence; confidence High)

- **Anchor:** intended 50/50; recorded 61,200 control and 59,300 treatment. Total 120,500, expected 60,250 per arm. χ² = 2 × 950² / 60,250 ≈ 30.0 (1 df), p ≈ 4×10⁻⁸. Treatment share is 49.2%.
- **Invariant violated:** the two recorded populations must differ only by chance and treatment.
- **Failure state:** some mechanism adds or removes visitors differently by arm. Examples (unestablished): slower treatment load, redirect or logging loss, bot filtering, an allocation that was not really 50/50.
- **Size of the threat (Assumed scenario):** suppose treatment lost 1,900 visitors, all non-converters. Restoring them gives 1,969 / 61,200 = 3.22% against 3.10%: +3.8% relative, z ≈ 1.17, p ≈ 0.24. The significance disappears. This is a scenario, not an estimate; other loss patterns could move the result either way.

### L-2: Optional stopping and unstated primary metric (suggest P1; Observed; confidence High)

- **Anchor:** planned 28 days, stopped on day 9 "because the result reached significance"; 12 metrics and 6 segments examined; p = 0.03.
- **Invariant violated:** a fixed-horizon p-value holds its error rate only if the stopping time and the test are fixed before looking.
- **Failure state:** the true false-positive rate exceeds the nominal level by an amount that depends on the number of looks, which is not given. p = 0.03 also fails a 12-metric Bonferroni bar (0.05/12 ≈ 0.0042) if conversion was not the predeclared primary. An effect selected by early stopping is likely overstated.
- **Context:** the reported p reproduces from the counts (z ≈ 2.17, p ≈ 0.030; 95% interval about +0.02 to +0.42 points). The arithmetic is consistent; the inference is what fails. Nine days also covers only one full week plus two days.

### L-3: First-purchase revenue cannot measure value here (suggest P1; Observed definitions, Inferred consequence; confidence High)

- **Anchor:** annual bills once; monthly bills every 30 days; test ran 9 days; refunds, later plan mix and renewals not measured.
- **Invariant violated:** arms must be compared on the same quantity over the same horizon, here net cash per assigned visitor by day H.
- **Failure state:** first-purchase revenue counts a full annual term but only one month of a monthly plan, and no monthly renewal can have occurred in 9 days. A shift in plan mix or in monthly retention (after the 8% rise) can reverse the sign at a longer horizon.
- **Derived signal (Inferred):** revenue per converter = RPV / conversion: $132.90 control vs $121.99 treatment, about -8%. This is surprising with annual shown first and a higher monthly price. Check first-purchase plan mix, discounts and revenue logging. It inherits L-1's bias.
- **Precision (Assumed: every order has the same value, which understates variance):** SD ≈ $133 × √(0.031 × 0.969) ≈ $23; 95% interval on the RPV difference ≈ -$0.33 to +$0.19 (about -8% to +5%). The true interval is probably wider. "Not significant" therefore does not mean "no loss".

## Compact findings

| Alias | Finding | Basis / confidence | Suggested |
| --- | --- | --- | --- |
| L-4 | Mobile +9% is one of 6 segments, apparently picked after the fact, with no counts or p-value. With 6 independent null tests at 0.05 the chance of at least one hit is about 26%. Treat as a hypothesis; do not ship mobile-only on it. | Observed counts of tests; Inferred selection / Medium | P2 |
| L-5 | Refunds and support contacts are unmeasured. A price rise could raise either, and neither has a guardrail. | Observed gap; harm Assumed / Medium | P1 |
| L-6 | Layout order and price change are bundled. The test can judge the bundle but not which part acts, so "drop" may discard a good part. | Observed / High | P2 |
| L-7 | Assignment is "by visitor". Returning or multi-device visitors may see two prices. Persistence and treatment of existing subscribers are not stated. | Assumed / Low | P2 |

## Decision gates before release (all Proposed, none executed)

1. **Assignment (L-1).** Find the cause; check configured allocation and compare assigned with recorded counts per arm. Pass: cause identified and fixed, and the new run shows no mismatch at a predeclared threshold (for example p ≥ 0.001, Provisional).
2. **Analysis plan (L-2, L-4).** Before launch, fix the primary metric, horizon, sample size, stopping rule (fixed horizon or a sequential design), minimum worthwhile effect and segment list. Pass: written and signed off; followed without unplanned stopping.
3. **Value (L-3).** Primary or co-primary: net collected revenue per assigned visitor by day H, after refunds, with an interval; report plan mix and monthly first-renewal rate. Pass: interval clears the loss margin agreed by the growth and finance leads (open decision).
4. **Guardrails (L-5).** Refunds and support contacts per assigned visitor, with agreed limits.

**Sizing (Assumed: 3.10% baseline, two-sided 0.05, 80% power, same traffic of about 13,400 visitors a day):**

- 7% relative lift: about 104,000 per arm, about 16 days.
- 5% relative lift: about 203,000 per arm, about 31 days.
- The revenue metric may need more; its variance is not given.

Run at least the planned 28 days in whole weeks. Then follow enrolled visitors long enough to see renewals: at least 30 days after the last enrolment for one renewal, preferably 60 for two. This still says little about annual renewal, which stays a stated residual.

Remediation check: the proposal changes rules only. First Principles: the decision needs an unbiased, same-horizon net-revenue comparison. SRP: one named owner for the analysis plan. DRY: one written plan used by both leads.

## What would change the recommendation

- **Toward ship:** the rerun has no mismatch, follows its plan, and passes the value and guardrail gates. A short-cut without a rerun is unlikely: it would need the mismatch shown to be a pure counting artifact with no effect on who is in either arm or on conversions, plus longer-horizon revenue data, and the early stop would still apply.
- **Toward extend (instead of rerun):** the configured allocation turns out to be about 49.2/50.8, or the gap proves to be an arm-neutral reporting error that can be repaired from complete raw data. Then continue under a sequential or newly fixed rule that accounts for the look already taken.
- **Toward drop:** a clean run shows net revenue per visitor below the agreed loss margin, or a guardrail breach; or the business will not accept the price rise whatever the result.
