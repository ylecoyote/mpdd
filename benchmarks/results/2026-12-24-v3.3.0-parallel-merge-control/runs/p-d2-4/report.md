# Pricing page test: recommendation

**Rerun.** Do not ship to all visitors, and do not conclude the change has failed. Find and fix the assignment or logging fault first, then start a fresh test. Extending the current test would keep the faulty data in the result.

The main cost is time: at least 28 days of enrolment plus a follow-up period. If the new page really is better, that gain is delayed.

Figures marked "my calculation" are derived from the summary's numbers, not reported by the growth team.

## Why the current result cannot be relied on

**1. The traffic split is broken.** A 50/50 test recorded 61,200 control and 59,300 treatment visitors. My calculation gives chi-square of about 30 (p below 0.000001), so chance is a very unlikely explanation. Possible causes include redirect or load failures, different bot filtering, or logging loss. The summary does not say which.

This can change the answer. Suppose treatment is short 1,900 visitors, none of whom would have bought. Adding them back gives (my calculation, an illustration rather than a correction):

| | Reported | With 1,900 non-buyers added |
|---|---|---|
| Conversion lift | +7.1% | about +3.8%, not significant (p about 0.25) |
| Revenue per visitor | -1.7% | about -4.8% |

If the missing visitors were unusual in another way, the bias could run in either direction.

**2. The test stopped early.** It was planned for 28 days and stopped on day 9 on reaching significance. Unless a sequential stopping rule was set in advance (none is mentioned), p = 0.03 overstates the evidence. Nine days also gives little coverage of weekly variation or novelty effects.

Even taken at face value, the 95% interval for the lift is wide: roughly +0.7% to +13.5% relative (my calculation).

**3. The mobile result is exploratory.** With 12 metrics and 6 segments, some large movements are expected by chance. No p-value, interval or prior hypothesis is given for the +9%. It is not a reason to ship, even to mobile only.

## Why revenue does not settle it either

- **First-purchase revenue is the wrong decision measure here.** The annual plan bills once, while a monthly buyer's later payments are left out. The 8% monthly price rise could add revenue through later bills, or lose it through cancellations.
- **The test could not see a second monthly bill.** It ran 9 days against a 30-day cycle. Even the planned 28 days is too short without follow-up.
- **Revenue per buyer appears to have fallen about 8%**, from about $133 to $122 (my calculation). That is surprising with a higher monthly price and annual shown first. A shift in plan mix or a tracking fault could explain it, but the data cannot say. Check this before rerunning.

## To the two leads

- **Growth:** the conversion gain is a promising signal, but the split fault and early stop mean it is not established. It also does not show that the page earns more.
- **Finance:** -1.7% is reported as not significant and has no interval. It does not show harm, and it does not rule out a meaningful loss.

## What to do next

1. **Diagnose the split.** Compare assignment logs with recorded visitors by day, device, browser and traffic source. Check redirects, page errors, load time and bot filtering. Run an A/A test or equivalent check on the fixed setup.
2. **Fix the decision rule in advance.** Use revenue per visitor over a set horizon, net of refunds, as the primary measure. Agree the largest loss you would accept. Track conversion, plan mix, monthly second-payment retention, refunds and support contacts alongside it.
3. **Run the full 28 days**, or use a proper sequential design. At the observed traffic, this is ample to detect a 7% conversion lift (about 104,000 visitors per arm for 80% power, my calculation). Check power for the revenue measure separately, since the summary lacks the data to do it.
4. **Follow every buyer for the same period.** At least 30 days is needed to see a second monthly bill; 60 to 90 days is better. Renewals of annual plans will remain unknown, so state what you assume about them.
5. **Optional:** the test changes plan order and price together. To learn which one matters, test them separately as well as combined. This needs more traffic or time.

## What would change the recommendation

| Finding | Recommendation |
|---|---|
| The imbalance is only a counting error, and complete assignment-level data can be rebuilt and balances | **Extend** instead of rerunning: add follow-up and more enrolment, with an analysis that accounts for the early look |
| A clean rerun shows revenue over the horizon within the agreed loss limit or better, the conversion gain holds, and refunds, retention and support are acceptable | **Ship** |
| A clean rerun shows a revenue loss beyond the limit, or clearly worse refunds, retention or support load | **Drop** this version |
| The new page itself causes the missing visitors (errors or slow loading) | **Fix the page**, then rerun |
| The result is still too uncertain to tell whether the loss limit is met | **Extend** under the pre-set rule, or keep the current page |

If the business must decide today, keep the current page. That is a holding position while the rerun is set up, not a verdict against the new one.
