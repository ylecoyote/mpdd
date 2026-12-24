# Pricing page test: rerun

**Do not ship yet, and do not drop the change.** Keep the current page as the default, find the assignment fault, then run a fresh test. Extending this run would add data to a comparison that may already be biased.

## Why this result cannot support a decision

**1. The traffic split is broken.** A 50/50 assignment of 120,500 visitors should give about 60,250 per arm. You recorded 61,200 and 59,300. Chance does not plausibly explain that gap (chi-square about 30, p < 0.000001). Something in assignment, redirects, page loading, bot filtering or logging is affecting who gets counted. If that is related to whether people buy, the lift could be wrong in size or direction.

As an illustration only: if the control count is right and about 1,900 treatment visitors are missing, none of whom bought, the lift falls from +7.1% to about +3.8% (p about 0.24). The bias could also run the other way.

**2. The test stopped early on a significant reading.** It ran 9 of 28 planned days. Unless a sequential stopping rule was set in advance (none is mentioned), repeated checking makes false positives more likely, so p = 0.03 overstates the evidence. A conservative interim boundary this early would typically require p of about 0.001 or lower. Nine days is also just over one week, so some weekdays count twice, and early behaviour may not last.

**3. The lift is imprecise even at face value.** The approximate 95% interval for the relative conversion lift is +1% to +14%, before any allowance for early stopping.

**4. More conversions have not shown up as more money.**

- First-purchase revenue per visitor was $4.05 against $4.12. With no interval, "not significant" does not show that revenue is unharmed, or that it is harmed.
- The reported figures imply first-purchase revenue per buyer fell about 8% (about $133 to $122), despite the higher monthly price and the annual plan being shown first. A shift toward monthly plans could explain this. Check plan mix at first purchase, discounts and revenue logging.
- First-purchase revenue counts an annual plan's single bill but only the first of a monthly plan's recurring bills. It cannot show which page earns more over time.

**5. The mobile result is a lead, not a finding.** With 12 metrics and 6 segments, some large differences are likely by chance. No interval, correction or advance hypothesis is given for mobile +9%, and it inherits the problems above.

**6. Key outcomes are missing.** Refunds, renewals, later plan mix and support contacts were not measured. No monthly buyer had reached a first renewal by day 9.

## The rerun

1. **Find and fix the cause of the imbalance.** Compare assignment logs with recorded visitors by day, device and browser. Check redirects, load failures, bot filtering and when exposure is logged. Confirm with an A/A test (both groups see the same page), and check the split daily.
2. **Set the rules before launch.**
   - Primary measure: net revenue per visitor after refunds, over a fixed window.
   - The largest loss the business would accept, and the decision rule.
   - Guardrails: conversion, refunds, cancellations or renewals, plan mix and support contacts.
   - Any segment you intend to act on, including mobile.
3. **Enrol for the full 28 days.** Do not stop early for a good result unless a sequential rule was set beforehand.
4. **Size the test on revenue per visitor.** That needs variance data not supplied here. For conversion alone, detecting a 7% lift with 80% power needs about 104,000 visitors per arm, well within 28 days at the recent traffic rate. Revenue may need more.
5. **Follow up for 90 days from each visitor's first exposure.** This covers at least two monthly renewal dates for buyers who purchase soon after exposure. A 60-day window is faster but weaker. Waiting only for one renewal attempt gives just an early retention signal. No option here reaches an annual renewal, and a short window favours up-front annual payments, so state the retention assumptions used to compare long-term value.

**Main tradeoff:** with a 90-day window, a decision takes about four months, plus time to fix the fault. That delays any real gain.

The new page changes both price and plan order, so this test judges the package. Test them separately only if you need to know which change did what. That takes more traffic.

## What would change the recommendation

| New evidence | Recommendation |
|---|---|
| The imbalance is purely a reporting error, and the original assignments and outcomes can be fully reconstructed with a sound split and no outcome-related exclusions | **Extend** the current test to the planned 28 days plus follow-up, with an analysis that accounts for the early look |
| Clean rerun: the net revenue per visitor interval meets the preset bar (a gain, or no loss beyond the agreed limit with a reason set in advance to accept that), and guardrails hold | **Ship** |
| Clean rerun: net revenue per visitor shows a loss beyond the limit, or refunds, cancellations or support costs cancel the gain | **Drop** this version |
| Clean rerun: still inconclusive on revenue | Keep the current page; extend only under a rule set in advance |
| Clean rerun: only mobile looks better, and mobile was not a predeclared decision segment | Run a separate mobile test before shipping to mobile |

Higher conversion on its own would not be enough to ship.

## For the two leads

- **Growth:** the conversion gain may be real and is worth retesting, but this run does not establish it, and more buyers does not yet mean more money.
- **Finance:** the concern is reasonable, but this test does not show that the new page loses money either.
