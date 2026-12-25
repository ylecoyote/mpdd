# Curlytron 1A

Verdict: do not report both targets as met. Recovery time: not met at the current backup size (calculated). Data loss: met in the January drill.

## Expanded findings

**CT-1. Recovery time is not met today. Suggested P0.** Basis: Inferred (arithmetic from Observed inputs). Confidence High under the supplied model. Reachability: any full restore of the latest backup.
- [task.md:19-27] Stage times: 30 min to start, 90 min copy, 60 min replay, 25 min checks. Non-copy total = 115 min.
- [task.md:28-31] Copy = 1,700 GB / 10 GB/min = 170 min. Total = 115 + 170 = 285 min = 4 h 45 min, against 240 min. Over by 45 min.
- Break-even size = (240 - 115) min x 10 GB/min = 1,250 GB. The latest backup is 450 GB above it.
- Assumes the start delay, checks and replay stay at January durations (replay volume is stated unchanged, task.md:32).
- Impact: a "met" report would tell the committee about a January database, not the current one. Report "Not met: projected about 4 h 45 min vs 4 h; not tested at current size".

**CT-2. The readout measures a different interval from the target. Suggested P1.** Basis: Observed. Confidence High.
- [task.md:9, 17, 19-23] 2 h 30 min is 09:30 to 12:00. The defined interval is 09:00 to 12:25 = 3 h 25 min (205 min).
- It omits 30 min before the restore and 25 min of checks (55 min). The drill itself passed with 35 min of margin, not 90.
- Report 3 h 25 min as the January drill result, never 2 h 30 min.

**CT-3. Take the size-dependent copy off the recovery path. Suggested P1.** Basis: Inferred. Proposed, untested.
- [task.md:28-30] Copy is the only size-dependent step. Options:
  - (a) Pre-stage: after each daily full backup, copy it to a restore host. A recovery then starts at log replay: about 30 + 60 + 25 = 115 min, assuming the 30 min start delay remains. Mechanics: the platform team owns a daily staging job; a staged copy counts only when complete and checked; until then keep the previous one and replay its longer log span (a 170 min copy adds about 7 min of replay if replay scales linearly, an assumption); alert on a failed or stale staging. Cost: host and storage, not given; the plan limit must also allow the daily 170 min copy.
  - (b) Raise the plan limit: needs at least 1,700 / 125 = 13.6 GB/min, with zero margin, and rises again with growth.
- Trimming the 55 min of start delay and checks cannot be relied on: it would have to fall to 10 min.
- Principle check: (a) removes size from the critical path instead of postponing the breach; (b) only postpones it. (a) adds a staged-copy state that needs one owner.
- Trade-off: (b) is simpler; (a) lasts longer but costs more to run.

## Compact entries

**CT-4. Data loss: report as met, with the loss stated. Suggested P1.** Observed. [task.md:17, 33-34] 08:52 to 09:00 = 8 min vs 15 min; 312 orders were missing. Report "Met in the January drill: 8 min; 312 orders missing". A 15 min target permits this loss, but the committee should see the number. This target does not depend on backup size.

**CT-5. Data loss result is one sample, not a bound. Suggested P2.** Inferred. [task.md:33] With 10 min copies, the gap at a stop is up to about 10 min plus transfer time when copies succeed. A single failed or late copy can exceed 15 min (two intervals = 20 min). No alert on missed copies is supplied; whether one exists is Unknown.

**CT-6. The 12-month drill interval follows the calendar, but the risk follows size. Suggested P1.** Inferred. [task.md:11, 28-31] Size went from 900 to 1,700 GB between January and now. If growth continued at a similar yearly amount (Assumed), 2,400 GB would make the copy alone 240 min before the next drill in 12 months. Proposed: compute predicted recovery = 115 min + size/10 from every daily backup, alert well before 240 min, and drill again at current size after any fix, not in 12 months. The calculation does not replace a drill.

**CT-7. Replay worst case depends on when the daily backup becomes usable. Suggested P2.** Assumed/Unknown. [task.md:32] If the 09:00 backup takes time to finish, a stop before it finishes needs more than one day of logs replayed, so more than 60 min. This only worsens CT-1. The completion time is not given.

## Not material
Team size, guide length and storage cost (task.md:35-37) do not bear on either target.
