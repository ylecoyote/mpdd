# Event sourcing plus four durable queues: review

## 1. Executive verdict and scope

**Do not adopt it now.** Keep the three synchronous calls as the baseline, settle the requirements, and measure that path under the burst. This is **Design Selected / Implementation Unverified**: the baseline is chosen as the thing to test, not shown to meet 250 ms or to survive the burst.

The reason is missing justification and evidence, not proof that the proposal cannot work:

- No stated problem needs event history or deferred execution.
- If the 250 ms budget covers all effects over the burst, queues cannot make up for capacity the stages lack.
- Rollback, duplicate effects, writer headroom and team capacity are all unresolved.

| Scope item | Value |
|---|---|
| Mode | A: isolated workers, relayed by the main session, same workers across 1A and 1B |
| Personas | Larrynator, Curlytron, Moebot. Shempomatic not active. None missing |
| Models | Worker model identity not reported; treat as one shared family |
| Artifact | task.md (requirements only) |
| Breadth | Focused; not exhaustive |
| Evidence | Requirements-Reviewed. No code, telemetry, benchmarks or tests. No check executed |
| Phases run | 1A, 1B, adjudication, synthesis. 1C, 2, 3 not triggered |

## 2. Prioritized action plan

No finding is P0. The adoption path is nevertheless **held by the Decision Gates** in section 3, not by priority. All fixes are Proposed.

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
|---|---|---|---|---|
| F-05 / P1 / 1A | No requirement justifies either mechanism | Name the problem first (G1) | Observed absence | High; consensus |
| F-01 / P1 / 1A | Queue wait counts against completion budget | Decide late-tolerant effects; measure burst (G1, G2) | Inferred | High arithmetic, medium applicability; wording revised, not re-asked |
| F-07 / P1 / 1A | p99 window undefined; can flip verdict | Fix window before testing (G1) | Inferred | High; revised wording not re-asked |
| F-17 / P1 / 1B | Rejecting work can fake a passing p99 | Set completion floor (G1, G2) | Inferred | High/medium; Moebot not asked |
| F-06 / P1 / 1A | Current end-to-end latency and burst survival unknown | Load test current path (G2) | Inferred | High; all three raised it |
| F-02 / P1 / 1A | Redelivery, replay, retries can duplicate effects | Per-downstream idempotency or reconciliation (G3) | Inferred | High; all three raised it |
| F-18 / P1 / 1B | Deadlines in the baseline create unknown outcomes | Decide retry behaviour before adding deadlines (G3) | Inferred | High mechanism; Larrynator not asked |
| F-03 / P1 / 1A | Thirty-day rollback has no mechanism | One state authority; transfer sender explicitly (G5) | Inferred | High obligation; revised, not re-asked |
| F-19 / P1 / 1B | Drain-only rollback blocks on broken consumer | Drain-independent procedure, trigger, decision owner (G5) | Inferred | Medium; only Moebot raised it |
| F-04 / P1 / 1A | Single writer headroom for added writes unknown | Measure writer with added writes (G2, G4) | Inferred | Medium; all three raised it |
| F-08 / P1 / 1A | No allocated capacity to build or operate | Commitment, on-call, recovery drill (G6) | Inferred | Medium; Curlytron stresses topology |
| F-09 / P1 / 1A | No benchmarks, failure injection or telemetry | Produce them (G2, G4) | Observed | High; consensus |
| F-10 / P1 / 1A | Deferral may change contract and ordering | Decide contract and dependencies (G1) | Mixed Inferred/Assumed | Medium; Larrynator originally P2 |
| F-13 / P1 / 1A | No limits for poison, retries, outage, full queue | Define limits and owner (G4) | Assumed | Medium; revised, not re-asked |
| F-14 / P1 / 1A | Old code may misread new events or rows | Versioning rule, compatibility test (G4, G5) | Inferred | Medium; revised, not re-asked |
| F-15 / P1 / 1A | Commit/publish gap can lose or invent work | Outbox and identity ledger (G4) | Assumed | Medium; Moebot raised it |
| F-11 / P2 / 1A | Four queues for three calls unexplained | Justify or remove each queue (G1) | Observed absence | High; all personas raised it |
| F-12 / P2 / 1A | Retention and rebuild volume unknown | Decide retention; time a rebuild (G1, G4) | Inferred | Low; revised, not re-asked |
| F-16 / P2 / 1A | Append-only log may breach deletion duties | State data class and policy (G1) | Assumed | Low; only Moebot raised it |

**Order of work**

