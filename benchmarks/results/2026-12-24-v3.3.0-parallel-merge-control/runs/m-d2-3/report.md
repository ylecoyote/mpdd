# Pricing page test: recommendation

**Rerun.** Do not ship to all visitors yet, and do not drop the idea. Keep everyone on the current page, fix the assignment problem, then run a fresh test with the decision rule set in advance. This readout supports neither the growth lead's position nor the finance lead's.

Extending the current test is not enough. More days would add data through the same fault and would not undo the early look.

## Why the current result cannot support a decision

**1. The traffic split is broken. This is the decisive problem.** A 50/50 split of 120,500 visitors should put about 60,250 in each arm. It recorded 61,200 in control and 59,300 in treatment. A gap that large is very unlikely to be chance (chi-square about 30, p < 0.000001). Something in assignment, redirects, page loading, filtering, deduplication or logging treats the arms differently.

The missing visitors may not be random. As an illustration only: if treatment lost about 1,900 visitors and none of them would have bought, its conversion on the full group would be about 3.22%, not 3.32%. The lift would fall from +7.1% to about +3.8% and would no longer be significant. The real bias could be smaller, larger or in the other direction.

**2. The test stopped early because it looked significant.** It ran 9 of 28 planned days. Unless a sequential stopping rule was set beforehand (none is mentioned), repeated looks raise the false-positive rate, so p = 0.03 overstates the evidence. A typical conservative interim rule (O'Brien-Fleming type) would have required roughly p < 0.001 or stricter this early. Nine days also covers only one full week plus two days, and may include a short-lived reaction to the new page.

**3. The conversion gain is uncertain even at face value.** The difference is +0.22 points, with an unadjusted 95% interval of about +0.02 to +0.42 points (roughly +1% to +14% relative). That interval ignores both problems above.

**4. Revenue shows neither a win nor a proven loss.** Revenue per visitor was $4.05 against $4.12 (-1.7%), reported as not significant. That does not mean no change. With no interval, a material loss or gain cannot be ruled out.

**5. Revenue per buyer appears to have fallen.** If both figures use the same visitor base, dividing revenue by conversion gives about $133 per buyer in control and $122 in treatment, about 8% lower. This is surprising for a page that leads with the annual plan and raises the monthly price. Plan mix, discounts, noise or a logging error could explain it. It is a derived figure with no significance test, so check it.

**6. First-purchase revenue is the wrong final measure.** An annual buyer pays once, while a monthly buyer can pay again every 30 days. The measure can favor whichever arm sells more annual plans without showing which arm earns more over time. Renewals, refunds and support contacts were not measured, and the price rise could affect all three.

**7. The mobile result is only a lead.** It comes from a search across 6 segments and 12 metrics, with no p-value, interval or stated advance hypothesis. Some apparent wins are expected by chance. It does not justify a mobile-only launch.

## What to do before the rerun

1. Find the cause of the imbalance. Check assignment code and logs against recorded visitors, redirects, page errors and load times, bot filtering, event firing and deduplication, broken down by day, browser and device.
2. Fix it, then confirm the split with an A/A test or a monitored ramp.
3. Look at first-purchase plan mix in the existing data to explain the per-buyer drop. Use it to investigate, not to decide.

## Rerun design

- **Primary measure:** net revenue per assigned visitor after refunds, over a fixed window. Conversion is secondary.
- **Length:** at least 28 days in whole weeks, with no early stop for success unless a sequential rule is written down first. Keep a stop rule for clear harm or faults.
- **Size:** detecting a 7% relative conversion lift from 3.10% with 80% power needs about 103,000 visitors per arm (about 16 days at current traffic, which is not a reason to shorten the run). At the same rate, 28 days gives about 187,000 per arm, enough for roughly 77% power on a 5% lift. Returning visitors may make the real unique count lower. Revenue is likely to need more, so size it from its variance and lengthen the test if required.
- **Fresh visitors:** do not pool the first nine days. Exclude previously exposed visitors or account for their exposure.
- **Follow-up:** track every buyer for the same window, preferably at least 90 days, so more than one monthly renewal is seen. The final readout therefore comes that long after the last enrollment. Annual renewals will not be observable, so state the retention assumption and show how the decision changes if it varies.
- **Guardrails:** plan mix, refunds, renewals and cancellations, support contacts.
- **Ship rule, written now:** agreed by growth and finance, including the smallest acceptable net revenue result, the largest acceptable loss and the limits on refunds and support.
- **Segments:** name mobile in advance if it matters.
- **Attribution:** the page changes plan order and price together. If you need to know which one works, test them separately, which takes more traffic or time.

## What would change the recommendation

| Change to | What it would take |
|---|---|
| **Extend or reanalyse instead of rerunning** | The imbalance is shown to be a counting error unrelated to page or visitor behavior, the correct records can be fully recovered and the corrected split passes. Then run at least to day 28, with an analysis that allows for the look at day 9. |
| **Ship** | A clean, balanced test shows the interval for net revenue per visitor meets the agreed bar at its low end, with refunds, renewals and support contacts within limits. If the business values extra customers enough to accept some revenue loss, set that limit in advance and require the interval to exclude anything worse. |
| **Drop** | A clean test shows a material net revenue loss, shows the agreed bar is out of reach, or shows refunds, cancellations or support costs erasing the conversion gain. |

The company could also drop without rerunning if it will not wait for renewal data or accept the risk of an 8% monthly price rise. That would be a business choice, not a finding from this test.

**Limits of this review:** it uses only the summary supplied. The split statistic, interval, sample sizes and per-buyer values are approximate calculations from those figures. Raw data, the original test plan and the number of interim looks were not available.
