# Larrynator, Iteration 1A (Mode A, Strategy anchoring)

Artifact: task.md as supplied. Evidence scope: Requirements-Reviewed. The arithmetic below uses reported figures only, and no underlying data was checked. Suggested priorities are not rulings.

## Expanded findings

### l-1: Sample ratio mismatch (suggested P0)
- **Anchor:** task.md:8, intended 50/50, recorded 61,200 control and 59,300 treatment.
- **Arithmetic:** expected 60,250 per arm. χ² = 2 × 950² / 60,250 ≈ 29.96 (1 df), z ≈ 5.47, p ≈ 4×10⁻⁸. This assumes independent per-visitor assignment at exactly 0.5.
- **Invariant violated:** arms must be comparable populations, counted by the same rule.
- **Consequence:** some step in assignment, delivery, logging or filtering differs by arm, so conversion and revenue per visitor (RPV) may both be biased in either direction.
- **Sensitivity (illustrative, not a bound):** if treatment is short 1,900 visitors relative to control and all were non-converters, treatment is about 1,969 / 61,200 = 3.22%. The lift falls from +7.1% to about +3.8% (z ≈ 1.2, p ≈ 0.25). If the lost visitors were mostly converters, the bias runs the other way.
- **Basis:** counts Observed; the mismatch Inferred from the arithmetic; its cause unknown. Confidence High that the split is inconsistent with 50/50. Reachability of outcome bias: Unknown.

### l-2: Stopped on significance at day 9 of 28 (suggested P0)
- **Anchor:** task.md:9 and :10.
- **Invariant violated:** a fixed-horizon p-value controls false positives only if the stopping point does not depend on the result.
- **Arithmetic:** the reported p reproduces. Pooled p̂ ≈ 3.208%, SE ≈ 0.1015 pp, difference 0.22 pp, z ≈ 2.17, p ≈ 0.030. It is therefore a nominal, uncorrected value.
- **Consequence:** the false-positive rate is above the nominal level by an amount that depends on the unreported number of looks. As an illustration, an O'Brien-Fleming-type boundary at 9/28 of the information needs |z| of roughly 3.5. That boundary was not predeclared, as far as the readout says. The 9 days also cover only one full weekly cycle plus 2 days, and no novelty or return-visitor effect can be assessed.
- **Basis:** early stop Observed; inflation Inferred. Confidence High.

### l-3: The metric that reached significance does not measure the decision (suggested P0)
- **Anchor:** task.md:10-11, :13-14.
- **Arithmetic:** first-purchase revenue per converter is $4.12 / 0.0310 ≈ $132.9 in control and $4.05 / 0.0332 ≈ $122.0 in treatment, about -8.2% (derived from rounded figures, no interval).
- **Mechanism:** an 8% monthly price rise with annual shown first coincides with lower revenue per buyer. A shift in mix toward cheaper purchases is one possible explanation, but plan mix at first purchase is not reported. Separately, annual bills once while monthly recurs every 30 days, so first-purchase revenue is not comparable across plan mixes. Its sign over 6 or 12 months could differ in either direction.
- **Consequence:** "conversion up" does not establish "business value up". The reported -1.7% RPV does not establish harm either: it has no interval and is labelled not significant.
- **Basis:** figures Observed; per-buyer drop Inferred; long-run value unknown. Confidence High that the readout cannot settle value.

## Other material findings (compact)

| alias | finding | basis | suggested |
| --- | --- | --- | --- |
| l-4 | 12 metrics and 6 segments, with no declared primary metric and no multiplicity correction reported (task.md:12). If conversion was picked from the 12, p = 0.03 does not clear a Bonferroni level of 0.05/12 ≈ 0.0042. | Observed counts; whether it was predeclared is unknown | P1 |
| l-5 | Mobile +9% is one of 6 segments, with no n, p or interval. It is a hypothesis, not a basis for a mobile-only ship. | Inferred | P1 |
| l-6 | Refunds, renewals, post-purchase plan mix and support contacts are unmeasured (task.md:13). These are the channels where a price rise or annual-first default could reverse the gain. | Observed gap; harm Assumed | P1 |
| l-7 | The treatment bundles two changes (layout and price), so the result cannot say which one did what. This matters only if a partial ship or redesign is considered. | Observed (task.md:7) | P2 |
| l-8 | Unknown whether a visitor keeps the same price across visits and devices, and whether existing customers were excluded. Crossover would contaminate the arms. | Assumed risk | P1 |

Remediation principle check: not triggered, since the proposals are measurement and process steps with no architectural change.

## Recommendation: rerun

Do not ship now, and do not drop yet. I prefer **rerun to extend** because extending keeps the mismatched data (l-1) and the already-peeked sample (l-2). The main tradeoff is at least 28 more days, plus whatever follow-up the revenue metric needs.

1. Find and fix the cause of the mismatch. Then confirm the split passes a predeclared mismatch check.
2. Predeclare one primary metric (revenue or contribution per visitor over a stated horizon that covers renewals), its non-inferiority or superiority margin, guardrails (refunds, support contacts, plan mix), and either a fixed horizon or a sequential stopping rule.
3. Run at least the full 28 days. At the observed rate of about 13,400 visitors a day, 28 days gives about 187k per arm. The minimum detectable relative lift in conversion is then about 5% (80% power, two-sided α = 0.05, base 3.1%). This assumes new unique visitors keep arriving at that rate, which is likely optimistic. It says nothing about RPV power, which needs the revenue variance (not supplied).

## What would change it
- **To extend instead of rerun:** the mismatch is shown to be a counting artifact independent of arm outcomes, the corrected counts pass the split check, and a valid sequential correction can be applied to the existing data.
- **To ship:** a clean rerun meets the predeclared value metric, with its interval clear of the margin, and no guardrail is breached. A conversion lift alone would not be enough.
- **To drop:** the clean rerun's interval for the value metric lies below the margin, or a guardrail breaches. Drop is also reasonable now if the business cannot wait for renewal-horizon evidence or will not run the price test again. That is a business choice, not something this data shows.
