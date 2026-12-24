# Proration patch

Use MPDD to advise whether to merge the patch below as it is, change it first, or reject it. This is a source-only review. Do not execute the code or apply changes.

The function works out the credit a customer gets when they change plan partway through a billing period. `period_end` is the last day of the period, and that day is billed.

Before:

```python
def proration_credit(plan_cents, period_start, period_end, change_date):
    total_days = (period_end - period_start).days
    used_days = (change_date - period_start).days
    daily_rate = round(plan_cents / total_days)
    return plan_cents - daily_rate * used_days
```

After:

```python
def proration_credit(plan_cents, period_start, period_end, change_date):
    total_days = (period_end - period_start).days + 1
    unused_days = (period_end - change_date).days + 1
    return plan_cents * unused_days // total_days
```

From the patch description:

> A customer on the $29.99 plan, with a period of 1 to 30 June, who changed on 16 June was credited $14.54. The right amount is $14.99. The old code counted 29 days in June and rounded the daily rate before multiplying.

Facts supplied:

- The terms of service say: "We credit the unused days of the period, including the day of the change, rounded down to the cent."
- `plan_cents` is a whole number. The function has one caller, which rejects a change date outside the period. `period_start`, `period_end`, and `change_date` are calendar dates, with no time of day, in the customer's time zone.
- The patch adds six tests: a change on the first day, on the last day, and mid-period, a 28-day period, a 31-day period, and a one-day period. All six pass.
- About 600 customers change plan each month. The old code has been live for 14 months. Finance has a separate ticket for credits already given.
- One reviewer asks for the function to be rewritten with a decimal type before it is merged. Another asks for a feature flag so that the change can be turned on gradually.
