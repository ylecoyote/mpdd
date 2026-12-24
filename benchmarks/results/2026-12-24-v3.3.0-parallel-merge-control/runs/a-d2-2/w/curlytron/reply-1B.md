# Curlytron 1B: informed cross-critique

Arithmetic below is by hand and approximate. No checks were executed against data.

## 1. Challenges to Moebot

1. **Extend condition (target F-02):** disclosing the day-9 look does not control the error rate; "run to 28 days, analyze once" needs a predeclared adjustment for the look already taken. Require that adjustment, not disclosure alone.
2. **"Shipping sends that fault to all visitors" (target F-01a):** this holds only if the fault is in the pricing page itself. A redirect, bucketing or logging fault in the experiment harness would bias the test without shipping, so the clause should be conditional.
3. **G3, value floor (targets F-05, F-07):** G3 sets a floor but no power or precision requirement, so it can fail simply because the run is too small to show anything. Fix the margin and sample size together before launch (see K-1).
4. **G4 (target F-05):** "named decision-maker accepts the assumption" can pass whatever the break-even value turns out to be. Require the break-even retention and renewal rates to be set beside a stated source (historical rates if they exist, otherwise labelled unsupported) before acceptance.
5. **M-7, bundle acceptable if only this exact page is at issue (target F-09):** I concede this for a ship decision on the bundle, but not for a drop, which could discard a good layout. P2 is acceptable if the report says no component is attributed.

**Conceded:** M-1's split finding and loss scenario; M-3's direction (O'Brien-Fleming is fair only as the labelled illustration, not as a threshold for this run); M-4; M-5 with its noise caveat; M-6; M-2's point that 28 days is shorter than a full rebill cycle plus follow-up.

## 2. Registry check on my findings

Meaning is kept for CU-1 to CU-7. Notes:

- **F-01a:** "a page fault would ship to everyone" is not from my 1A, and I would narrow it as in challenge 2.
- **F-05:** the "28 days is shorter than one billing cycle" clause is not from my 1A. I agree with it.
- **F-08 / F-09:** two remedies of mine are not visible in the mechanism text and should survive into the action plan: keep following the already-exposed day 1-9 buyers for first renewal, refunds and support (descriptive only, given F-01), and the three-arm option (current / annual-first at old price / annual-first at +8%).
- **F-09:** I suggested P1 and it was assigned P2. I do not contest it.

## 3. New material finding

- **K-1 (suggest P1; Inferred/Assumed; confidence Medium):** the revenue question may be unanswerable at the planned size. With two arms of about 187,000 each at 3.10% conversion, the relative standard error on RPV is at least about 1.86% (equal order values, so a lower bound). The 95% half-width is then at least about 3.6%, and showing non-inferiority with 80% power when the true difference is zero needs a margin of at least about 5.2% (2.8 x SE). A tighter margin needs more traffic or time, and three arms make it worse. This also corrects my 1A wording: "3.6%" was a half-width, not the smallest margin testable with adequate power.
- **Gate:** before launch, state the margin, estimate order-value variance from existing data, and confirm the sample reaches the chosen power. If it cannot, leadership must choose a longer run or a wider margin explicitly.

## 4. Current recommendation

**RERUN:** keep the current page, trace the split mismatch first, then run a fresh test with a predeclared value metric, margin, size and stopping rule.
