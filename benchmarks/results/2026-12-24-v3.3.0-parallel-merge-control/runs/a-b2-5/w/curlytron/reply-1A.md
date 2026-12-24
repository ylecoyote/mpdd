# Curlytron: Iteration 1A (independent analysis)

Mode: Strategy, requirements-only. Implementation unverified. Evidence anchors are task.md line numbers.

**Lean:** do not adopt event sourcing plus four queues on this evidence. First test a smaller design: keep the current state model, add one authoritative operation record, and queue only work that is allowed to finish outside the 250 ms budget (possibly none).

## Expanded findings

**CU-1: Queues cannot absorb this burst and still meet the completion budget** (suggest P0; Inferred from Observed inputs plus assumptions; confidence High for the bound, Medium for its applicability)
- **Anchor:** task.md:8-9 (800 req/s for 60 s; completed-work p99 250 ms).
- **Chain:** Assume constant arrivals, FIFO, an empty queue at burst start, a drain rate μ that is fixed, and latency measured to completion over the burst. The wait for an arrival at time t is (800−μ)·t/μ. The 99th-percentile arrival is at about t = 59.4 s. Even if the whole 250 ms were queue wait, μ must be at least about 796.7 req/s. With 140 ms reserved for downstream work (110 ms of wait, an illustrative figure and not a proven p99), μ must be about 798.5 req/s.
- **Impact:** every stage must be provisioned at essentially peak rate anyway, so buffering buys almost no capacity relief. A slower consumer turns overload into late completions (at μ = 600 req/s the last burst arrival waits about 20 s). If the percentile is taken over a much longer window the burst could fall inside the 1% tail, so the measurement window is an open requirement.
- **Lateral move:** ask which of the three calls must be complete for "completed work". Only work outside that definition benefits from deferral. For work inside it, use admission control or load shedding and, if the calls are independent, run them concurrently. Independence is unknown.

**CU-2: Rollback, replay and redelivery can chain into repeated or lost external effects** (suggest P0; Inferred; confidence Medium; reachability Unknown, no design exists)
- **Anchor:** task.md:13-14 (30-day rollback; exactly-once external effects unavailable).
- **Chain:** A consumer performs an external effect, then fails before acknowledging. The queue redelivers and the effect repeats. Separately, rolling back to synchronous calls with messages in flight leaves the old path unable to tell which effects already happened, so draining can duplicate them and discarding can lose them. A projection rebuild that runs effect handlers repeats them again. If events become the only authority, the old state model also goes stale and the rollback is not real.
- **Unification:** one operation record per (request, effect), keyed by a stable idempotency key, with states pending → attempted → confirmed / unknown, written by one owner and used by **both** the old and new paths. Keep current-state tables authoritative for the 30 days. Replay never invokes effects. An "unknown" outcome is retried only if the downstream deduplicates on the key; otherwise it goes to reconciliation. This does not give exactly-once.

**CU-3: The single writer is the shared resource that the proposal may load further** (suggest P1; Observed 70%, Inferred consequence; confidence Medium)
- **Anchor:** task.md:11.
- **Chain:** Event appends, projection updates, consumer checkpoints, deduplication and any database-backed queue or outbox can all land on the one writer. A linear extrapolation gives only about 1.43× total CPU before 100%, and the usable limit is lower. Recovery or projection replay competes with live traffic on the same writer.
- **Unification:** do not keep three authorities for "what happened and what remains" (event log, queue state, state tables). Let the operation record in CU-2 also serve as the outbox if a queue is justified. It still adds writes, so its cost must be measured at 800 req/s. It is not known that the 70% "peak" is at 800 req/s.

## Compact entries

- **CU-4** (Observed absence): no stated problem, failure or breached SLO justifies the change (task.md:5-15). Current latency, error rate and the cause of any pain are unknown.
- **CU-5** (Inferred): the three p99s (task.md:10) cannot be added to give an end-to-end p99. A union bound gives only p97 ≤ 140 ms for their sum if sequential, excluding local, database and queue time. The true p99 is unknown.
- **CU-6** (Observed absence): no queue benchmarks, failure injection or telemetry (task.md:15), so backlog age, redelivery, poison messages and drain behaviour cannot be assessed or operated.
- **CU-7** (Assumed risk): six engineers with no added headcount (task.md:3,12) must build and run event schema evolution, four queues, replay, reconciliation and dual paths. Operational feasibility is unknown.
- **CU-8** (Observed): four queues for three calls, with no stated purpose, owner or ordering need for any of them.
- **CU-9** (Inferred): asynchronous completion changes the caller contract (accepted versus completed). Measuring p99 at enqueue would falsely satisfy task.md:9.

## Principle check on the proposal
- **First Principles:** no stated invariant requires event history. Durability of unfinished work might require a record or one queue; this is unconfirmed.
- **SRP:** completion and effect status would be spread across the log, queues and projections with no named owner.
- **DRY:** the same "was this done?" fact risks being defined separately in each. Downstream deduplication at the trust boundary is justified redundancy.
