# Larrynator: Iteration 1A (isolated)

Evidence: `task.md` as supplied, the only source. Support is Requirements-Reviewed for every finding; implementation is unverified and no check below has been executed. "Observed" means stated in task.md, not measured by me. Priorities are for the adoption decision.

**Position:** do not adopt event sourcing plus four queues now. Keep the synchronous path and measure it.

## Expanded findings

### L-1: Queues move burst excess into waiting time, and the 250 ms budget counts that wait
- **Anchor:** 800 requests/s for 60 s; 250 ms p99 on *completed work*; no queue benchmarks or telemetry (Observed).
- **Invariant:** if end-to-end completion rate C is below the arrival rate, backlog must grow. An early acknowledgement does not stop the completed-work clock.
- **Failure state (Inferred):** model assumptions are constant arrivals, constant C, FIFO, empty queue at the start, and service time ignored, which favours the proposal.
  - Backlog at burst end = (800 - C) x 60 requests. Last-arrival wait = backlog / C seconds.
  - Drain time = backlog / (C - 120), assuming arrivals return to the 120/s average.

| C, requests/s (hypothetical) | Backlog at burst end | Last-arrival wait | Drain time |
| --- | --- | --- | --- |
| 800 | 0 | 0 s | 0 s |
| 790 | 600 | 0.76 s | 0.9 s |
| 700 | 6,000 | 8.6 s | 10.3 s |
| 400 | 24,000 | 60 s | 85.7 s |

  - If p99 is judged over the 48,000 burst arrivals, at most 480 may be late, so arrivals through t = 59.4 s must wait no more than 0.25 s. That gives C >= 800 x 59.4 / (59.4 + 0.25) = 796.6 requests/s. This is an optimistic necessary condition, not a sizing target; real service time and variance require more.
  - So queues barely relax the completion rate needed during the burst. They help only if workers can raise C, which is Unknown.
- **Boundary that could reverse this:** the p99 window is not stated. One burst is 48,000 / (120 x 86,400 = 10,368,000) = 0.46% of a day's requests. A daily p99 could therefore pass with the whole burst late. Break-even is 48,000 / 0.01 = 4,800,000 requests, or 40,000 s (11.1 h) at 120/s, assuming one burst per window and that the average includes it. Backlogged arrivals after the burst lengthen this slightly.
- **Confidence:** High in the conservation argument; Low on actual C. **Feasibility:** Unknown.
- **Proposed priority:** P0 for adoption, because a hard constraint has no supporting evidence.
- **Check (Proposed):** define the p99 window and the completion event. Then replay 800/s for 60 s against the current path, and against any candidate, measuring arrival to last required effect, backlog, and oldest-message age.

### L-2: Thirty-day rollback has no defined authority for state written after cutover
- **Anchor:** thirty-day rollback is required (Observed). No rollback design is supplied (Observed absence).
- **Invariant:** on any day through day 30, the old path must be able to resume from complete, current state, with no accepted work lost or repeated.
- **Failure state (Inferred):** once the event log is authoritative, the old model goes stale unless something keeps it current. Switching back then drops post-cutover changes, strands queued messages, or repeats effects already performed. At the average rate the window covers 120 x 86,400 x 30 = 311,040,000 requests; the number of events per request is Unknown.
- **Confidence:** High that a mechanism is needed; Medium on the specific failure, since the design is unseen. **Feasibility:** Unknown.
- **Proposed priority:** P0 for adoption.
- **Principle check:**
  - *First Principles:* the rollback requirement necessitates current old-format state. Event sourcing does not provide it by itself.
  - *SRP:* exactly one store may be authoritative at a time. Two independently written stores create competing owners.
  - *DRY:* business rules would exist in both the old write path and the event handlers for 30 days, and could drift.
- **Remediation (Proposed):** keep the current database authoritative, which avoids the problem. If event sourcing is later justified, name one authority per phase, derive the other store from it, reconcile the two, and define how in-flight messages are drained or fenced.
- **Check (Proposed):** rehearse a late-window rollback under load with non-empty queues, and reconcile every accepted request and effect.

### L-3: The proposal may add work to the component with the least known headroom
- **Anchor:** single-writer database at 70% CPU during peak (Observed). I assume "peak" is the 800/s burst; task.md does not say so.
- **Invariant:** total write-path work must fit one writer. Adding consumers does not add writer capacity.
- **Failure state (Inferred, conditional):** if events, projections, outbox rows, or deduplication records share this database, work per request rises. Thirty CPU percentage points remain. If CPU scales linearly and is the limiting resource, added work equal to 30/70 = 43% of today's per-request cost uses all of them. That is an exhaustion point, not a safe target: latency would normally degrade earlier, and locks or I/O may bind first. Drain traffic also extends the high-load period.
- **Confidence:** Medium. **Reachability:** Unknown, because event-store and queue placement is unspecified. A separate store lowers this load but adds a system to operate and a cross-store consistency boundary.
- **Proposed priority:** P1; it becomes a blocker if placement on this database is confirmed without a passing load test.
- **Check (Proposed):** profile writer CPU, lock wait, and commit latency by statement at 800/s. Then measure the added cost of the exact proposed writes.

