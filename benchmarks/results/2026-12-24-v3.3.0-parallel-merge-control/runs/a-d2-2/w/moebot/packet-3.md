# Phase 3 packet: Moebot (delta-only remediation)

Same contract, rules and constraints (skill/agents/moebot.md, skill/references/validation.md, evidence.md, task.md). The Materiality Lock and phase 2 are complete. If you no longer hold your earlier context, say so before answering. Nothing can be executed against data; label checks Proposed and do not invent authoritative values.

## Your assigned artifact
The decision gates and checks, not repeating others' inventories: assignment/split integrity before and during the rerun (with any synthetic matrix fully enumerated per your precision rules), stopping and harm-stop rule, rollout and reversal checks. Say which gates block release.

At most three new bullets, about 180 words excluding code, gate tables and matrices. Register any new material finding compactly. End with any objection to the adjudications below (or 'none').

Write your reply to w/moebot/reply-3.md.

## Adjudications after phase 2 (orchestrator)

Principle check for the release rule (assessed before the rulings): First Principles: one same-window value comparison per assigned visitor is needed because the two plans bill on different cycles. SRP: one named owner for the analysis plan; finance and growth own the margin. DRY: one written definition of the measure, used by both leads. It changes a rule only, with no new system state.

| # | Point | Ruling |
|---|---|---|
| B1 | Larrynator against Moebot's 1B wording: break-even beside observed cash decides nothing | Accepted. The measure needs a pass/fail rule. |
| B2 | Retention input (Moebot, Larrynator L-9): do not assume treatment retains like control | Accepted. Historical current-price curve for control; a predeclared stressed treatment case plus a stated break-even multiplier; first rebill observed per arm. |
| B3 | Window (Curlytron K-2, Moebot M-11) | Accepted: days [0, 360) from each visitor's first exposure for enrolment-level value, so one annual charge and at most 12 monthly charges (days 0 to 330). Annual renewal does not enter (Moebot's self-correction to A7). Curlytron's "from purchase" differs only in the clock start; the plan must name one. |
| B4 | Curlytron: also require point estimate >= 0 | Revised. Whether release needs a gain or only no material loss is an owner decision (L-10), to be fixed before launch. |
| B5 | Sizing | Revised: at p = 0.031, 80% power, two-sided 0.05, two equal arms, n per arm = 2 x (2.8/m)^2 x (0.969 + CV^2)/0.031. Machine check at CV = 0: m 5% about 196,000; 4% about 306,000; 3% about 545,000 (Moebot's 316,000 and 565,000 are rounding-high). Real CV is unknown, so these are floors. Power must not choose the margin. |
| B6 | F-05 and F-05a count | One P0 blocker (F-05, with sub-mechanism F-05a). The tilt is toward treatment only if treatment moved buyers to annual, which is unconfirmed. |

New entries: F-14 (K-2, M-11; "12 months" undefined: 12 vs 13 monthly charges, or an annual renewal at the boundary, can flip the verdict; Inferred, High, P1). F-15 (L-9; one observed rebill cannot show later price-driven churn, and already-charged buyers cannot be undone; Inferred, Medium, P1). F-16 (L-10; a non-inferiority margin permits shipping a true loss of up to m; Inferred, High, P2). F-13 stands as "may be underpowered"; its 5.2% figure is a first-purchase lower bound.

---
## Full phase 2 contribution: larrynator

# Larrynator: Phase 2 (ML-1)

I still hold my 1A and 1B context. Arithmetic was done by hand and is approximate. No check was executed against data.

## ML-1

- **Against Moebot: keep the 12-month view, but make it a pass/fail rule with fewer assumptions.** "Break-even values beside observed cash" decides nothing, and one retention rate shared by both arms would hide the effect of the 8% price rise. **Proposed rule (Assumed / Provisional):**
  - **Measure:** net value per assigned visitor over 360 days from each visitor's own first exposure, V = (annual cash net of refunds + first monthly charges × expected number of monthly charges, at most 12) / assigned visitors.
  - **Horizon effect:** this window holds one annual charge, so **annual renewal does not enter** (it stays a stated residual). The unobserved input is monthly retention after the first rebill, plus later refunds.
  - **Inputs:** first-rebill survival observed separately per arm, each buyer followed 35 days. Months 3-12 follow a decay curve taken from historical monthly data and fixed before launch, with a predeclared pessimistic variant.
  - **Pass:** the lower 95% bound of the relative difference in V is above -m under both curves. The interval includes the uncertainty in the observed rebill rate.
  - **Observed 35-day cash:** report it, but never as sufficient to pass. A failure on it is strong harm evidence only if plan mix confirms that treatment sold more annual.
- **Can the rerun answer it? Not established.** For two equal arms, n per arm ≈ 2 × (2.8 × CV / m)², where CV is the per-visitor SD/mean of V. With equal order values, CV² ≈ (1 - p)/p ≈ 31. This gives about 181,000 per arm at m = 5.2% and about 544,000 at m = 3% (about 81 days of enrolment at 13,389 a day). Real CV is larger because annual and monthly values differ, so these are floors.
  - Second-order effect: moving from first-charge cash to V changes the CV and adds retention-estimate uncertainty, so sizing on conversion or on equal order values will undershoot.
  - Calendar: 28 days of enrolment plus 35 days of follow-up is at least 63 days. No release on the earlier conversion readout; only predeclared harm stops in between.
  - **Evidence gaps that block fixing the numbers:** prices and annual share, historical monthly retention, order-value variance, and the margin m (growth and finance decision). Without historical retention, report the break-even decay curve and hold release unless a named decision-maker accepts it against a stated source.

## Adjudications

- **F-05a holds, with its condition stated.** At any window under 360 days, later monthly charges are missing while the annual charge is complete (refunds aside). This tilts toward treatment **only if treatment actually moves buyers to annual**, which is unconfirmed; the -8% per converter is a reason to doubt it.
- **F-13 holds as conditional.** It bites for margins near or below about 5%, and the 5.2% figure is a floor. I would not call a wider margin adequate without the variance estimate.
- **A1 to A10:** I challenge none.

## New material findings (compact)

- **L-9 (suggest P1; basis Inferred; confidence Medium):** one observed rebill cannot show later price-driven churn. The month 3-12 curve is the same assumed shape in both arms, so V can pass while the higher price loses more subscribers later. Gate: predeclared pessimistic treatment-only decay, a break-even value, and a named post-release retention check. Already-charged buyers cannot be undone by switching the page back.
- **L-10 (suggest P2; basis Inferred; confidence High):** passing "non-inferior within m" allows shipping a true loss of up to m. If the aim of the price rise is more revenue, the owners must say whether release needs a gain (superiority, which needs a larger sample if the true gain is modest) or only no material loss. This should be decided before launch.

---
## Full phase 2 contribution: curlytron

# Curlytron Phase 2

My earlier context is retained. Arithmetic is by hand and approximate. No checks were executed against data.

## 1. ML-1

- **Cut the horizon at 360 days per buyer and the annual-renewal assumption drops out.** Larrynator's "cash by day H" is tilted for a short H, and a calendar H also gives early enrollees more rebills than late ones. Use value per assigned visitor over days [0, 360) from that visitor's purchase: annual is one charge net of refunds; monthly is price x (S0 + ... + S11), where S_k is the share still paying at charge k. The only unknown is then the monthly survival curve. The rerun can observe first charge, refunds and the first rebill (35-day follow-up, so about 63 days in total for 28 days of enrolment). S2 onward must come from historical current-page retention, which is not in the readout. Since that history is at the old price, report the **break-even multiplier** on treatment's later survival (the value at which the release rule just fails) and have the owners judge it against a named source. Annual renewal and anything after day 360 remain a stated residual.
- **Release rule I would adopt:** the point estimate of the V360 difference is at least 0, **and** its lower 95% bound is above -m. The first condition stops a margin from being used to ship an observed loss. m is an owner decision; 5% of control V360 is my **Assumed / Provisional** placeholder. K-1's power figure was for first-purchase revenue with equal order values and does not carry over, because mixing annual and monthly values adds spread. For 80% power at zero true effect, n per arm is about 2 x (2.8/m)² x (0.969 + CV²) / 0.031, with CV the spread of value among buyers. At m = 5% that is about 196,000 for CV = 0 (about 29 days at 13,389 visitors a day) and about 400,000 for CV = 1 (about 60 days). The point-estimate condition also means a truly neutral page passes only about half the time. **Evidence gap:** CV and historical survival. Estimate both from existing billing data before launch. Without them, nobody can say that the rerun can answer the value question, and release stays held by that gate.

## 2. Adjudications

- **F-05a holds, as a claim about the measure.** At day 9 an annual buyer shows their whole first-year charge while a monthly buyer shows one of up to twelve. The size of the tilt depends on a plan-mix shift that the readout does not report, and F-06 hints it may not have happened. I would count F-05 and F-05a as one P0 blocker, not two.
- **F-13 holds, conditionally.** The 5.2% figure is a floor for first-purchase revenue at about 187,000 per arm. It is not the power of whatever measure is finally chosen. P1 is fine provided the sizing gate holds release.
- No other adjudication challenged.

## 3. New material

- **K-2 (suggest P2; Inferred from 30-day billing; confidence High):** an undefined "12-month" measure is ambiguous. A 365-day window holds 13 monthly charges (days 0 to 360), and a window that includes day 365 also picks up the annual renewal, so the boundary alone can move the result. The analysis plan should fix it, as [0, 360) does above.

---
## Full phase 2 contribution: moebot

# Moebot 2: ML-1

Earlier context retained. Arithmetic is by hand. No checks were executed.

## 1. ML-1

- **Curlytron's gate is necessary but its numbers are only a floor.** K-1's 5.2% assumes equal order values and prices first-purchase revenue, not the release measure. At that floor, a 4% margin needs about 316,000 per arm (about 47 days of enrolment) and 3% about 565,000 (about 84 days), before follow-up. A margin of 5% means the business accepts a loss of that size, so power must not choose the margin: the owners choose it, then time follows. Modelling later charges from assumed rates can narrow the printed interval without adding any evidence about retention, so the rate uncertainty has to be shown separately.
- **Rule I would adopt.**
  - *Release measure:* net revenue per assigned visitor over 365 days, after refunds. Charges through the follow-up are observed; later monthly charges are modelled. This is the only release metric; conversion is secondary and cannot trigger an early ship.
  - *Retention:* use a sourced historical rate for control. Do **not** assume the treatment arm retains the same, since that assumption favours shipping an 8% price rise. State the break-even treatment retention, and set it beside the observed first rebill by arm (35-day follow-up, provisional).
  - *Margin:* named finance and growth owners fix it before launch. Ship only if the lower 95% bound clears it under the predeclared retention range.
  - *Size:* at least 28 days in whole weeks, or longer if the chosen margin needs it at 80% power, using order-value variance from existing data. One read, after the last cohort's follow-up.
  - *24 months:* sensitivity only, showing the break-even annual renewal rate.
  - *Evidence gap:* the readout gives no prices, plan mix, retention, refund rate or order variance, so no margin, size or break-even value can be set now. If no usable historical retention exists, the rerun cannot settle 12-month value from 35 days of follow-up. The choice is then a longer observation or a named owner accepting the unsupported assumption.

## 2. Adjudications

- **F-05a holds.** It is a statement about the direction of the short-window tilt, not about the sign of long-run value.
- **F-13 holds** as "may be underpowered", Medium. Its figures should be labelled first-purchase lower bounds, not a sizing of the 12-month measure.
- **Correction to my own 1B (affects A7 and the F-05 gate):** annual *renewal* is not needed for a 365-day measure, because an annual buyer pays once in days 0 to 364. It enters only beyond 12 months. The 12-month assumption that matters is monthly retention.
- No other adjudication challenged.

## 3. New material

- **M-11 (within F-05; suggest P1; Inferred from the 30-day cycle; High).** "12 months" must be defined by dates. Days 0 to 364 contain 13 monthly charges (days 0, 30, ... 360); "12 months" counted as 12 charges contains one fewer. For a subscriber retained all year that is an 8.3% difference, about the size of the price rise, so it can flip the verdict. Predeclare the date window and report the 12-charge sensitivity.
