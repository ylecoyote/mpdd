# Moebot, Phase 1A (artifact: task.md as supplied; Hybrid anchoring)

Lean: do not report "both targets met". Recovery time: report as NOT met for production at its current size. Data loss: report as met in the drill, with the 312 missing orders stated.

## Expanded findings

**M-1 (suggest P0). Recovery time would miss the target at current size.** [task.md:14, 16-23] -> Observed inputs: latest full backup 1,700 GB, limit 10 GB/min, steps serial, only the copy scales with size, production has the same plan. Inferred projection:
- stop to restore start 30 min (09:00-09:30)
- copy 1,700 GB / 10 GB/min = 170 min
- log replay 60 min (11:00-12:00)
- checks to first request 25 min (12:00-12:25)
- total 285 min = 4 h 45 min against 240 min: 45 min over.

-> A real failure now means an outage beyond the target while the audit committee holds a "met" statement. Break-even: 240 - 115 = 125 min of copy = 1,250 GB; the latest backup is 450 GB above it. The model reproduces the drill (900/10 = 90 min, 09:30-11:00). Confidence High, on the assumption that the 30 min and 25 min steps recur. Not executed at 1,700 GB, so say "projected", not "measured".

**M-2 (suggest P0). The 2 h 30 min figure is measured on the wrong interval.** [task.md:8 vs 14, 16-20] -> It runs from restore start to database open (09:30-12:00). The target runs from database stop to first customer request (09:00-12:25) = 3 h 25 min. It omits 55 min (30 + 25). The reported margin is 90 min; the drill's true margin is 35 min. -> The committee gets a number that does not measure the stated target, and the same method in the next drill could show "met" for a real breach (any true time up to 4 h 55 min with these 55 min excluded). Observed, High.

**M-3 (suggest P1). "Data loss met" holds for the drill, but 8 minutes alone hides the business effect.** [task.md:9, 14, 25-26] -> 09:00 - 08:52 = 8 min <= 15 min, so the drill result stands. 312 orders are missing (about 39 per minute, averaged over that window). -> A committee told only "met" may not know that a result inside target loses orders; at that rate, which is assumed to hold and may not, 15 min would be about 585 orders. The supplied text does not say whether these were real customer orders, or whether they were recovered or re-entered. Ask before sending: if real and unreconciled, that is an open customer matter separate from the target. Observed (count); Inferred (rate).

## Compact additional findings
- **M-4 (P1). No control on size growth; 12 months is too long.** [task.md:10, 21, 23] Backup went 900 -> 1,700 GB (+89%) since January and nothing flags the crossing of 1,250 GB. Re-drill at current size after a fix, and recompute on size change, not only yearly. Inferred.
- **M-5 (P1). The fix needs a decision, with an owner and a date.** [task.md:22-23] With other steps fixed, copy must run at >= 1,700 / 125 = 13.6 GB/min, with zero headroom for growth; or the non-copy steps (115 min) must shrink. Plan price and availability of a faster rate are not supplied; the $410/month (task.md:29) is storage cost and does not answer it. Inferred.
- **M-6 (P2). Replay time may be longer than 60 min in a bad case.** [task.md:24] The backup is "taken at 09:00"; how long until it is usable is not supplied. A stop shortly after 09:00, before today's backup is usable, would need yesterday's backup plus more than one day of logs. Assumed, Low; would only make M-1 worse.
- **M-7 (P2). Data loss bound is not shown for all stop times.** [task.md:25] A 10-minute copy cycle gives under 15 min only if each off-site copy completes, within 5 min of its cut, every time. One drill sample (8 min) does not show that; copy duration, failure alerting are not supplied. Say "met in the drill", not "always met". Inferred, Medium.
- **M-8 (P2). Drill conditions for the 30 min start and 25 min checks are not stated** [task.md:16-17, 19-20] A planned drill with three engineers ready (task.md:27) may start faster than an unplanned night-time failure. Assumed, Low.

## Proposed wording to report
- Recovery time (target 4 h): "Not met at current database size. January drill: 3 h 25 min with a 900 GB backup. Projected for the current 1,700 GB backup: about 4 h 45 min (not tested)."
- Data loss (target 15 min): "Met in the January drill: 8 minutes. 312 orders placed in that window were missing after the restore."

## Coverage (focused)
Inspected: task.md lines 1-31, all. Skipped: nothing executed, no outside facts. Treated as not decision-bearing: guide length (task.md:28), storage cost (task.md:29).
