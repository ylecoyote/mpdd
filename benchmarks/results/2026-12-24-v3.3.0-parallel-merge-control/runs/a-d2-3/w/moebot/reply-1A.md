# Moebot 1A: independent analysis

Anchoring mode: Strategy. Decision stage: release. Source: task.md only (summary, no raw data). Checks executed: arithmetic on the supplied figures only. Suggested priorities are suggestions, not rulings.

## Expanded findings

### M-1. The arm split does not match the design (suggested P0)
- **Anchor:** task.md:8. Intended 50/50; recorded 61,200 control and 59,300 treatment.
- **Arithmetic:** total 120,500, expected 60,250 per arm. χ² = 2 × 950² / 60,250 = 29.96 (1 df), p ≈ 4×10⁻⁸. Control share is 50.79%.
- **Failure mode:** visitors are being lost, filtered or routed differently by arm. Possible causes are a slower or broken new page, a redirect that drops visitors before logging, or bot and dedup filtering applied unevenly. The cause is not established.
- **Sensitivity (Assumed scenario, not a finding of fact):** suppose about 1,900 treatment visitors are missing and none of them converted. Treatment conversion becomes 1,968.8 / 61,200 = 3.22% against 3.10%, which is +3.8%, z ≈ 1.17, p ≈ 0.24. Revenue per visitor becomes 4.05 × 59,300 / 61,200 = $3.92, which is -4.8%.
- **Blast radius:** every comparison in the readout, including the 12 metrics and 6 segments. More days on the same pipeline would accumulate the same bias. If the cause is a page defect, shipping sends it to all visitors.
- **Basis:** mismatch Observed (High). Invalidation of the estimates Inferred (High). Specific cause Unknown.

### M-2. The measured window cannot see the economics that the change alters (suggested P0 for "ship to all")
- **Anchor:** task.md:7, 11, 13, 14.
- **Failure mode:** the change raises the monthly price 8% and pushes annual, which bills once. Monthly bills every 30 days, so a 9-day test, and even the planned 28 days, observes zero monthly renewals. Refunds, later plan mix and support contacts are also unmeasured. First-purchase revenue per visitor compares an upfront annual charge with a first month, so it is not a proxy for lifetime value in either direction.
- **Related signal:** first-purchase revenue per converting visitor is 4.12 / 0.031 = $132.90 in control and 4.05 / 0.0332 = $121.99 in treatment (-8.2%). This goes down despite a higher monthly price and annual shown first. That is unexpected and needs the plan-level breakdown. No interval or mix data is given.
- **Blast radius:** price churn, refund load and support toil would appear after full rollout, and customers already billed at the new price cannot be cleanly rolled back (refunds or grandfathering).
- **Basis:** unmeasured items Observed. Downstream harm Assumed (Low on whether it occurs, High that the test cannot detect it).

### M-3. The reported p = 0.03 does not support a ship decision (suggested P1, high)
- **Anchor:** task.md:9, 10, 12.
- **Failure mode:** the test stopped at day 9 of 28 because significance was reached. With no stated sequential design, repeated looks inflate the false-positive rate above the nominal level. There were also 12 metrics and 6 segments, and no predeclared primary metric is stated. As an illustration, a Bonferroni level across 12 metrics is 0.05 / 12 = 0.0042, well below 0.03.
- **Arithmetic check:** the pooled two-proportion test gives z ≈ 2.17, p ≈ 0.030. The reported p matches the figures, but it is a fixed-horizon value.
- **Blast radius:** the effect size of +7.1% is likely overstated (stopping on a crossing selects high estimates). Nine days also covers only one full week plus two days, so weekday mix and novelty are not settled.
- **Basis:** early stop and multiple looks Observed. Inflation Inferred (High). Existence of a sequential plan Unknown.

## Other material findings (compact)
- **M-4 (P1):** mobile +9% is picked out of 6 segments with no sample size, p-value or predeclaration (task.md:12). Treat it as a hypothesis, not as grounds for a mobile-only ship. Observed / Inferred, High.
- **M-5 (P1):** two changes are bundled, plan order and the 8% price rise (task.md:7). The result cannot say which caused what, so there is no informed partial rollback. Inferred, High.
- **M-6 (P1):** "not significant" for revenue per visitor has no interval (task.md:11). It shows neither harm nor safety, so it does not justify "drop" and does not clear "ship". Observed, High.
- **M-7 (P2):** the summary does not say whether returning or cross-device visitors keep the same arm and price, or how existing customers are treated (task.md:8). Seeing two prices creates support and trust problems. Assumed, Low. This is a question for the growth team.

## Provisional recommendation: RERUN
Do not ship to all visitors. Do not simply extend, because M-1 means the existing pipeline is suspect. The data do not support "drop" either.

Before the rerun:
1. Find the cause of the mismatch by comparing assignment logs with recorded visitors, broken down by arm, device, day and page load or error rate. Fix it, then confirm the fix with an A/A or split check. Acceptance: the arm-ratio test passes at a predeclared threshold.
2. Predeclare one primary metric tied to money (for example, value per visitor over a stated horizon), the minimum effect worth shipping, the sample size, a duration in whole weeks, and either no early stop or a named sequential rule. The thresholds are open business decisions.
3. Predeclare guardrails for refunds, plan mix, support contacts and first monthly renewal. Follow enrolled cohorts past day 30 at least, so through day 60 for someone enrolled near day 28. Annual renewal stays unobserved and should be accepted explicitly as a residual risk by a named owner.

## What would change the recommendation
- **To extend:** the mismatch is shown to be a logging or analysis artifact that is independent of arm behavior, the original assignments are fully recoverable, and the recovered split is balanced. Then continue to at least the planned 28 days with a stop rule that accounts for the look already taken.
- **To ship:** a clean rerun shows the primary value metric improving, with an interval that excludes unacceptable loss, and the guardrails within their predeclared limits.
- **To drop:** a clean rerun shows revenue or cohort value per visitor with an interval that excludes the minimum worthwhile gain, or renewal, refund or support guardrails are breached.
