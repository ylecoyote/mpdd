# Curlytron: Iteration 3 (per-effect contract and release sequence)

Support stays Requirements-Reviewed. Everything below is Proposed and unexecuted.

## 1. Artifact

Stages are named S1 to S5 to keep them apart from rules R1 and R2. Ages run from the request's arrival. A receiver is the dependency that applies the effect.

### Contract

K1 to K9 are set for each effect. K10 to K16 are shared.

| Key | Value | Owner | Derived from it, and how | While it is missing |
| --- | --- | --- | --- | --- |
| K1 | Normal deadline | SLO owner | Call deadline `c`. For calls in series, the three `c` values plus database and reply time must fit in 250 ms. Retries stop at the count cap, or when less than `c` is left. | 250 ms |
| K2 | Latest finish `L`: never late, late only while its dependency is down, or always allowed late | SLO owner | The class R2 uses. Age alert = `L` minus the on-call owner's response time. | Never late |
| K3 | What counts as down and as recovered, and how recovery is probed | SLO owner with the receiver's owner | When to skip calls, refuse or save, and start the drain. A request already past its first call is always saved, so keep room for arrival rate × (time to declare down + `c`) of them (F-44). | No refusal rule; each call fails at its own deadline |
| K4 | Action after `L` | SLO owner | The loop holds the record for its owner, or keeps sending and reports it late. | Hold and report |
| K5 | Is the call's result used by the reply or by another call? (C-15) | Service lead, from the code | Yes forces "never late", whatever K2 says. | Yes |
| K6 | Does the receiver apply an ID once, even while an earlier call runs? | Receiver's owner | No means no automatic re-send, so no S5. | No |
| K7 | How long the receiver remembers an ID, `M` | Receiver's owner | Last automatic re-send at age `M` - `c`, so `M` must exceed `L` + `c`. | Re-send only within the same request |
| K8 | Can the receiver refuse an accepted effect? | Receiver's owner | Yes needs an undo step with a named owner, or the effect stays synchronous. | Yes |
| K9 | Does order matter, and does the receiver reject an older version? | Business owner; receiver's owner | If order matters, every call carries the record's version. | Order matters and nothing checks it |
| K10 | p99 window and population | SLO owner | Pass line for every latency test, plus a maximum lateness if a whole burst may miss. | Report burst p99 and longest completion; claim no pass |
| K11 | Meaning of "thirty-day rollback" | Sponsor | Spacing between stages (C-17). | Revert possible on any day through day 30 |
| K12 | Must intake continue in an outage, at what rate, and for how long `H`? | Sponsor | Records to save, `S` = accepted rate × `H`. With today's traffic and one burst inside the outage: 120 × `H` + (800 - 120) × 60 = 120 × `H` + 40,800. | No |
| K13 | Can callers keep a refused request and retry it under the same ID, and for how long? | Callers' owners | R2 rule 2. The unique key is kept for longer than the last retry. | Do not tell callers that retries are safe |
| K14 | Calls in progress each receiver can take | Receiver's owner | Divide it in advance: a fixed share for the loop, the rest across instances, so the drain never takes the live share. Drain rate `d` = loop share / mean call time. Leave room for two loops, because the old sender may still be running (R1 rule 3). Open records allowed = `d` × (`L` - `H`). | No S5; S3 ships without a call limit |
| K15 | Writer limit: CPU and commit latency | Database owner | Pass line for every stage that adds work to this database. | No stage adds work to it |
| K16 | Manual cases a day | Engineering lead | At the limit, S5 stops accepting. For a receiver that fails K6, it also sets `c`: the latency that at most K16 of the day's 10,368,000 calls exceed (120/s × 86,400 s, one call per request). That guards against hung calls; it is not a latency tool. If cases still pass the limit, treat the dependency as down. | No S5. For a receiver that fails K6, set `c` above the longest call S1 recorded |

### The three effects today

| Effect | Supplied | K1 | K2 | K3 | K4 | K5 | K6 | K7 | K8 | K9 | Procedure returns |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| First call | Marginal p99 35 ms; load and window not stated | Open | Open | Open | Open | Open | Open | Open | Open | Open | NEITHER |
| Second call | Marginal p99 45 ms; same gap | Open | Open | Open | Open | Open | Open | Open | Open | Open | NEITHER |
| Third call | Marginal p99 60 ms; same gap | Open | Open | Open | Open | Open | Open | Open | Open | Open | NEITHER |

