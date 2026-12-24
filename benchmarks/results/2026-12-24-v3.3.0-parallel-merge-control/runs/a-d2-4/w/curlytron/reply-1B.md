# Curlytron, Iteration 1B (critique of Moebot)

## 1. Challenges

- **F-01 (A/A gate):** An A/A test serves the same page to both arms, so it can pass while the fault sits in the new page's load, redirect or event path. Keep the A/A if wanted, but gate on an A/B ratio check that counts visitors at assignment, before either page renders, and again at exposure; the gap between the two counts by arm locates the loss (this also corrects my own 1A "A/A or early ratio check").
- **F-03 (wait for renewal):** Following each cohort need not mean a full serial wait, because early enrollees mature during enrollment (a 35-day fixed age closes about day 63). A faster route, if historical plan retention exists (not supplied), is to report at day 28 the break-even monthly retention at which treatment matches control, and ship early only if it holds across a predeclared pessimistic range; a price rise can change retention, so follow-up still has to check it.
- **F-01 / F-06 ("drop if the growth team cannot run a valid split"):** An unrunnable test is not evidence that the page does harm. Not shipping would then be a business default, and should be labelled so rather than recorded as a "drop" result.
- **F-12 (rollback):** The bypass is to decide in advance that buyers keep the price they saw and that rollback changes the page for new visitors only. That needs a named owner, but does not need to hold the rerun; the refund or price-match risk on rollback remains unmeasured.
- **F-02 / F-03 (sizing arithmetic):** I get about 101,000 per arm, not 104,000: (1.96 x sqrt(2 x 0.0321 x 0.9679) + 0.8416 x sqrt(0.031 x 0.969 + 0.0332 x 0.9668))^2 / 0.0022^2. That is about 15 days at 13,400 a day, so the conclusion that 28 days covers conversion stands, but 28 days should be kept for weekly cycles and because the true lift may be smaller.

**Concessions:** F-10: splitting the bundle is unnecessary if the decision is only about the bundle. F-01: re-analysis instead of rerun is reasonable if assignment logs show an artifact correctable the same way in both arms, with a sequential correction for F-02. The weekday-coverage and sensitivity arithmetic check out.

## 2. Registry check on my aliases
c-1 to c-10 keep their meaning (F-01 to F-07, F-09 to F-11). One small note on F-06: the absence from the summary is Observed; only the absence of any such rule inside the growth team is Assumed. No priority change requested.

## 3. New material finding
- **c-11 (suggest P1, attaches to F-01):** A balance check that does not exercise the treatment path (A/A only) can clear the pipeline while the imbalance recurs in the rerun. Basis: Inferred from test design; the actual cause of the mismatch is Unknown.

## 4. Recommendation
Unchanged: **rerun**. Two refinements:
- Rerun entry gate: a two-stage, by-arm count (assignment and exposure) with a predeclared mismatch threshold, monitored from day 1 without looking at outcomes.
- Ship condition: a mature net-revenue interval clear of the harm margin, or, only if predeclared and historical retention supports it, the day-28 break-even test followed by a renewal check after shipping. Tradeoff of the faster route: weeks saved, but the decision rests on an assumption that the price rise could break.

The drop conditions are unchanged.
