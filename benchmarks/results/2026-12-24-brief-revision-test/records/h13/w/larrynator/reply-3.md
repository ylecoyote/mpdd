# Larrynator 3: invariants and patch delta (Proposed; nothing executed)

```diff
- Result: both recovery targets are met for the production database.
- Recovery time: 2 hours 30 minutes, from the start of the restore to the database opening. The target is 4 hours.
- Data loss: 8 minutes. The target is 15 minutes.
+ Recovery time (database stop to first customer request; target 4 h): NOT MET at current size.
+   January drill, 900 GB: 3 h 25 min. Projected, 1,700 GB: 4 h 45 min (calculated, not tested).
+ Data loss (target 15 min): MET IN THE JANUARY DRILL: 8 minutes; 312 orders were missing.
```

- **Recovery invariant:** `T = t_first_request - t_stop <= 240 min`, at current full-backup size S (GB), rate R (GB/min) and the longest log replay P of the daily cycle. Projection: `T = D + S/R + P + C`; January values D = 30 (stop to restore start), P = 60 (one day of logs), C = 25 min, so `S/R <= 125` (1,250 GB at R = 10; R >= 13.6 at 1,700 GB). Restore-start-to-open time never counts as T.
- **Data-loss invariant:** `L = t_stop - time of the oldest write missing after restore <= 15 min`, with missing writes counted and listed. With copy interval 10 min and transfer time d, successful copies bound L by `10 + d`, so `d <= 5 min` is required; one failed copy can break it. d is not supplied.
- **Verdict states (proposed; `<= limit` counts as met):** `Met` only for a timed drill at current size and process; `Not met` for a measured or projected exceedance, labelled which; `Not demonstrated` otherwise. A projection under 240 min never yields `Met`.

**Anchor correction (my 1B was wrong; Moebot is right):** task.md reported results 8-9, next step 10, targets 14, times 15-20, sizes 21, rate 22, serial steps 23, daily backup and replay 24, log copies 25, orders 26, engineers 27, guide 28, cost 29. My 1A cites from 16 upward also need checking against this list. No values change.

No new material finding.
