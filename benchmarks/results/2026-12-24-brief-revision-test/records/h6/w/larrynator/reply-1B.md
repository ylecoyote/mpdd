# Larrynator 1B

## Challenges to Curlytron

1. **C-2, "The extra flags are right 1.3% of the time": not established.** 520/40,440 is the net difference between two flag sets, not the fraud share of the added flags; that holds only if the model flags everything the rules flag, and overlap is not supplied. The -$56,900/month replacement result stands, but it says nothing about the value of model-only holds in C-3.
2. **F-10 (from C-1), "below the rules' 3,240": the comparison mixes up unreviewed with passed.** The supplied rule is that a flagged payment "is held until a person reviews it", so unreviewed fraud is delayed in the hold, not shown to get through. I would reject F-10 as a loss of catches and fold the real effect (unbounded delay, unknown timeout rule) into F-01.
3. **C-3, "catches can only add to the rules' 3,240 at bounded workload": only under conditions it does not state.** The 6,800 spare is a monthly average built from an unverified 773/day, so added holds need a daily cap after rules flags on peak days; spare slots also still cost $2.50 each, so fill them only while the marginal slice is above 2.9% fraud, not merely because they are free.
4. **C-3 step 2, "so their truth is measured": overstated.** A review verdict on an unheld payment is a reviewer's judgement, and reviewer accuracy and the ability to judge an unheld payment are not supplied. It is an early proxy to check against later fraud reports.

## On P-1
The gate text "count and dollars / extra fraud x $85 > extra reviews x $2.50" joins two different tests. Keep both and state them separately: (a) at equal or capacity-bounded load the model catches more fraud than the rules, by count and value; (b) value of extra catches exceeds extra review cost. Customer-loss cost stays outside (b) and is unmeasured (F-07), so passing (b) is necessary, not sufficient.

## Registry check
- F-01, F-03 to F-09 keep the meaning of L-1, L-3 to L-8.
- F-02: meaning kept. Priority changed from my suggested P0 to P1; I accept, since F-01 and F-03 block adoption on their own. One point to retain in its text: the model's live precision is worse than the rules' (5.9% vs 14.0%), with 3x the genuine-flag rate.
- F-11: keeps the meaning of the label caveat in my proposal. P-3 is stated correctly.

No new material finding.
