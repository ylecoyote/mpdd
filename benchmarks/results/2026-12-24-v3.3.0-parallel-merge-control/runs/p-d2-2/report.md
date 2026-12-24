# Pricing page test: recommendation

**Rerun. Do not ship to all visitors, and do not drop the idea.** Find and fix the assignment fault first, then run a new test with a fixed duration and a revenue-based decision rule.

The readout cannot tell us whether the new page makes or loses money.

## Why the current result cannot be used

**1. The traffic split is broken.** A 50/50 assignment of 120,500 visitors should give about 60,250 per arm. It gave 61,200 and 59,300. A gap that large is very unlikely by chance (chi-square about 30, p < 0.000001).

Something is dropping, filtering, redirecting or double-counting visitors unevenly between arms. If the affected visitors differ in how likely they are to buy, the comparison is biased.

The size of the bias matters here. Suppose treatment is missing 1,900 visitors and none of them bought. The conversion lift would fall from +7.1% to about +3.8%, and revenue per visitor would fall from -1.7% to about -4.8%. This is an illustration, not an estimate. The true cause could push either way.

**2. The test was stopped early on a significant result.** It ran 9 of 28 planned days. Checking repeatedly and stopping at the first p < 0.05 produces false positives much more than 5% of the time. The reported p = 0.03 does not account for this. A typical strict early-stopping rule (O'Brien-Fleming) would need p below roughly 0.001 at this point. The readout mentions no such rule.

**3. The conversion gain is uncertain even at face value.** Ignoring both problems above, the 95% interval for the lift is about +0.7% to +13.5%.

**4. The mobile result is not evidence yet.** With 12 metrics and 6 segments, some large movements are expected by chance. No segment size, interval or prior hypothesis is given for mobile's +9%.

## Why the revenue figure does not settle it either

- **The -1.7% does not show a loss.** It is reported as not significant and has no interval, so a meaningful loss or gain may both be possible.
- **First-purchase revenue is the wrong measure for this change.** An annual buyer's one payment counts in full. A monthly buyer counts for only the first 30 days, however long they stay.
- **One pattern needs explaining.** From the reported figures, first-purchase revenue per buyer fell from about $133 to $122 (-8%). This happened although the monthly price went up 8% and the annual plan was shown first. A shift toward monthly plans could cause it, as could discounts, a changed annual price, currency or device mix, or a logging error. The readout does not say. Check this before the rerun.

## The two positions

- **Growth (ship now):** the conversion gain rests on a broken split and an early stop. Conversion also is not revenue.
- **Finance (drop):** the revenue dip is inconclusive and leaves out everything after the first purchase. Dropping would discard an untested idea.

## What to do

**Before restarting**
1. Trace the split gap: assignment logs, redirects, page load failures, bot filtering, caching and event firing, broken down by day, device and browser.
2. Run an A/A test or a short instrumentation check until the split is as expected.
3. Reconcile recorded purchases and revenue with billing records.

**The rerun**
- Start fresh. Do not pool these 9 days with the new data.
- Keep each visitor in the same arm, and at the same price, across visits.
- Enrol for the full 28 days. At the current traffic rate that is about 187,000 visitors per arm, enough to detect roughly a 5% relative conversion lift (80% power, two-sided 5%).
- Make revenue per visitor, net of refunds, the decision metric. Follow each visitor for at least 60 days after entry so that monthly renewals show up. Check the sample size for this metric using actual revenue variance, because it may need more traffic than conversion does.
- Set the largest revenue loss you would accept before starting, and report intervals.
- Track plan mix, refunds, renewals, cancellations and support contacts. Annual renewals will not be visible for a year, so state that as a remaining risk.
- Do not stop early for a good result unless a sequential rule is written down in advance. Stopping for clear harm or a broken split is fine.
- Name any segment hypothesis, such as mobile, in advance.

If it is affordable in traffic, test the layout change and the price rise separately. As designed, the test cannot say which one caused any effect. Separating them needs more visitors or a longer run.

## What would change the recommendation

| Finding | Recommendation |
|---|---|
| The split gap is only a counting error in the visitor totals, with assignment, purchases and revenue verified intact for both arms | **Extend** to the full 28 days instead of rerunning, using an analysis that accounts for the early look |
| Rerun: the split is sound and the interval for net revenue per visitor is clearly above zero, with no serious guardrail harm | **Ship** |
| Rerun: revenue is neutral within the agreed loss limit and conversion is up | **Ship** only if the business has decided in advance that more customers at similar revenue is worth it, and retention holds |
| Rerun: the revenue interval shows a loss beyond the limit, or refunds or cancellations rise materially | **Drop** this version |
| Rerun: the interval is too wide to tell a gain from an unacceptable loss | **Extend**, under a rule agreed in advance |

No result from the existing data alone would justify shipping while the split is unexplained.
