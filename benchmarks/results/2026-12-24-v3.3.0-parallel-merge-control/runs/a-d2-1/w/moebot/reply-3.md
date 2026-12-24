# Moebot phase 3 (all Proposed, unexecuted)

Context held; nothing missing.

- **A short ramp cannot clear F-01.** To catch a 3.1% one-arm deficit with 80% power at p < 0.001 takes about 69,000 assigned visitors (noncentrality ≈ n × 0.0157² ≈ 17.1), about 5 days at the 9-day average of 13,400 a day. Repeat the check on the full run.
- **Watch each check fail first:** before launch, feed the sample-ratio check synthetic data with 3.1% of treatment records dropped, and the ship/drop calculation data with a known loss beyond m. A check that passes either is void.
- **New, compact (N-1; relates to F-04, F-07; Assumed, Medium, P1):** the primary metric needs billing, refund and renewal records joinable to the pre-render assignment ID. Nothing shows this exists; it is a condition of G3.

## Decision Gates (adoption/release: each blocks "ship")

Evidence state for every gate: Proposed, not executed.

| Gate (findings) | Decision and claim tested | Method | Acceptance | Value / if it fails |
|---|---|---|---|---|
| **G1 Reuse of the 9-day data** (F-01, F-14, F-16) | Whether to extend: the existing arms are comparable | Inspect assignment logs, join to outcomes, serving history since day 9 | Logs exist and join, mismatch cause shown outcome-independent, exposure since day 9 known | Could save a rerun / extend unavailable; rerun. F-16 data is planning input only |
| **G2 Predeclaration** (F-02, F-03, F-04, F-05, F-09, F-13, F-15) | The next test can reach a verdict | Signed document before launch; finance owns metric, m, wait, residual | Names: the primary metric (below); m, or a superiority bar (F-15); longest wait; required duration from per-visitor value variance fits that wait; whole-week enrollment; fixed or sequential stopping rule; segments and other metrics exploratory | Stops an undecidable test / do not launch; do not widen m after data |
| **G3 Delivery-path integrity** (F-01, F-10, N-1) | Assignment, exposure and billing records are complete | Matrix M, then live checks | M passes; chi-square p ≥ 0.001 (provisional) overall and per device on ramp and full run; assigned-to-exposed rate by arm, device, browser within a gap named in G2 (open); every assigned visitor analysed | Protects all outcomes / no verdict; fix and restart |
| **G4 Economics** (F-04, F-05, F-06, F-13) | The change does not lose value beyond m | 12-month net revenue per assigned visitor, months 0-11, observed first renewal in both arms, two predeclared retention scenarios, interval reported; plan mix and charged prices by arm | **Ship:** lower bound > -m (or > 0 if superiority) under pessimistic. **Drop:** upper bound < -m under optimistic. **Else:** keep current page. Annual price per arm matches the declared one | The verdict / see rule. Month-12 renewal and later monthly retention need finance's named acceptance |
| **G5 Guardrails** (F-07) | No unacceptable harm from the price | Refunds, support contacts and payment-2 retention, per assigned visitor, by arm | Limits and follow-up windows named in G2 (open); all within | Catches hidden cost / drop |
| **G6 Bundle** (F-08) | Applies only if the owner would ship one change alone | Owner states this before launch; if yes, add the arm and re-run sizing | Recorded answer; if yes, that arm meets G4 | Avoids wrong attribution / only the bundle may ship |
| **G7 Release** (F-11, F-12, F-14) | Release and reversal are owned | Inspect current routing; written release plan | Current serving confirmed now; existing-subscriber treatment stated; named rollback owner; price honoring for new buyers stated; holdback decision recorded | Limits blast radius / no release |

### Matrix M (G3, pre-launch test traffic)
Cross-product, **54 cells**: arm {A control, B treatment} × device {D desktop, P phone, T tablet} × browser {C Chromium, S Safari, F Firefox} × case {1 normal, 2 leave before render, 3 return visit, same browser}. Cell ID = arm-device-browser-case. Set and browser list are provisional.

| Case | Expected outcome in every arm, device, browser |
|---|---|
| 1 | One assignment record, one exposure record, assigned arm's page and price; a test purchase joins to the ID |
| 2 | Assignment record exists, no exposure record, visitor stays in the denominator |
| 3 | Same arm and price, no second assignment counted |

30 trials per cell (1,620 total); pass only if all 30 in each cell match. Zero failures would not show that loss never occurs. Cross-device and cleared-cookie exposure (F-10) is not covered; report it as residual.

## Later Hardening (non-blocking)
- Recurring A/A and automated sample-ratio alerting.
- Follow the closed cohort through payments 3-12 and the month-12 annual renewal; compare with the two scenarios.
- Log cross-device exposure where accounts allow.