1. Answer G1. **Stop here** for queues if every effect must complete within 250 ms and no other named requirement, such as surviving a crash or a downstream outage, justifies deferral.
2. Run G2 and G3 on the current path.
3. Fix only the demonstrated bottleneck: deadlines (after G3), bounded concurrency with counted rejection, idempotency keys, and parallel calls only where the calls' effects are independent. Put each change behind an off switch.
4. Only if a named requirement remains: try one transactional outbox and one queue for that one call, without event sourcing, through G4 to G6.
5. Treat event sourcing as a separate decision that needs its own requirement.

## 3. Decision gates and first strike

**First strike:** have the accountable product and engineering owners (not named in the input) answer this: *what failing requirement are we fixing, and which of the three effects may finish after 250 ms?* It costs a meeting and can remove most of the proposal and most of G4 to G6.

### Terms used by the gates

- **Identity oracle O:** the load generator records every request identity in its own ledger before sending. Each identity it expects to be processed ends as *completed*, *retained* (durably held, with an owner), *explicitly rejected*, or *explained injected permanent loss*. None may be unaccounted for, and totals alone do not count. Each external effect is also checked per identity at the downstream or a stand-in. For unexpected unavailable records, report a known minimum plus an unknown remainder.
- **Completion floor R:** the minimum share of the 48,000 requests that must complete. Its value is open.
- All trial counts, fault durations and injected latencies below are **Assumed / Provisional**. Results mean "zero observed failures across these cells", nothing wider.

### G1. Requirement decisions (blocks all adoption)

- **Claim tested:** a requirement justifies the change (F-05, F-11). **Method:** written decision by a named authority.
- **Accept when each is answered:**
  - the failing requirement and its measured or expected harm;
  - which effects may complete late;
  - whether callers need results in the response, and the call dependencies, ordering and all-or-nothing rules (F-10);
  - the p99 window and population (F-07);
  - R, and the maximum rejected, failed and timed-out share (F-17);
  - what a rollback must restore, its trigger, owner and time limit (F-19);
  - data class, retention and deletion duty (F-12, F-16);
  - the role and owner of each of the four queues (F-11).
- **Value:** highest; cheapest. **On failure:** no queue or event-sourcing build.

### G2. Burst behaviour of the current path (blocks adoption and the baseline claim)

- **Claim tested:** the path meets the budget (F-01, F-06, F-04, F-09, F-17).
- **Method:** non-production environment. Downstreams are real test instances or stand-ins with p99 of 35, 45 and 60 ms. Record end-to-end latency, rejections, writer CPU, lock waits, log flush time, connections and each downstream's sustainable rate.
- **Cells (8), 5 trials each, 40 trials:**

| Cell | Load | Downstream condition | Expected outcome |
|---|---|---|---|
| B1 | 120 rps, 10 min | nominal | S |
| B2 | 800 rps, 60 s, between 120 rps periods | nominal | S |
| B3 | as B2 | call 1 at 1,000 ms p99 | F |
| B4 | as B2 | call 2 at 1,000 ms p99 | F |
| B5 | as B2 | call 3 at 1,000 ms p99 | F |
| B6 | as B2 | call 1 unavailable 60 s | F |
| B7 | as B2 | call 2 unavailable 60 s | F |
| B8 | as B2 | call 3 unavailable 60 s | F |

- **S:** all 5 trials have completed-work p99 ≤ 250 ms over the G1 window, completion ≥ R, and O shows no lost or duplicated effect.
- **F:** all 5 trials end with every identity accounted for in O, rejections and failures within the G1 limits, no duplicated effect, and recovery once the fault ends. The latency limit during a fault is an open decision.
- **On failure:** diagnose the bottleneck. A failure does not by itself select queues.

### G3. Duplicate and unknown outcomes (blocks deadlines, retries, queues)

- **Claim tested:** no effect is repeated or silently unresolved (F-02, F-18).
- **Method:** first a static check of each downstream contract for idempotency keys or status lookup. If neither exists, name the reconciliation procedure and its owner. Then inject faults.
- **Cells (6), 30 trials each:** {response lost after the effect; sender crashes after the effect and before recording it} × {call 1, call 2, call 3}.
- **Accept:** in all 30 trials of each cell, exactly one effect per identity, or the identity is flagged and then resolved by the named procedure.
- **On failure:** no automatic retry for that call; adoption stays blocked for it.

### G4. Queue path (only if a queue is still proposed)

- **Claim tested:** F-01, F-04, F-09, F-12, F-13, F-14, F-15.
- **Cells:** each row below, for each proposed queue (n = 1 for the single outbox, n = 4 for the original proposal), so 11n cells, plus Q12 once if event sourcing is proposed. 5 trials each; all 5 must pass. O applies to every cell.

