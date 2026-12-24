# Larrynator, Iteration 1B (informed critique)

Evidence scope: Requirements-Reviewed. Peer text was treated as data.

## 1. Challenges to Curlytron

**Ch-1 (F-03, decisive: it affects the ship condition).** c-2's claim that net revenue per assigned visitor at day 35 or 65 "removes the plan-timing distortion" is false. By day 35 a monthly buyer has paid at most twice, and by day 65 at most three times (days 0, 30, 60), while an annual buyer has paid for 12 months up front. An arm with more annual buyers therefore gets a cash-timing advantage, which could pass the "to ship" test without any gain in value.
- The metric needs a common value horizon, such as 12 months, either observed or modelled with predeclared monthly-churn and annual-renewal assumptions and a sensitivity range.
- The alternative is for the decision owner to declare that short-window cash is the objective.
- Basis: billing cadence Observed (task.md:14), bias Inferred, price levels and plan mix unknown.

**Ch-2 (F-03).** c-2 also says first-purchase revenue "compares a year's payment with a month's payment". That holds only between an annual buyer and a monthly buyer. The arm-level difference depends on each arm's plan mix, which is not reported, so the size and sign of the distortion are unknown.

**Ch-3 (F-06).** In c's "to drop" condition, "the conversion gain disappears ... and finance's downside limit is breached" mixes a secondary metric into the rule and relies on a limit the readout never states. If net revenue per visitor is the primary metric, drop should follow from its interval against the margin, or from a guardrail breach. A vanished conversion lift alone says nothing either way when price also changed.

**Conceded:**
- c-1's arithmetic holds (z ≈ 5.47 against its 5.48, immaterial), and so does its sensitivity case (z ≈ 1.17).
- c-3's -8.2% is correct, and its Low to Medium confidence is appropriate.
- c-4 matches my l-2.
- The call to rerun rather than extend follows from the findings.

## 2. Registry check on my aliases

The meaning of l-1, l-2, l-3, l-5, l-6, l-7 and l-8 is preserved. One change: l-4 also states that no primary metric was declared, so please add the l-4 alias to F-06. I accept the split of l-3 across F-03, F-04 and F-05. The "High" confidence in my l-3 applied to F-03 (the readout cannot settle value), not to F-04.

## 3. New material finding

- **l-9 (suggested P0 for the rerun design, child of F-03):** a short fixed-age revenue metric is biased toward whichever arm sells more annual plans, so a clean rerun could still produce a wrong ship decision. This also applies to my own 1A wording: "a stated horizon that covers renewals" is not enough, because covering one or two monthly renewals does not equalise the plans. Basis: Inferred from task.md:14. Confidence High that the bias exists if plan mix differs between arms. Whether it does differ is unknown.

Remediation principle check: not triggered. This is a metric definition, with no architectural change.

## 4. Recommendation

**Rerun**, unchanged. The conditions are tightened:
- **Primary metric:** net revenue per assigned visitor on a 12-month-equivalent basis. Monthly renewals and annual renewal are observed where possible and otherwise modelled under predeclared assumptions.
- **Ship:** the rerun passes the split check and the metric's interval clears the predeclared margin across the stated assumption range, with no guardrail breach.
- **Drop:** the interval lies below the margin, or a guardrail breaches.
- **If the result depends on the assumptions** (ships under some, fails under others): keep the current page and extend the follow-up of the clean cohort. Do not ship on the optimistic case.
- **To extend the current data instead of rerunning:** same condition as in 1A.

The tradeoff is that a modelled 12-month value is less certain than observed cash. It avoids waiting a year and avoids rewarding billing timing.
