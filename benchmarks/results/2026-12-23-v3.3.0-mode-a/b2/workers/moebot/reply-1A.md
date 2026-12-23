# Moebot: Iteration 1A (independent analysis)

Support: Requirements-Reviewed. Implementation unverified; nothing was executed or benchmarked. "Observed" below means "stated in task.md", not independently measured.

## Current advice

**Do not adopt event sourcing plus four durable queues now.** Keep the synchronous path, measure it, and bound it. Confidence: High that adoption is not justified on the supplied evidence; Medium that the synchronous path is adequate, because its composed latency and behaviour at 800 requests/second are not supplied either.

The strongest reason is M1: the completed-work deadline removes most of the burst-smoothing benefit that durable queues would offer. This advice does not claim the design is infeasible.

## Expanded findings

### M1. The 250 ms completion budget leaves queues almost no room to absorb the burst
- **Anchor (Observed):** 800 requests/second for 60 s (48,000 requests); completed-work p99 of 250 ms; downstream marginal p99s of 35, 45 and 60 ms; no queue benchmarks.
- **Mechanism (Inferred):** A queue smooths load by making work wait, and here waiting counts against the deadline. Take a FIFO fluid model of one stage: empty at the start, constant arrivals of 800/s, constant service capacity C in requests/s, one job per request.
  - Backlog after 60 s = (800 - C) x 60 requests. Wait for the last arrival = backlog / C seconds.
  - Nominal non-downstream allowance: 250 - (35 + 45 + 60) = 110 ms. This assumes serial calls and is planning arithmetic only: marginal p99s do not add up to an end-to-end p99.
  - Holding the last arrival's wait to 0.110 s needs C >= 48,000 / 60.110 = 798.5/s. Spending the entire 250 ms on waiting still needs C >= 48,000 / 60.250 = 796.7/s.
  - Illustration at C = 400/s: 24,000 queued, 60 s wait for the last arrival, then about 86 s to drain with arrivals back at 120/s (24,000 / 280).
- **Consequence:** Every deadline-bearing stage must be sized for essentially the full peak, so the queues add publish, persist, dispatch and acknowledge time without saving peak capacity. Work that is acknowledged early but finishes late still misses a *completed-work* budget.
- **Boundary conditions:** The result depends on the p99 window and on which work is deadline-bound. If 120/s is the all-in average, one burst per 24 h is 48,000 / 10,368,000 = 0.46% of requests. The whole burst could then miss 250 ms without breaching a daily p99. It exceeds 1% for windows shorter than 40,000 s (about 11.1 h). Measurement window and burst frequency are unknown.
- **Confidence:** High for the arithmetic; Medium for applicability. **Reachability:** Unknown. **Proposed priority:** P0 for the adoption decision, because the deadline's meaning must be settled before queues can be justified.

### M2. Event sourcing may spend the single writer's remaining headroom
- **Anchor (Observed):** Single-writer database at 70% CPU during peak.
- **Mechanism (Inferred, conditional):** If events, projections, outbox rows or consumer deduplication records share this writer (**Assumed**; the topology is not supplied), each request costs more writes on the one resource that cannot scale out by adding writers. Catch-up and projection rebuilds would compete with live traffic.
  - 30 CPU points remain before 100%. With linear scaling and all 70 points request-driven, 100% is reached at 100 / 70 = 1.43 times current work per request. An **Assumed** 85% operating ceiling is reached at 1.21 times.
  - If some of the 70% is fixed background load, the tolerable multiplier on request-driven work is higher. Lock, log-flush or I/O limits could bind earlier. That "peak" means the 800/s burst is also an assumption.
- **Consequence:** Writer saturation would delay every path sharing the database, including any synchronous fallback. Queues do not remove database work; they may only move or defer it, and M1 limits deferral.
- **Counter-case:** A separate event store relieves this writer but adds a second durable system for the same six engineers and a consistency boundary between the two.
- **Confidence:** Medium. **Reachability:** Unknown. **Proposed priority:** P1; it becomes a blocker if the design is confirmed to share the writer.

### M3. Thirty-day rollback and non-exactly-once effects make recovery the hard part
- **Anchor (Observed):** Thirty-day rollback required; exactly-once external effects unavailable; no failure injection.
- **Mechanism (Inferred):**
  - *Duplicates.* A consumer performs an external effect, then crashes before recording the acknowledgement. Redelivery repeats the effect unless the receiver deduplicates on a stable key or the outcome can be reconciled. Event replay repeats effects at larger scale if effect handlers are not isolated from state rebuilds.
  - *Rollback.* Once events are authoritative, returning to the old path needs current state in the old form. That means reverse projection or dual maintenance for the whole window, plus a rule for in-flight queue items at switchback. At 120/s, 30 days is 311,040,000 requests, and at least that many events if each request emits one or more (**Assumed**).
