**Move to 50% this Thursday as planned, provided the failure alert is first shown to page the on-call engineer. It has never been tested, so a failing new path could go unnoticed and the rollback would start late. Until it passes, stay at 5%.**

## Why

- **The alert is the gap.** It has not fired, and nobody has tested that it does. Seven quiet days look the same whether the new path is healthy or the alert is broken. At 50%, the new path would take about 89 requests a second on average, or about 320,000 an hour, against about 9 a second now. These are requests exposed, not requests that would fail, and they assume total traffic stays as it was; peak rates are not given. The fix is a test before Thursday, set out below.
- **The rest supports the move.** At 5%, the new path had fewer failed requests (0.02% against 0.03%) and a faster 95th percentile load time (180 ms against 410 ms). Rollback was rehearsed and took under 4 minutes, the old path keeps full capacity, and every shift for two weeks is staffed by people who have done the rollback. These limit the harm once a problem is noticed. They do not show how the new path behaves at 50%.
- **Do not switch to 10%, 25%, 50% over three weekly steps.** The proposal names no failure that the extra stages would catch and that a rollback would not contain. It reaches 50% two weeks later, at about the end of the stated staffing period, and does not test the alert.

## What to do

**Before moving to 50% on Thursday**

1. **Test the alert from end to end.** Create a difference in failure rates at the data the alert reads, without harming real users. It passes when the real comparison trips at its normal threshold, the on-call engineer confirms receiving the page within a time stated beforehand (10 minutes, two alert cycles, is a suggestion), and any temporary change is undone. If you can only lower the threshold, that shows that paging works but not that the real rule trips; someone must then separately confirm the normal threshold.
2. **Confirm the threshold is useful.** Write it down and agree that it trips at a failure level at which the team would want to roll back, including at 50% traffic.
3. **Record what the test does not cover.** Find out whether failed requests are counted at the servers or by what clients receive. If at the servers, some failures to reach the network may be invisible to the alert. State this and any other part the test skipped.

If the alert fails the test, fix it, retest and move once it passes. Going ahead instead with a person watching both failure rates is weaker and does not give you a working alert. It should happen only if the release owner accepts that risk in writing, naming the watcher, how often they check (at least every 5 minutes), the difference that triggers rollback, and that the watch lasts until the alert has been shown to page.

**What can follow (not blocking)**

- Watch 95th percentile load time by hand during the move; the alert compares failure rates only.
- Check content and content type for images uploaded since the day 5 comparison. That comparison of all 3.2 million images found no differences, but no check of later uploads is reported, and the alert may not count a wrong content type as a failure.

## What would change this

- A known limit on the new path or in the network contract that would be reached between 5% and 50% would justify an intermediate step. None is given, and none has been ruled out.
- An alert that cannot be made to work by Thursday would move the date.

## Basis

This rests only on the supplied facts, which were read; nothing was run or tested, and no other system or data was examined. The most important unknowns are whether the alert works and how the new path behaves at higher load. A fuller review record with the detailed findings is available if you want it.
