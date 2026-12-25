# Curlytron 1A (independent, blind)

**Recommendation: merge as is.** I found no material defect in the "After" function. Source-only: nothing was executed, and the six passing tests are a supplied fact whose assertions I have not seen.

## Basis (Observed in task.md; arithmetic by hand)
- Terms (supplied facts): unused days, including the change day, rounded down to the cent. After: `total_days = (end - start) + 1`, `unused_days = (end - change) + 1`, `plan_cents * unused_days // total_days`. Both counts are inclusive, multiplication comes before the single floor, and all operands are integers, so the result is exact.
- June: total 29+1 = 30; unused 14+1 = 15; 2999*15 = 44985; 44985//30 = 1499 ($14.99). Before: total 29; used 15; round(2999/29 = 103.41) = 103; 2999 - 103*15 = 1454 ($14.54). The patch description checks out.
- Boundaries: change on first day gives plan_cents; on last day gives plan_cents//total_days; one-day period gives plan_cents (Before would divide by zero). The single caller rejects out-of-period dates, and the inputs are calendar dates, so no time-of-day or DST path (supplied facts).

## The two reviewer proposals (principle check: requirement, owner, knowledge)
- **Decimal rewrite: reject.** The requirement is an exact floor to the cent; integer `//` already gives it. Decimal would add a precision/rounding-mode choice that can diverge from the terms, with no defect to remove.
- **Feature flag: reject for this patch.** A flag adds state and keeps a path that contradicts the terms (Before) live for some customers. About 600 changes a month does not show an operational need, and the change is a few pure lines that can be reverted (Inferred).

## Compact non-blocking notes (no finding registered)
- C-a (Assumed, outside the patch): if a charge for the new plan is computed elsewhere, it must treat the change day consistently with this credit, or that day is billed twice or not at all. No such code is supplied; this is not a reason to hold the merge.
- C-b (Observed, for the existing finance ticket, not this patch): Before can also return a negative credit, e.g. 31-day period, 2999, change on last day: total 30, round(99.97) = 100, 2999 - 100*30 = -1; correct is 2999//31 = 96. The ticket's recalculation should use the new formula against what was actually issued or charged.
- C-c (Unknown): test source is not supplied, so I cannot tell whether any test would fail if `//` became `round`. The June case (1499.5) would be a cheap one to pin if it is not already. Optional.
