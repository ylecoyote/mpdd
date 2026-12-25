# Larrynator 1B

## Critique of Curlytron (units $k/month unless stated)

- **C4 (F-05), 27.5 months is wrong under the stated terms.** 9.744m lets one-year contracts stop in any month, but they run 12 months: for 24 < m ≤ 36 the one-year path pays 25.056×36 = 902.0 against 19.14×36 = 689.0 for three-year, and for 12 < m ≤ 24 it pays 601.3, so the crossover is **24 months**, not 27.5 (usage stops entirely, same rates at renewal; Moebot's text has no 27.5).
- **C3 (F-06), the "floor" is a past minimum, not a guarantee.** 0.6×58 = 34.8 assumes no downward trend and a proportional 40% in the low month, neither supplied, and a slip or larger move changes it; call 19.14 the lower-risk size, not a safe one.
- **C3 (F-06), "under-committing is correctable" is only partly true.** Forgone discount is not recovered, and the rate and term of a later addition are not guaranteed (see L11); the asymmetry still favours starting low.
- **C2 (F-02), the inverted-incentive point holds, but state its range.** It applies only while eligible usage is below coverage C/0.55; above coverage, moving work does not leave paid-for commitment idle.
- **C5 (F-11), no challenge to the logic, only to its weight.** Nothing shows the workloads differ in variability or can be reordered, so it should not affect the signing decision.

## Registry check on my findings

- F-01, F-02, F-03, F-04, F-07, F-08, F-09, F-10: meaning kept.
- **F-05:** my 19.8-month figure is kept; the added "about 27.5 vs 1-year renewals" is not mine and should read 24 months, for the reason above.
- **F-06:** meaning kept, but **I narrow my own L3.** The ~30 size rests on 55.2 = 0.6×92, and L4 says 92 is a high-side base, so 30 should be an illustration or upper bound, not the recommendation. Recommended first tranche: about 19 (at most), then size from observed post-move usage. The marginal rule (P(U>K) > 0.55 for three years, > 0.72 for one) should stay attached to the finding.

## F-14 (orchestrator)

**Narrow.** The arithmetic holds (0.45×36.8 = 16.56 = 0.45×92 - 0.45×55.2), but it is an upper-end opportunity cost at flat usage of 92, a perfectly sized three-year commitment and no discount on the new type (none supplied, which is not the same as none existing). Put it to engineering as a cost of the move to weigh against its unsupplied benefits, not as a reason to stop it; at the one-year rate it is 0.28×36.8 = 10.3.

## New compact finding

- **L11** Terms for later additions are not supplied: whether an addition gets the same rate, whether it starts its own full term, and when the first commitment takes effect. "Add later" may mean staggered lock-ins running past the original three years. Observed gap. High. P2. Gate: ask the provider before 31 March.
