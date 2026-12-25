# Moebot: Iteration 1A (Strategy Mode)

Verdict: do not sign $60,000/month for three years. Commit a much smaller amount, sized to old-type usage after the move, and add later.

Symbols: U = monthly usage at on-demand prices; C = monthly commitment; d = discount. Covered usage = C/(1-d). Monthly bill = C + max(0, old-type U - C/(1-d)) + new-type U.

## Expanded findings

### M1. After the August move the proposal costs more than no commitment (suggested P0)
- Anchor: task.md "cover about 40% of current usage", "covers only the current processor type", "unused commitment is lost". Basis: Inferred (the arithmetic follows from the terms; the move is a plan). Confidence: High on arithmetic, Medium on timing and share.
- Failure: old-type U falls to 0.6 x 92,000 = 55,200. $60,000 covers 60,000/0.55 = 109,091, so only 55,200/109,091 = 50.6% is used. Bill = 60,000 + 0.4 x 92,000 (36,800) = 96,800, against 92,000 on-demand: a loss of 4,800 a month.
- Blast radius: assume a term starting 1 April, steady U of 92,000 and the full 40% moved on 1 August (the source says the move only *starts* then). 4 months x +32,000 = +128,000; 32 months x -4,800 = -153,600; net -25,600 over 36 months, against the claimed +1.5 million. A slower move reduces the loss. Total old-type plus new-type U would have to exceed 60,000/0.6 = 100,000 just to break even after the move, above the 12-month high of 97,000.

### M2. The savings figure is wrong even with no migration (suggested P0)
- Anchor: "saves $41,400 a month". Basis: Inferred from the billing terms. Confidence: High.
- Failure: 41,400 = 0.45 x 92,000, which assumes a bill of 50,600. The bill is the fixed 60,000, so the saving is 92,000 - 60,000 = 32,000 a month, 1,152,000 over 36 months (not 41,400 x 36 = 1,490,400). In the 58,000 low month the commitment loses 2,000; in the 97,000 high month it saves 37,000. $60,000 is above even what 92,000 of usage needs (0.55 x 92,000 = 50,600).
- Blast radius: the approver is deciding on an overstated number, and the proposal does not show the obligation: 60,000 x 36 = 2,160,000, not cancellable as far as the supplied terms show.

### M3. A three-year lock has no way down, and the move may not stop at 40% (suggested P1; held by a gate)
- Anchor: "can be added later" (nothing lets it be reduced); only the current processor type covered. Basis: Assumed (that more workloads could move within 36 months; the source neither says so nor rules it out). Confidence: Low on occurrence, High on consequence.
- Failure: take a right-sized 3-year C = 0.55 x 55,200 = 30,360. It saves 55,200 - 30,360 = 24,840 a month while old-type U holds. If old-type U went to zero after month m, net = 24,840m - 30,360(36 - m); break-even m = 36 x 30,360/55,200 = 19.8 months. The 1-year equivalent (C = 0.72 x 55,200 = 39,744) breaks even at 12 x 39,744/55,200 = 8.6 months.
- Blast radius: up to 30,360 a month of dead spend, and a discount that penalises finishing the migration (organisational trap).
- Gate: engineering's written 36-month plan for the remaining 60%. Accept a 3-year term only for the amount whose old-type usage is expected to last well past month 20.

## Compact entries

- M4 (Inferred, High): sizing on an average is unsafe, since unused money is lost each month and overflow is only billed at list. The average is of three months only; the 12-month range is 58,000 to 97,000 and the cause of the low is unknown (seasonality or trend).
- M5 (Inferred, Medium): a floor-sized 3-year C = 0.55 x 0.6 x 58,000 = 19,140 stays fully used in a repeat of the low month after the move. It saves 19,140 x 0.45/0.55 = 15,660 a month, 563,760 over 36 months. Average-sized C = 30,360 saves 24,840 a month, 894,240 over 36 months if U holds. Both assume the 40% share applies evenly to every month.
- M6 (Inferred, High): waiting also costs money. Each month without even the floor commitment forgoes about 15,660. "Do nothing until the migration ends" is not the safe default. Before August a floor commitment is also fully used.
- M7 (Observed terms, Inferred consequence, Medium): 31 March should not drive the size. The same rates have been offered for four years and amounts can be added later, though that history does not guarantee future rates. Ask whether the offer lapses or simply renews.
- M8 (Inferred, High): 1-year versus 3-year at the post-move average: saving 0.28 x 55,200 = 15,456 versus 24,840 a month, a difference of 9,384. A mix (3-year for the durable floor, 1-year for the next layer) limits lock-in.
- M9 (Assumed, Medium): the move itself is operationally soft: "plans to start", "about 40%". A slip favours a larger commitment, and overshoot punishes it. Dual running during cut-over could raise usage temporarily; do not size on it.
- M10 (Assumed, Low): no term is supplied for discounts on the new processor type. Ask the provider; do not assume there are none or that they match.
- M11 (Inferred, Medium): ownership. Finance built the case without the engineering plan in it. One named owner should hold commitment sizing, with engineering sign-off and a review of utilisation monthly and before every top-up.

## Proposal check (first principles, SRP, DRY)
The requirement is a lower bill, not a large discount rate. A fixed commitment trades rate for rigidity, so size it only to usage that will certainly remain, under one owner (M11). DRY has no material bearing here.

## Coverage
Inspected: task.md in full. Skipped: nothing in scope; no outside prices, terms or cash-discounting assumed, and no checks beyond hand arithmetic.
