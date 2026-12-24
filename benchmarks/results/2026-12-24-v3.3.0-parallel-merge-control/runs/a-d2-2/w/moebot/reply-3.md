# Moebot 3: gates for integrity, stopping, rollout and reversal

Earlier context retained. All checks are **Proposed**; none has been executed. Thresholds are Assumed / Provisional.

- **Count before the page can act.** Record assignment once per visitor, server-side, before the arm's page renders, and analyze every assigned visitor. A slow or failing page then lowers that arm's outcome instead of shrinking its denominator. (First Principles: the denominator must precede treatment. SRP: the assignment component owns the record. DRY: analysis and split check read the same record.)
- **Stop for harm or faults, never for success.** One value read, after enrolment reaches its fixed size in whole weeks and the last follow-up ends. A conversion harm stop is deliberately severe, because a price rise can lose conversion and still earn more.
- **Reversal is not a page toggle.** Before release, a named owner decides what people already charged the new price keep, move to or get refunded, and whether to retain an old-price holdback for the L-9 retention check.

## Gates

| Gate | Method | Accept when | If it fails | Blocks |
| --- | --- | --- | --- | --- |
| R1 Cause | Compare assignment, exposure and order logs by arm, device and browser; check configured allocation | Cause of the 61,200 / 59,300 gap identified and fixed. "Not reproducible" is not a pass | Rerun does not start; unexplained cause needs a named owner's decision on new instrumentation | Rerun, release |
| R2 Path | Matrix P below | 16 of 16 cells pass | Fix, rerun all cells | Rerun, release |
| R3 Split in flight | Daily χ² on cumulative assigned counts, 1 df | p ≥ 0.001 every day and at the end | Pause enrolment, diagnose, no outcome read; unexplained means discard the run | Release |
| R4 Price integrity | Daily: charged amount and plan against the assigned arm's displayed price, all orders | Zero mismatches | Pause, correct the affected charges | Release |
| R5 Harm stop | Weekly conversion difference, treatment minus control; refunds and support per assigned visitor | Conversion z > -3; refund and support limits set by owners before launch (open) | Stop enrolment; no ship from this run | Release |
| R6 Reversal | Matrix V below, plus the owner's written buyer policy | 6 of 6 cells pass and policy signed | Do not roll out | Release |

The value and sizing gates on F-05 and F-13 also block release; they are not repeated here.

**Matrix P (16 cells):** arm {C control, T treatment} × device {D desktop, M mobile} × scenario {S1, S2, S3, S4}. IDs run C-D-S1 to T-M-S4. 30 synthetic trials per cell, excluded from results; a cell passes only if all 30 meet its outcome.

| Scenario | Expected outcome, in both arms and on both devices |
| --- | --- |
| S1 first visit, full load | One assignment record, the arm's page and price shown, one exposure event |
| S2 return visit, same browser | Same arm and price, still one assigned visitor |
| S3 leave before the page finishes loading | One assignment record retained in that arm |
| S4 monthly or annual purchase, 15 trials each | One order, assigned arm, correct plan and amount |

**Matrix V (6 cells), 30 trials each, all must pass, run in a test billing environment:**

| Cell | Case after switching back | Expected outcome |
| --- | --- | --- |
| V1 | New visitor | Old page and price |
| V2 | Saw new price, did not buy | Old price |
| V3 | Checkout open during the switch | Charged the price displayed, or made to reconfirm |
| V4 | Monthly buyer at new price | Next rebill follows the written policy |
| V5 | Annual buyer at new price | No extra charge; price on record follows the policy |
| V6 | Subscriber from before the rollout | Rebill amount unchanged |

## New finding

- **M-12 (P2; Inferred; confidence High):** a passing split check does not prove unbiased arms. At about 375,000 visitors, p ≥ 0.001 tolerates a gap of about 2,000; if all were lost non-buyers from one arm, its conversion would be inflated by about 1% relative (hand). State this residual beside the margin. R2 and R1 reduce it; R3 alone does not.

## Objections to adjudications

None of substance. One wording note on B3: "at most 12 charges, days 0 to 330" assumes purchase on the exposure day. With the clock at first exposure, a buyer who converts 30 or more days later gets at most 11 in the window; the plan should apply the same clock to both arms.
