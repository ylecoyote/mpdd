# Moebot, Iteration 2 (locked issue F-03 / F-03a)

Context is complete on my side. Evidence scope: Requirements-Reviewed.

## Critique of Curlytron (position b: day-28 break-even, ship early)

- **The early read has no renewal data for the new price.** At the close of a 28-day enrollment the average buyer is about 14 days old, and no monthly buyer has reached a 30-day renewal. The "pessimistic range" therefore rests wholly on old-price retention (not supplied), in exactly the place where an 8% rise could change behaviour. Refunds are also immature.
- **"Check after shipping" has no comparison or exit.** Once the page goes to 100% there is no concurrent control, and annual buyers keep their terms (F-12). I reject the early-ship route unless a predeclared holdback stays on the current page and a named owner has a rollback rule. Even then it is a business bet, not the test's result.

## Concrete resolution

**Metric:** 12-month net revenue per assigned visitor, by arm.
`V = [ sum over annual buyers (A - refunds) + sum over monthly buyers (sum k=0..11 of P x S(k), - refunds) ] / N_assigned`
A is the annual price and P the monthly price in that arm. S(k) is the share still paying at charge k, with S(0) = 1.

**Horizon:** finish enrollment (at least 28 days), then follow every buyer for at least 35 days. The decision comes about day 63 after a passing split gate. S(1) is then observed per arm. S(2) to S(11) are modelled from historical retention, anchored on each arm's S(1), with a predeclared pessimistic penalty on treatment.

**Rule** (delta = V_treatment / V_control - 1; margin m set by the decision owner before launch, not supplied):
- **Ship:** the lower bound of the 95% interval on delta is above -m in every predeclared scenario, and guardrails hold.
- **Drop:** the upper bound is below -m in every scenario, or a guardrail breaches.
- **Otherwise:** keep the current page and read the same cohort again at day 65 after enrollment closes (S(2) observed). Do not ship on the best scenario.

**While waiting:** after enrollment closes, serve the current page to new visitors. Existing buyers keep the price they bought at. Follow the old 9-day cohort descriptively only.

**Evidence gaps that block this:** plan mix by arm, A and P, historical monthly retention, refund window, revenue variance, and m. With no retention history, report the break-even S-curve and wait longer. Do not invent a model.

## Adjudication challenge

- **A-05 is too broad.** Annual renewal does not need to be assumed for a 12-month metric. One annual payment and up to 12 monthly charges cover the same service year, and the renewal falls after it (task.md:14). What must be modelled is monthly survival. Annual renewal matters only for a longer horizon, so treat it as a sensitivity check, not an input that holds the decision.

## New material finding

- **m-POWER (suggest P0 for the rerun design):** conversion sizing does not size the value metric. Illustration, **Assumed** buyer-revenue CV of 0.5 to 1.0, about $133 per buyer, 3.1% conversion, about 187,000 per arm (28 days): the standard error of relative delta is about 2.1% to 2.6%. To have 80% power to rule out a loss when the true effect is zero, m must be about 5.7% to 7.3%. This excludes retention-model uncertainty, and 12-month values may spread more than first purchases. If the owner's margin is tighter, 28 days of enrollment is not enough. Compute this from real variance before launch.

## Final recommendation

**Rerun**, keeping the current page meanwhile, with a passing treatment-path split gate, the 12-month value rule above, and m and sample size fixed before launch.