K10 to K16 are Open too. The supplied thirty days and 70% CPU do not settle K11 or K15. "First" to "third" is the order in `task.md`, not a known call order.

### Procedure

```
# First match wins. An Open value takes its "while it is missing" default.
# NEITHER = stop at S3: synchronous, and refuse before the first call while a needed dependency is down.

mechanism(effect):
  K12 is not "yes, with a rate and H"                          -> NEITHER   # R2.1, the default
  K13 says callers can keep it and retry under the same ID     -> NEITHER   # R2.2
  K2 is "never late", or K5 is yes                             -> NEITHER   # R2.3, C-15
  not receiver_ok                                              -> NEITHER   # R1.1
  K8 is yes and no undo step has an owner                      -> NEITHER   # F-45
  H + S/d > L                                                  -> NEITHER   # C-16
  writer test at K12's rate on top of the burst fails K15      -> NEITHER   # F-06, isolated copy
  K2 is "always allowed late"    -> P4 if d > 120/s, else NEITHER           # R2.5, F-30
  today's path calls before it commits                         -> SAVE_A    # R2.4
  otherwise                                                    -> SAVE_B    # R2.4

receiver_ok = (K6 is yes, and M > L + c, and K9 is safe)
              or the business accepts a stated rate of duplicates or losses
```

### Stages

Every value is Open, so the procedure returns NEITHER for all three effects and the sequence ends at S3. Nothing in S4 is built until it returns a mechanism.

| Stage | Adds | Operations and state changes | Owner role | Rollback target | Must be true before it ships |
| --- | --- | --- | --- | --- | --- |
| S1 Measure | Traces of the three calls, commits, and writer load | No change to business state. Traces go to a store other than the constrained database. Failed requests are compared with receivers' records. | Service lead | Today's release | Sampling is fine enough to show a 60 s burst |
| S2 Identify | Operation ID on every request and call; unique key | Optional columns for the ID and a hash of the business fields. Unique key on caller + ID. Each call carries caller + ID + effect name. Look up the key before the first call. Same ID and content: re-send only calls whose receiver passes K6, then answer from the stored row. Same ID, different content: reject. No ID: run as today. | Service lead; database owner approves the key | Today's release, which ignores the optional columns | K6 asked of each receiver; today's release has run against the new columns; the key and lookup pass K15. If they fail, ship the IDs alone and keep S4 closed |
| S3 Bound | Call deadlines, attempt caps, call limits, refusal while a dependency is down | No stored state. Dependency down: refuse before the first call, with one probe at a time to detect recovery. Timeout: re-send under the same ID if K6 passes; otherwise reply "unknown". | Service lead; SLO owner approves `c` and K3 | S2 | S1 baseline in hand; each receiver tested with one ID sent twice at once; callers handle "refused" and "unknown" |
| S4 Prepare | Effect status and the finishing loop | Record format: a status on the state row if the call's content cannot change before the loop sends; otherwise a separate record holding that content. The loop looks for `pending` and finds none, because no stage writes it yet. | Named effect owner and a backup | S3 | The procedure returns P4, SAVE_A, or SAVE_B |
| S5 Accept | An acceptance switch for one effect | Code below. Rollback follows R1 rule 3. | The same two, both on call | S4, and nothing older while an ID is open | S4 has run its full thirty days (C-17); after a revert, S4's loop finishes records written by the S5 build, with the old sender healthy, stuck, and killed; the outage, burst, and recovery drill passes; callers handle "pending"; F-12 conditions met |

```
# S5, for the one accepted effect. No transaction is open during a call.
at entry, before the first call, if the mechanism is P4 or the dependency is down:
  refuse if: no operation ID, or the outage is older than H,
             or open records >= d * (L - H) - the K3 room

SAVE_A:  call unless down -> commit the state row once, marked done or pending -> reply
SAVE_B:  commit the state row, marked pending -> call unless down -> mark done if applied -> reply
P4:      commit the state row, marked pending -> reply "pending"

loop, oldest first, at most d per second; one probe at a time while its own calls fail:
  before sending:  age > L (unless K4 allows it), or age + c >= M   -> parked, owner told
  after sending:   applied, or reported as a repeat                 -> done
                   refused for good                                 -> parked, owner told
                   no answer                                        -> stays pending

effect owner:  parked -> done, or reversed by the undo step
K16 reached:   acceptance switch off
```

