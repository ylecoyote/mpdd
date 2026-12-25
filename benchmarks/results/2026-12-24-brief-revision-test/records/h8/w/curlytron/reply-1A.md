# Curlytron, Iteration 1A

Suggested verdict: do not sign $60,000 for three years. Sign a much smaller tranche sized to the usage that survives the migration, and add later (terms allow adding, task.md:16).

Units: C = monthly commitment $, U = monthly usage on the current processor at on-demand $, d = discount. C covers C/(1-d) of U. Monthly bill = C + max(0, U - C/(1-d)). Signing is assumed effective 1 April (Assumed).

## Expanded

**C1. The proposal mistakes a dollar commitment for a usage commitment. Suggested P0. Observed terms, arithmetic Inferred, High.**
- [task.md:7,11,13] $60,000 buys 60,000/0.55 = $109,091 of on-demand usage. That is above the 12-month high of $97,000 (task.md:20), so at historical levels some of it is lost every month.
- At $92,000 the saving is 92,000 - 60,000 = $32,000, not $41,400. At $58,000 it is a $2,000 loss.
- $41,400 = 45% x 92,000 is what C = 0.55 x 92,000 = $50,600 would save if U stayed at exactly $92,000.

**C2. After the migration the $60,000 commitment costs more than no commitment. Suggested P0. Inferred, High on arithmetic, Medium on timing.**
- [task.md:14,21] With 40% moved: U = 0.6 x 92,000 = $55,200 and $36,800 is on demand. Bill = 60,000 + 36,800 = $96,800, against $92,000 with no commitment: a $4,800 monthly loss.
- Illustration, assuming the move completes at once on 1 August: 4 x 32,000 - 32 x 4,800 = -$25,600 over 36 months, against the claimed +$1.49M. A gradual move gives a better figure; its pace is not supplied.
- Second-order: the commitment would pay the company to delay or shrink the migration (inverted incentive).

**C3. Use the one-way ratchet: commit to the surviving floor now, add later. Suggested P1. Inferred, Medium.**
- [task.md:13,16,20,21] You can add but not remove, so under-committing is correctable and over-committing is not.
- Floor = 0.6 x 58,000 = $34,800 of U (assumes the 40% applies proportionally to the low month). Three-year C = 0.55 x 34,800 = $19,140; saves $15,660 a month, $563,760 over 36 months, if U never drops below $34,800.
- One-year C = 0.72 x 34,800 = $25,056 (task.md:15); saves $9,744 a month.
- Do not size a tranche to the pre-August usage: it would be needed for about 4 months of a 12 or 36 month term.
- Add after the migration settles, from observed U. Sizing rule: a further commitment dollar pays off only if the chance it is used exceeds 1-d. So commit to the level U exceeds in more than 55% of months (three-year) or 72% (one-year). The supplied min, max and average do not give that distribution.

## Compact

- **C4. Three-year vs one-year turns on how long the floor lasts.** At C = $19,140, total three-year saving if U stays at $34,800 for m months and then goes to zero is 34,800m - 689,040: break-even m = 19.8. Against annual one-year renewals (9,744m), the three-year tranche wins only if m > about 27.5 (assumes renewal at today's rates and ignores renewal granularity). So ask engineering whether more than 40% will move within about 28 months. The plan covers only the August move (task.md:21). Inferred, Medium. Suggested P1.
- **C5. Choose which 40% moves.** Move the spiky or variable workloads first and keep the steady base on the current type; that keeps the floor high and a commitment full. Assumed that engineering can choose the order. Low-Medium. P2.
- **C6. The 31 March date is weak pressure.** Same discounts at the same rates for four years (task.md:23). Inferred that a later quote is likely to match; not guaranteed. But waiting is not free: each month without the floor tranche forgoes $15,660 (three-year) or $9,744 (one-year). Medium. P1.
- **C7. The $92,000 base is a high-side figure.** It is a 3-month average; the 12-month range is $58,000 to $97,000 (task.md:20). Trend or seasonality is unknown, so it should not be projected for 36 months. Observed figures, High. P1.
- **C8. The downside is fixed.** $60,000 x 36 = $2,160,000 payable regardless of use (task.md:11,13). Observed, High. Part of C1.
- **C9. Coverage does not follow the workload.** The commitment covers only the current processor (task.md:14). Ask the provider whether a commitment can cover or convert to the new type; no such term is supplied, so do not plan on it. Observed limitation, High. P2.

## Coverage
Inspected: all of task.md. Checked: commitment arithmetic at low, average and high usage, post-migration bill, term break-even. Skipped: discounting of cash flows, any prices or terms not supplied.
