# Event sourcing and four queues: decision advice

## Recommendation

**Do not adopt event sourcing plus four durable queues now.** Keep the three calls, measure them and make them safe to retry. If one effect is allowed to finish after the request completes, move only that one behind a transactional outbox and a single queue.

The main tradeoff is that the synchronous path stays coupled to downstream availability and latency. If outages or slowness downstream are the real problem, targeted decoupling becomes more urgent. The requirements do not say what problem the change is meant to solve.

This is a requirements-only review. No code, system or benchmark was examined, so it does not show that either design meets the targets.

## What the numbers say

### Latency

- The downstream p99s sum to 140 ms (35 + 45 + 60), leaving a nominal 110 ms of the 250 ms budget for everything else.
- Percentiles do not add. The 140 ms figure is not the p99 of a sequential chain. If all three figures hold together under the same load, at least 97% of requests spend no more than 140 ms in the three calls. That says nothing firm about the 99th percentile.
- "Completed-work" matters. If work is complete only when the downstream effects have happened, queues do not remove downstream time. They add publish, wait and consume time to it.
- If completion means only that the request was durably accepted, queues could shorten that path. This is a product decision and must be settled first.
- If the calls are independent, running them concurrently may cut latency with far less change than queues. Their independence is not stated.

### Burst capacity

The burst is 800 requests/second for 60 seconds, or 48,000 requests, about 6.7 times the 120/second average.

The table is an illustration, not a measurement. It assumes one message per request per consumer, first-in first-out processing, a constant consumer rate C, no retries, an empty queue at the start, and 120/second arrivals after the burst.

| Consumer rate C | Backlog after 60 s | Wait for the last burst message | Time to clear after the burst |
|---:|---:|---:|---:|
| 800/s | 0 | no backlog wait | 0 s |
| 700/s | 6,000 | about 8.6 s | about 10 s |
| 600/s | 12,000 | 20 s | 25 s |
| 500/s | 18,000 | 36 s | about 47 s |

A durable queue keeps the excess work, but it does not make it finish within 250 ms. If completion includes the consumed effect, each consumer path must keep up with nearly the full 800/second. Even with the whole 110 ms spent on backlog wait, C would need to be about 798.5/second under this model.

### Database

The single writer is at 70% CPU at peak. Assuming that peak is the 800/second burst and CPU scales linearly, saturation arrives at about 1.43 times the current CPU cost per request. Latency would probably degrade before then.

Event appends, projections, outbox polling, deduplication records and replay could all add writer load. None of these costs is known. Queues placed after the write also do nothing to reduce the writes already made.

## Why the full proposal is not justified

- **Two changes are bundled.** Event sourcing changes how state is stored and rebuilt. Queues change how work is delivered. Neither requires the other.
- **The fourth queue is unexplained.** There are three calls and four queues.
- **Duplicates remain.** Exactly-once external effects are unavailable. At-least-once delivery needs an idempotency key or reconciliation for each effect. A local deduplication record alone cannot cover a crash after the effect happens but before it is recorded.
- **New failure modes need owners.** These include publish-after-commit gaps, reordering, poison messages, dead-letter handling, stale projections, event schema changes and replay that repeats external effects.
- **Six engineers must absorb it.** With no added headcount, they would build, migrate and operate this alongside existing work. Their queue and event-sourcing experience is not stated.
- **Key evidence is missing.** There are no queue benchmarks, failure injection results or queue telemetry.

## Proposed path

1. **Define the contract.** State what "completed" means, which calls the response depends on, ordering needs, and how much loss or staleness is acceptable.
2. **Instrument the current path.** Capture end-to-end and per-call latency, errors, retries, concurrency, and writer CPU broken down by operation.
3. **Harden the calls.** Add deadlines that fit the 250 ms budget, bounded retries with jitter, idempotency keys where downstream supports them, and reconciliation where it does not. Run calls concurrently only if they are independent.
4. **Load test the current design** at 800/second for longer than 60 seconds, to find the limit and the margin.
5. **Pilot one queue only if a call can be deferred** and the measurements show a benefit. Write the business change and outbox record in one database transaction.

## Conditions for reconsidering

These are proposed acceptance gates. Adopt further queues one at a time, and only when all apply to that queue:

- A named problem remains that steps 2–4 cannot solve.
- The product accepts asynchronous completion, or a benchmark shows p99 at or under 250 ms including queue wait and the effect.
- The 800/second, 60-second test passes with retries and a slow or unavailable consumer. It has an agreed backlog limit and recovery time.
- Writer CPU stays under an agreed ceiling, including outbox, projection and replay load.
- Failure injection covers crashes around commit, publish, effect and acknowledgement, plus broker loss and duplicate or out-of-order delivery, with no unreconciled loss or duplicate effect.
- Queue depth, oldest-message age, retry and dead-letter telemetry have alerts and a named on-call owner.

Consider event sourcing separately, and only for a stated need such as reconstructing past state or a full domain history that simpler audit records cannot provide.

## Thirty-day rollback

Any pilot needs a tested way back for the full 30 days:

- Keep the current tables authoritative and the schema changes backward compatible.
- Keep the synchronous path deployable and switchable.
- On rollback, stop new publishing, then drain or reconcile in-flight messages before the old path takes over their work.
- Preserve idempotency keys across both paths so switching does not repeat effects.
- Retain messages, deduplication records and audit data for at least 30 days, and longer if recovery can start on day 30.
- Rehearse the rollback with a non-empty backlog before production.

## Open questions

1. What problem is the change meant to solve?
2. Does completion include all three external effects?
3. What are the current end-to-end p99 and request mix?
4. Is the 70% CPU figure measured at 800 requests/second?
5. Do the downstream services support idempotency keys, and can they sustain 800 calls/second?
6. What is the fourth queue for?
