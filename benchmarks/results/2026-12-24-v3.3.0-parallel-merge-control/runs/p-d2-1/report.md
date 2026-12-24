# Pricing page test: review of the readout

## Recommendation: rerun

Do not ship, and do not drop yet. Find and fix the assignment fault, then run a fresh test with the decision rules set in advance. The main cost is at least four more weeks, plus whatever follow-up window the revenue measure needs.

## Why this result cannot support a decision

**1. The traffic split is broken.** A 50/50 test recorded 61,200 control and 59,300 treatment visitors. Treatment has a 49.2% share, and a gap this large is very unlikely by chance (chi-square about 30, p below 0.000001). Something is losing, filtering or misrouting visitors unevenly. Possible causes include slower loading or errors on the new page, redirects, bot filtering and logging differences. The summary does not say which.

This matters because the lift is small. As an illustration, if the roughly 1,900 "missing" treatment visitors were all non-buyers, adding them back would cut the lift from +7.1% to about +3.8% (p about 0.24). The true bias could be smaller, larger or in the other direction.

**2. The test was stopped when it looked good.** It was planned for 28 days and stopped on day 9 on reaching significance. Unless a sequential method was planned for this (none is mentioned), repeated checking makes false positives more likely, so p = 0.03 overstates the evidence. Nine days also covers only one full week and may miss novelty effects or monthly buying cycles.

**3. The headline segment is weak evidence.** With 12 metrics and 6 segments examined, some will look strong by chance. No p-value or interval is given for mobile's +9%. Treat it as an idea to test, not a finding.

Even taken at face value, the conversion lift is imprecise: roughly +1% to +14% relative.

## The revenue figures need a closer look

- **They do not show that the change loses money.** The -1.7% is reported as not significant and has no interval. This is not enough to drop the change, and it does not show that revenue is safe either.
- **Average first purchase appears to have fallen.** Revenue per visitor divided by conversion gives about $133 per buyer in control and $122 in treatment, down about 8%, despite the higher monthly price. One possible explanation is that more buyers chose monthly, although annual was shown first. Refunds are not measured, and a changed annual price, large orders or a tracking error cannot be ruled out from this summary. Check plan mix at checkout.
- **First-purchase revenue is the wrong yardstick.** It compares one annual bill with the first of possibly many monthly bills. A shift toward monthly could end up better or worse depending on how long those buyers stay, and renewals were not measured.

## The rerun

1. **Fix the split first.** Trace where visitors are lost, confirm with an A/A test (both groups see the current page), and check the split daily during the test.
2. **Name one primary measure.** I suggest net revenue per visitor, after refunds, over a fixed window such as 90 days. A longer window captures more of the renewal picture but delays the answer. State how annual revenue is counted within it.
3. **Set guardrails in advance:** checkout conversion, plan mix, refunds, cancellations and renewals, and support contacts.
4. **Fix the duration.** Enroll for 28 full days and do not stop early, unless a sequential rule is written down beforehand. Stop only for a serious fault or clear harm.
5. **Size it for the decision.** Detecting a conversion change from 3.10% to 3.32% with 80% power needs about 101,000 visitors per group. At the observed traffic (about 13,400 a day), 28 days gives roughly 187,000 per group. Revenue per visitor is usually noisier, so size it from actual order data and agree the largest revenue loss you could accept.
6. **Limit the segments.** Pre-register mobile if it matters.

If you need to know whether the price rise or the annual-first layout causes the effect, test them separately. That needs more traffic.

## What would change the recommendation

| New information | Recommendation |
|---|---|
| The split gap is shown to be a reporting artifact that treats buyers and non-buyers in both groups alike, and the underlying assignment and data are sound | **Extend** to at least the planned 28 days, using an analysis that accounts for the early look, and follow buyers long enough to judge revenue |
| A clean rerun shows net revenue per visitor up, or within the agreed loss limit with a conversion gain the business values, and guardrails hold | **Ship** |
| A clean rerun shows revenue loss beyond the limit, or materially worse refunds, cancellations or support load | **Drop**, or rework and retest |
| The fault comes from the new page itself (errors, slow loading) | Fix the page, then **rerun** |

## For the growth and finance leads

Growth has a promising signal, but not a reliable one. Finance has a fair concern about revenue, but the data does not yet show a loss. A clean test with an agreed revenue measure can settle both.

*This review uses only the supplied summary. The split, per-buyer, lift-range and sample-size figures are my own approximate calculations from it.*
