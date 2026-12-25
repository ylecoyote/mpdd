# Curlytron, Iteration 1A (independent)

**Suggested verdict:** do not approve as proposed. Approve a narrower package (F2) and gate any end date (F1, F3).

## Expanded findings

### F1. The loss exceeds the claimed saving even in the best retention case (suggest P0)
- **Anchor:** "22 of the 74 ... do not let them use a hosted service. They pay $1.6 million"; "hosted service costs a customer about 25% less"; "Ending it saves $1.1 million"; "Nobody would leave."
- **Chain:** The 22 cannot move, so $1.6M/yr is lost. The other 52 pay $2.9M - $1.6M = $1.3M. If every one moves, repricing loses 25% x $1.3M = $0.325M/yr. The minimum annual revenue loss is therefore $1.925M, against a $1.095M ($570k + $525k) claimed saving: at least $0.83M/yr worse. Because the staff are redeployed, the $1.095M is freed capacity, not reduced spend, so in cash terms the floor is -$1.925M/yr unless that capacity earns new money (no figure supplied).
- **Basis/confidence:** arithmetic Observed; loss of the 22 Inferred from their stated rules; High. Falsifier: a material share of the 22 confirms in writing that the hosted service is permissible.

### F2. The two costs can be attacked without ending the edition (suggest P1)
- **Anchor:** "Two-thirds of on-premise support time goes on the six oldest"; "still sells the on-premise edition to new customers"; "each must also work on-premise".
- **Unification:** (a) Stop new on-premise sales now, so the obligation stops growing (five signed last year). (b) Retire the six oldest releases on a published date, with an upgrade path: up to 2/3 x $525k = $350k/yr of support capacity (assumes the 35% is the on-premise time; upper bound, since upgraded customers still need support). (c) Break the release coupling: hosted ships when ready, and on-premise takes features on a slower scheduled release train. The single rule "every feature must work on-premise before it ships" is what creates the claimed month; removing the rule, not the edition, removes the delay.
- **Mechanism and response:** one owner sets the on-premise release cadence and supported-version window; hosted release no longer blocks on on-premise compatibility; on-premise defects and security fixes stay on the supported releases; a customer who cannot upgrade by the date is handled as a named exception with a price and an end date.
- **Principle check:** First Principles: the requirement is to keep serving customers who cannot be hosted, not feature parity on day one. SRP: cadence and version window get one owner instead of every feature team. DRY: the supported-version policy lives in one place. New cost: the two editions can diverge, and backporting takes work.
- **Basis/confidence:** Inferred; Medium. Falsifiers: contracts require feature parity or old-release support; engineering shows the delay comes from shared architecture that slower on-premise releases would not remove. It frees less than the three engineers.

### F3. The 12-month date does not deliver the saving on that date (suggest P1)
- **Anchor:** "Nine of the 74 have contracts that end later than the proposed date. They pay $800,000 a year."
- **Chain:** Either support runs on past month 12, so the engineering and support effort largely persists for a tail of unknown length (the fixed cost of keeping the edition alive does not fall in proportion to customers), or the contracts are broken, with unquantified liability and revenue loss.
- **Basis/confidence:** contract dates Observed; persistence of cost Inferred; High that the date is constrained, Medium on cost size. Gate: list the nine end dates and obligations.

## Other material findings
- **C1. Survey is weak support for migration.** 33 of 74 did not answer; only 18 said they would move, 14 would look at competitors, 9 did not know. Overlap with the 22 is not given, so do not add the groups. Observed; High.
- **C2. Concentration.** On-premise is 74/1,120 = 6.6% of customers but $2.9M/$14.2M = 20.4% of revenue; the headcount framing understates the stake. The 22 average about $73k/yr against about $25k for the other 52. Observed; High.
- **C3. Roadmap benefit is unmeasured.** "About a month later" is the director's estimate, with no count of affected features and no revenue or churn effect. Assumed; High that it is unquantified. Check: compare feature-complete and release dates for recent features.
- **C4. Saving is not itemised against tail work.** Migration effort for movers, and support for longer contracts, are not costed. Inferred; Medium.
- **C5. New-sale revenue forgone by stopping sales (F2a)** is not supplied (five signed, value unknown). Some may be buyers who cannot use hosted. Observed gap; High. Gate: value and hosting eligibility of those five.
- **C6. Premium option, untested.** The same use costs about 33% more on-premise than hosted (1/0.75). A further price rise for a regulated-only tier might help fund the edition, but no willingness-to-pay figure is supplied. Assumed; Low.

## Coverage
Inspected: task.md, the specification, the named shared sections, evidence.md. Skipped: all outside facts, competitor and legal assumptions.