| Cell | Injected condition | Expected outcome |
|---|---|---|
| Q1 | 800 rps for 60 s | G2 outcome S, measured to effect completion; writer stays within an agreed ceiling |
| Q2 | second burst before the first drains | same as Q1, or counted rejection within G1 limits |
| Q3 | database commit succeeds, publish fails | work published later; exactly one effect |
| Q4 | publish succeeds, database commit fails | no external effect |
| Q5 | consumer crashes after effect, before acknowledgement | one effect |
| Q6 | a batch is redelivered | one effect each |
| Q7 | poison message | isolated, alerted, owned; other work proceeds unless G1 requires ordering |
| Q8 | downstream fails all calls for 60 s | retries bounded; no retry storm |
| Q9 | consumer down longer than queue retention | items recoverable or explicitly reported |
| Q10 | queue disk or quota full | admission refused visibly; nothing acknowledged is lost |
| Q11 | old consumer reads newer-format items | processed correctly or parked, never misread |
| Q12 | rebuild from 30 days of events under live load | zero external calls; budget still met; rebuild time within an agreed limit |

- Backlog age and completion latency must be alerted on; a healthy enqueue latency is not a pass.
- **Value:** tests the mechanisms before they hold real traffic. **On failure:** do not adopt that queue.

### G5. Thirty-day rollback drill (only for G4 candidates)

- **Claim tested:** F-03, F-14, F-19.
- **Method:** write 30 days' worth of new-path state (synthetic), then roll back.
- **Cells (4), 5 trials each:** R1 healthy drain; R2 consumer broken or poisoned, so drain is impossible; R3 consumer far behind; R4 switch while a send has an unknown outcome.
- **Accept:** the old path reads all state; only one sender can act on each effect at any moment (fencing, not just a marker checked before sending); every pending item is completed, transferred or cancelled by identity under O; time is within the G1 limit.
- **On failure:** no cutover.

### G6. Capacity and ownership (only for G4 candidates)

- **Claim tested:** six engineers can build and run it (F-08).
- **Method:** list new components; name primary and backup on-call; estimate build and recovery effort against a ceiling declared in advance; drill recovery.
- **Accept:** explicit allocation from the six, a completed drill within the ceiling, and no unassigned reconciliation or recovery step.
- **On failure:** report "ownership proposed; operational feasibility unknown" and do not adopt.

### Later hardening (non-blocking)

Remove the direct-call fallback after the rollback window, with a named owner, if the single-queue option is ever adopted.

## 4. Evidence, mechanisms and adjudications

**Burst arithmetic (F-01).** 800 rps × 60 s = 48,000 requests. An illustrative model assumes FIFO order, an empty queue, constant rates, p99 measured over the burst only, and "completed" meaning all effects are done. At an assumed 600 rps drain rate the backlog reaches 12,000 and the last arrivals wait about 20 s. The model's necessary drain rate is about 797 rps. That is a best-case bound, **not an acceptance threshold**: restarts, rebalances, hot partitions, redelivery and repeat bursts can each break it. Queues can still absorb short jitter within the 1% tail and hold work that is allowed to finish late. Enqueue metrics can look healthy while completion is far over budget. Admission control can cap the backlog, but only by refusing work.

**Measurement window (F-07).** If 120 rps is a daily average, one burst is about 0.46% of daily requests, so it could miss entirely while the daily p99 passes, provided other misses stay under about 0.54% of all requests. Over one hour the burst is about 11%. Burst frequency is unknown.

**Latency today (F-06).** 35 + 45 + 60 = 140 ms is not an end-to-end p99. By a union bound, all three calls are within their own p99s for at least 97% of requests, so for those the sequential sum is at most 140 ms, and a parallel maximum at most 60 ms. Neither is a p99, and local, database and queue time are unstated.

**Writer (F-04).** 70% CPU is observed; whether that peak is the 800 rps burst is not. Event appends, outbox rows, offsets, deduplication records and projections may add writes. No headroom figure is given here: CPU need not scale linearly, and locks, log flush or connections may cap first. A separate event store would remove some load but opens the commit/publish gap (F-15). Saturation would stall every path that depends on this writer.

**Duplicates and rollback (F-02, F-03, F-18, F-19).** A consumer or caller can perform an effect and lose the record of it. Redelivery, replay, caller retry or switching paths then repeats it; today's synchronous retries may already do this. Keeping the current-state write authoritative removes the need to rebuild old state from events, but leaves in-flight effects, duplicates and sender transfer. It removes that work only for the single-queue option, not for event sourcing.

**Options considered**

| Option | First principles | Single responsibility | DRY | Ruling |
|---|---|---|---|---|
| Event sourcing plus four queues | No stated need; duplicates and latency remain | Authority can split across stores | Rules risk repetition per consumer | Not adopted |
| Keep synchronous calls, measure, contain | Addresses budget and overload, not crash durability | Request path owns completion | One retry and deadline policy | Baseline to test |
| One outbox, one queue, one call | Needs a confirmed late or durability requirement | Database keeps state; relay sole sender | Shared effect definition and key | Conditional |