## Other material findings

| Alias | Mechanism | Basis | Confidence | Reachability / feasibility | Priority | Remediation or check (all Proposed) |
| --- | --- | --- | --- | --- | --- | --- |
| L-4 | No supplied requirement needs event sourcing: no audit, replay, or temporal-query need is stated. Nor is any failure of the three calls. The mechanism lacks a stated cause. | Observed absence; consequence Inferred | High | Not applicable | P1 | Write down the failure or requirement to be solved. Evaluate event sourcing and queues as separate decisions. |
| L-5 | Exactly-once external effects are unavailable. A worker that performs an effect and crashes before recording it will repeat it on redelivery; recording first can lose it. Synchronous retries have the same ambiguity, but queues make redelivery routine. | Constraint Observed; mechanism Inferred | High | Reachable if effects are external and redelivery occurs; whether the three calls cause such effects is Unknown | P1 | For each effect, identify a stable idempotency key honoured by the receiver, or a reconciliation or compensation process. Test a crash between effect and record. |
| L-6 | 35 + 45 + 60 = 140 ms is a nominal sum, not an end-to-end p99. By the union bound, all three stay within their p99s at least 97% of the time, so 140 ms bounds only p97 of downstream time. The remaining 110 ms is not a spendable budget. | Inputs Observed; bound Inferred | High | Actual p99 Unknown | P1 | Trace joint end-to-end latency, including the database, retries, and whether the calls run in series. |
| L-7 | Whether the current path meets 250 ms at 800/s is not stated. Without that baseline, neither benefit nor regression can be shown. | Observed absence | High | Unknown | P1 | Run the L-1 replay on the current path first. |
| L-8 | Six engineers with no added headcount would own four queues, retries, poison messages, replay, schema evolution, and the rollback path. No capacity or on-call figure is supplied. | Inputs Observed; burden Inferred | Medium | Unknown | P1 | Name an owner and response procedure for each queue; estimate effort against current load before approval. |
| L-9 | No limit or overload response is defined for the queues. Sustained C below arrivals grows backlog without bound; a poison message can block an ordered queue. | Observed absence; mechanism Inferred | Medium | Unknown | P1 | Set maximum age and depth, rejection behaviour, retry cap, and dead-letter ownership. Inject a downstream outage. |
| L-10 | Four queues replace three calls with no mapping given. Ordering, partial completion, and who declares the request complete are undefined. | Observed count; consequence Inferred | Medium | Unknown | P1 | Provide a state machine with one completion owner and terminal states for partial failure. |
| L-11 | Retained immutable events need versioned readers. Any deletion obligation would conflict with immutability; no such obligation is stated. | Assumed | Low | Unknown | P2 | Confirm retention and deletion requirements before any event design. |

## Alternatives considered
- **Keep and measure the synchronous path (preferred).** It adds no new authority, preserves rollback trivially, and produces the missing baseline. If measurement shows a problem, consider bounded timeouts, admission control, and running the calls concurrently *if* they are independent. Concurrency also raises simultaneous downstream load, so it needs its own test.
- **One durable outbox and one queue, for one effect (conditional).** This fits only if a specific effect must survive a downstream outage and may finish outside 250 ms. The current database stays authoritative and the outbox owns delivery intent only, so ownership stays clear. It still adds writes to the constrained writer (L-3) and still needs duplicate handling (L-5).
- **Full proposal (rejected for now).** It adds state authorities and coordination without a stated requirement that needs them (L-4), while two hard constraints remain unsupported (L-1, L-2).

## Recommendation and what would change it
**Do not adopt now. Confidence: High that the supplied evidence does not justify adoption; Low on whether some narrower asynchronous design would eventually help.**

I would reconsider queues if:
1. a named effect must survive downstream failure, or the baseline replay shows the synchronous path missing its budget; and
2. a prototype meets the completed-work p99 over the agreed window under the 800/s burst, with measured writer headroom; and
3. crash, redelivery, and outage injection leave every effect idempotent or reconciled; and
4. a loaded rollback rehearsal passes, and the six-person team has named owners.

Event sourcing needs one more thing: a requirement for history or replay that a simpler audit table cannot meet.

My position would weaken most quickly if completion may lawfully occur after 250 ms for some effects, or if p99 is measured over a day or longer. Either would remove much of L-1, but not L-2 or L-4.
