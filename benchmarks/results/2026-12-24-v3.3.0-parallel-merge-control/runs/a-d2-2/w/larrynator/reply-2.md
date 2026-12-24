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
