# 1B: Larrynator

## Challenges to Curlytron
None material. Re-derived by hand: June before/after (1454 / 1499); the first-day, last-day and one-day boundaries (Before has total_days = 0 on a one-day period, so it divides by zero); C-b (31-day period, last day: total 30, used 30, round(99.97) = 100, 2999 - 3000 = -1; After gives 2999//31 = 96). The two reviewer-proposal rulings follow from task.md's terms and facts.

## Registry fidelity
- F-01: meaning kept.
- F-02: provenance overstated for me. My L-2 said only that earlier credits are on the Finance ticket; it did not claim the old code can return a negative credit. That mechanism is Curlytron C-b. I now agree with it from the arithmetic above (basis Inferred, confidence High). It concerns the Before code, which this patch removes, so it does not affect the merge.
- F-03: acceptable, with one limit. I said only that the new plan's charge is outside the supplied artifact; I did not assert any defect or that such a calculation exists here.

## New findings
None.

## Recommendation
Unchanged: merge as is. F-01 to F-03 are all non-blocking. Source-only, nothing executed.
