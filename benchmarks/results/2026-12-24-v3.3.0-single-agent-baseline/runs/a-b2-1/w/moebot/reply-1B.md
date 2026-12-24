# Moebot 1B: critique of Larrynator

## Challenges
- **F-01 / LA-1 (long-window boundary):** "The burst is under 1% of a window above 4.8 million requests" is necessary but not enough for a late burst to pass: every other late request, later bursts, and arrivals queued behind the draining backlog share the same 1% allowance. At exactly 4.8 million, the burst alone uses all of it. The window escape should not be read as making undersized consumers acceptable (the 797 req/s model result itself I accept).
- **F-02, F-03 / LA-2 (invariant):** "Each external effect must be neither lost nor repeated" cannot be the acceptance condition where a downstream offers no idempotency or status lookup, given `task.md:14`. The gate needs a stated outcome per downstream (deduplicated, reconciled within a named time by a named owner, or accepted duplicate or loss), otherwise it either never passes or passes on an unstated assumption.
- **F-04 / LA-3 (1.43x bound):** The bound holds only if all of the 70% scales with per-request write cost; fixed background CPU would raise the tolerable multiplier, while lock, log or I/O limits could cut in sooner. Treat 1.43x as an illustration, not a threshold, in any gate (this applies equally to my M-2 "43% more work").
- **F-05 / LA-5 (queue only a late-allowed effect):** If "completed" includes all three effects, moving one behind a queue still has to finish inside 250 ms or else changes the requirement. The option is valid only after a requirement owner says that effect is outside completion; A-1 and my own "smaller alternative" carry the same condition.
- **F-06 / LA-6, F-08 / LA-8, F-07 / LA-7, F-09 / LA-9, F-10 to F-12 / LA-10, LA-11, LA-4:** no material challenge. One addition to F-08: the input does not say the 35/45/60 ms values were measured at 800 req/s, so they may not hold during the burst.

## Registration check (my findings)
- **M-1 → F-01, F-08:** meaning narrowed. F-01 drops the operational failure: under overload a queue converts fast refusal into hidden message age, missed deadlines and caller retries, with **no admission limit or maximum message age defined**. Please restore it in F-01 or register it separately.
- **M-2 → F-04, F-09:** F-04 drops that the one writer serves old and new paths, so dual-running, replay or a projection rebuild can stall live traffic, and rollback is hardest when the writer is saturated. Please restore.
- **M-3 → F-02, F-03:** kept. The conditional retention scale (311,040,000 requests if 120 req/s must be retained for 30 days) is not carried; keep it as detail under F-03.
- **M-4 → F-07, M-5 → F-06/F-11, M-6 → F-05, M-7 → F-12, M-8 → F-10, M-9 → F-14:** kept. I suggested P1 for M-5; I do not object to P0 for adoption.

## New material finding
| Alias | Finding | Basis / confidence | Suggested |
| --- | --- | --- | --- |
| M-10 | The 250 ms p99 covers completed work only, and no success-rate, rejection or deadline-miss limit is given. A design (including A-1 with load shedding) could pass by refusing, timing out or dead-lettering requests during the burst. Any gate needs a completion or goodput criterion counted over offered requests. | Observed omission; Inferred consequence / High | P1 (gate with F-01) |
