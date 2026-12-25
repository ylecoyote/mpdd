# Proration patch: merge as it is

I found no defect that needs a change before merging. This is from reading the source and checking the arithmetic by hand. I did not run the code, and I did not see the test code.

## Why the new code is right

- **Day counts.** `period_end` is billed, so the period has `(period_end - period_start).days + 1` days. The terms count the day of the change as unused, so there are `(period_end - change_date).days + 1` unused days.
- **Rounding.** `plan_cents * unused_days // total_days` multiplies first and rounds down once, as the terms require. It uses only integers, so there is no floating-point error.
- **Edges.** The caller keeps the change date inside the period, so `unused_days` runs from 1 to `total_days`. A change on the first day credits the full price, and a change on the last day credits one day. A one-day period works; the old code would have divided by zero.
- **Dates.** The inputs are calendar dates with no time of day, so clock changes cannot shift the day counts.
- **The reported case.** 2999 × 15 // 30 = 1499, or $14.99. The old code gives 2999 − 103 × 15 = 1454, or $14.54. Both match the patch description.

## The two review requests

- **Decimal type: don't require it.** The input is whole cents and the calculation is exact integer arithmetic with the required round-down. A rewrite would not correct any result, and it would add a rounding setting that could be set wrong.
- **Feature flag: don't add one.** A gradual rollout would leave some customers on a calculation that does not follow the terms. With about 600 plan changes a month, that has a real cost. The change is small and can be reverted if needed. The tradeoff is that there is no instant off switch.

## Pass to the finance ticket (does not block the merge)

The old code could produce a **negative credit**. For a $29.99 plan in a 31-day period, with a change on the last day, it gives 2999 − 100 × 30 = −1 cent. The correct credit is 96 cents. Finance should check for zero or negative credits and how the caller handled them. I don't know whether any such case occurred.

## Optional

If the six tests don't already include it, add the 16 June case and expect 1499. The exact value is 1499.5, so this test would catch a later change from rounding down to rounding up or to Python's `round`, which would give 1500.
