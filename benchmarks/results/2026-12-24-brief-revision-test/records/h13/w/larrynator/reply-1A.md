# Larrynator 1A: independent analysis (Hybrid anchoring)

**Position:** do not report "both met". Recovery time: not met at today's backup size (projected 4 h 45 min against 4 h; January drill 3 h 25 min, not 2 h 30 min). Data loss: met in the drill (8 min against 15 min), with 312 missing orders stated beside it.

## Expanded findings

**L-1 (suggest P0). The reported recovery time measures the wrong interval.**
- [task.md:8, task.md:14, task.md:16-21] -> the target's clock runs from database stop to first customer request served -> the readout measured restore start to database open (09:30-12:00 = 150 min). Contract interval is 09:00-12:25 = 205 min = 3 h 25 min. It omits 30 min before the restore and 25 min of checks (55 min). The drill still passed 240 min, with 35 min to spare, not the 90 min implied.
- Basis Observed. Confidence High.

**L-2 (suggest P0). The January pass no longer holds at the current backup size.**
- [task.md:22-24] -> recovery time must hold for the data that would be restored now -> copy 900 GB / 10 GB/min = 90 min (matches 09:30-11:00); 1,700 / 10 = 170 min. Total 30 + 170 + 60 (replay) + 25 = **285 min = 4 h 45 min**, 45 min over target.
- Break-even: copy <= 240 - 30 - 60 - 25 = 125 min, so full backup <= 1,250 GB at this limit, or copy rate >= 1,700/125 = 13.6 GB/min (zero margin).
- Removing only the 30 min lead gives 255 min; removing only the 25 min checks gives 260 min. Both still fail.
- The team's own narrower interval would give 170 + 60 = 230 min and still appear to pass, so repeating the drill with the same clock would hide the breach.
- Basis Inferred (projection; assumes the 30 min lead, 60 min replay and 25 min checks are unchanged; replay per task.md:24-25, only copy depends on size per task.md:24). Confidence High for the arithmetic, Medium-High for the real duration. Not measured.

**L-3 (suggest P1). A 12-month drill interval with no size trigger lets the breach go undetected.**
- [task.md:11, task.md:22] -> the evidence for a capacity-bound target must be refreshed when the bounding input changes -> the full backup went from 900 to 1,700 GB (+89%) since the January drill, and nothing described recalculates the projection. Follow-up: recompute projected time against current backup size on a short cycle, alert below 1,250 GB with margin, and re-drill after the copy limit or process is fixed, not in 12 months.
- Basis Inferred (no size monitoring is described; its absence is not established). Confidence Medium.

## Compact entries

- **L-4 (P1).** Data loss met in the drill: 09:00 - 08:52 = 8 min <= 15 (task.md:15, 27-28). Observed, High. The readout omits 312 missing orders; the committee should see the count. Whether these were real customer orders, and whether they were re-entered or reconciled, is unknown.
- **L-5 (P2).** Data loss beyond this one instance: with 10 min copies on schedule the gap is about 10 min plus copy transfer time (unknown); one missed or late copy can give up to about 20 min > 15. Whether copy failures are detected is not stated (task.md:27). Inferred, Medium.
- **L-6 (P2).** The 285 min case uses a full day of logs, which is the worst case for a stop near 09:00 (task.md:25). If replay scales linearly with log age (Assumed), total = 225 + 2.5 x (hours since backup) min, so only stops within about 6 h of the backup would meet 240 min. A target must hold for any stop time, so worst case governs.
- **L-7 (P2).** The drill's 30 min before restore start is one sample; the text does not say whether the drill was planned or staffed out of hours (task.md:17-18, 29). A real incident could take longer. Unknown.

## Recommended wording for the report

- **Recovery time:** "Not met for the current database. The January drill took 3 h 25 min from stop to first customer request (target 4 h). With today's 1,700 GB backup, the same process is projected at about 4 h 45 min. This is a calculation, not a tested result."
- **Data loss:** "Met in the January drill: 8 minutes (target 15). 312 orders placed between 08:52 and 09:00 were missing after the restore."

Not relevant to the verdict: restore guide length, storage cost, engineer count as such (task.md:29-31). Cost of a higher copy limit is not given.
