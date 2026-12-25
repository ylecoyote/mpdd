# On-call change: recommendation

**Do not adopt the day/night split. It leaves night pages per engineer unchanged, so it misses the aim. Instead, keep the weekly rota and hold the reporting-server disk alert so that it is sent only from 08:00 to 20:00, every day.** Nothing holds the rejection of the split. The alert change needs the two checks below before it is switched on.

## Why

**The split removes no night pages.** Each engineer now has three on-call weeks in 24 and, on average, 15 night pages (120 ÷ 8). Under the split, each would have three day weeks and three night weeks. Those three night weeks still bring about 15 night pages, if pages keep arriving as they have. The aim needs 7.5 or fewer. A shift is half as long, but there are twice as many of them.

**The split also costs more.** On-call weeks per engineer rise from three to six in every 24. Pay is per week whatever the shift length, so it rises from $9,600 to $19,200 per 24 weeks if the rate stays the same. "No new hires" does not mean no new cost.

**One alert causes most night pages, and its fix already waits.** The disk alert sent 78 of the 120 night pages, and all 78 were fixed on the next working day. Holding it overnight would leave 42 night pages, or 5.25 per engineer on average: a 65% cut, if the mix of alerts stays similar.

| Per 24 weeks | Today | Split | Alert held overnight |
|---|---|---|---|
| Average night pages per engineer | 15 | 15 | 5.25 |
| On-call weeks per engineer | 3 | 6 | 3 |
| Team on-call pay | $9,600 | $19,200 | $9,600 |

The delay in sending is at most 12 hours. The fastest a reporting server has ever gone from 80% to full is nine days. That is a past record, not a limit, and the chance of a faster fill is unknown.

The held pages do not disappear. Day pages could rise from 48 to as many as 126, and total pages would not fall. Tell the team this.

## What to do

**Before switching on the alert limit** (setup takes about an hour):

1. **Test the setting.** An alert raised outside the hours must be held and then sent at 08:00. Confirm that only the reporting-server disk alert is limited.
2. **Confirm the clean-up timing.** A named person must own the file deletion, and held alerts must be dealt with well within nine days, including over the longest stretch without a working day.

**What can follow:**

- At 12 weeks, check that there have been no more than 30 night pages in total and that no reporting disk has filled. If a disk has filled, remove the limit and reassess.
- At 24 weeks, count night pages for each engineer. The 5.25 is an average, and the aim is per engineer.
- If the tool and monitoring allow it, add a second disk alert at a higher fill level that pages at any hour.
- Consider scheduled deletion of old files, once there is a rule for which files are safe to delete. It might reduce disk alerts by day and night.
- Watch the time to acknowledge night pages. The average rose from 4 to 7 minutes between the first and last 12 weeks. No cause is given, and the slowest of all pages (12 minutes) was still within the 15-minute limit.

## What would change this

- **The alert cannot safely wait:** for example, a disk can fill within the holding time, or the deletion cannot be relied on. The alert limit would then need rethinking. This would not make the split meet the aim.
- **Night pages change:** if other alerts grow enough to push an engineer above 7.5 night pages in 24 weeks, holding the disk alert is not enough, and those alerts need attention.

## Basis

This rests only on the memo and facts supplied; the arithmetic was checked, but nothing was tested on the paging tool or servers. The most important unknown is whether the next 24 weeks will look like the last, including how fast disks fill. A fuller review record with the detailed findings is available if you want it.
