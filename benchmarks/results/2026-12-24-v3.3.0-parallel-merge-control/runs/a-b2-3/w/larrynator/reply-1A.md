# Larrynator, Iteration 1A (Strategy mode, Requirements-Reviewed, implementation unverified)

Provisional position: do not adopt the whole design now. The requirements neither show that it is needed nor that it can meet them. This is not evidence that it cannot work.

## Expanded findings

### L1. Queues cannot materially buffer the burst if the 250 ms budget applies to it
Basis: Inferred. Confidence: High for the arithmetic, Medium for its applicability. Suggested priority: P1.

- **Anchor:** 800 req/s for 60 s (task.md:8), completed-work p99 of 250 ms (task.md:9).
- **Model (Assumed):** fluid FIFO, zero initial backlog, constant arrival rate, aggregate completion capacity μ req/s, p99 measured over the burst's own 48,000 requests. The slowest 1% then arrive after t = 59.4 s.
- **Invariant:** wait = (800 − μ) × t / μ. Even if all 250 ms were queue wait, with no service time, μ ≥ 800 × 59.4 / 59.65 ≈ 797 req/s.
- **Failure state:** at μ = 600 req/s the backlog reaches 12,000 by the end of the burst and the last arrivals wait 20 s.
- **Consequence:** every stage on the completion path must be provisioned for nearly the full burst. Durability and decoupling do not add capacity. Deferred work counts against the budget until it completes, so an early acknowledgement does not satisfy it.

### L2. Replay, redelivery and rollback have no stated correctness mechanism
Basis: Inferred (constraints Observed). Confidence: High that the obligation exists, Low on whether it can be met. Suggested priority: P1.

- **Anchor:** exactly-once external effects unavailable (task.md:14), 30-day rollback (task.md:13).
- **Invariant:** each business operation produces an acceptable external effect under redelivery, replay and version reversal.
- **Failure states:** (a) a consumer performs the effect, crashes before acknowledging, and repeats it; (b) a projection rebuild re-fires effects; (c) on day 20 the team rolls back, but the old synchronous path cannot read state that now exists only as events or in-flight messages; (d) switching back while queues drain executes an operation on both paths.
- **Needed, absent from the artifact:** stable operation identity, downstream idempotency or a reconciliation procedure for ambiguous outcomes, replay that is structurally unable to call externals, and one named state authority with a tested reverse path. Whether the three downstreams accept idempotency keys is unknown.

### L3. The single writer has unmeasured headroom for event sourcing
Basis: Observed 70% CPU (task.md:11); effect Inferred. Confidence: Medium. Suggested priority: P1.

- **Model (Assumed):** CPU is linear in write work. A multiplier k on total CPU cost per request gives 0.7k, so k ≈ 1.43 saturates the writer, and any tighter operating ceiling allows less.
- **Failure state:** event appends, outbox or offset writes and projection updates on the same writer push it into saturation at burst; latency and the queue backlog then grow together.
- **Unknown:** whether "peak" means the 800 req/s burst, what k is, and whether events or projections would share this database.

## Compact findings

| Alias | Finding | Basis | Confidence | Priority |
|---|---|---|---|---|
| L4 | No stated problem necessitates the change. task.md reports no latency breach, outage, audit, history or decoupling requirement. Event sourcing and queuing are separable decisions, and the count of four queues against three calls (task.md:3) is unexplained. | Observed absence | High (about the artifact only) | P1 |
| L5 | Current latency compliance is unknown. 35 + 45 + 60 = 140 ms (task.md:10) is not the p99 of the chain: marginal p99s do not add to a joint p99, and local, database and queue time are unstated. Call order and dependencies (hence any parallelisation) are unknown. | Inferred | High | P1 |
| L6 | The p99 measurement window is undefined and can change the verdict. If 120 req/s (task.md:7) is a daily average (about 10.4 M requests), one 48,000 burst is about 0.46% of traffic and could miss the budget entirely while daily p99 passes. Over one hour at that average it is about 11%. Burst frequency is also unknown. | Inferred | High | P1 |
| L7 | Six engineers with no added headcount (task.md:12) have no stated capacity for queue and projection operations, on-call, event schema evolution, dead-letter handling, reconciliation or recovery drills. Operational feasibility is unknown. | Inferred | Medium | P1 |
| L8 | No benchmarks, failure injection or queue telemetry exist (task.md:15). Publish and durability latency, redelivery behaviour, backlog age and recovery time are all unmeasured, so none of L1 to L3 can be closed. | Observed | High | P1 |
| L9 | Asynchronous stages may break ordering or read-after-write expectations that the synchronous chain provides. The task states no requirement either way. | Assumed | Low | P2 |

## Alternatives and principle check

**Rejected for now: full event sourcing plus four queues.**
- First Principles: no stated invariant necessitates it. It does not remove downstream latency or the duplicate-effect ambiguity, and it adds places where both must be handled.
- SRP: authority over business state could split among the current database, the event log and projections. No owner is stated.
- DRY: business rules may be duplicated across the old path, new consumers and rollback logic for the 30-day window. This cannot be inspected.

**Preferred baseline to test (Proposed): keep the three synchronous calls.** Instrument the end-to-end path, load-test 800 req/s for 60 s, and add per-call deadlines, idempotency where the downstreams support it, and admission control. Parallelise only calls shown to be independent. Admission control rejects work, so whether rejection is acceptable is an open requirement.
- First Principles: measures and addresses the stated budget without new durable state. It does not by itself resolve ambiguous external outcomes on timeout.
- SRP: the request path and existing database keep their current authority.
- DRY: one implementation of the rules.

**Conditional next step:** if measurement shows one call can legitimately complete outside the 250 ms budget (a requirement change), evaluate a single transactional outbox and queue for that call alone. It still needs idempotency, a writer-load measurement, a named owner and a drain-based rollback. Event sourcing should need its own stated requirement.

## What would change my position
A load test showing the current path misses the budget for a cause that the proposed design addresses, plus evidence of writer headroom (k), consumer capacity of at least about 797 req/s under L1's model, safe duplicate handling, a rehearsed 30-day rollback and committed team capacity. These are necessary, not sufficient.
