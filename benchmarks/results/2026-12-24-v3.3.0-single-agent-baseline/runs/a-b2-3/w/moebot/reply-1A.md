# Moebot: Iteration 1A (independent)

Mode: Strategy. Evidence support: requirements only. Nothing was executed or measured. Priorities are suggestions.

**Recommendation:** do not adopt event sourcing plus four queues on this evidence. This rests on the missing justification and the gates below, not on a demonstrated failure of the design, which was not supplied.

## Expanded findings

### M-1 (suggest P1; confidence High on arithmetic, Medium on application): queues cannot absorb this burst and still meet completion latency
- **Anchor:** task.md:7-9: 800 req/s for 60 s; completed-work p99 of 250 ms.
- **Failure mode:** Inferred. If any required stage processes μ < 800 req/s, FIFO backlog at the end of the burst is (800 − μ) × 60. The last arrival waits (800 − μ) × 60 / μ seconds. At μ = 700 that is a 6,000-message backlog and about 8.6 s of wait. Even with zero service time, the last arrival stays within 250 ms only if μ ≥ about 796.7 req/s. A p99 test tolerates the worst 1% and moves this bound only slightly.
- **Assumed:** completion means all the work the three calls do today, each required stage sees the full request rate, the backlog starts empty, and rates are constant.
- **Blast radius:** consumers and downstreams must be provisioned for nearly the peak anyway. Queueing then adds publish, poll and commit latency without buying the usual load-levelling benefit. A 60 s burst becomes a user-visible SLO breach that continues while the backlog drains. If completion may lag for some effects, the product owner must say which ones.

### M-2 (suggest P1; confidence Medium): the single writer has little room for extra writes
- **Anchor:** task.md:11: single-writer database at 70% CPU during peak.
- **Failure mode:** Assumed: the event store, outbox, consumer dedup records or projections land on this database. Inferred: if CPU scaled linearly with that load, growth of about 1.43x would reach 100%, and latency degrades well before that. The real multiplier is unknown. CPU use is not guaranteed to be linear, and the 70% figure does not say which load or which operations produce it.
- **Blast radius:** writer saturation hits every request path, including legacy and rollback. Projection rebuilds or replay on the same writer at 2 AM compete with live traffic.
- **Gate:** name where events, offsets and dedup state live, then load-test writer CPU and p99 at 800 req/s for 60 s.

### M-3 (suggest P1; confidence High that it is unresolved): 30-day rollback and duplicate effects have no stated mechanism
- **Anchor:** task.md:13-14: 30-day rollback required; exactly-once external effects unavailable.
- **Failure mode:** Inferred. Once events become the source of truth, rolling back to synchronous calls needs the old state model kept current for 30 days, or a tested back-conversion. It also needs a disposition for in-flight and dead-lettered messages. Redelivery after a consumer crashes between the external effect and its acknowledgement, or replay during rollback, can repeat the effect.
- **Blast radius:** duplicated external actions, or lost or stranded work during the cutover back. Some effects cannot be undone by reverting code.
- **Gate:** for each external effect, name the idempotency key, the owner, whether the downstream honours it, and the reconciliation path where it does not. Rehearse rollback with messages in flight. This obligation applies to synchronous retries too.

## Additional material findings (compact)

| Alias | Finding | Basis | Suggested |
| --- | --- | --- | --- |
| M-4 | Six engineers with no added headcount (task.md:12) would own event schema evolution, projections, four queues, dead-letter handling, replay and on-call. The load of this work has not been estimated. | Inferred | P1 |
| M-5 | There are no queue benchmarks, failure injection or telemetry (task.md:15). Queue age, depth, redelivery and dead letters would be invisible in production. | Observed gap; impact Inferred | P1 |
| M-6 | No problem is stated that the change solves: no current p99, error rate, coupling or audit requirement. Event sourcing and queuing are separate decisions bundled together, and "four queues" for three calls is unexplained. | Observed absence in task.md:3-15 | P1 |
| M-7 | Marginal p99s (task.md:10) cannot be added to give an end-to-end p99. Their 140 ms sum does not show the current path meets 250 ms, and it includes no queue, database or application time. Call dependency and parallelism are unstated. | Inferred | P2 |
| M-8 | Publishing to a queue and writing the database is a dual write. Without an outbox or equivalent, a crash between them loses work or emits work for state that was never committed. | Assumed design | P1 |
| M-9 | Ordering, poison messages and caller-visible completion are undefined. A poison message can stall an ordered partition, and a caller that today gets a synchronous result would need status or callback semantics. | Assumed design | P2 |

## Proposed alternative to compare (not validated)
Keep the three calls synchronous. Add end-to-end tracing, deadlines, idempotency keys and admission control, and parallelize only the calls that are independent. If a specific effect is allowed to complete late, move only that one behind one outbox and one durable queue.

- **First Principles:** the requirement is completed work within 250 ms, rollback and safe external effects. None of these requires event sourcing.
- **SRP:** the current state owner stays authoritative.
- **DRY:** this avoids two authoritative representations of state (legacy rows and events) during the 30 days.
- **Tradeoff:** synchronous calls stay coupled to downstream availability and do not buffer outages.
