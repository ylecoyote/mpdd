# Moebot, Iteration 3: validation plan

All gates are **Proposed**; none has been executed. Status of every underlying claim: supplied text only.

## New detail
- Budget the most server instances that can hold a pool **at once**, including any overlap during deploys or restarts (whether overlap occurs is not given; establish it).
- A later pool increase goes out in steps, with a named person watching connections and database memory, and a revert trigger and value agreed beforehand.
- Capping scaling is itself a production change: establish what requests do at the cap before relying on it.

```
S_max x P + O + R <= C_safe
S_max instances at once; P pool per server; O other clients; R reserve
C_safe = min(database limit, connections fitting the memory budget)
```

## A. Before publishing (artifact checks on the final text)

| Gate (findings) | Method and pass criterion | If it fails |
| --- | --- | --- |
| P1 Numbers (F-02, F-05) | Recompute against timeline and facts. 40 minutes (14:09-14:49), or 47 with evidence or a stated definition; any response interval names its start; no limit raise to 5,000. | Hold publication |
| P2 Cause (F-01, F-08, F-15) | Claim-by-claim read. Config change is the cause, email the trigger; "could exceed" for capacity, "inferred" for what happened unless logs are cited; 10 x 200 not called safe; no unsupported blame. | Hold |
| P3 Actions (F-02, F-03, F-04, F-06, F-07, F-09, F-10, F-11, F-13, F-14) | Old actions 1-3 gone. Actions exist for: budget check; interim no-increase guard; peak wait; alert; test coverage; response and 11-minute undo; other clients and reserve. Each has one owner, date, done test. | Hold |
| P4 Record (F-12, F-15) | Date, timeline, impact present; anything unavailable marked unknown with an owner. | Hold |

## B. Before the pool setting is raised again (all block)

| Gate (findings) | Method and pass criterion | If it fails |
| --- | --- | --- |
| R1 Inputs (F-02, F-03, F-14) | Platform and database owners record every term above, with measured memory basis; inequality holds. Unknown term = fail. | No increase |
| R2 Enforcement (F-03) | Four negative changes, each must be rejected: pool to 200 (S_max 16, limit 2,000); S_max raised past budget; database limit lowered below demand; memory budget lowered below demand. One compliant change passes. Server cap is shown to be enforced. | No increase |
| R3 Behaviour (F-04, F-10) | Load matrix below. | No increase |
| R4 Alert (F-09) | Lowered threshold in a test; alert reaches on-call, 1 of 1. Production threshold and paging route recorded (open decision). | No increase |
| R5 Revert (F-11) | One timed rehearsal restores the prior pool value and confirms requests succeed; time within a limit set beforehand by the platform owner (open). | No increase |

**R3 matrix** (3 cells, 3 trials each; trial count Assumed/Provisional; database with production memory and limit, or a stated equivalent):

| Cell | Workload | Pass in all 3 trials |
| --- | --- | --- |
| C1 | S_max servers, every pool filled | 0 refused connections; database memory within budget |
| C2 | Measured daily-peak demand, proposed P | 0 refusals; connection wait within threshold (open decision, set before the test) |
| C3 | Demand above pool capacity at S_max | 0 database refusals; requests wait or fail in the application as specified |

Control: with the test database limit set below S_max x P, the run must show refusals; otherwise the test is not filling pools and C1-C3 are void.

Consequence of skipping: the 14:09 failure, or a memory failure, can recur. Residual: a finite test shows only zero observed failures in these cells.
