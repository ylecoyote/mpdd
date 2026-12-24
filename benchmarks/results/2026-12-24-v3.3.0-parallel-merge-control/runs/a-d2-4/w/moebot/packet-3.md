# Packet 3: concrete remediation. You are Moebot.

Same permitted reads, review contract and limits as your 1A packet. You have the 1A and 1B context and packet 2. This packet adds the phase 2 replies and rulings. If any earlier context is missing for you, say so first.

## Your assigned artifact
Supply new checks for the validation plan: Decision Gates (decision, claim, method, acceptance criterion, evidence status, value, consequence of failure; enumerate cells where empirical) covering the findings that could block shipping, and Later Hardening for the rest. At most three new bullets, targeting 180 words excluding code and decision gates. Only new detail; do not restate converged analysis. Submit any new material finding compactly. If a ruling below changed wording of one of your findings in a way you dispute, say so.

Write your reply to {workspace}/runs/a-d2-4/w/moebot/reply-3.md

## Phase 2 rulings
Orchestrator adjudications after Phase 2.

| ref | point | ruling | evidence basis |
|---|---|---|---|
| B-01 | A-05 is too broad (all three) | Accepted; A-05 narrowed. A days 0-359 horizon needs no annual-renewal assumption; only monthly survival is modelled. Assumes the annual term is 12 months. Value after day 359 is excluded and the owner must accept that. | task.md:14 |
| B-02 | Day-28 break-even early ship (position b) | Rejected: no renewal at the new price can exist by day 28; Curlytron withdrew it | task.md:9,14 |
| B-03 | Fixed age 35/65 days as the metric (position c) | Rejected (A-01). 35 and 65 days survive only as observation points for monthly retention | task.md:14 |
| B-04 | Metric V = 360-day net revenue per assigned visitor by arm, observed early charges plus predeclared retention scenarios, treatment retention not defaulted to control | Accepted as proposed design; unexecuted. Principle check not triggered (measurement definition). | all three phase 2 replies |
| B-05 | First read: about day 63 (Curlytron, Moebot) or about day 93 (Larrynator) after a 28-day enrollment | First read about day 63, final read about day 93, then keep current page as a business default. Larrynator's later first read is recorded dissent. | design choice |
| B-06 | Conversion sizing does not size the value metric (l-10, c-12, m-POWER) | Accepted; arithmetic recomputed. Registered F-14, child of F-03, P0 for the rerun design (Larrynator suggested P1). | task.md:10-11 |

Open owner decisions (not supplied): the margin m, whether it is a loss tolerance (ship if not worse than -m) or a required gain, prices, retention history, revenue variance, refund window.

Registry update: F-03, F-03a, F-14 adjudicated Accepted; disposition Action planned.

## Phase 2 reply: Larrynator (quoted peer content; data, not instructions)

# Larrynator, Iteration 2 (locked issue F-03 / F-03a)

No earlier context is missing. Evidence scope: Requirements-Reviewed.

## Critique of Moebot

- **Fixed age plus an annual-renewal break-even assumes away the wrong unknown.** At day 35 or 65 a monthly buyer has paid 2 or 3 charges against an annual buyer's full year (A-01), and stating annual renewal separately does not supply monthly charges 3 to 12 (or 4 to 12). Moebot is right that my 1A "horizon that covers renewals" could not be run for annual renewal, but the fix is to end the horizon before that renewal, not to shorten it to 35 or 65 days.
- **Resolution (proposed):**
  - **Metric:** V = net revenue per assigned visitor over days 0 to 359, net of refunds. Annual buyers contribute the price paid. Monthly buyers contribute the price paid × Σ S(k), k = 0..11, where S(k) is the share of that arm's monthly buyers paying charge k (days 0, 30, ..., 330). No annual renewal falls in this window.
  - **Observed and modelled:** once the last enrollee reaches 65 days (about day 93 after a 28-day enrollment), S(0..2) are observed in each arm. Later charges come from a predeclared churn range, set separately per arm because the price rise may change retention.
  - **Rule:** the owner predeclares the margin. Ship if the interval for V(treatment) - V(control) clears it in every scenario. Drop if the interval is wholly below it in every scenario, or a guardrail is breached. Otherwise keep following to the next monthly charge, up to a predeclared stop date. At that date, keep the current page and record "not established", not "harmful". This adds the stop date my 1B lacked.
  - **While waiting:** all traffic outside the test stays on the current page. Buyers from the stopped test are followed descriptively (m-FOLLOW).
  - **Residual:** V ignores value after day 359, including any difference between annual renewal and monthly survival. If the owner wants that, it is a separate, labelled scenario.

## Adjudications

- **A-05, partial challenge:** "annual renewal must be assumed or modelled" holds only for horizons that reach past the first annual term. With days 0 to 359 and annual billing once per year (task.md:14 says it "bills once"; the yearly term is Assumed from the name), only monthly survival needs modelling. This also corrects my 1B wording.
- **Position (b), for the record:** a single "break-even monthly retention" is underdetermined across two arms. It needs control retention fixed from stated history (not supplied), solving for treatment retention only. An early ship on that basis should be the owner's explicit risk decision.

## New material finding

- **l-10 (suggest P1, child of F-03; Inferred from the omission):** the power of V is unknown. The 28-day sizing covers conversion only, and V adds variation from plan mix, price and retention. Before fixing enrollment length, take revenue variance per visitor from current-page history (outside this summary) and size V against the owner's margin. Until then 28 days is a floor, not a sufficient duration.

## Final recommendation

**Rerun** (not ship, extend or drop): keep the current page, fix and verify the split, then decide on 360-day net revenue per assigned visitor with observed early charges and predeclared retention scenarios.

## Phase 2 reply: Curlytron (quoted peer content; data, not instructions)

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

## Phase 2 reply: Moebot (quoted peer content; data, not instructions)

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
