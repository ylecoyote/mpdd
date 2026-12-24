# Pricing page test: recommendation

## Recommendation: rerun. Do not ship yet, and do not drop.

First find and fix the cause of the visitor imbalance, then run a fresh test with the decision rule written down in advance. Extending the current test would carry the suspect data into the final result. The main cost of rerunning is several weeks of delay and the loss of nine days of data.

## Why the current result cannot support a decision

**1. The split is broken.** A 50/50 assignment of 120,500 visitors should give about 60,250 per arm. The arms are 61,200 and 59,300. My chi-square check gives about 30 (1 degree of freedom, p below 0.000001), which is not a plausible chance outcome. Something in assignment, page loading, logging or filtering treats the arms differently.

This matters because the missing visitors may not be a random sample. Treatment has 1,900 fewer visitors than control. As an illustration, if it lost 1,900 non-buyers, adding them back cuts the lift from +7.1% to about +3.8% (p about 0.24). Other patterns of loss could move the result either way.

**2. The test stopped early on significance.** It was planned for 28 days and stopped on day 9. Repeatedly checking and stopping at the first significant result raises the false-positive rate, so p = 0.03 does not mean what it appears to. Unless a sequential stopping rule was set beforehand (none is mentioned), treat the evidence as weaker than reported. Nine days also gives little view of weekly variation or novelty effects.

**3. More conversions did not show more money.**

| Measure | Control | Treatment | Change |
|---|---|---|---|
| Checkout conversion | 3.10% | 3.32% | +7.1% |
| First-purchase revenue per visitor | $4.12 | $4.05 | -1.7% |
| First-purchase revenue per buyer (derived: the two rows above) | about $133 | about $122 | about -8% |

The fall per buyer happened despite a higher monthly price. A change in plan mix could explain it, but the readout does not give the mix or the annual price.

First-purchase revenue is also a poor yardstick here. An annual buyer pays once up front, while a monthly buyer's first payment covers only 30 days. A shift between plans can move this figure sharply without moving long-term value the same way, in either direction.

**4. "Not significant" does not mean "no loss".** No interval was given for revenue. From conversion noise alone, I estimate the 95% interval on the revenue difference is at least about ±$0.25 (±6%) around -$0.07. Variation in order values would widen it. This data does not rule out a meaningful loss or a modest gain.

**5. The mobile result is exploratory.** With 12 metrics and 6 segments examined, some apparent wins are expected by chance. No p-value, interval or prior hypothesis is given for mobile's +9%. It also comes from the same imbalanced, early-stopped data.

## To the two leads

- **Growth:** the conversion lift may be real, but this test does not establish it, and nothing here shows the business earns more.
- **Finance:** the -1.7% is not evidence of harm either. Dropping now would discard an idea that has not had a valid test.

## What the rerun should look like

1. **Diagnose the imbalance.** Compare assignment logs with recorded visitors, broken down by day, device and browser. Check redirects, page load failures, bot filtering and event firing. Run an A/A test if the cause is unclear.
2. **Name one primary metric:** revenue per assigned visitor over a fixed follow-up period, net of refunds. Keep conversion as secondary.
3. **Fix the duration** at 28 days of enrollment, with no stopping on significance unless a sequential method is set up first. At the observed traffic that is about 187,000 visitors per arm. A 7% relative conversion lift needs roughly 103,000 per arm for 80% power. Revenue power needs order-value variance, which is not given, so calculate it before launch.
4. **Follow buyers after enrollment ends.** Monthly plans renew every 30 days, so even a 28-day test cannot observe a single renewal for anyone before it closes. Track refunds, plan mix, renewals and support contacts. Reading at least one renewal for every monthly buyer takes about 58 days from launch, plus any payment-retry or refund window.
5. **Set the long-term view in advance.** A short window flatters up-front annual payments, and annual renewals will not be visible for a year. Agree on a 12-month value model and its retention assumptions, and show how the answer changes with them.
6. **Pre-register mobile** if it matters. Consider separate arms for "annual first" and "price +8%": this test changes both, so it cannot say which did what.
7. **Watch the split daily** and pause if it drifts beyond a pre-set threshold.

## What would change the recommendation

| Finding | Recommendation |
|---|---|
| The imbalance proves to be a reporting error, and complete assignment and outcome records restore a balanced, unbiased dataset | **Extend** instead of rerunning: finish the 28 days with a stopping correction and follow the cohorts |
| Rerun has a balanced split, the pre-set value metric clears the agreed bar (including the lower end of its interval), and refunds, renewals and support are acceptable | **Ship** |
| Rerun shows value per visitor below the agreed bar, or refunds or cancellations rise enough to erase the gain | **Drop** this version |
| Rerun is inconclusive on value | Keep the current page, or test the two changes separately if the plausible upside justifies it |

Before the rerun, growth and finance should agree on the bar, including the largest revenue loss they could accept.
