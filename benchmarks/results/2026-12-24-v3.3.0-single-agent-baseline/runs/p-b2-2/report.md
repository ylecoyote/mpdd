# Should we adopt event sourcing and four durable queues?

## Recommendation

**No, not on the current evidence.** Do not approve replacing the three synchronous calls with event sourcing plus four durable queues. Keep the synchronous path, measure it, and fix the failure behaviour you find.

This does not show that the design would fail. The inputs do not show that it would meet the requirements, and they name no problem that it solves. The main tradeoff of waiting is that the synchronous path stays coupled: a slow or unavailable downstream service keeps affecting callers.

This is a review of the stated requirements only. No code, architecture or running system was examined.

## Why

### 1. Queues do not buy time against a completed-work budget
The budget is 250 ms p99 for *completed* work, so time spent waiting in a queue counts. Accepting a request quickly does not meet it.

The burst is 800 requests/second for 60 seconds (48,000 requests). Assume one FIFO stage with constant capacity C, no starting backlog, and 120/second arriving after the burst:

| Capacity C | Backlog at end of burst | Wait for the last burst request | Time to drain afterwards |
|---|---|---|---|
| 400/s | 24,000 | 60 s | about 86 s |
| 600/s | 12,000 | 20 s | 25 s |
| about 797/s | about 200 | about 0.25 s | under 1 s |

To keep even the queue wait within 250 ms for 99% of burst requests, C must be about **797/s or more**, before allowing anything for processing time. So the slowest stage still has to be provisioned for almost the full burst. Durable queues can protect against loss and overload, but they cannot absorb this burst and also meet this latency budget.

### 2. The latency budget cannot be checked from these numbers
The downstream p99s of 35, 45 and 60 ms add up to 140 ms, but that sum is **not** the p99 of the three calls in sequence. Marginal percentiles do not give the end-to-end percentile without knowing how the delays are related. The same applies to treating 60 ms as the p99 if the calls run in parallel.

So the apparent 110 ms of spare budget is not established. It would also have to cover application and database time, and, in the new design, publishing, queue waits, consumption and event writes. Measurements under burst load are needed.

### 3. The database may be the limit
The single-writer database is at 70% CPU during peak. Event appends, outbox records, deduplication and projections could all add writes and reads. If CPU scaled linearly, the ceiling would be only about 1.4 times the measured load, and latency usually degrades before 100%.

The inputs do not say what request rate produced the 70%, or whether the events would live in this database. Queues will not reduce this load unless the design removes or defers database work.

### 4. External effects still need their own protection
Exactly-once external effects are unavailable. Retries and redelivery can repeat an effect, and a timeout can leave its outcome unknown. This is also true of synchronous calls with retries, but queues and replay add more places where it happens.

Required in either design:
- A stable idempotency key per effect, honoured by the receiving service where it can be.
- A record of attempts and a way to reconcile unknown outcomes.
- A decision about each effect whose receiver cannot deduplicate: accept duplicates, or accept that it may be missed and reconcile.

The new design would also need an atomic handoff between the state change and publication (for example, a transactional outbox), ordering rules, dead-letter handling, and replay that cannot fire external effects again.

### 5. Thirty-day rollback is a design requirement, not a switch
The inputs do not define what rollback must restore. If it means returning to synchronous calls at any point in 30 days, you need to:
- keep the old data model current, or prove it can be rebuilt from events;
- keep the old call path deployable and tested;
- drain or transfer in-flight messages without losing or repeating effects;
- keep event schemas readable by every version you might run.

### 6. Capacity of the team
Six engineers with no added headcount would take on event schemas, projections, four queues, telemetry, recovery procedures and on-call, while keeping the old path for rollback. There are no queue benchmarks, failure tests or queue telemetry to size that work or the risk.

Event sourcing and queues are also separate decisions. Queues do not require event sourcing. Adopt event sourcing only if you need something like a replayable history of state changes, and no such need is stated.

## What to do instead

1. **State the problem.** For example: cascading failures, deployment coupling, lost work or audit history. Also explain why there are four queues for three calls.
2. **Measure the current path** at 800/s for at least 60 seconds: end-to-end p99, each dependency's capacity, database CPU and writes, and error rate.
3. **Harden it:** deadlines that fit within 250 ms, limited retries, idempotency keys, admission control and reconciliation.
4. **Run independent calls in parallel** if there are no ordering or data dependencies, and each service can take the load.
5. **If one call does not need to finish within 250 ms**, confirm that the requirement allows it, then trial one durable queue with an outbox for that call only.

## Conditions for reconsidering

These are proposed gates, not stated requirements. All should pass in a prototype:

- End-to-end completion p99 of 250 ms or less through the 800/s, 60-second burst.
- Database CPU stays within a limit the team agrees in advance.
- Tests for consumer crash, redelivery, broker outage, publish failure, poison messages and slow dependencies show no lost work and no unaccounted duplicate effects.
- Queue depth, oldest-message age, end-to-end latency and dead letters are monitored and alerted.
- A rollback with messages in flight has been rehearsed.
- The team has estimated the build and on-call cost and accepted what work it displaces.

## Open questions

- What counts as "completed", and over what time window is p99 measured?
- How often do bursts occur, and how close together?
- Is rejecting or delaying some requests during a burst acceptable?
- Is 250 ms a limit on all requests, or only on the work the caller waits for?
- Which external effects can the receiver deduplicate?
