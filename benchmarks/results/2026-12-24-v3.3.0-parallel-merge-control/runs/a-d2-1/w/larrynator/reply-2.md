# Larrynator 2: L1 (F-04 with F-13)

Context from 1A, 1B and the Phase 2 packet is held; nothing is missing. Nothing executed. All thresholds are Proposed.

- **Metric and renewal evidence (answers MB-2).** Moebot is right that assumed churn must not decide the verdict unseen. But one observed renewal shows only payment 2 of 12, and a break-even churn figure is a test only if something measured is compared with it.
  - **Primary metric:** 12-month net revenue per assigned visitor. It is annual cash less refunds, plus monthly price × expected number of 30-day payments (1 to 12), with non-buyers counted as zero. Annual renewal at month 12 falls outside this horizon and is a named residual.
  - **Evidence:** observe first-renewal retention and refunds by arm. Predeclare an optimistic and a pessimistic retention curve for payments 3 to 12, both anchored on that observation and on any historical monthly curve (not supplied).
  - **Rule:** ship only if the lower CI bound clears the margin under the pessimistic curve. Drop only if the upper bound misses the margin under the optimistic curve. Otherwise the result is inconclusive and the current page stays.
  - **Break-even, for scale:** holding conversion and plan mix fixed, an 8% monthly price rise breaks even on monthly buyers if their expected payment count falls by no more than 1 − 1/1.08 ≈ 7.4%. The all-buyer break-even needs plan mix and the annual price, neither of which is given.

- **Duration (F-13): derive it from the margin δ; do not default to 28 days.**
  - From the buyer-count floor, 2.8 × 3.2% × √(9/E) ≤ δ, so E ≥ 9 × (8.96/δ%)² enrollment days.
  - δ = 5% gives E ≥ 29 days (5 whole weeks). δ = 3% gives E ≥ 81 days (12 weeks). δ = 10% makes the floor short, so whole weeks and renewal follow-up govern instead.
  - These are optimistic minima (order-value variance and MB-4 lengthen them), at a true effect of zero.
  - Total time to a verdict is at least E + 30 days of follow-up, about 65 days at δ = 5%.
  - Before launch, finance states δ and the longest wait it will accept. If the variance-based duration exceeds that wait, the test as designed cannot reach a verdict. The owner must then widen δ, enlarge traffic or drop the price element by business choice, and say that this was not shown by evidence.
  - **Evidence gaps:** per-visitor value variance, δ, the acceptable wait, plan mix and retention by plan.

New compact item (Assumed, Low, P2; relates to F-04): monthly buyers from the 9-day test reach their first renewal from day 31. If logs exist and they kept their price, their retention is a cheap planning input for the curves above. Because of F-01 it is not decision evidence.