S3 may ship inside S2's thirty days, because both can be undone together. S5 may not open inside S4's (C-17). A second late effect repeats S5. A new pending-record format repeats S4, so that a loop able to read it ships first.

Owner roles are proposed. Whether six engineers can carry them is Unknown until S5's drill.

### Deleted from the original proposal

| Original item | What happens to it |
| --- | --- |
| Event store, projections, replay, event versions | Deleted. The current database stays the only authority. |
| Four queues, their broker, and four consumers | Deleted. At S5, one status and one loop serve one effect. |
| Retry, expiry, and dead-letter rules per queue | Deleted. K1 to K16 are the only source, and `parked` replaces the dead-letter queue. |
| Replacing all three calls | Deleted. The three calls stay. S5 lets one of them finish late. |

## 2. New material problems

- **C-15 (suggested parent F-03): a result that is needed now cannot arrive late.** The contract asked how late an effect may be, but not whether the reply or another call uses its result. If either does, saving the call leaves the request with nothing to return or pass on, whatever deadline the SLO owner allows. K5 closes this, and the code can answer it before anyone is asked. *Basis:* Inferred. *Confidence:* High on the mechanism. *Reachability:* Unknown: what the three calls return. *Priority:* P1 if R2 rule 4 or 5 is tried.
- **C-16 (suggested parent F-23): contract values set separately can be impossible together.** R2 picks a mechanism from the effect's class alone. Saved work waits out the outage and then the drain, so `L` must be at least the larger of `H` and `S`/`d`. `H` + `S`/`d` is always enough, so the procedure uses it. Example with Assumed values: a 10-minute outage containing one burst saves 120 × 600 + 40,800 = 112,800 records. At `d` = 100/s the drain takes 1,128 s, so `L` must be at least 1,128 s, and 600 + 1,128 = 1,728 s is always enough. *Basis:* Inferred. *Confidence:* High on the arithmetic. *Reachability:* Unknown: every value is Open. *Priority:* P1 if R2 rule 4 or 5 is tried.
- **C-17 (suggested parent F-39): overlapping rollback windows break the thirty-day constraint.** R1 rule 2 forbids restoring anything older than S4 while an ID is open. If S5 opens inside S4's own thirty days, one parked ID, or a receiver that is down, blocks S4's rollback. S5 therefore waits until S4 has run its full thirty days, unless the sponsor accepts that S4's rollback depends on closing every ID first. For the same reason, callers are told that retries after a timeout are safe only once S2 has run its thirty days; reverting S2 would make those retries repeat effects. *Basis:* constraint Observed; conflict Inferred. *Confidence:* High if the constraint applies to every release (K11 is Open). *Reachability:* Unknown: release dates. *Priority:* P0 for any asynchronous effect, as F-39.

## 3. Final position check

- **R1: supported as written**, including both rulings. A lookup-only receiver does not qualify for a first trial, so I drop my phase 2 exception. The old sender is stopped by default.
- **R2: supported as written** for a dependency outage. There is one case it does not decide. If S1 shows a missed budget and the slow effect may always finish late, rule 1 still returns "neither", although the ruling on M→L 1 leaves room to defer that effect. I read R2 as silent on that case, not as forbidding it.

**Rows I do not support as written.** For all four I support the mechanism, evidence state, and priority. Only the remediation is disputed.

| F-ID | My position |
| --- | --- |
| F-12, F-47 | On the synchronous path, reaching the daily limit has no consequence, so it should set the call deadline for a receiver that does not apply IDs once and, if still exceeded, count the dependency as down (K16). |
| F-14, F-29 | R1 rule 1 requires the receiver to reject older versions, so the "hold" option contradicts it and should be dropped. |

**All other rows.** I support every row I did not name as currently written, including mechanism, evidence state, priority, and remediation: F-01 to F-11 (with F-04a to F-04c and F-05a to F-05d), F-13, F-15 to F-28 (with F-16a), and F-30 to F-46. C-15, C-16, and C-17 add to F-03, F-23, and F-39; they do not dispute those rows.
