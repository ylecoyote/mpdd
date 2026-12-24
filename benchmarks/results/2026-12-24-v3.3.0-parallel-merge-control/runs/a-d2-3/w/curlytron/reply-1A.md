# Curlytron, Iteration 1A (independent)

Anchoring: Strategy. Stage: release. Arithmetic uses the figures in task.md only. Priorities are suggestions.

## Expanded findings

### C-A1. The arms are not the 50/50 split that was intended (suggest P0)
Basis: Observed counts (task.md:8). Confidence: High that there is a mismatch; cause and direction of bias Unknown.

- Anchor: 61,200 vs 59,300. Total 120,500, expected 60,250 per arm. chi-square = 2 × 950² / 60,250 = 29.96 (z = 5.47, p ≈ 4e-8).
- Chain: something treatment-dependent changes who gets recorded (redirect or load loss, bot filtering, logging at render, assignment re-bucketing). The people missing from the denominator need not be average, so the +7.1% (task.md:10) can be manufactured or hidden.
- Sensitivity, not an estimate: treatment has about 1,969 conversions (59,300 × 3.32%). Add 1,900 missing non-converting visitors and treatment is 1,969 / 61,200 = 3.22%, lift +3.8%, z ≈ 1.2, no longer significant. Other compositions of the missing group could raise the lift instead.
- Impact: every number in the readout, revenue included, is uninterpretable as a causal effect until the cause is found. Extending this test would accumulate more of the same defect.

### C-A2. The success measure cannot see what the treatment changes (suggest P1)
Basis: Observed (task.md:7, 11, 13, 14); consequences Inferred. Confidence: High that it cannot be seen; Low on the sign.

- Chain: the treatment reorders toward annual (billed once) and reprices monthly (billed every 30 days). First-purchase revenue counts a year for one buyer and 30 days for another, so it moves with plan mix, not with value. Renewals, refunds and plan mix after the first purchase are not measured.
- Revenue per converter: control 4.12 / 0.0310 = $132.90; treatment 4.05 / 0.0332 = $121.99 (-8.2%). An annual-first page with a higher monthly price would be expected to raise this if it pushed buyers to annual. It fell. That hints at a mix shift away from annual, or at a data problem. No interval is given, so this is a question, not a result.
- A full 28-day rerun is still shorter than one 30-day billing cycle: it observes zero monthly renewals.
- Structural simplification: replace the 12-metric set with one predeclared decision metric, net collected revenue per assigned visitor (after refunds) over a fixed horizon longer than at least two billing cycles, with conversion as a diagnostic. The horizon matters: a short one favours upfront annual billing.

### C-A3. The significance claim does not survive how it was reached (suggest P1)
Basis: Observed (task.md:9, 10, 12); boundary value Assumed. Confidence: High that p = 0.03 is not the stated error rate.

- Stopped on day 9 of 28 (32% of planned duration) on reaching significance. Nominal z ≈ 2.17. Illustration only: an O'Brien-Fleming style single interim at 32% information needs about 1.96 / sqrt(0.32) ≈ 3.5, assuming constant accrual. No sequential plan is reported.
- Compounding: 12 metrics and 6 segments. If up to 72 cuts were tested at 0.05 with no true effect, about 3.6 would pass by chance. The mobile +9% (task.md:12) has no p-value or interval and should carry no decision weight.
- 9 days also over-weights two weekdays and says nothing about how long a price effect lasts.

## Other findings (compact)

- C-A4 (Inferred, Medium): two changes are bundled (layout and +8% monthly price, task.md:7), so a win or loss cannot be attributed, and "drop" (task.md:16) would discard both. Bypass: in the rerun use arms for current, annual-first only, and annual-first plus price, if traffic supports it (power not computed). A price-only arm completes a 2×2 but costs more.
- C-A5 (Assumed, Low): assignment is "by visitor" (task.md:8). If that is a cookie or device, a returning or cross-device buyer may see both prices, which contaminates arms and risks support or trust harm. This could bear on the mobile segment.
- C-A6 (Observed, High): support contacts and refunds are unmeasured (task.md:13), so there is no guardrail for price complaints.
- C-A7 (Observed, Medium): total first-purchase revenue was 61,200 × 4.12 = $252,144 vs 59,300 × 4.05 = $240,165. This -4.7% is partly the unequal allocation and must not be quoted by either side as the effect.

## Provisional recommendation: RERUN (do not ship, do not drop, do not extend)

1. Find the cause of the mismatch and fix it. Check assignment vs exposure counts by browser, device and day. Acceptance: a short A/A or ramp with no sample-ratio mismatch at a predeclared threshold.
2. Rerun with a predeclared metric, sample size, stopping rule and segments, for at least the full 28 days, then keep following the exposed cohorts (or a holdback) through at least two monthly renewals before the price decision is final.
3. Lateral option: if the business wants movement sooner, test or release the annual-first layout at the current price separately from the price increase. It still needs a valid test of its own; this readout does not clear it.

What would change it:
- **Extend instead:** only if the mismatch proves to be a reporting artifact that leaves both arms' outcomes intact (for example, a mistaken count in the summary, with the true split balanced). Then run to 28 days under a sequential-valid analysis and follow renewals.
- **Ship:** a clean rerun showing net revenue per visitor over the horizon not below control by more than a predeclared margin, with the lower bound meeting it, and refunds and support within guardrails.
- **Drop:** a clean rerun showing that lower bound failing, or a business rule that rejects the 8% increase regardless (then test layout alone).

## Coverage
Inspected: task.md lines 1 to 16. Not available: raw data, intervals, traffic by day, plan prices, plan mix, assignment implementation. No code run.
