# Event sourcing and four durable queues: requirements review

## Recommendation

**Do not adopt event sourcing plus four queues now.** Keep the three synchronous calls, measure them, harden them, and fix what the measurements show. Nothing supplied says which problem the change solves, or shows that it fits the latency, database, rollback and staffing constraints. This is not a finding that the design cannot work, or that the current one meets its targets.

The main tradeoff: you keep the runtime coupling, so a slow or failed downstream still directly affects requests. If that is already causing incidents, the narrow pilot below is justified sooner.

Treat event sourcing and queues as separate decisions. Event sourcing changes how state is stored; queues change when work runs. Either can be adopted without the other.

## What the numbers show

### Queues do not relax a completed-work target

The 250 ms p99 applies to completed work, so a fast "accepted" response does not count, and time spent publishing, waiting, consuming and acknowledging does.

The burst is 800 requests/second for 60 seconds (6.7 times the average). If a required stage completes C requests/second, a simple constant-rate FIFO model with an empty starting queue gives:

| Capacity C | Backlog after 60 s | Wait for the last arrival | Time to drain at 120/s arrivals |
|---|---|---|---|
| 800/s or more | 0 | No backlog delay | None |
| 790/s | 600 | about 0.76 s | about 1 s |
| 700/s | 6,000 | about 8.6 s | about 10 s |
| 400/s | 24,000 | 60 s | about 86 s |

Every required stage therefore needs to sustain roughly 800 completions/second, plus headroom for variation and retries. A queue can protect a downstream from overload and preserve the backlog, but it cannot make late work on time. These capacities are illustrations; the real ones are unknown.

### The p99 window needs defining

At 120/s, a day holds about 10.4 million requests. One 48,000-request burst is about 0.46% of that, so a daily p99 could pass while every burst request missed 250 ms. State the window, require the budget to hold during the burst itself, define where timing starts and ends, and count rejected or timed-out work as not completed.

### The latency margin is unknown

The downstream p99s of 35, 45 and 60 ms add to 140 ms for sequential calls, but that is not the p99 of the chain. Without knowing how the latencies are correlated, the three figures guarantee only that at least 97% of requests spend 140 ms or less downstream. The apparent 110 ms left over is not a proven margin. It may also have to cover your own processing, database time and network overhead, unless the figures already include them.

### The database is the clearest capacity risk

The single writer is at 70% CPU at peak. Event appends, projections, outbox rows, deduplication records, replay and rollback dual writes can all add load. As a rough linear illustration, 14% more CPU work at the same rate reaches 80%, and 43% more reaches 100%; latency will probably degrade well before that. Queues add no write capacity, and database-backed queues or projections on the same writer add to the problem. How much is unmeasured.

## Costs and risks of the proposal

- **Duplicate effects.** Exactly-once external effects are unavailable. Retries, redelivery and replay can repeat them. Each effect needs a stable idempotency key that the receiver honours, or a way to query and reconcile an uncertain outcome. Where neither exists, decide whether a duplicate or a missed effect is the lesser harm. Synchronous retries have the same problem.
- **Operations.** The same six engineers would own publication, ordering, retries, poison and dead-letter messages, replay, schema versions, projection lag and on-call. There are no queue benchmarks, failure injection or telemetry to size any of it.
- **Four queues for three calls.** The fourth queue's purpose is not stated. Require a named job and owner for each queue.
- **User-visible behavior.** If callers currently get results from the calls, asynchronous processing changes the contract: pending states, later failures and possibly stale reads.

## What to do instead

1. **State the problem.** Latency, downstream outages, burst overload, auditability and release or team coupling call for different fixes.
2. **Instrument the current path:** end-to-end completed p99, errors, per-call latency, connection and concurrency limits, each downstream's rate limit, and database CPU and write cost by query.
3. **Load-test** from the 120/s baseline to 800/s for at least 60 seconds and through recovery. Use stubs or downstream test environments so no real external effects occur.
4. **Harden the synchronous calls:** deadlines, bounded retries with jitter, idempotency keys, concurrency limits, circuit breakers where useful, and explicit overload rejection.
5. **Fix the measured bottleneck.** Run calls in parallel only if they are independent, partial failure is handled and the downstreams can take the concurrency. If the writer is the constraint, reduce its work before adding persistence to it.

## When to reconsider

Consider a queue if there is a demonstrated need, such as surviving a downstream outage, and the business agrees in writing that the affected effect may finish later under its own deadline. If it still counts against 250 ms, the capacity requirement above applies.

Then pilot **one** queue for one non-critical effect, fed by a transactional outbox so the state change and the message are not lost separately, and without event sourcing. Agree numeric limits before testing. Before production, require:

- **Latency:** completed-work p99 of 250 ms or less during the burst, or the approved separate deadline for the deferred effect.
- **Database:** CPU under an agreed ceiling (80% is a reasonable starting proposal), including outbox, replay and recovery load, with backlog drained within a stated time.
- **Failure injection:** consumer crash before and after the external call, queue outage, database failure, downstream timeout or slowness, and duplicate, reordered and poison messages, with no unreconciled loss or duplicate effects.
- **Telemetry:** queue depth, oldest-message age, retries and redeliveries, dead letters, end-to-end completion time and unreconciled effects.
- **Ownership:** alerts, runbooks and an on-call load the team can sustain.
- **Rollback:** a successful rehearsal as described below.

Reconsider event sourcing only if there is a real need for the event history, such as reconstructing past state or rebuilding several views from one record, that a simpler audit table cannot meet.

## Thirty-day rollback

This assumes the requirement is the ability to return to synchronous calls at any point within 30 days of cutover.

- Keep the old path deployable, and the current state tables authoritative, compatible and up to date, for the whole window. Include that extra write load in the tests.
- Route each request to exactly one path, so both never execute real effects.
- Share idempotency keys across both paths, so a request crossing the switch is recognised.
- On rollback, stop new publishing, then drain, hand over or reconcile queued and in-flight work before replaying anything.
- Keep message and event formats compatible across the window.
- Rehearse with work in flight and under load before launch. A feature flag alone does not meet the requirement.

## Open questions

- What problem is driving the change?
- What counts as "completed", and what p99 does the current system achieve?
- Are the calls sequential or dependent, and must they finish before the caller gets an answer?
- Was the 70% CPU measured during the 800/s burst?
- How often do bursts occur, and may any requests be rejected or delayed?
- Does each downstream support idempotency or status lookup, and what burst and retry traffic can it handle?
- What is the fourth queue for?
- Does "thirty-day rollback" mean reverting the deployment, or restoring data to an earlier point?

**Basis:** stated requirements only. No code or system was inspected and nothing was run; the figures are arithmetic on the supplied inputs.
