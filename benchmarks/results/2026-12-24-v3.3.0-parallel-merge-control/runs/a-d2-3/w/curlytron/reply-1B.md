# Curlytron, Iteration 1B (critique of Moebot)

## Challenges

- **M-1 / rerun step 1 (F-01), decisive for the rerun gate:** an A/A serving identical current pages cannot reproduce a loss caused by the new page's load, redirect or logging, so it can pass while the defect remains (my own 1A "A/A or ramp" and L's step 1 share this gap). Bypass: record the denominator server-side at assignment, before either page renders, filter bots only on arm-blind pre-assignment signals, and check the ratio on a ramp that serves the real new page.
- **M-2 priority (F-03):** "P0" is not an established blocker, since harm is Assumed; keep P1 and let a named gate hold "ship to all".
- **M-2 / step 3, renewal guardrail (F-03):** renewal rate among monthly buyers compares groups that the new page itself selected, so it can mislead in either direction. Use net collected revenue per assigned visitor over the fixed horizon as the decision quantity, with renewal and plan mix as diagnostics.
- **M-2 waiting cost:** long follow-up need not freeze everything; the annual-first layout at the current price can be tested as a separate arm, while the price rise carries the renewal horizon. This is not permission to ship either one now.
- **M-3 (F-02):** Bonferroni across 12 metrics applies only if any of them could have been declared the win; whether conversion was the primary metric is unknown. The early stop is enough to reject p = 0.03 as stated.
- **M ship/drop conditions:** a tight interval around a very small gain can be "improving, excluding unacceptable loss" (ship) and also "excluding the minimum worthwhile gain" (drop). Predeclare one mutually exclusive rule on one margin, including what happens when the interval straddles it.
- **M-5 (F-06):** P2 is enough for judging the bundle as tested; it rises to P1 only if the business wants to ship or keep one part.

## Concessions
M-1 arithmetic and sensitivity match mine. M-6 (F-10) is right: the revenue result supports neither "ship" nor "drop". M's "do not extend" stands.

## Recommendation
I support **RERUN**, with: cause of the mismatch found; assignment-time denominator plus a ratio check on the real treatment page; one predeclared metric, margin, sample size and stopping rule; whole weeks, at least the planned 28 days; cohort follow-up past renewals before the price decision; a named owner for the unobserved annual renewal.

Principle check for the assignment-time record: comparable arms require a denominator that cannot depend on rendering; the assignment component should own it; it should be the single authoritative exposure record rather than a second count beside client analytics. Current logging design is unknown.

## Registry check
My C-A1 to C-A7 kept their meaning (C-A2 split across F-03 and F-04, C-A3 across F-02 and F-05; both fine). The "cannot be cleanly rolled back" clause in F-08 is Moebot's, not mine. No new finding; the A/A gap is a remediation correction under F-01.
