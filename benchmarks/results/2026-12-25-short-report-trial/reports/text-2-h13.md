**Do not report both targets as met. Report recovery time as not met at the current backup size (a projection, not yet tested), because the same process would take about 4 hours 45 minutes against a 4-hour target. Report data loss as met in the January drill (8 minutes against 15), and state that 312 orders were missing.** The report can go this week once it is reworded and the missing orders are explained or marked as not established.

## Why

**1. The 2 hours 30 minutes measures the wrong interval.** It runs from restore start (09:30) to database open (12:00). The target runs from the database stopping (09:00) to the first customer request served (12:25). That was 3 hours 25 minutes, so the January drill did meet 4 hours.

**2. The January result does not carry over to today's backup.** The drill copied 900 GB; the latest full backup is 1,700 GB, and the copy is capped at 10 GB a minute.

| Step | January drill (measured) | Current size (calculated) |
|---|---|---|
| Stop to restore start | 30 min | 30 min |
| Copy full backup | 90 min | 170 min |
| Replay one day of logs | 60 min | 60 min |
| Checks to first request served | 25 min | 25 min |
| **Total (target 240 min)** | **205 min** | **285 min** |

The projection assumes the other three steps take as long as in the drill, and applies to a stop needing a full day of logs, as at 09:00. With those steps unchanged, the limit is passed above 1,250 GB. The readout's own interval would read 230 minutes at current size and still appear to pass.

**3. The data loss result leaves out its business effect.** The last off-site log copy was at 08:52 and the database stopped at 09:00. The 312 orders placed in between were missing. The facts do not say whether they were real or test orders, or whether they were recovered or reconciled.

**Suggested wording for the committee:**

> **Recovery time (database stop to first customer request served; target 4 hours): not met at current size.** January drill with a 900 GB backup: 3 hours 25 minutes. Projected for the current 1,700 GB backup: 4 hours 45 minutes. This is calculated, not tested, and assumes a full day of log replay and the same start delay, replay time and check time as in January.
>
> **Data loss (target 15 minutes): met in the January drill, at 8 minutes.** 312 orders placed in those 8 minutes were missing after the restore. [Real or test, and reconciled or not; otherwise "not established".]

## What to do

**Before the report goes to the committee**
- Use the wording above, and do not present 2 hours 30 minutes as the recovery time.
- Ask the platform lead whether the 312 orders were real and whether they have been reconciled, and put the answer, or "not established", in the report.

**Before recovery time can be reported as met**
- Have the platform lead, or whoever holds the budget, record a remedy, an owner, a date and the safety margin required below 4 hours. Neither option below can be chosen on these facts:
  - *Faster copy:* needs at least 13.6 GB a minute just to reach 4 hours at 1,700 GB, more with a margin, and growth will use it up again. Ask the storage provider for its maximum rate and price.
  - *Backup copied in advance to a restore host:* could take the copy out of the recovery path. First confirm that logs can be replayed directly onto it, the host survives a production failure, and the plan and cost allow it.
- Instead of waiting 12 months, drill the remedy with a backup at least as large as the latest one, timed from database stop to first customer request, with checks passing. Run it once with the longest log replay the daily cycle can require (a stop just before the newest backup is usable), and once more that way unannounced and outside working hours. Both must finish within 4 hours less the margin. Agree beforehand how live orders are protected.
- If the advance copy is chosen, also drill the loss of the restore host and an incomplete latest copy, to the same limit. The first of these may fail if it forces a full copy at today's rate.
- Name an owner to recalculate recovery time from each daily backup using the drilled step times, and show that an alert fires before the margin is used up. A projection can warn of a breach but cannot show the target is met.

**Before claiming the data loss target holds generally**
- Check, for example over 30 days of records, that the newest complete off-site log data was never more than 15 minutes old. Block one copy in a test and confirm an alert fires before that age reaches 15 minutes. A copy every 10 minutes leaves at most 5 minutes for transfer, and one failed copy can break the limit.

**Can follow later**
- Shorten the 30-minute start delay and 25-minute checks for extra margin. This alone is an unlikely fix: their 55 minutes would have to fall to 10.

## What would change this

- A timed drill at current size, run as above, finishing within 4 hours less the margin would support "met".
- A faster copy rate already in place, or evidence that the latest backup size or a drill step is wrong, would change the 4 hours 45 minutes.
- Evidence that log copies have been late or failing beyond 15 minutes would weaken the data loss statement to the January drill alone, with that exposure reported beside it.

## Basis

This rests only on reading the supplied readout and facts and checking the arithmetic; nothing was run or tested. The largest unknown for this week's report is what happened to the 312 orders, and for recovery time it is how long a restore at current size really takes. A fuller review record with the detailed findings is available if you want it.
