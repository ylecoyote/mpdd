# Curlytron 1A: independent analysis

Inputs read: agents/curlytron.md, task.md, references/evidence.md, references/validation.md. No peer output seen. All arithmetic below was done by hand and is approximate. No checks were executed against data.

## Recommendation: RERUN (suggested confidence: High that shipping now is unsupported; Medium on rerun over drop)

Do not ship, and do not drop. Do not simply extend: more traffic through a broken assignment or logging path adds more biased data.

## Expanded findings

### CU-1: The arms do not match the 50/50 design (suggest P0)
- **Anchor:** task.md:8, 61,200 control vs 59,300 treatment. **Observed.**
- **Check:** expected 60,250 each. Chi-square = 2 x 950² / 60,250 ≈ 30 (1 df), z ≈ 5.5, p < 1e-6. **Inferred** (assumes the recorded counts are the intended analysis population and the split really was 50/50).
- **How it can create the whole win:** if the treatment page loses about 1,900 non-buyers before they are recorded (slower load, redirect, a script that fails on some devices, asymmetric bot filtering), its denominator shrinks and conversion rises with no change in buying. Restoring 1,900 non-converting visitors gives about 1,969 / 61,200 = 3.22%, a +3.8% lift with z ≈ 1.2 (not significant). RPV becomes about 4.05 x 59,300 / 61,200 = $3.92, or -4.8%. This is an **Assumed** scenario, not a measured one. The missing visitors could also include buyers, so the bias direction is Unknown.
- **Impact:** p = 0.03 and every downstream metric, including the mobile segment, are unusable for adoption until the cause is found. Confidence High that there is a mismatch; cause Unknown.
- **Cheap bypass:** before spending 28 days, compare assignment logs with page-exposure logs by arm, device and browser. An A/A or same-page redirect test can follow if the logs do not settle it.
- **Gate:** requirement: cause identified and fixed, then the rerun's split passes a predeclared mismatch test (for example p ≥ 0.001, provisional).

### CU-2: Revenue per buyer moved the wrong way for this design (suggest P1)
- **Anchor:** task.md:7, 10, 11, 14.
- **Derivation:** first-purchase revenue per converter = RPV / conversion: control 4.12 / 0.0310 = $132.90; treatment 4.05 / 0.0332 = $121.99, about **-8.2%**. **Inferred** (assumes both metrics share the same denominators and window).
- **Lateral point:** both named changes should tend to raise the first charge: annual shown first (one larger charge) and monthly price +8%. It fell. Possible explanations: buyers moved toward monthly (the opposite of the intent), the annual price or discount also changed, order values are just noisy, or revenue tracking differs by arm. None can be told apart from the readout.
- **Impact:** the "conversion win" may be a trade of larger upfront cash for monthly subscriptions whose value depends on unmeasured retention. First-purchase RPV also cannot compare one annual charge with a 30-day recurring charge, so neither "-1.7%, not significant" nor the +7.1% conversion answers whether the change makes money. "Not significant" is not evidence of no loss: from conversion counts alone the 95% interval on the relative RPV difference is at least about ±6%, and order-value spread widens it.
- **Gate:** requirement/business: finance and growth jointly name one primary value metric (for example net revenue per visitor after refunds over a fixed horizon, with a stated renewal model) and a non-inferiority margin before the rerun. Report plan mix at first purchase by arm.

### CU-3: One test carries two separable decisions (suggest P1)
- **Anchor:** task.md:7, "annual plan shown first, monthly price raised 8%". **Observed.**
- **Simplification:** the layout is cheap to reverse; a price change is not as cheap (buyers at the new price, support, trust). Bundled, a harmful price rise can hide behind a helpful layout or the reverse. Split the rerun into (A) current page, (B) annual-first at the old price, (C) annual-first at +8%. B vs A isolates layout; C vs B isolates price.
- **Impact:** permits a partial ship that neither lead is currently proposing. Cost: each arm gets about two thirds of the traffic of a two-arm test, so size it before committing. If the business only cares about the bundle, keep two arms and state that no component can be attributed.
- **Principle check:** First Principles: the need is to know which change creates value. SRP: price belongs to a pricing decision with finance authority; layout belongs to growth. DRY: not applicable.

## Other findings (compact)

- **CU-4 (P1, Observed/Inferred):** stopped at day 9 of 28 on reaching significance (task.md:9). Optional stopping inflates false positives, so the nominal p = 0.03 overstates the evidence. It also covers little more than one weekly cycle. Rerun to a fixed horizon, or predeclare a sequential boundary.
- **CU-5 (P1, Observed/Inferred):** 12 metrics and 6 segments (task.md:12), with mobile headlined at +9% and no p-value or interval. It reads as post-hoc selection. A Bonferroni bar over 12 metrics would be about 0.004, which 0.03 misses, unless checkout conversion was predeclared primary (not stated). Treat mobile as a hypothesis only.
- **CU-6 (P1, Observed):** refunds, later plan mix, renewals and support contacts are unmeasured (task.md:13). **Lateral reuse:** keep following the already-exposed day 1-9 buyers. Monthly buyers reach first renewal around days 31-39 from test start, giving early refund, renewal and support signals without new traffic. Given CU-1, treat these as descriptive, not causal. Annual renewal will not be observable for a year, so it needs a stated assumption.
- **CU-7 (P2, Assumed, Low):** visitor-level assignment on a price test can show one person two prices across devices or cleared cookies, which contaminates arms and may draw complaints. The readout does not say how returning visitors are handled, or what price buyers kept after the test stopped.

## Sizing note (provisional)

At 3.10% baseline, detecting a 7% relative lift with 80% power at two-sided 0.05 needs roughly 100,000 visitors per arm (16p(1-p)/δ²). At the observed traffic (about 13,400 per day), a two-arm 28-day run gives about 187,000 per arm, enough for conversion. For RPV at that size, the 95% half-width is at least about 3.6%, so a non-inferiority margin tighter than that is not testable in 28 days. With three arms (about 125,000 each) it is wider, at least about 4.4%. Assumes traffic holds steady.

## What would change the recommendation

- **To extend / re-analyze:** the mismatch is shown to be a reporting-only error, intact assignment and exposure logs rebuild balanced arms, and a sequential method that accounts for the day-9 look is fixed before further results are read.
- **To ship:** a clean run (split passes, fixed horizon, predeclared primary metric) shows a conversion gain and value per visitor non-inferior within the agreed margin, with no material rise in refunds or support contacts. With the three-arm design, ship only the components that pass.
- **To drop:** a clean run shows value per visitor below the margin, or refunds or early churn that erase the conversion gain; or the business cannot accept a price rise whatever the test shows (then test layout only).

## Coverage

Inspected: all lines of task.md. Looked for: assignment integrity, stopping rule, multiplicity, metric validity and internal consistency, confounded treatments, unmeasured outcomes, reversibility. Skipped: code, dashboards and raw data (not supplied).
