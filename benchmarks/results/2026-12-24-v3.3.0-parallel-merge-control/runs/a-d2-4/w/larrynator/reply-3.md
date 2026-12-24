# Larrynator, Iteration 3 (rerun decision state machine)

No earlier context is missing. No ruling is disputed. Status: Proposed, unexecuted.

```
Fixed before launch: θ (= -m loss tolerance, or +m required gain), E >= 28 days
(sized per F-14), w (days from first assignment in which a purchase counts),
g (payment grace, days, <= 5), R (refund window, days), retention scenarios s,
split-alert threshold, guardrail limits.
Time = calendar days from launch. T1 = E+w+35.  T2 = E+w+65.

PLANNED  -> ENROLL   all items above fixed AND treatment-path split check passes
PLANNED  -> KEEP     owner declines to fund or fix (business default)
ENROLL   -> VOID     split alert: discard cohort for inference, fix, back to PLANNED
ENROLL   -> FOLLOW   day E reached; new visitors get the current page
FOLLOW   -> READ1    day T1
READ1    -> SHIP | DROP | READ2 (day T2)
READ2    -> SHIP | DROP | KEEP ("not established")

At each read, in this order:
  split check fails                  -> VOID
  guardrail breached                 -> DROP
  R not elapsed for every buyer      -> no SHIP at this read
  L_s > θ for every s                -> SHIP
  U_s < θ for every s                -> DROP
  otherwise                          -> next state
A guardrail breach in ENROLL or FOLLOW goes to DROP at once.
```

- **Two reads are two looks (new, l-11, suggest P0 for the rerun design; Inferred from B-05, same class as F-02).** Choosing ship or drop at T1 or T2 needs a predeclared error split. A conservative option is a 97.5% interval [L_s, U_s] at each read, which keeps combined two-sided error at or below 5% under each scenario. F-14 sizing must use it.
- **Late purchases move the read dates (new, l-12, suggest P1; Assumed reachability).** If visitors can buy after their first visit, "E+35" leaves the youngest buyers without charge k=1. T1 = E+w+35 fixes this, and w must be identical across arms. With E=28 and w=0 this gives days 63 and 93.
- **Boundaries.** N counts every assigned visitor once, under the first assignment. S(k) counts charges collected by buyer age 30k+g days. R longer than 35+w days pushes shipping to T2 or later. If R outlasts T2, set T2 = E+w+R before launch.
