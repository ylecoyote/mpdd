# Larrynator: Iteration 1A (independent, Strategy mode, requirements only)

Provisional verdict: **do not adopt on this evidence**. No implementation was inspected. No check was executed. All support is Requirements-Reviewed at most.

## Expanded findings

### L-1. A burst backlog cannot coexist with completion inside 250 ms (suggested P1)

- **Anchor:** 800 req/s for 60 s, 48,000 requests (task.md:8). Completed-work p99 of 250 ms (task.md:9).
- **Model (Assumed):** fluid, FIFO, constant arrival rate, empty backlog at burst start, constant stage capacity μ < 800 req/s, zero service time (favourable to queues), and p99 evaluated over the burst's own requests.
- **Formal result (Inferred):** a request arriving at time t waits t(800 − μ)/μ. Keeping 99% of arrivals (t up to 59.4 s) within 0.25 s requires μ ≥ 800 × 59.4 / 59.65 ≈ **796.6 req/s**.
- **Failure state:** at μ = 700 req/s the backlog reaches 6,000 and the wait at burst end is about 8.6 s. Every required stage must still sustain nearly the full burst rate. Durable queues keep the excess work but do not finish it in budget. "Queues absorb the burst" is therefore not a valid adoption argument for completed-work latency.
- **Boundary that can reverse this:** the p99 window and population are unstated (task.md:9). If p99 is taken over at least 4.8 million completions containing only one such burst (about 11 h at 120 req/s, task.md:7), all 48,000 burst requests fit inside the permitted 1%. The requirement owner must define the window and whether bursts need to meet the budget.
- **Confidence:** High for the arithmetic under the stated model; Medium for how it applies, because the window is unknown.

### L-2. No demonstrated need, and the single writer is the unbounded risk (suggested P1)

- **Anchor:** downstream marginal p99s of 35, 45 and 60 ms (task.md:10); single-writer DB at 70% CPU at peak (task.md:11).
- **Need (Observed absence):** task.md states no current completed-work p99, no synchronous-path failure, and no audit or history requirement that event sourcing would satisfy.
- **Latency caveat (Inferred):** marginal p99s do not add to an end-to-end p99. If the calls are serial, a union bound gives only P(sum > 140 ms) ≤ 3%, which bounds about p97, not p99. This excludes local work and DB time. So the current path is neither shown to meet nor shown to miss 250 ms. Splitting it into queued stages does not shorten the downstream calls if the same completion still depends on them.
- **Writer invariant at risk (Inferred):** event appends, publish bookkeeping, consumer deduplication and projections add writes if they land on this database (placement unknown). Under a linear CPU model in which all 70% scales with this workload, added cost above about 43% of current per-request CPU (100/70 − 1) saturates the writer at peak, before any safety margin. Whether "peak" means the 800 req/s burst is Assumed.
- **Failure state:** the writer saturates, commits and consumers slow, backlog grows, and L-1 applies.
- **Confidence:** Medium. **Reachability:** Unknown.

### L-3. Effect safety and 30-day rollback have no defined owner or state machine (suggested P1)

- **Anchor:** exactly-once external effects unavailable (task.md:14); 30-day rollback (task.md:13).
- **Invariant:** each business operation produces its external effect no more often than the business tolerates, across retry, redelivery, replay and path switching.
- **Transition flaw (Inferred):** `effect performed -> crash before ack/record -> redelivery -> effect repeated`. A second one is `state committed -> crash before enqueue -> work lost`, unless publication is atomic with the commit (an outbox or equivalent, which adds writer load, see L-2).
- **Rollback (Inferred):** returning to synchronous calls within 30 days must account for queued, in-flight and dead-lettered messages, and for state that exists only as new events. `rollback -> synchronous retry of an operation still queued -> duplicate effect`. Rollback therefore needs a drain or fence, one idempotency identity shared by both paths, and a maintained way to read or convert new-format state.
- **Ownership:** the effect boundary should own deduplication (downstream idempotency keys, or reconciliation where unsupported). Whether the three downstreams support this is Unknown.
- **Confidence:** High that the obligations follow from at-least-once or ambiguous-outcome delivery; Unknown whether they are feasible here. The same ambiguity already exists for synchronous retries, so measure the baseline too.

## Compact additional findings

- **L-4 (Observed, task.md:15):** no queue benchmarks, failure injection or queue telemetry. Capacity, tail latency, recovery and alerting for four queues are unestablished.
- **L-5 (Observed task.md:6,12; impact Inferred):** six engineers with no added headcount would own four queues, an event store, schema evolution, replay, projections and two paths during rollback. No effort estimate or existing experience is supplied.
- **L-6 (Inferred, task.md:3):** event sourcing and asynchronous queuing are separable decisions bundled as one. Each needs its own requirement. The reason for four queues against three calls is not given.
- **L-7 (Assumed/unknown, task.md:3,9):** it is not stated whether callers need the downstream results in the response, or whether the calls depend on each other's order. Async replacement would change the completion contract, and the SLO endpoint must still be measured at true completion, not at enqueue.

## Direction (Proposed, unexecuted)

Keep the synchronous path. Define the p99 window and endpoint. Measure current end-to-end p99 and writer CPU per request at 800 req/s for 60 s. Then fix only what fails: for example timeouts, idempotency keys, admission control, or parallel calls if they are independent. These are options, not established fixes.

Principle check: the four queues and event store add state, coordination and a second authority for operation status. No stated invariant currently requires them (task.md:5-15). Reconsider if a requirement appears that needs durable deferred completion or event history.
