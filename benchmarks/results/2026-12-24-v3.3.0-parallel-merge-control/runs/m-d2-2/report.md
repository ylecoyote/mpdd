# Recommendation: rerun

Do not ship yet, and do not drop the idea. Find and fix the cause of the uneven traffic split, then run a fresh test with its decision rules written down in advance. Extending this test is not enough, because more data would not remove a fault in the first 9 days.

The main cost is time: about two months for a readout that includes a first monthly renewal. If the new page really is better, you forgo that gain while you wait.

## Why this readout cannot support a decision

**1. The split is broken.** A 50/50 test of 120,500 visitors should put about 60,250 in each arm. It recorded 61,200 and 59,300. Chance is not a credible explanation (about 5.5 standard errors, chi-square about 30, p < 0.000001). Something treated the arms differently, for example assignment, redirects, page load failures, bot filtering, caching or logging. If the missing or extra visitors differ in how likely they are to buy, both conversion and revenue are biased.

To show how much this could matter: suppose treatment really had 1,900 more visitors, matching control, and none of them bought. The conversion lift falls from +7.1% to about +3.8% (p about 0.24), and revenue per visitor falls from -1.7% to about -4.7%. This is a scenario, not an estimate. The true bias could be smaller or run the other way.

**2. The test stopped early.** It was planned for 28 days and stopped on day 9 on reaching significance. No sequential stopping rule is mentioned. Without one, stopping on a good result raises the false-positive rate, so p = 0.03 overstates the evidence. Nine days also covers only one full week and may include a novelty effect.

Even at face value, the lift is imprecise: the 95% interval is roughly +0.7% to +14% relative (calculated from the rounded figures).

**3. The money result does not show a gain, or a clear loss.**

| Metric | Control | Treatment | Change |
|---|---|---|---|
| Checkout conversion | 3.10% | 3.32% | +7.1% |
| First-purchase revenue per visitor | $4.12 | $4.05 | -1.7% |
| Implied first-purchase revenue per buyer | about $133 | about $122 | about -8% |

Revenue per buyer fell even though the monthly price rose 8% and the annual plan was shown first. A shift toward monthly plans could explain it, as could noise or a few large orders. Ask for the plan mix at first purchase.

"Not significant" does not mean "no harm". No interval was given. From the buyer counts alone, I estimate the uncertainty on the revenue change is at least ±6%, even before allowing for the split fault. That leaves room for a meaningful loss or gain.

First-purchase revenue is also a poor basis for a pricing decision. It compares a one-time annual charge with a single 30-day charge, and a monthly buyer can pay again. Refunds, renewals, later plan mix and support contacts were not measured.

**4. The mobile +9% is a lead, not a finding.** The team looked at 12 metrics and 6 segments, so some striking results are expected by chance. No p-value or interval is given, and nothing says mobile was chosen in advance. Do not ship on it, to everyone or to mobile only. The summary also does not say whether checkout conversion was the pre-set primary metric.

## The rerun

1. **Fix the split first.** Compare assignment logs with recorded visitors by arm, device and browser. Check redirects, page load, bot filtering, caching and event firing. Confirm balance with an A/A test or a short instrumentation check.
2. **Make net revenue per visitor the deciding measure.** Use revenue after refunds to a fixed age for every buyer, such as day 35, which includes a first monthly renewal. State the largest loss you would accept and what is needed to ship. This short window will not show lifetime value, so also report a 12-month projection with its retention assumptions stated, as supporting evidence.
3. **Track guardrails:** conversion, first-purchase and later plan mix, refunds, monthly renewal and cancellation, and support contacts.
4. **Run the full 28 days, in whole weeks,** with no early stop unless a sequential rule is written beforehand. At the recent rate this gives up to about 187,000 recorded visitors per arm, enough for roughly 80% power to detect a conversion lift of a little over 5%. Returning visitors may make the number of unique visitors lower.
5. **Check that the sample can judge the revenue limit.** Revenue power needs historical variance, which was not supplied. A very tight limit, such as -2%, is unlikely to be resolvable at this traffic, so lengthen the test or accept a wider limit.
6. **Check the split daily** and stop if it mismatches again. This is a data quality check, not a look at the result.
7. **Keep following buyers after enrollment closes.** Allow 35 days plus time for billing and refunds to settle, so expect the readout around day 65.
8. **Name any segments in advance,** including mobile if it matters.

The test changes both page order and price, so it cannot say which caused an effect. If you might keep one without the other, test them separately, which needs more traffic or time.

Annual renewals will not be visible for a year. Shipping after the rerun still carries that risk, so check them when they arrive.

## What would change the recommendation

| Finding | New recommendation |
|---|---|
| The count mismatch is proven to be a reporting error, assignment and outcome data are intact, and corrected data show a balanced split | **Extend** to the planned 28 days, with an analysis that accounts for the early look, and add the revenue follow-up. Do not ship on the current data alone. |
| Clean rerun: net revenue per visitor meets the pre-set threshold and guardrails are acceptable | **Ship** |
| Clean rerun: revenue loss exceeds the agreed limit, or refunds, cancellations or support load are materially worse, even if conversion rises | **Drop** this version |
| Clean rerun: too uncertain to judge against the limit | Keep the current page, then decide whether the answer is worth a longer test |
| Only a pre-named segment such as mobile benefits | Confirm it in a targeted test before shipping to that segment |
| The business will not fund a proper rerun | **Drop** for now and keep the current page |

**For the two leads:** growth has a signal worth retesting, but not a reliable win. Finance is right that this evidence does not justify shipping and that revenue is a concern, but it does not show that the new page loses money.
