# Pricing page test: decision review

# Part 1: Decision brief

## Recommendation

**Rerun the test. Do not ship the new page to all visitors on this readout, and do not drop it yet.** Start the rerun only after the visitor-count fault is explained and fixed and the decision rule is written down. Extending the current test is not enough.

This is a judgement that the readout cannot support a decision either way. It does not show whether the new page is better or worse.

## Why

1. **The two groups are not the intended 50/50 split.** 61,200 visitors were recorded on the current page and 59,300 on the new one. A gap that large is very unlikely to be chance (about 4 in 100 million, assuming independent 50/50 assignment). Something differs between the groups in who was assigned, shown the page or recorded. The cause and the direction of any bias are unknown. As an illustration only: if the new page had lost 1,900 visitors who would not have bought, the conversion lift would fall from +7.1% to about +3.8% and would no longer be statistically significant. The opposite kind of loss would raise it.
2. **The test was stopped early because it looked significant.** It ran 9 of 28 planned days. Stopping that way makes a false win more likely and tends to overstate its size, so p = 0.03 cannot be taken at face value. The team also looked at 12 metrics and 6 segments. The mobile +9% is one pick from several, with no range around it. Treat it as an idea to test, not as evidence.
3. **The revenue figure cannot settle the argument.** It counts only the first purchase, so it sets a full annual bill against one 30-day bill. No monthly renewal, the main place an 8% price rise could hurt, can appear in 9 days, and the planned 28 days would not have shown one either.
4. **The finance case is not proven.** Revenue per visitor fell from $4.12 to $4.05 (-1.7%), with no range given. "Not significant" shows neither harm nor safety.
5. **One number needs explaining.** First-purchase revenue per buyer works out to about $133 on the current page and $122 on the new one (-8%), although the monthly price is higher and the annual plan is shown first. It could be buyers choosing cheaper plans, a billing or measurement difference, or noise. This is calculated from the summary and assumes one first purchase per buyer. Losing non-buying visitors cannot by itself explain it.

## What to do

All of these are proposals. None has been carried out. Steps 1 to 5 must be done before the rerun starts.

1. **Do this first: find out why the groups are uneven.** Compare visitors assigned with visitors recorded, for each page, by device, browser and day. Meanwhile, do not roll the new page out.
2. **Explain the revenue-per-buyer gap.** Break the 9 days of billing down by page and plan: buyers, purchases per buyer, price billed, discounts and how revenue is defined. Fix any fault found.
3. **Finance and growth agree a written plan and name one decision owner.**
   - Main measure: money per assigned visitor, after refunds, over a stated horizon (360 days is a placeholder). It combines cash actually collected with a projection of later monthly bills, using a stated range for how many subscribers stay.
   - Each buyer is observed for the same period from assignment. That period must cover the usual delay before buying, plus 30 days, plus time for failed payments to be retried. A flat 35 days would show a renewal only for people who bought within about 5 days.
   - How much revenue loss is acceptable, or how much gain is required.
   - Limits for refunds and support contacts.
   - What happens if the result is unclear. The suggestion is to keep the current page.
   - Mobile and other segments are exploratory only.
   - Check that the planned traffic is enough for the revenue measure, using past buyer-level data.
4. **Record each visitor's group on the server before the page loads, and carry it into billing** so that renewals and refunds stay tied to it. Prove this with test purchases, renewals, refunds and support contacts on both pages, including failed page loads and blocked analytics. Testing two copies of the current page against each other is not enough, because it cannot reveal a fault caused by the new page. Whether your systems can do this is unknown.
5. **Confirm you can run two prices at once.** Name an owner. Show that new visitors can be returned to the old price while enrolled buyers keep the price they accepted. Write down whether existing subscribers are affected.
6. **Run for at least 28 days in whole weeks, then wait until every buyer's observation period ends, and read the result once.** At the current traffic, 28 days gives about 187,000 visitors per group, roughly a 77% chance of detecting a 5% relative lift in conversion. The chance of settling the revenue question is unknown. The decision will come more than eight weeks after launch. During the run, watch only whether counting and billing are working, not which page is winning.

**Then apply the rule agreed in step 3:**

- Ship if the whole plausible range for the revenue difference clears the agreed bar across all the retention assumptions, and refunds and support contacts are within limits.
- Drop if the whole range is worse than the acceptable loss under every retention assumption, or a limit is clearly breached.
- Otherwise keep the current page.
- If the counting checks fail, discard the run. Do not read the result or trim out the bad days or devices.

A higher conversion rate alone is not a reason to ship, and flat conversion alone is not a reason to drop.

## What would change this

- **The old data could be used to describe what happened** if server records written independently of the page showed that the gap is only a recording error and every assigned visitor could be rebuilt. No such record is described. Even then, the early stop would remain, so the old data could not justify shipping.
- **Ship or drop** would follow from a sound rerun under the rule above.
- **If the business will not run two prices for the observation period,** say so now. The choice then is to ship after a sound conversion and revenue reading, with a named owner explicitly accepting the unmeasured renewal risk, or to drop. Do not settle it by quietly shortening the period.
- Waiting has a cost: if the new page really is better, the gain is delayed. Shipping now could instead reveal renewal or refund harm a billing cycle or more later, when some buyers already hold the new prices.

## How far to trust it

The confidence that this readout cannot support shipping is high. This review used only the supplied summary. Figures were recalculated by hand, not run as code, and no logs, billing data, assignment code or daily results were seen. The causes of the uneven groups and the revenue-per-buyer gap are unknown. Three separately briefed reviewers all recommended a rerun, which is not independent proof. Four lower-priority items are left to the record: separating the layout effect from the price effect, watching the 9-day buyers' first renewal for early warning signs, keeping a small group on the old page after any rollout, and checking annual renewals at 12 months.

*Supporting detail is in the review record below.*

---
