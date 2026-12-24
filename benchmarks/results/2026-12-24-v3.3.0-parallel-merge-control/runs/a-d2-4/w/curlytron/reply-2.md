# Curlytron, Iteration 2 (locked issue F-03 / F-03a)

Context is complete (1A, 1B and this packet).

## 1. Critique of Larrynator's position (a)

- **The horizon can be chosen so that annual renewal drops out.** Over days [0, 360), an annual buyer pays once (day 0) and a monthly buyer pays at most 12 times (days 0 to 330). The only long unknown is then monthly retention, and no annual-renewal assumption is needed. The residual: value after day 360, including annual renewal, is ignored, and the decision owner must accept that.
- **"Clears the margin across the assumption range, else extend follow-up" has no end and can be gamed by the range.** The treatment's monthly retention must not default to control's, because the price differs. The extension needs one predeclared final date and a default.

**Concrete resolution** (proposed, unexecuted):
- **Metric, per arm:** V = (annual cash + monthly first-payment cash x S) / assigned visitors, net of refunds. S = 1 + s1 + ... + s11, where s_k is the fraction of monthly first-payment cash still collected at renewal k. Δ = V_treatment - V_control.
- **Inputs:** s1 is observed by arm. s2 to s11 come from the historical retention shape scaled to observed s1, with a predeclared pessimistic-to-central range applied to treatment. Also report the break-even value: S*_T = (N_T x V_C - annual cash_T) / monthly first-payment cash_T.
- **Horizon:** enrol for at least 28 days, then follow 35 days, so every monthly buyer has reached the first renewal (about day 63).
- **Ship:** split check passes, guardrails hold, and the lower 95% bound of Δ is above -margin in every scenario.
- **Drop:** a guardrail breaches, or the upper bound is below -margin in every scenario.
- **Otherwise:** one more read 65 days after enrollment closes (two renewals, about day 93). If still unresolved, keep the current page and label it a business default, not "drop".
- **While waiting:** new visitors outside enrollment get the current page. Follow the old cohort descriptively (m-FOLLOW). Fix the margin, scenarios and retention source before launch.
- **Evidence gaps:** both prices, first-purchase plan mix by arm, retention history, revenue variance and the margin. Without retention history, s2 to s11 are pure assumption. Then report break-even only and let a named owner judge it; do not ship early.

## 2. Adjudications
- **A-05, narrow it:** "annual renewal must be assumed or modelled" holds only for horizons that reach past the annual term. It does not apply to the 360-day metric above (task:14).
- **Position (b):** I weaken my own proposal. At day 28 no enrollee has reached a day-30 renewal, so a break-even ship would rest wholly on history, with a price the history never saw. I no longer recommend the early ship.
- A-01 is correct; I withdraw the claim that a 35/65-day fixed age removes the timing distortion.

## 3. New material finding
- **c-12 (suggest P1, P0 for the rerun design; relates to F-03, F-05):** 28 days is sized for conversion, not money. Lower-bound illustration on first-purchase revenue, using control's mean of $132.9 per buyer: SD per visitor is at least sqrt(0.031 x 0.969) x 132.9 = about $23.0. At 187,000 per arm, the 95% half-width of the difference is then at least about $0.15, or 3.6% of $4.12. A tight margin (say 2%, hypothetical) could not be resolved, and "not significant" would recur. Predeclare the margin, then size the test on value variance from billing history. Basis: arithmetic on task:10-11, assuming independent visitors and 28 days at the current rate. The 12-month metric's variance is unknown.

## 4. Final recommendation
**Rerun** (do not ship or drop), judged on 360-day modelled net revenue per assigned visitor, sized for that metric, with the current page as the default until it clears.
