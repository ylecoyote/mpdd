# Pricing page experiment: review

# Part 1: Decision brief

## Recommendation

**Rerun.** Do not ship the new page to all visitors, do not drop it, and do not extend the current test. First find out why the two groups are unequal. Then run a fresh test with the decision rule written down before it starts.

## Why

1. **The test did not split visitors as designed.** It was meant to be 50/50 but recorded 61,200 on the current page and 59,300 on the new one. A gap that large is very unlikely by chance (about 4 in 100 million). The cause is unknown. If the new page loses some visitors before they are counted, its results could look better or worse than they are. As an illustration only: if the 1,900 visitors in the gap belonged to the new page and none bought, the conversion gain would fall from 7.1% to about 3.8% and would no longer be statistically significant. More days on the same setup would likely carry the same fault.
2. **The reported p = 0.03 does not mean what it appears to.** The test was stopped on day 9 of 28 because it had reached significance, and no plan for early looks is reported. Stopping that way raises the chance of a false win, and the 7.1% is probably overstated. The 9% mobile figure was picked from 6 segments and has no sample size or interval, so give it no weight.
3. **The test cannot see whether the change makes money.** Only the first payment was measured. An annual buyer pays once and a monthly buyer pays every 30 days, and no renewals, refunds or later plan changes were observed. The reported 1.7% drop in first-purchase revenue per visitor has no interval, so it shows neither harm nor safety. The finance lead's case is not established either.
4. **One number needs explaining.** First-purchase revenue per buyer fell from about $132.90 to $121.99 (8.2%), even though the new page raised the monthly price and showed the annual plan first. It could be a shift to cheaper plans, discounts or a data fault. The summary cannot tell which.

## What to do

All of these block the decision. Start with the first.

1. **First: find the cause of the unequal groups.** Compare who was assigned to each page with who was recorded, by page, device and day. Also check the plan and price on orders. We do not know whether a record of assignment exists. If it does not, have the server record each visitor's assigned page before either page loads.
2. **Settle customer protection before anyone new sees the higher price.** Write down what monthly and annual buyers pay and can get refunded if you ship, drop, stop for harm or end without an answer. Include what earlier buyers from this test and existing customers see, and whether a visitor keeps the same page across visits and devices. Name an owner. Set limits for refunds and support contacts, a review schedule, and a switch that turns the new page off, and try the switch.
3. **Write and sign the decision rule before the restart.** It should state:
   - The deciding measure: collected revenue per assigned visitor, after refunds. Checkout conversion is supporting information.
   - The time window after each visitor's assignment. It should include at least one monthly renewal.
   - How annual payments are counted (see below).
   - The smallest result worth shipping.
   - The sample size, a duration in whole weeks of at least 28 days, and either no early stop or a stated early-stop rule.
   - Which segments count, and who decides.

   A window under a year that counts cash when collected favours the annual plan. Choose in advance between cash, value earned inside the window, or a modelled lifetime value with stated retention assumptions. A full year of cash is not neutral either: it can count 13 monthly charges against one annual payment.
4. **Prove the fix, then ramp.** In a test environment, break the tracking on purpose and confirm your checks catch it. Then send a limited ramp of real traffic to the real new page and reconcile assigned against recorded visitors. Running two copies of the current page is not enough, because it cannot reproduce a fault caused by the new page. Do not read sales results from the ramp or include them later.
5. **Run the test and read the result once,** after the last visitor's time window and refund window have closed.
   - Ship if the low end of the interval for the revenue difference is at or above your smallest worthwhile result, and refunds and support are within limits.
   - Drop if the high end is below it, or a refund or support limit is breached.
   - Otherwise keep the current page. Do not extend without a rule set in advance.
   - If the groups fail the integrity check again, draw no conclusion either way.

## What would change this

- **Extend instead of rerun:** only if source records show the summary's counts were wrong and the real split was balanced, or the lost records can be recovered from a record made at assignment and the recovered split balances. The extension rule must allow for the day-9 look and be fixed before anyone sees corrected results.
- **Ship or drop:** only the clean rerun's result against the rule above.
- **Drop without a rerun:** the business decides it will not raise the monthly price whatever the result. The annual-first layout at the current price would then need its own test. This readout does not support releasing it.

## How far to trust this

The only material was the one-page summary. Its figures were recalculated, but no raw data, tracking code, billing setup or traffic by day was examined, and no proposed check has been run. Confidence is high that the split is wrong and that the significance claim is unsound. The cause, the direction of the bias and the true effect on revenue are unknown. Three reviewers working separately all advised rerunning, but they share one model family, so their agreement is weak corroboration. Two points remain open among them: how large the ramp should be (large enough to detect a repeat of the gap, or small to limit exposure to the new price), and how long to follow buyers (one monthly renewal or two).

Lower-priority matters are in the record: four items on separating the layout from the price rise, visitors seeing both prices, misleading revenue totals and the unevenness of a one-year window.

The review record follows.

---
