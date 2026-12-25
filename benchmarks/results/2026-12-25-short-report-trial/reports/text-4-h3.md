**Move to 50% this Thursday as planned, but only after the failure alert has been shown to page the on-call engineer. Until it has, a fault at 50% could go unnoticed and the rollback would start late. Skip the 10%, 25%, 50% ladder.**

## Why

1. **The alert is the gap that holds the move.** It has not fired, and nobody has tested that it can. Seven quiet days fit both a healthy path and a broken alert. At 50%, the new path would average about 89 requests a second, against about 9 now, or roughly 320,000 requests exposed for each hour a fault goes unnoticed (weekly averages; peaks are unknown). The fix is the test below.

2. **The other supplied facts support moving.** At 5%, the new path had fewer failed requests (0.02% against 0.03%) and a faster 95th percentile load time (180 ms against 410 ms). Rollback took under 4 minutes in a rehearsal, the old path keeps full capacity, and every shift is staffed with people who have done the rollback. The strongest point against: nothing shows how the new path behaves at about ten times its current volume, and these 5% results do not predict it.

3. **The slower ladder does not address the gap.** It names no failure that a week at 10% or 25% would reveal and rollback would not contain. It does not test the alert. It reaches 50% two weeks after Thursday, at the end of the two weeks for which staffing is stated.

## What to do

### Before Thursday's move to 50%

1. **Prove the alert.** Create a difference in failure rates without harming real users, feeding it in where the alert's comparison reads its data. It passes when:
   - the alert trips at its real production threshold;
   - the on-call engineer confirms receiving the page within a delay stated before the test (suggested, not an established standard: 10 minutes);
   - the team confirms that threshold is one at which they would want to roll back, including at 50% volume;
   - any temporary change is restored, and any part of the chain the test did not exercise is written down.

   If only a lowered threshold is possible, it is partial evidence: also check the real threshold and have the team explicitly accept it.

2. **Find out where failed requests are counted.** This decides where to feed in the test. If only the servers count them, failures that users see but never reach a server could be missing from both the 0.02% and the alert. That is a possibility to check, not a known defect. Record whatever the alert cannot see.

**If the alert does not pass:** stay at 5%, fix it, retest, and move when it passes. Going ahead on a manual watch would not meet the condition. It would need the release owner's written acceptance of the risk, a named watcher comparing both failure rates at least every 5 minutes, a written difference that triggers rollback, and the watch continuing until the alert is shown to page.

### During and after the move (does not block it)

- Watch 95th percentile load time by hand. The alert compares failure rates only, so it is not shown to catch a slowdown or a wrong content type.
- Compare content and content type for images uploaded since the day 5 comparison. That comparison of all 3.2 million images found no differences, but no check of later uploads is supplied.
- Confirm that 24 hours is an enforced maximum for a deleted image staying visible. As stated, it is within the 48-hour rule.

## What would change this

- **A known limit between 5% and 50%,** such as a delivery network quota or a limit on how much the new path can fetch from your servers: add a step aimed at testing that limit before 50%.
- **An alert that cannot be made to work by Thursday:** the date slips.
- **Wrong content or content types on recent uploads:** reopen the upload fix before increasing traffic.

## Basis

This review used only the facts in the request; nothing was run or tested. The main unknown is behaviour at higher and peak volume, which the alert and rollback would help contain but which has not been tested. I can provide the full review record if you want it.
