# Larrynator, Iteration 3 (delta only; all Proposed, not executed)

No disagreement with rulings 1-9. The orchestrator's addition holds only if queueing can be switched on before the filter runs; the facts say events queue "during the load", so that is Assumed.

- **The saved list must be write-once.** Define L = file IDs absent from the table at the first attempt, saved before the first insert. A resume loads `L - table`; it never overwrites L. Recomputing and re-saving would shrink the back-out record to the last attempt's rows.
- **The loader's own drop count is a free stop condition.** No ID in L has reached the table, so the 30-day check should drop 0. Any drop means the filter, L or the table state is wrong.
- **Filter time counts against the queue.** Queue hold = filter + load + post-load check (+ any retry) must stay under 48 h; the load alone leaves 44 h.

```
F = file IDs (2,400,000);  T = table IDs, all history
start queueing
first attempt:  L = F - T
                STOP unless |L| = 1,490,000 and |F ∩ T| = 910,000 (10,000 on each of 91 days)
                save L
resume:         R = L - T
                STOP unless |L ∩ T| + |R| = 1,490,000 and |(F ∩ T) - L| = 910,000
load L (resume: R);  STOP if the loader drops any event
post-load:      |L - T| = 0; rows added by the load = 1,490,000;
                no ID twice (140 customers, usage 1 Sep-30 Nov)
release queue;  step 2 only after post-load passes
back-out:       delete only IDs in L
```

**Boundary:** this assumes the table kept every original under the file's ID, and that only this load inserts file IDs while it runs. If the first stop fires, load nothing and investigate.
