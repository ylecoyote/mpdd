# Moebot, Iteration 1A (independent analysis)

Suggested advice: **do not approve as written.** Approve narrower steps instead (M5, M6). Inspected: task.md only (supplied figures). Skipped: market and competitor facts (not given).

## Expanded findings

**MB-1. The revenue at risk exceeds the claimed saving, even in the friendliest case (suggest P0).** Observed inputs, Inferred result. Confidence High on arithmetic, Medium on outcome.
- Anchor: "22 of the 74 have said that their own rules do not let them use a hosted service. They pay $1.6 million a year." vs "saves $1.1 million a year" ($570,000 + $525,000 = $1.095M).
- Failure: the other 52 pay $2.9M - $1.6M = $1.3M. If every one of them moves at the same use and pays "about 25% less", they pay about $0.975M. Best-case revenue loss = $1.6M + $0.325M = **about $1.93M a year**, against $1.095M claimed. Worst case is the whole $2.9M (20.4% of $14.2M).
- Blast radius: 74 customers (6.6% of 1,120) carry 20.4% of revenue. The 22 average about $73,000 a year, against about $10,800 for non-on-premise customers. A customer count is the wrong measure.
- Falsifier: the 22 (or most of their $1.6M) can in fact use the hosted service or an exception form of it.

**MB-2. The "$1.1 million saving" is not a saving (suggest P0).** Observed. Confidence High.
- Anchor: "The three engineers and the support staff would move to other work in the company. Nobody would leave."
- Failure: the cost stays on the books; what is freed is capacity. The revenue loss is cash. So the company goes from $14.2M revenue to about $12.3M or lower with, on these facts, no lower payroll. Any offset depends on the value of the "other work", which is not given.
- Also gross, not net: moved customers still need hosted support, and migrating them takes engineer and support time during the 12 months. Neither is deducted. Both sizes are unknown (Inferred, Medium).

**MB-3. The 12-month date cannot be executed for nine contracts (suggest P1; gate).** Observed. Confidence High on the date conflict, Unknown on legal effect.
- Anchor: "Nine of the 74 have contracts that end later than the proposed date. They pay $800,000 a year."
- Failure: at month 12 the company either keeps on-premise running for these nine (the engineers and support are not freed, and the old-release burden may persist) or stops and breaks contracts. The proposal has no plan, cost or owner for either. Contract end dates and exit clauses are not supplied. Overlap between these nine and the 22 is unknown, so do not add $800,000 to $1.6M.

## Compact findings
- M1. Survey is weak evidence for migration. 41 of 74 answered; 18 (24% of 74) said they would move, 14 would look at competitors, 9 did not know, 33 are silent. Revenue per answer group is not given, and overlap with the 22 is not given. Observed counts, High.
- M2. The company still sells on-premise (five new customers last year), so each sale adds an obligation that a 12-month end would have to unwind. Pausing new sales is a separate, earlier decision; it forgoes new revenue of unstated size. Observed/Inferred, High.
- M3. The roadmap claim is one unmeasured estimate, "about a month later", with no revenue or retention value attached. It may be real but cannot yet be weighed against about $1.9M. Observed, High.
- M4. Recovery is one-way: a customer who leaves after the announcement is unlikely to be recovered by reversing it, and departures can start at announcement, before any capacity is freed at month 12. Assumed, Medium.
- M5. Cheaper lever: retire the old releases. "Two-thirds of on-premise support time goes on the six oldest" of 11. If the $525,000 is all on-premise support, about $350,000 of support time sits there. That is an upper bound on capacity freed, not a promise: upgraded customers still raise tickets, upgrade help costs time, contracts may protect versions, and some of the 22 may be slow to upgrade. Inferred, Medium. It costs no hosted move. Check contracts first.
- M6. Reasonable replacement proposal: keep on-premise for now; set a support window that retires the six oldest releases; offer hosted as a voluntary move; decide on new sales and on-premise pricing separately; measure the roadmap delay and support hours by release and customer for one or two quarters. No price response is supplied, so a price rise is untested.
- M7. A partial end (keeping only the 22) may free little: the on-premise build, release and support duties remain while any customer is on it. How much of the three engineers scales with customer count is not given. Assumed, Medium.

## Questions that would change the advice
Which of the 22 have a real, permanent bar? What are the nine contracts' end dates and exit terms? What revenue do the 14 "competitors" and the silent 33 represent? What is the expected value of the redeployed work and of shipping a month earlier? Are the three engineers fully on on-premise work?
