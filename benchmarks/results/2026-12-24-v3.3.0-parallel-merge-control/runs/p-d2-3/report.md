# Pricing page test: review and recommendation

## Recommendation: rerun

Do not ship yet, and do not drop. Find and fix the assignment fault, then run a new test with its decision rule written down in advance. The cost is at least four more weeks, plus a follow-up period for revenue.

Extending the current test is not enough, because it would keep data from an assignment process that appears to be broken.

## Why this readout cannot support a decision

**1. The 50/50 split failed.** The arms have 61,200 and 59,300 visitors, against an expected 60,250 each (chi-square about 30, p < 0.000001). Chance does not plausibly explain this. Something is losing, adding, filtering or misrouting visitors differently by arm. Possible causes include redirect or load failures, bot filtering, caching and logging differences. The summary does not say which.

This can matter as much as the effect itself. As an illustration only: if the treatment arm lost about 1,900 visitors relative to control, and none of them would have bought, the lift falls from +7.1% to about +3.8% and is no longer significant. The real bias could be smaller, larger or in the other direction.

**2. The test was stopped early on significance.** It was planned for 28 days and stopped on day 9. Stopping when a result crosses p < 0.05 raises the false positive rate, so the reported p = 0.03 does not mean what it would at the planned end. A planned sequential rule would normally demand much stronger evidence this early. Nine days also covers the days of the week unevenly and leaves little time to see how behaviour settles.

**3. The conversion result is weak even at face value.** The reported figures reproduce p of about 0.03, with a 95% interval of roughly +1% to +14% relative. That calculation ignores both problems above.

**4. The mobile result is not evidence yet.** With 12 metrics and 6 segments examined, some will look good by chance. No interval or p-value is given for mobile +9%, and the summary does not say it was chosen in advance. Treat it as a hypothesis. The summary also does not say whether conversion was the pre-declared primary metric.

## What revenue does and does not show

- Revenue per visitor was -1.7%, with no interval. "Not significant" does not mean "no change". From the order counts alone, the 95% interval is likely at least about ±6%.
- Average first-order value, derived from the figures, fell from about $133 to $122 (-8%), even though the monthly price rose 8%. A shift in the plans or tiers bought could explain this, but the summary does not show it. Get the first-purchase plan mix by arm.
- First-purchase revenue is not comparable across plans. An annual buyer pays once up front, while a monthly buyer pays again every 30 days. If the arms differ in plan mix, this measure can favour either one over a longer period.
- Refunds, renewals and support contacts were not measured, so a higher conversion rate could still mean less money or unhappier customers.

## On the two positions

- **Growth lead (ship now):** the conversion lift is the best point estimate available, but it rests on a faulty split and an early stop, and it says nothing about retained revenue.
- **Finance lead (drop):** the revenue dip is indistinguishable from noise on this data and measured over too short a period. Dropping would treat an unknown as a loss.

## The rerun

1. **Fix the split first.** Trace where the 1,900-visitor gap arises. Run an A/A test or a short instrumentation check, and monitor the split daily.
2. **Run the full 28 days**, with no stopping on significance. If early stopping is wanted, define a sequential rule beforehand. At the observed traffic (about 13,400 visitors a day), 28 days gives about 187,000 per arm. That is enough to detect roughly a 5% relative conversion lift with 80% power.
3. **Make net revenue per visitor the deciding metric**, after refunds, over a fixed window such as 90 days from purchase, with its interval. Set the largest acceptable loss beforehand, and check that the sample can resolve it.
4. **Track guardrails:** refunds, plan mix, monthly cancellations or repeat charges, and support contacts. Annual renewals will not be visible for a year, so state the renewal assumption used.
5. **Pre-declare segments**, including mobile if it matters.
6. **Consider separating the two changes** (annual shown first, and the 8% monthly increase). The current design cannot say which one does what. A four-arm test can, at the cost of less precision per comparison.

## Decision rule for the rerun

| Result | Action |
|---|---|
| Split is healthy, the interval for net revenue per visitor stays above the acceptable loss, and guardrails hold | Ship |
| Net revenue per visitor is clearly below the acceptable loss, or refunds or support contacts rise materially | Drop |
| Conversion rises but the revenue interval is still too wide to judge | Keep following the same cohorts to the pre-set horizon before deciding |

## What would change this recommendation

- **Toward using the existing data:** the gap turns out to be a counting error that can be corrected from raw logs without depending on which page was shown, and the corrected split passes. I would then consider extending rather than rerunning, with an analysis that accounts for the early look.
- **Toward drop now:** the fault or other data shows the new page is causing harm, such as broken checkout on some devices, a surge in refunds or complaints, or a clear fall in longer-term revenue.
- **Toward ship now:** I see no plausible reading of this summary alone that justifies it. If the business must act before a rerun finishes, that is a judgment taken without reliable test evidence and should be described that way.
