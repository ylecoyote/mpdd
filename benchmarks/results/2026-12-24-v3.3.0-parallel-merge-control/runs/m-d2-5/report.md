# Pricing page test: rerun

**Do not ship yet, and do not drop the idea.** Keep the current page for all visitors, find the assignment fault, then run a fresh test. Running this test longer will not repair a broken split. The cost is about four more weeks of enrollment, plus follow-up time to see billing outcomes.

## Why this result cannot support a decision

**1. The split is broken.** A 50/50 split of 120,500 visitors should give about 60,250 per arm. You recorded 61,200 and 59,300. Chance is not a plausible explanation (chi-square about 30, p < 0.000001). Something in assignment, redirects, page loading, filtering or logging treated the arms differently, so they may not be comparable.

This can easily matter. As an illustration only: if treatment is missing 1,900 visitors and none of them bought, the conversion lift falls from +7.1% to about +3.8% (no longer significant), and the revenue per visitor change goes from -1.7% to about -4.8%. The bias could also run in treatment's favor. It depends on who is missing, which the readout does not say.

**2. The test was stopped early on significance.** It ran 9 of 28 planned days. Unless a sequential stopping rule was set in advance (none is reported), p = 0.03 overstates the evidence. Nine days also covers only one full week, with two weekdays counted twice, and says little about whether the effect lasts. Even taken at face value, the 95% interval for the conversion lift is wide: roughly +1% to +14%.

**3. Revenue does not back up the conversion gain.** First-purchase revenue per visitor fell 1.7%. Together with the conversion figures, that implies revenue per buyer fell about 8% (roughly $133 to $122), even though the monthly price rose 8%. A shift from annual to monthly plans could explain this, but no plan mix is given. "Not significant" with no interval does not show that revenue is unharmed, and it does not show that revenue fell.

**4. First-purchase revenue is the wrong horizon.** It counts an annual plan's single bill against only the first bill of a monthly plan. By day 9, no monthly buyer from the test had reached a second bill. Refunds, renewals and support contacts are also unmeasured, so the long-run value could be higher or lower than it looks.

**5. The mobile result is exploratory.** With 12 metrics and 6 segments, some large movements can appear by chance. The +9% comes with no sample size, interval or correction. Treat it as a hypothesis, and do not ship to mobile only on this basis.

## To the two leads

- **Growth:** there is a signal worth retesting, but not a result to ship on. It measures purchases, not money.
- **Finance:** the concern is reasonable, but this test does not show that the new page loses money. Dropping now would discard an idea that has not had a fair test.

## The rerun

1. **Fix the split first.** Compare assignment logs with recorded visitors by day, device and browser. Check redirects, load failures, bot filtering, caching and where the visit is logged. Confirm with an A/A test or a short monitored ramp through the same code path.
2. **Set the decision rule before launch.**
   - Primary measure: net revenue per assigned visitor over a fixed window, after refunds and including rebills. I suggest 90 days, which covers monthly rebills but not annual renewals, so write down the assumption used for those.
   - Also track conversion, plan mix, refunds, cancellations and support contacts, with limits for harm.
   - State the smallest result that justifies shipping and the largest revenue loss you would accept.
   - Name any segments in advance, including mobile.
3. **Fix the sample size and duration.** Run at least 28 days with no early stop for success, unless a proper sequential rule is set beforehand. At the observed traffic:
   - Detecting a 7% conversion lift with 80% power needs about 103,000 visitors per arm, roughly 16 days.
   - 28 days gives about 188,000 per arm, enough to detect roughly a 5% relative change in conversion.
   - Revenue needs its own power calculation from visitor-level data, and may need a larger sample.
4. **Allow follow-up time.** Keep measuring after enrollment closes until every buyer has reached the end of the window. With 28 days of enrollment and a 90-day window, the final readout comes about four months after launch.
5. **Keep each visitor on one page and price** across visits, and honor the price each buyer was shown.
6. **Decide whether you need to separate the changes.** Plan order and the 8% price rise are bundled, so this design cannot say which did what. Testing them separately needs more traffic or time. A two-arm test is enough if you are only deciding on the package.

## What would change the recommendation

| Finding | Recommendation |
|---|---|
| The count gap is only a reporting error: complete assignment logs restore an even split, with complete visitor and purchase outcomes | **Extend** to the planned 28 days instead of restarting, with an analysis that accounts for the early look and for any break in traffic since day 9 |
| A clean test shows net revenue per visitor meets the preset bar, and refunds, cancellations and support contacts are within limits | **Ship** |
| A clean test shows revenue loss beyond the accepted limit, or refunds, cancellations or support contacts break their limits | **Drop** this version |
| A clean test shows higher conversion but unclear revenue | Keep the current page and wait for more renewal data. Do not ship on conversion alone unless the business agreed in advance to trade revenue for more buyers |

**Ask the growth team now for:** raw assignment counts by day and device, the planned stopping rule and how often results were checked, the first-purchase plan mix, and the interval on revenue per visitor.
