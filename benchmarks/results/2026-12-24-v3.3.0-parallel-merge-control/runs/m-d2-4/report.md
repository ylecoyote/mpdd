# Recommendation: rerun. Do not ship or drop on this readout.

Stop this test, find and fix the assignment problem, then run a fresh one. This result can neither support nor reject the new page. Extending would add data to a comparison that may already be biased. The tradeoff is delay: about four weeks of enrollment plus follow-up, after the fix, before any gain can be banked.

## Why this result can't be relied on

**1. The split is broken.** A 50/50 assignment of 120,500 visitors should give about 60,250 per arm. You recorded 61,200 and 59,300 (50.8 / 49.2). By my calculation (chi-square about 30, p < 0.000001), chance does not credibly explain this. Visitors may be lost, filtered, misassigned or double-counted differently by arm. The summary does not say which.

The possible error is large enough to matter. As an illustration only, suppose treatment is missing 1,900 visitors, none of whom would have bought. Restoring them cuts the conversion lift from +7.1% to about +3.8%, no longer significant (p about 0.25), and moves revenue per visitor from -1.7% to about -4.8%. The bias could also run the other way.

**2. The test stopped when it looked good.** It ran 9 of 28 planned days, ending on reaching significance. Unless a sequential stopping rule was set in advance (none is mentioned), repeated checking inflates false positives, so p = 0.03 overstates the evidence. Nine days also gives little view of weekly variation or novelty effects. Even at face value, the approximate 95% interval for the lift is wide: about +0.7% to +13.5% relative.

**3. The mobile result is a lead, not evidence.** It is one of 6 segments, alongside 12 metrics, so some favorable results are expected by chance. No p-value, interval or prior hypothesis is given, and it comes from the same faulty assignment. It does not justify even a mobile-only launch. The readout also doesn't say that conversion was chosen as the primary metric in advance.

**4. Conversion is not the business outcome.**
- The reported figures imply first-purchase revenue per buyer fell from about $133 to $122 (-8%), despite the 8% higher monthly price. A shift in plan mix could explain this, as could noise or the assignment fault. Check plan mix by arm, price configuration, discounts and revenue logging.
- First-purchase revenue compares an annual buyer's single bill with only the first 30 days of a monthly buyer, who may renew or cancel. It cannot show which page earns more over time.
- Refunds, renewals and support contacts were not measured, and these are where a price rise could cost you.

## The two positions

- **Growth lead (ship now):** there may be a real conversion lift, but this test has not established it, and it says little about what the price rise is worth.
- **Finance lead (drop):** the concern is reasonable, but -1.7% "not significant" with no interval shows neither harm nor safety.

## The rerun

1. **Fix and verify assignment.** Check where visitors are assigned and where exposure is recorded, redirects and load failures, bot and consent filtering, and differences by day, device and browser. Confirm the fix with an A/A test or short instrumentation run. Keep returning visitors in the same arm, check the split daily, and pause if it fails.
2. **Predeclare the primary metric:** net revenue per assigned visitor, after refunds and including renewals, over 90 days from first exposure. I prefer 90 days to a shorter window such as 60 because it captures more monthly renewals. Guardrails: conversion, plan mix, refunds, cancellations and renewals, and support contacts.
3. **Predeclare the bar.** Growth and finance should agree the smallest gain worth shipping and the largest loss they can tolerate.
4. **Fix size and stopping rule.** Run at least 28 days, longer if sizing requires, with no early stop for success unless a proper sequential method is specified. At the current traffic (about 13,400 visitors a day), 28 days gives roughly 187,000 per arm, enough for 80% power on about a 5% relative conversion lift. Returning visitors may reduce the unique count. Revenue needs its own power calculation from visitor-level variance, which is not supplied, and may require a longer test.
5. **Allow full follow-up.** With 28 days of enrollment and a 90-day window, the final readout comes about four months after launch.
6. **Name mobile in advance** if it matters to the decision.
7. **Consider separating plan order from price** (for example a 2×2 design). The current test cannot say which caused any effect. This needs more traffic or time.

A 90-day window includes no annual renewals and favors upfront annual payments. Write down the assumptions about annual renewal behind any ship decision, and keep tracking these cohorts.

## What would change the recommendation

| Finding | Call |
|---|---|
| Logs show the imbalance is only a reporting error, every visitor's original arm and outcome can be recovered, the true split passes the check, and a valid sequential analysis can account for the early look | **Extend** the current test instead of rerunning, to a preset endpoint with the metrics above. Weaker evidence than a fresh run, since results have been seen and there was a pause. |
| Clean run: healthy split, net revenue per visitor meets the agreed gain, its interval rules out an unacceptable loss, and guardrails hold | **Ship** |
| Clean run: a loss beyond tolerance, a gain worth having is ruled out, or refunds, churn or support costs cancel the gain | **Drop** this version. Consider testing annual-first without the price rise. |
| Clean run: still inconclusive | **Don't ship.** Extend only under a rule set in advance; otherwise keep the current page. |

For shipping I require a worthwhile gain, not merely no unacceptable loss: a price change with unobserved annual renewals carries risk that needs an upside to justify it. If the business ships anyway for strategic reasons, or before the longer readout, treat that as a judgment call about pricing, not something a test has shown to be safe.

**Ask the growth team now:** what caused the uneven split, what were the primary metric and stopping rule, what was the first-purchase plan mix by arm, and what is the interval on revenue per visitor?
