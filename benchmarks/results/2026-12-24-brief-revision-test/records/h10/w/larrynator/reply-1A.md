# Larrynator 1A: independent analysis (Strategy mode, supplied figures only)

Suggested advice: **Do not approve as proposed.**

## Expanded findings

**L1. Revenue lost exceeds the claimed saving, even in the best case.** (Arithmetic Observed; outcome Inferred; High; suggest P0)
- Anchor: "74 on-premise customers pay $2.9 million"; "22 ... rules do not let them use a hosted service. They pay $1.6 million"; "hosted service costs a customer about 25% less".
- Invariant violated: value freed must be at least the revenue given up. If the 22 leave and all other 52 move, retained revenue = ($2.9M - $1.6M) x 0.75 = $0.975M/yr. Loss = $1.925M/yr, against a claimed $1.095M/yr (rounded to $1.1M). Shortfall about $0.83M/yr.
- Failure state: break-even needs $1.805M of hosted revenue, i.e. $2.41M at on-premise prices, from a group that pays $1.3M today. It cannot be reached by better migration alone. It needs the 22 to be wrong about their rules, a different price, or roadmap revenue of at least $0.83M/yr that nobody has estimated.
- Boundary: assumes the stated 22 cannot move, the 25% applies across these accounts, and steady annual rates. Hosting cost to serve movers and migration cost are not supplied; any such cost widens the gap.

**L2. The $1.1M is redeployed capacity, not money saved.** (Observed; High; suggest P1)
- Anchor: "would move to other work in the company. Nobody would leave."
- Invariant violated: a saving requires spend to fall. Payroll does not change, so the cash effect is $0 while revenue falls by at least $1.925M/yr under L1's assumptions.
- Failure state: the decision-maker books $1.1M against a loss. The capacity is worth something only to the extent the other work is, and that work is not named or valued.

**L3. A narrower action targets much of the support cost without ending the edition.** (Inferred; Medium; suggest P1)
- Anchor: "Eleven older releases are still supported. Two-thirds of on-premise support time goes on the six oldest."
- Bound: if the 35% ($525,000) is all on-premise support time, the six oldest account for about $350,000/yr of it (two-thirds). This is a ceiling, not a forecast: customers on those releases must upgrade, upgraded customers still need support, and how many are on them and what they pay is not supplied.
- Failure state if ignored: the whole $2.9M is put at risk to recover cost that is partly caused by release policy.
- Principle check: First principles, the requirement is lower support load and faster delivery; a supported-release limit removes part of the load directly, ending the edition removes all of it at the cost of the customers. SRP: one owner for the release support window. DRY: not applicable on the supplied facts. Effect on engineering time and the one-month delay is Unknown.

## Other material findings (compact)

- **L4.** "Only 74 of 1,120" understates weight: 6.6% of customers, 20.4% of revenue ($2.9M/$14.2M). Average about $39k against about $11k for the other 1,046. Observed, High.
- **L5.** The 12-month date conflicts with nine contracts ($800,000/yr) that end later. Either the edition and part of the team stay on past the date, or the company breaches or renegotiates. Overlap with the 22 and end dates are not supplied. Observed conflict, High; consequence Inferred. Suggest P0 as a gate on the date.
- **L6.** New on-premise sales continue (five last year). Each may add customers and obligations running past the end date. Pause or add an end-date clause now; revenue forgone from that is not supplied. Inferred, Medium.
- **L7.** The survey does not support a migration forecast: 33 of 74 did not answer; of 41, 18 would move (44%), 14 would look at competitors, 9 did not know. Revenue by answer and overlap with the 22 are not supplied. Observed, High.
- **L8.** The central benefit is unmeasured: "about a month later" is the director's estimate, with no count of affected features and no revenue effect. Observed that it is an estimate, High.
- **L9.** Even with zero departures, moving all 74 cuts revenue by about $725,000/yr (25% of $2.9M) unless hosted pricing for them is changed. Inferred, High. This is part of L1's loss, not additional to it.

## What would change the advice (proposed checks, none executed)
1. Confirm with the 22, account by account, that their rules truly exclude hosting.
2. Get revenue, release version and contract end date per account for all 74.
3. Measure the roadmap delay and put a revenue value on it.
4. State hosting cost per migrated customer and migration cost.
