# Event sourcing and four durable queues: requirements review

## Recommendation

**Do not adopt the proposed design now.** Keep the current source of truth and the three synchronous calls, measure them, and harden them.

The main tradeoff: the synchronous path stays coupled to downstream availability and has no durable buffer for bursts or outages. If accepted work must survive a downstream outage, state that requirement, because it could change this advice.

This does not show that queues cannot work here. The inputs do not show that they can, and they name no problem the design is meant to solve. This advice rests only on the stated requirements and simple arithmetic. No code, architecture or running system was examined.

## Why

**1. Queues do not remove work from a completion deadline.**
The 250 ms p99 applies to completed work, so a fast acknowledgement does not meet it. Publish, persist, queue wait, consume, processing and state updates all count.

The burst is 800 requests/second for 60 seconds (48,000 requests), 6.7 times the average. For one first-in, first-out stage with steady capacity C below 800/s, starting empty and receiving 120/s after the burst:

| Capacity C (req/s) | Backlog after 60 s | Wait for the last burst arrival | Drain time after burst |
|---|---|---|---|
| 790 | 600 | about 0.8 s | about 1 s |
| 700 | 6,000 | about 8.6 s | about 10 s |
| 400 | 24,000 | 60 s | about 86 s |

Even if queue wait could use the whole 250 ms, C would have to be about 797/s. So every stage in the completion path needs roughly 800/s plus margin for variation, including while consumers scale, rebalance or restart. A queue absorbs a burst by delaying it, which this budget mostly does not allow.

**2. Define the p99 window.**
At 120 requests/second average, a day holds about 10.4 million requests, and 1% of that is about 104,000. If there is one such burst a day, a daily p99 could pass even if all 48,000 burst requests missed 250 ms. Say whether the target applies per minute, during bursts or over a longer period.

**3. The latency margin is unproven.**
35 + 45 + 60 = 140 ms, but this is not the p99 of the three calls in sequence, and the nominal 110 ms left over is not a measured margin. Marginal p99s say nothing about correlation. Without more data, they guarantee only that at least about 97% of requests spend 140 ms or less in the three calls. It is also unknown whether the figures were measured at 800/s, or whether the calls must run in order.

**4. The database is a likely constraint.**
It is a single writer at 70% CPU at peak. Event appends, projections, outbox rows, deduplication records and replay can all add writes. If CPU scaled linearly, about 43% more cost per request would saturate it, and latency is likely to degrade before that. The added cost is unmeasured. Draining a backlog also prolongs the high load. Queues do not add writer capacity. It is unstated whether "peak" means the 800/s burst, and whether anything besides CPU limits the writer.

**5. Duplicates and uncertain outcomes remain.**
Exactly-once external effects are unavailable. A consumer can cause an effect and fail before acknowledging it, so assume redelivery. Each effect needs one of:

- an idempotency key the receiver honors;
- a way to query the outcome and reconcile;
- an explicit business decision to accept possible duplicates or possible loss.

The design also needs publishing tied to the database commit (for example through an outbox), rules for ordering, partial completion and poison messages, and replay that never repeats external effects. Callers need a defined contract if results are no longer in the response. Timeouts on the current synchronous path are just as ambiguous if you retry, so check that now.

**6. Event sourcing is a separate decision.**
Queues do not require it. Consider it only if you need to rebuild state from history or need that history as the authoritative record. Neither need is stated. Audit history alone may need only an append-only audit table.

**7. The same six engineers absorb all of it.**
With no added headcount they would own event schemas and versioning, projections and rebuilds, ordering, retries, dead-letter handling, replay, lag alerts and on-call for four queues. There are no queue benchmarks, failure injection or queue telemetry to start from. It is also unexplained why three calls need four queues.

## Thirty-day rollback

I read this as the ability to return to synchronous processing at any point in the 30 days after cutover. Please confirm. It requires:

- the old path kept runnable;
- the existing data model kept current and authoritative, or a tested way to convert back;
- state and schema changes that the old code can still read and write;
- a way to stop intake, then drain or hand over in-flight work without losing or repeating effects;
- idempotency keys or a record of completed effects shared by both paths;
- a rehearsed rollback, including with a backlog present.

Switching traffic back, or a feature flag alone, is not enough.

## What to do next

1. **State the problem.** Latency, downstream outages, lost work, audit history, burst handling and team decoupling call for different and often smaller fixes.
2. **Define the requirement.** Set the p99 window, what "completed" means, which calls the caller must wait for, how often bursts occur, whether work may be rejected or delayed during them, and what loss or duplication is acceptable.
3. **Measure the current path:** end-to-end and per-call latency distributions, errors, timeouts, retries, database CPU, locks and write cost.
4. **Harden it:** deadlines that fit within 250 ms, idempotency keys, bounded retries, concurrency limits, overload rejection and fewer database writes. Run calls in parallel only if their data, ordering and failure handling are independent.
5. **Load test** at 800/s for at least 60 seconds with production-like data, injecting slow, failed and timed-out downstream calls.

## When to pilot a queue

Pilot only if **both** are true: evidence or a stated requirement shows that one effect needs durable deferral, and either the product owner agrees it may finish outside the 250 ms budget or a test shows it still meets it. Being able to defer a call is not by itself a reason to queue it.

The pilot is **one queue with a transactional outbox, without event sourcing**, for that effect. Agree these pass conditions beforehand:

| Gate | Pass condition |
|---|---|
| Need | A named requirement that the hardened synchronous path fails |
| Latency | Completed-work p99 at or below 250 ms in the agreed window, at 800/s for 60 s, including a cold or scaling start. Deferred work has its own approved deadline |
| Backlog | Drains within an agreed time, including after a downstream outage |
| Database | CPU stays under an agreed ceiling (for example 80%) with all new writes, including during drain |
| Failure | Killed producers and consumers, broker outage, lost acknowledgements, slow downstream and redelivery cause no lost accepted work and no unhandled duplicates |
| Operations | Alerts exist for lag, oldest-message age and dead letters, a named owner fits current capacity, and recovery has been rehearsed |
| Rollback | Reversal succeeds with work in flight and remains workable for 30 days |

These are proposed criteria, not measured results. Each further queue needs the same evidence.

## What could change this advice

Measurements showing that the synchronous path cannot meet the latency or reliability needs, a requirement for reconstructable history, or a proven queue platform the team already runs would each justify reassessing.
