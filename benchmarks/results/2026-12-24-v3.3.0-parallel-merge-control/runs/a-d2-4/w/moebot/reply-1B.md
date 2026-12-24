# Moebot, Iteration 1B (informed critique)

Evidence scope: Requirements-Reviewed. Arithmetic uses reported figures only.

## 1. Challenges to Larrynator

- **F-03 (ship criterion):** "a stated horizon that covers renewals" cannot be run as written for annual plans, whose first renewal is about 12 months out. Use net revenue per assigned visitor at a fixed buyer age (for example about 35 days, or 65 for two monthly renewals), and state the annual-renewal assumption separately with a break-even value.
- **F-01 (fix and confirm):** "find and fix, then confirm the split" has no failure branch and no test method. A fault caused by the new page (redirect, load, checkout script) only shows when that page is served, so the check must run on exposure counts with the real treatment, split by device and browser, and the rerun should not start its outcome clock until it passes.
- **F-02 (O'Brien-Fleming illustration):** about 3.5 is right as arithmetic (1.96 / sqrt(9/28) = 3.46), but it assumes information accrues evenly with days and a plan that did not exist. It should not be used to "correct" the day-9 data; the finding stands without it.
- **F-07 (Bonferroni, l-4):** the 0.05/12 level applies only if conversion was chosen after looking, which is unknown, as the l-4 text itself says. It should not be quoted as showing that the headline fails.
- **Concessions:** the 28-day sensitivity reproduces (about 187,000 per arm, minimum detectable lift about 5.1% relative). "Drop is a business choice, not a data result" is correct, and rerun over extend is sound.

## 2. Registry check on my aliases

m-SRM, m-REV, m-STOP, m-SEG, m-PRIMARY, m-GUARD, m-ROLLBACK, m-EXPOSE and m-BUNDLE keep their meaning. No change needed to any mechanism. One note: under F-10, keep my qualifier that the bundling matters only if a partial ship or redesign is considered (Larrynator and Curlytron say the same).

## 3. New material findings

- **m-AA (correction to my own 1A rerun condition 1; also bears on c-diagnosis under F-01):** an A/A test serves no new page, so it can pass while a treatment-path fault remains. It checks the assigner and logger only. Basis: Inferred. Suggest P1, attach to F-01.
- **m-CARRY:** visitors who saw the higher price in the 9-day test can return during a rerun and be assigned to control, or see the old price after anchoring on the new one. State whether prior assignments are kept, excluded or re-randomized, identically in both arms. Basis: Assumed; reachability Unknown. Suggest P1, related to F-09.
- **m-FOLLOW:** the buyers from the stopped test already exist. Following both cohorts for refunds, support contacts and the first 30-day renewal costs no new exposure and gives an early harm signal. Because of F-01 it is descriptive only and cannot justify shipping. It also presumes arm labels were retained, which is not stated. Basis: Assumed. Suggest P2 (action).

## 4. Recommendation

**Unchanged: rerun.** Do not ship, and keep the current page as the default meanwhile.

Two changes to my conditions:
- **Rerun condition 1** becomes: find the cause, then pass a predeclared sample-ratio check with the real treatment being served, checked on counts only. An A/A run is a supplement, not sufficient.
- **Drop condition:** I withdraw "or the growth team cannot run a valid split" as a drop trigger. That outcome means "do not ship, keep the current page"; it says nothing about whether the change is harmful. Drop needs a valid result below the margin or a breached guardrail, or an explicit business decision not to pay for the test.
