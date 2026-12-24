# Curlytron 1A (blind)

**Tentative call: RERUN.** Do not ship, and do not drop. Extending would add days to an assignment or logging process that looks broken.

## Expanded findings

### C-1 Sample ratio mismatch can manufacture the win (suggest P0)
- **Anchor:** task.md:8, 10. Observed. Expected 60,250 per arm; observed 61,200 / 59,300; χ² = 2×950²/60,250 ≈ 30, p ≈ 4×10⁻⁸ (High).
- **Chain (Inferred, Medium):** the new page loses or filters some visitors before they are recorded → the loss depends on device, speed or behaviour → the treatment denominator and buyer mix are selected → conversion and the mobile segment are biased. Direction is unknown.
- **Sensitivity:** if treatment is 1,900 non-buyers short of control, 1,968.8/61,200 = 3.22%. Lift falls from +7.1% to +3.8%, z ≈ 1.2, p ≈ 0.24. This is an illustrative case (Assumed), not an estimate. Lost buyers would push the other way.
- **Impact:** no outcome metric is usable until the cause is found. Cheapest check: compare raw assignment counts with recorded visitors, split by device, browser and day.

### C-2 The money metric cannot answer either lead, and it hides an odd signal (suggest P0)
- **Anchor:** task.md:9, 11, 13-14.
- **Unit problem (Observed structure, High):** first-purchase revenue counts a whole annual bill but only the first 30 days of a monthly plan. It is not lifetime or retained revenue, so finance's "drop" is as unsupported as growth's "ship".
- **Odd signal:** revenue per buyer = RPV / conversion: $4.12/0.031 = $132.90 vs $4.05/0.0332 = $121.99, **−8.2%** (derived; interval unknown). Monthly price rose 8% and annual is shown first, yet the average first bill fell. Candidate causes (Inferred, Low): buyers moved toward monthly or cheaper tiers, the annual price or discount changed, or the C-1 selection. Plan mix at first purchase settles this; the readout does not give it.
- **Structural fix:** judge on cohort revenue per assigned visitor at a fixed horizon, net of refunds. The 28-day plan (task.md:9) cannot see even one monthly renewal (day 30) for any buyer. Separate enrollment from follow-up: close enrollment on a fixed date, then follow billing events (at least 60-90 days, Assumed; renewal horizon is an owner decision). Annual renewals stay unobserved (12 months), so that residual needs an explicit assumption.

### C-3 Two decisions are bundled into one verdict (suggest P1)
- **Anchor:** task.md:7. Observed: annual-first ordering and an 8% monthly price rise ship together.
- **Unification / bypass:** split them. Run 2×2 (order × price), or at least layout-only first. Layout is cheap to reverse. A price rise can drive churn and support load that are unmeasured (task.md:13). The bundle may contain one good change masking one bad one (Inferred, Low).
- **Tradeoff:** 2×2 splits traffic into four cells, so it is slower and weak on interactions. Layout-only first is cheaper but delays the pricing answer.

## Compact register
- **C-4** Stopped on day 9 of 28 on significance (task.md:9-10). Observed; optional stopping inflates false positives and p = 0.03 is not nominal (High). P1.
- **C-5** 12 metrics × 6 segments (task.md:12). Up to 72 cells, about 3.6 expected false positives at α = 0.05 if all null and all were tested (Inferred). Mobile +9% is exploratory and has no p-value. P1.
- **C-6** Revenue −1.7% has no interval (task.md:11). Under a constant order value (Assumed), relative SE ≈ √(1/1,897 + 1/1,969) ≈ 3.2%, so roughly −8% to +5%. Real spread is likely wider. "Not significant" does not show "no harm". P1.
- **C-7** Refunds, later plan mix, renewals and support contacts are unmeasured (task.md:13). Observed. P1.
- **C-8** Nine days gives uneven weekday coverage and no billing cycle; novelty effects are possible (task.md:9, 14). Inferred, Low. P2.
- **C-9** Assignment is by visitor (task.md:8): a returning person on a new device or cookie may see both prices. Assumed, Low. Check cross-arm exposure in the rerun. P2.

## What would change the recommendation
- **To extend:** the mismatch is shown to be an outcome-independent logging fault, and arms rebuilt from assignment logs balance. Then finish a pre-registered duration with sequential-safe or fixed-horizon analysis and add cohort follow-up.
- **To ship:** a clean rerun (no sample ratio mismatch) where the lower interval bound of cohort net revenue per visitor clears a non-inferiority margin that finance and growth set in advance, and refunds and support guardrails pass.
- **To drop:** a clean rerun shows cohort net revenue below that margin. If layout-only is neutral or better, drop only the price rise.
