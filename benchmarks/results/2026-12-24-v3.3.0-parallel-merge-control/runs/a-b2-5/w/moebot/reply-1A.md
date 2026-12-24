# Moebot: Iteration 1A (independent analysis)

Mode A. Anchoring: Strategy. Requirements-Reviewed only; implementation unverified. Source: task.md. Priorities are suggestions. No finding claims a reproduced failure.

## Expanded findings

### M-1. Durable queues cannot hide a burst from a completed-work budget (suggest P1; adoption gate)
- **Anchor (Observed):** 800 req/s for 60 s (48,000 requests); completed-work p99 250 ms.
- **Failure mode (Inferred from a fluid bound, High confidence within its assumptions):** Assume empty initial backlog, constant rates, FIFO, every request passes through the stage, and p99 is judged over the burst requests. A stage draining mu < 800/s then delays the arrival at time t by (800 - mu)t/mu. Keeping the t = 59.4 s arrival within 250 ms needs mu >= about 796.7/s, even with zero service and broker time. So every required stage needs roughly burst-rate capacity anyway. A stage at 700/s ends the burst with 6,000 messages queued and about 8.6 s of delay.
- **Blast radius:** Requests are durably accepted but complete late. Producers see success while the backlog, retries and timeouts build. Which of these calls must complete inside 250 ms is unstated. If an acknowledgement could count as completion, that is a requirement change needing its own decision.

### M-2. The single writer has little known headroom for the added write work (suggest P1; adoption gate)
- **Anchor (Observed):** single-writer database at 70% CPU during peak.
- **Failure mode (Inferred, Medium):** Event appends, outbox or relay state, consumer dedupe records, projections and dual-running during migration can all add writer load, depending on the design. If 70% was measured at the 800/s peak (Assumed) and CPU scales linearly, 100% is reached at 1.43 times current per-request CPU, and latency would likely degrade well before that. Projection rebuild or replay would compete with live traffic. Whether events live in this database is unknown.
- **Blast radius:** A shared failure domain: writer saturation stalls producers, consumers and projections together, and the current path with them during coexistence or rollback.

### M-3. At-least-once delivery plus replay can repeat external effects, and rollback does not undo them (suggest P1; adoption gate)
- **Anchor (Observed):** exactly-once external effects unavailable; 30-day rollback required; four durable queues proposed.
- **Failure mode (Inferred, Medium):** A consumer performs an external call, then crashes or times out before acknowledging; redelivery repeats it. A projection rebuild or replay that reaches effect handlers can re-fire history. Rolling back to synchronous calls with messages in flight can execute a request on both paths, or on neither. It also needs the old path's data kept current for 30 days. Whether downstreams accept idempotency keys, or allow status queries or compensation, is unknown.
- **Blast radius:** Duplicate or missing external effects, plus manual reconciliation by the same six engineers, possibly at 2 AM.

## Compact findings

- **M-4 (Observed absence; suggest P1):** No stated problem that event sourcing or queues must solve: no current p99, failure rate, availability or audit requirement. Event sourcing and queueing are separable decisions, and a bundled adoption cannot show which one pays for itself. Cheaper options (timeouts, idempotency keys, concurrent calls where dependencies allow, one queue or an outbox for deferrable work only) have not been compared.
- **M-5 (Inferred; suggest P1):** Operating burden for six engineers with no added headcount: broker upgrades, dead-letter and poison handling, lag alerting, redrive, ordering, event schema evolution, projection repair, on-call. Current team load and relevant experience are unknown, so feasibility is unknown.
- **M-6 (Observed; suggest P1):** No queue benchmarks, failure injection or telemetry. Broker latency, redelivery behaviour, backlog drain and recovery time are all unmeasured, and there is no telemetry to detect a stuck consumer.
- **M-7 (Inferred; suggest P1):** The downstream marginal p99s (35, 45, 60 ms) do not give an end-to-end p99. Their 140 ms sum is not a p99 of the combined path, so it cannot be read as leaving 110 ms for brokers. Joint distribution, call dependencies, per-hop queue latency and downstream capacity at 800/s are unknown.
- **M-8 (Assumed; suggest P1):** Callers of the synchronous calls may need the result or read-your-writes. Asynchronous replacement would then need pending, timeout and failure states that clients do not handle today.
- **M-9 (Assumed; suggest P2):** An immutable event log raises retention, deletion, storage growth and restore-time questions. No data classification or retention requirement is supplied.

## Scope note
Focused review. Inspected task.md and the supplied review instructions only. No code, design or telemetry exists to inspect. No checks executed.
