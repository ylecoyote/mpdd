# Larrynator, Iteration 3 (delta only). All items Proposed; nothing executed.

- **One rule, one margin (F-03, F-14, R8).** Fix M, the confidence level and the sample size before restart. Read once at the declared end, unless a sequential rule was predeclared. A guardrail that cannot be assessed counts as Inconclusive, never as passed. Inconclusive keeps the current page and permits no unplanned extension.
- **Annual revenue must be defined, not just the horizon (F-12).** Choose one option in the block below before restart and apply it to both arms. Do not switch after reading; report the others only as sensitivities.
- **Window boundary.** Each visitor's window is half-open, [assignment, assignment + H) days. Read only after the last enrolled visitor's window, plus the declared refund window, has closed. Otherwise late cohorts are credited with less monthly revenue.

```
V_arm = sum(net revenue in window) / assigned visitors     [USD per assigned visitor]
D     = V_treatment - V_control;   interval [lo, hi];   M = margin, same units (sign is a business choice)

0 INVALID       assignment/recording gate fails -> no ship or drop verdict on D
1 DROP          valid AND a guardrail limit is breached
2 SHIP          valid, guardrails assessed and passing, lo >= M
3 DROP          valid, guardrails assessed and passing, hi <  M
4 INCONCLUSIVE  every other valid case (lo < M <= hi, or a guardrail unassessable)

Annual purchase, price P_A, billed at day t:
 CASH     P_A - refunds, all at day t. If H < 365 this favours annual mix.
 EARNED   P_A x min(H - t, 365)/365 - refunds. Monthly P_M is prorated the same way (days served/30).
          Measures value earned inside H only.
 MODELLED expected discounted value over a declared lifetime, using declared retention for both plans.
          An assumption, not an observation.
 H >= 365 an annual renewal counts only if billed before day H.
```

## Gate G1 (F-01, F-11): before restart and again at the final read

| Cell | Arm (real page) | Device |
|---|---|---|
| A1 | current | mobile |
| A2 | current | non-mobile |
| A3 | new | mobile |
| A4 | new | non-mobile |

- **Method:** reconcile identities in the assignment-time record against recorded visitors, per cell and per day. Test the arm split against 50/50.
- **Pass:** every assigned identity is recorded or has an arm-blind, pre-assignment exclusion reason. The split test passes its threshold.
- **Success control:** a test checkout completes in every cell.
- **Fail:** case 0. Ramp duration and volume per cell are open.

## Open, not to be invented here
M, confidence level, H, annual-revenue option, refund window, guardrail limits (refunds, support), revenue variance, minimum effect, sample size, split-test threshold, ramp volume, and the F-13 price-honouring policy, owner and harm stop rule.

## New compact entry
**L-9** (Inferred from 30-day billing, task.md:14; High; P2, attach to F-12): at H = 365, cash counting gives a surviving monthly buyer 13 charges (days 0 to 360, covering 390 days) against one annual year. A 12-month horizon is therefore not neutral under CASH either; it leans towards monthly unless the last charge is prorated.

No ruling changed my meaning.
