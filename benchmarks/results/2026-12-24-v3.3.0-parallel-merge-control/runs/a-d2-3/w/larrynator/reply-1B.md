# Larrynator, Iteration 1B (critique of Curlytron)

## Challenges

1. **C-A1 acceptance (also applies to my own L-1 step 1):** an A/A check serves the same page to both arms, so it cannot reproduce loss caused by the new page (slow load, redirect, render-time logging). The gate must compare assignment logs with recorded exposure on the real A-versus-B split (a ramp, by device and day), with an A/A only as an extra pipeline control.

2. **C-A2 horizon:** "longer than at least two billing cycles" does not remove the bias it names, because any horizon under 12 months credits an annual buyer with a full year and a monthly buyer with only the months elapsed. The rerun needs a predeclared retention or lifetime-value model for both plans (or a 12-month read), with its assumptions stated. My "stated horizon" in L-3 has the same gap, so I revise it.

3. **Lateral option 3:** "test or release the annual-first layout" must be test only. This readout cannot separate layout from price and has an unexplained mismatch, so it supports releasing neither.

4. **C-A4 three arms:** feasible for conversion only on assumptions. At about 13,400 visitors/day, 28 days gives about 125,000 per arm, against my rough 103,000 for a 7% lift at unadjusted 5%. Two comparisons at 2.5% need about 125,000, which leaves no margin. Smaller layout-versus-price differences and revenue power are not covered, so a third arm needs its own power statement.

5. **Extend condition (C-A and mine):** a "sequential-valid analysis" chosen after seeing p = 0.03 is not predeclared. If extension ever applies, the rule must count the day-9 look and be fixed before any corrected outcomes are viewed.

**Concessions:** C-A1's sensitivity calculation matches mine. C-A2 is right that revenue per converter is a question, not a result. C-A3's 1.96/sqrt(t) figure is correctly labelled as illustrative.

**Principle check:** not triggered. These are changes to the experiment's gates and metric, with no new architectural state or ownership.

## Recommendation
I support **RERUN** (not ship, extend or drop), with challenges 1 to 3 applied as conditions:

- Ship needs a clean split on the real variants, the full predeclared duration, and net value per visitor (with the stated lifetime-value assumption) clearing a predeclared margin, with refunds and support inside guardrails.
- Drop needs a clean rerun that fails that margin, or a business decision against the price rise itself.
- Extend applies only if the mismatch is proven to be a reporting or counting artifact independent of arm, subject to challenge 5.

## Registry check
- My findings keep their meaning, with these small changes:
  - F-02's "effect likely overstated" is not wording from my 1A. I agree with it as an inference.
  - F-04 omits "discounts" from my list of possible causes.
  - F-03 should retain that I proposed it holds both ship and drop through a gate.
- F-08 and F-09 are not mine.

## New material entries
- **L-7** (Inferred, High): an A/A-only fix check can pass while the treatment-specific loss behind F-01 remains. Attach to F-01's gate.
- **L-8** (Inferred, High): a net-collected-revenue metric with a horizon under 12 months systematically favours annual-plan mix, so it could approve or reject on cash timing alone. Attach to F-03's gate.
