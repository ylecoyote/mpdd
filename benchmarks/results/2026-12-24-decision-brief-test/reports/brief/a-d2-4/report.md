# New pricing page: decision brief

## Recommendation

**Rerun the test. Do not ship now, and do not record the change as harmful and drop it.** Keep the current page for all visitors outside the new test. Start the rerun only after the cause of the uneven visitor split is found and fixed.

## Why

1. **The two groups may not be comparable.** A 50/50 split should give about 60,250 visitors each. You recorded 61,200 and 59,300, a gap far too large to be chance. The cause is unknown, so the bias could run either way. As an illustration only: if the new-page group is missing 1,900 visitors relative to the current-page group and none of them would have bought, the conversion lift falls from +7.1% to about +3.8% and is no longer statistically significant.
2. **The test was stopped because it looked significant.** Stopping at day 9 of a planned 28 for that reason makes false wins more likely. The reported p = 0.03 cannot be taken at face value.
3. **The revenue figure cannot show what the change is worth.** An annual buyer pays once and a monthly buyer pays every 30 days, and no renewals were observed. Revenue per first-time buyer works out to about $132.90 on the current page and $122.00 on the new one (-8.2%, no interval), despite the price rise. The cause is unknown. The -1.7% in revenue per visitor, "not significant" with no interval, shows neither harm nor safety.

So the growth case is not supported by this readout, and neither is the finance case.

**Why not just extend?** Adding days keeps the unexplained split and the stop-on-a-good-result problem in the data.

## What to do

These are proposed steps. None has been carried out.

**Before the rerun starts**

1. **First step: find the cause of the split.** Count visitors by group both when they are assigned and when the page is shown, with the real new page being served, overall and for mobile and non-mobile. A test that shows the same page to both groups is not enough, because it can miss a fault in the new page.
2. **Check that each page shows, charges and records its own price**, for both plans, and that a returning visitor stays in the same group. Proposed bar: all 120 test checkouts match and all 60 return visits keep their group. Compare the old test's revenue with billing records (proposed tolerance 0.5% per group, or explain the gap), and check plan mix at first purchase if it was recorded. Decide how to treat existing subscribers and people who saw the earlier test, the same way for both groups.
3. **Write down the decision rule.**
   - The one deciding measure: revenue per assigned visitor over 12 months (days 0 to 359), net of refunds.
   - The margin: how much loss you can tolerate, or how much gain you require. The owner must set this; the readout gives none.
   - The range of assumptions about how long monthly buyers keep paying, set separately for each page.
   - The two review dates, a stricter confidence level for each (proposed: 97.5% intervals) so that looking twice does not repeat the early-stopping mistake, and a final stop date.
   - Limits for refunds and support contacts, the refund window, and the alert level for an uneven split.
   - How many days after a first visit a purchase still counts, the same for both pages.
   - Segments, including mobile, are exploratory only.
4. **Test the revenue calculation and size the test.** A made-up case where buyers only switch from monthly to annual, at equal yearly value, must show no difference. Then use revenue variability from your billing history to set the number of visitors (proposed: 80% chance of reaching a clear answer). Run at least 28 days. That covers conversion, but may not be enough for revenue: with assumed variability, 28 days only supports a tolerated loss of roughly 6% to 7%, before allowing for the two reviews or uncertainty about renewals.

**Run and decide**

5. **Enroll, then wait.** Watch the split and the guardrails daily. After enrollment closes, show new visitors the current page. With 28 days of enrollment and same-visit purchases, review at about day 63 and, if unresolved, about day 93.
6. **At each review:**
   - If the split check fails, discard the results and fix it.
   - If a refund or support limit is breached, drop (at any time).
   - **Ship** only if the new page clears your margin under every assumption, the refund window has closed (or a reserve set in advance covers it), and a named person owns rollback with a written rule for what existing buyers keep.
   - **Drop** if it falls below the margin under every assumption.
   - Otherwise wait for the second review. If still unclear, keep the current page and record "not established", not "harmful".

The cost of this route is time: about two to three months from a clean start, with any real gain delayed.

Five lower-priority items are left to the record: follow-ups on the old test's buyers, plan switching, separating layout from price, novelty effects and a mobile-specific test.

## What would change this

- **Toward using the existing data instead of rerunning:** logs show the split gap is a counting or filtering artifact that can be corrected the same way in both groups, and a valid correction for early stopping is applied. The 12-month value question would still need follow-up.
- **Toward a faster decision:** the business states that short-term cash, not 12-month value, is the goal. That changes the deciding measure, not the split problem.
- **Toward not shipping without a rerun:** the business will not pay for a valid test or cannot wait. Keep the current page, and call it a business choice, not a test result.
- **Toward ship or drop:** only a valid rerun meeting the conditions in step 6.

## How far to trust this

This review read only your summary. No raw data, logs, code or billing records were inspected, and no check was run; the figures are hand calculations from rounded numbers. The split problem and the early stop are solid. The cause of either group's numbers, the effect on long-term value and any harm from refunds or support load are unknown. The rerun design is untested and depends on inputs not supplied: prices, renewal history, revenue variability, refund window and your margin. All three reviewers recommended a rerun, but they may share the same blind spots, and the last additions to the design were not cross-checked between them.

The supporting record follows.

---
