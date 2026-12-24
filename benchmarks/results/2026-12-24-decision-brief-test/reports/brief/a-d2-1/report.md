# Pricing page experiment: ship, extend, rerun or drop?

# Part 1: Decision brief

## Recommendation

**Rerun. Do not ship the new page now, and do not drop it.** First find out why the two groups came out unequal, then run a new test with its money measure, loss limit and length fixed in advance. Neither the growth lead's nor the finance lead's position is supported by this summary.

## Why

1. **The groups do not match the intended 50/50 split.** Control recorded 61,200 visitors and the new page 59,300. Chance does not explain a gap that size (about 4 in 100 million). The cause is unknown. If the new page loses some visitors before they are counted, conversion, revenue and segment results can all be skewed, in either direction. As an illustration only: if about 1,900 non-buyers went missing from the new-page group, the conversion lift would fall from 7.1% to about 3.8%, which would not be statistically significant.
2. **The test stopped early because it looked significant.** It ran 9 of 28 planned days. Checking and stopping like this produces false wins more often than the reported p = 0.03 suggests. With 12 metrics and 6 segments and no stated main measure, the mobile result (+9%) is only a lead to explore.
3. **The money question has not been measured.** Revenue counts a whole year's payment for annual buyers but only the first month for monthly buyers, and no renewals or refunds were seen. An 8% monthly price rise could lose money through cancellations that nobody has observed yet.
4. **The revenue dip does not show harm either.** The −1.7% per visitor has an uncertainty of at least about ±6%, so it shows neither damage nor safety.
5. **One odd signal needs explaining.** First-purchase revenue per buyer fell about 8% (from about $133 to $122, derived from the readout), despite the higher monthly price and the annual plan shown first. Possible causes are a shift to monthly or cheaper plans, a changed annual price or discount, or the unequal groups. This is inferred; the summary cannot tell them apart.

## What to do

All of these are proposals; none has been carried out. Steps 1 to 6 must be done before shipping.

1. **First: check the existing logs and what is being served now** (the log check is assumed to take about a day). Compare who was assigned to each page with who was recorded, by day, device and browser. Confirm what visitors have seen since day 9; if the new price is still live, it is reaching buyers without a decision. If there are no assignment logs, stop investigating and treat the old result as unusable.
2. **Agree the rules before launching anything.**
   - *Main measure:* revenue per visitor assigned to each page over 12 monthly billing periods, net of refunds, counting non-buyers as zero. It leaves out the renewal of annual plans at month 12.
   - *Loss limit:* finance states how much revenue loss per visitor, as a percentage of control, is tolerable. Allowing any tolerance means a page that loses slightly less than that could be shipped; if that is unacceptable, require proof of a gain.
   - *Longest wait:* how long the business will wait for an answer.
   - *Guardrails:* limits for refunds, support contacts and second-month retention.
   - *Scope:* if anyone would ship the price rise or the annual-first layout alone, test them separately. Otherwise test them together.
3. **Size the test from the loss limit, not from habit.** At current traffic, a 5% limit needs at least about 28 days of new visitors plus 30 or more days to see the first monthly renewal, so about two months. A 3% limit needs at least about 80 days of new visitors before that follow-up. These are optimistic minimums. If the need exceeds the longest wait, say the test cannot decide; do not loosen the limit after seeing data.
4. **Fix and prove the measurement.** Record each visitor's assignment on the server before the page loads and analyze everyone assigned. Make sure billing, refunds and renewals can be linked to that record; nothing shows they can today. Give each page its own price identifier. Run the pre-launch device and browser tests (details in the record). Feed the checks a deliberately broken data set and confirm they fail.
5. **Run the new test on the real new page.** Check the split at days 2 and 7 and at the end of enrollment. A test showing both groups the same page is not enough. If the check fails, stop enrolling, fix, and restart from zero. Run whole weeks for the planned length, or use an early-stopping rule declared in advance.
6. **Decide by the agreed rule, and plan the release.**
   - Ship only if the measure stays within the loss limit even under a pessimistic assumption about later cancellations, and guardrails pass.
   - Drop if it breaches the limit even under an optimistic assumption, or a guardrail fails.
   - Otherwise keep the current page and price.
   - Before any release, name who can roll it back, say how existing subscribers and new buyers at the new price are treated, and decide whether to hold back a comparison group.

Lower-priority follow-ups are left to the record: three items on ongoing monitoring, later renewals and cross-device tracking.

## What would change this

- **Extend instead of rerun:** the logs exist, link to purchases, show that the gap is a counting fault unrelated to who buys, and show what was served since day 9. The extension would still need an analysis that allows for the early look, plus renewal follow-up.
- **Ship:** a clean new test meets the ship rule above.
- **Drop:** a clean new test breaches the loss limit or a guardrail. Dropping is also reasonable if the business will not run a valid test and does not need the price change for other reasons. If the two changes were tested separately, only the failing one need be dropped.

## How far to trust this

Only the written summary was examined. No data, logs, code or live page was read or run, and the calculations were done by hand. "Do not ship or drop on this evidence" rests on facts stated in the summary. The cause of the unequal groups, the reason for lower revenue per buyer and the effect on cancellations are all unknown. The loss limit, test length and later cancellation assumptions are business choices or estimates. Even a good new test will observe only the first monthly renewal; finance has to accept the risk in later months explicitly. The reviewers all favored a rerun, but they were probably versions of the same model, so their agreement is weak confirmation.

*The findings, test conditions and disagreements are in the review record below.*

---