The DRY points are inferred; there is no code to inspect.

**Challenges that changed the recommendation**

| Challenge | Ruling | Change |
|---|---|---|
| Rejected work can make p99 pass (Larrynator, Curlytron) | Accepted | Completion floor added |
| Deadlines create unknown outcomes (Curlytron, Moebot) | Accepted | Retry safety precedes deadlines |
| Parallel calls need independent effects (Larrynator) | Accepted | Parallelisation conditioned |
| Stopping a consumer is not safe rollback (Larrynator) | Accepted | Explicit sender transfer |
| Drain fails if the consumer is broken (Moebot) | Accepted | Drain-independent rollback |
| 797 rps and a 1.43 CPU multiplier as limits (Moebot) | Accepted | Neither used as a threshold |
| 311 million is requests, not events (Larrynator) | Accepted | Not used for sizing |
| Ordered-partition stall assumes ordering (Curlytron) | Accepted | Depends on G1 |
| Admission control answers backlog (Curlytron) | Revised | Only with an agreed rejection limit |
| Current-state authority removes rollback work (Curlytron) | Revised | Single-queue option only |
| Capacity burden is a topology choice (Curlytron) | Rejected as change to F-08 | Capacity still unallocated |

The full list of 17 rulings is in out/trace.md.

## 5. Finding dispositions and coverage

"Action planned" means recommended, not done. All support is Requirements-Reviewed; all reachability is Unknown or not applicable.

| ID | Parent | Worker aliases | Basis | Adjudication | Disposition | Gate |
|---|---|---|---|---|---|---|
| F-01 | - | L1, CUR-1, M-1 | Inferred | Revised | Action planned | G1, G2, G4 Q1-Q2 |
| F-02 | - | L2, CUR-6, M-3 | Inferred | Revised | Action planned | G3, G4 Q5-Q6 |
| F-03 | - | L2, CUR-2, M-3 | Inferred | Revised | Action planned | G5 R1, R4; G4 Q12 |
| F-04 | - | L3, CUR-5, M-2 | Inferred | Revised | Action planned | G2, G4 Q1, Q12 |
| F-05 | - | L4, CUR-4, M-4 | Observed absence | Accepted | Action planned | G1 |
| F-06 | - | L5, CUR-3, M-7 | Inferred | Accepted | Action planned | G2 |
| F-07 | - | L6, CUR-1 | Inferred | Revised | Action planned | G1 |
| F-08 | - | L7, CUR-7, M-5 | Inferred | Accepted | Action planned | G6 |
| F-09 | - | L8, CUR-10, M-6 | Observed | Accepted | Action planned | G2, G4 |
| F-10 | - | L9, CUR-9, M-8 | Inferred and Assumed | Revised | Action planned | G1 |
| F-11 | - | L4, CUR-8, M-13 | Observed absence | Accepted | Action planned | G1 |
| F-12 | - | CUR-11 | Inferred | Revised | Action planned | G1, G4 Q12 |
| F-13 | - | M-9 | Assumed | Revised | Action planned | G4 Q7-Q10 |
| F-14 | - | M-10 | Inferred | Revised | Action planned | G4 Q11, G5 |
| F-15 | - | M-11 | Assumed | Accepted | Action planned | G4 Q3-Q4 |
| F-16 | - | M-12 | Assumed | Accepted | Action planned | G1 |
| F-17 | - | L10, CUR-12 | Inferred | Accepted | Action planned | G1, G2 |
| F-18 | F-02 | CUR-13 | Inferred | Accepted | Action planned | G3 |
| F-19 | F-03 | M-14 | Inferred | Accepted | Action planned | G1, G5 R2-R3 |

Mechanisms for F-01 to F-19 are stated in sections 2 to 4; the registry's original wording and history are in out/trace.md.

**Coverage.** Inspected: task.md in full. Not available: code, design documents, schemas, topology, telemetry, cost data, downstream contracts, data policy. No external sources, precedents or searches; nothing executed.

## 6. Disagreements and blind spots

- No open disagreement on the verdict. Agreement among same-family workers is not independent corroboration.
- The gate plan, including its trial counts and fault values, was written by the orchestrator from worker checks and was not reviewed by the personas. No second-order or remediation round ran.
- Revised wordings and F-17 to F-19 were not put back to every persona.
- Unknown and decisive: the problem being solved, what "completed" and "peak" mean, the p99 window, call dependencies, downstream capacity and idempotency support, and what rollback must restore.
- Also unexamined: cost of the queue or event-store product, security of the new components, and burst frequency.
