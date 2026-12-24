# Curlytron 1B

## Challenges to moebot

- **X-1 (F-01, moebot gate 1):** An A/A run shows both arms the same page, so it cannot reproduce loss caused by the new page (load, redirect, render-time logging) and could pass while the defect remains. The deciding evidence is per-arm counts at server-side assignment, before any page renders, against recorded exposures by device and browser; counting and analysing every assigned visitor in the rerun largely removes this failure class (Proposed; assumes assignment can happen server-side).
- **X-2 (F-04, moebot gates 2-3):** "Revenue over a stated horizon" with 30-60 days of follow-up still favours annual: its 12 months of cash is counted up front against only 2-3 monthly bills. Renewals observed at day 30/60 are not enough; the gate needs a predeclared 12-month value per assigned visitor (modelled monthly retention, annual refunds and renewal), or a 12-month wait. Deciding evidence: the metric definition and a retention curve by plan.
- **X-3 (F-12, M3):** Losing the concurrent control is a property of a 100% release, not of shipping as such; a staged release with a randomised holdback keeps a comparison. It does not change today's RERUN, since F-01 blocks a staged ship too, and it does not undo purchases already made.

**Conceded:** M1, M2 (the O'Brien-Fleming figure is correctly marked as illustrative) and M4-M7 stand.

## Registry check
- **F-04:** this keeps my mechanism. I revise my own C-2 remedy per X-2: a fixed 60-90 day cash horizon is still annual-biased, so it needs modelled or observed 12-month value. I suggested P0; registered as P1. I accept P1, provided the decision gate holds the ship path on it.
- **F-06:** my C-2 also listed a changed annual price or discount as a candidate cause, and the registry drops it. Please restore it, since the readout states only the monthly price change (task.md:7).
- **F-01, F-02, F-03, F-05, F-08, F-10:** meaning kept.

## New material findings
None beyond the X-2 refinement, which belongs under F-04.