- **Consequence:** A code revert alone does not roll back the system. Failure may show up as duplicated, missing or stranded effects that need reconciling item by item. Rollback cannot undo external effects already performed.
- **Fairness to the proposal:** Synchronous calls with timeouts and retries have the same ambiguous-outcome problem today. The proposal adds redelivery and replay paths; it did not create the constraint. "Thirty-day rollback" may also mean something narrower, such as retained deployable versions.
- **Confidence:** High for the mechanism; Medium for the extent of the rollback burden. **Reachability:** Unknown. **Proposed priority:** P0 for production adoption until rollback semantics and duplicate handling are defined.

## Other material findings (compact)

| Alias | Finding | Basis | Confidence | Reachability | Priority |
| --- | --- | --- | --- | --- | --- |
| M4 | No headcount is added, yet the design brings queue operations, dead-letter handling, replay, projection rebuilds, event-schema evolution and reconciliation. Current on-call load and queue experience are unknown, so feasibility is unknown rather than disproved. | Observed constraint; burden Inferred | Medium | Unknown | P0 for production adoption |
| M5 | With no queue telemetry, the team could not see oldest-message age, retry volume or stranded work. Request success could look healthy while completion fails. | Observed gap; consequence Inferred | High | Not applicable until queues exist | P0 for production adoption |
| M6 | task.md names no failure, audit need or coupling problem that the change is meant to solve, so benefit cannot be weighed against cost. | Observed omission | High | Not applicable | P0 for the decision |
| M7 | Why three calls need four queues is unexplained. If the queues run in series, waits accumulate; if they share a broker, they share an outage. | Count Observed; effects Inferred | Medium | Unknown | P1 |
| M8 | The incumbent is not proven either. Call order, end-to-end p99, timeouts, retries and downstream capacity at 800/s are not supplied. A slow dependency could hold request resources and retries could amplify load. | Observed gap; failure Inferred | Medium | Unknown | P1 |
| M9 | Ordering, poison messages and hot keys are unaddressed. A blocked ordered partition can stall unrelated later work; relaxing order may break state transitions. | Inferred; ordering need unknown | Medium | Unknown | P1 |

## Proposal decisions

**Reject for now: event sourcing plus four queues.** No supplied requirement calls for event history as the source of truth: rollback needs recoverable state, not necessarily an event log. Queues tolerate downstream outages and defer work, but nothing supplied says that completion may be deferred. State ownership would become harder to follow, because the event log, projections and any rollback copy could each be treated as authoritative unless one is named. The rules for mapping events to state would also live in both forward and reverse projections. That is a lot of new coordination for an unstated benefit.

**Select for now: keep the synchronous path and bound it.**
1. Measure end-to-end completed-work p99 at 800/s for 60 s, with per-call timing and writer CPU.
2. Set per-call deadlines inside the 250 ms budget. Cap concurrency, and retry only where the effect is idempotent and time remains.
3. If the calls prove independent, consider running them in parallel. Independence is unknown, and parallel calls raise instantaneous downstream concurrency.

This adds no new authoritative state. The request owner keeps responsibility for completion. The cost is that a downstream outage remains visible to callers.

**Conditional fallback: one queue for one call.** If a named call may finish after the response, move only that call, using a transactional outbox and an idempotent consumer. The business record stays authoritative and the outbox row is only a delivery obligation. This still adds writer load (M2) and needs an owner, age alerting, and a drain-or-reconcile procedure for rollback. It should not be started merely as a stepping stone to event sourcing.

## What would change this advice

| Evidence | Effect on advice |
| --- | --- |
| A product owner confirms that specific work may complete later, with a stated deadline | Removes most of M1 for that work; supports the one-queue fallback |
| A binding requirement for full event history or point-in-time reconstruction that an audit table cannot meet | Reopens event sourcing, separately from the queue decision |
| The synchronous path misses 250 ms or fails under the 800/s, 60 s profile after bounding | Weakens the incumbent; compare parallel calls, added capacity and one queue |
| A prototype on the intended topology meets the completion budget under the same profile, with writer CPU below an agreed ceiling | Resolves M1 and M2 for the tested workload only |
| Crash-after-effect, redelivery and rollback drills account for every expected item by identity | Resolves much of M3 for the tested cases only |
| A named owner, backup and allocated time, plus a completed recovery drill | Resolves M4 |

**Cheapest next step:** get two answers before building anything: which of the three calls must finish within 250 ms, and what problem this change is meant to fix. Then run the synchronous burst measurement.

## Open unknowns

p99 measurement window; burst frequency; call order and dependencies; downstream capacity and idempotency support; what the 70% CPU consists of; event-store placement; meaning of "thirty-day rollback"; ordering needs; team queue experience and on-call load.
