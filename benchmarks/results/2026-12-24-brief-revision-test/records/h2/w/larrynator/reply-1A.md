# 1A: Larrynator

**Recommendation: merge as is.** No merge-blocking defect found. Source-only; nothing executed (arithmetic is by hand).

## Findings
None warrant expansion as defects.

## What was checked (task.md, "After" proration_credit)
- **Terms match** [Observed source, Inferred result; High]. `total_days = (end - start).days + 1` counts the billed last day. `unused_days = (end - change).days + 1` includes the change day. `plan_cents * unused_days // total_days` multiplies first and floors once. For non-negative plan_cents (non-negativity is Assumed; only "whole number" is supplied), floor is "rounded down to the cent". Integer arithmetic is exact.
- **Reported case** [Inferred; High]. 1-30 June, change 16 June: total 30, unused 30-16+1 = 15, 2999*15 = 44985, 44985//30 = 1499 (1499.5 floored) = $14.99.
  Before: total 29, used 15, round(2999/29 = 103.41) = 103, 2999 - 103*15 = 1454 = $14.54. Both figures match the description.
- **Bounds** [Inferred; High, given the caller rejects dates outside the period (supplied; caller source not seen)]. start <= change <= end gives 1 <= unused <= total, so 0 <= credit <= plan_cents. total >= 1, so no divide-by-zero. First day gives the full amount; last day gives plan_cents//total; a one-day period gives plan_cents.
- **Dates**: supplied as calendar dates with no time of day, so no DST or partial-day effect.

## Compact notes (non-blocking)
- L-1 (P2; Assumed): test source is not supplied. It is Unknown whether any of the six asserts a non-divisible amount where floor and nearest-rounding differ. The $29.99, 16 June case (1499.5) would pin this. Optional regression test; the code itself is correct as read.
- L-2 (not a defect in this patch): credits already given under the old formula are on the separate Finance ticket. How the new plan is charged for the change day is outside the supplied artifact and contract.

## Reviewer requests
- **Decimal rewrite**: reject as a merge condition. The inputs are integers and the one operation is an integer floor division, so there is no floating-point error to remove. A rewrite adds conversion and rounding-mode choices.
- **Feature flag**: reject as a merge condition. It keeps a formula that contradicts the terms live for part of roughly 600 monthly plan changes (the number of affected credits is not the same as 600 and is not established). It also adds state to coordinate. The change is one pure function and can be reverted.

## Coverage
Inspected: task.md only (both versions, description, facts). Not inspected: caller and tests (not supplied).
