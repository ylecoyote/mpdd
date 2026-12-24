# Event sourcing and four durable queues: requirements review

## Recommendation

**Do not adopt this design now.** Keep the synchronous path, measure it, and fix the specific problem the measurements show. Nothing in the inputs shows a need for event history or replay, or that queues would meet the latency budget. This is not a finding that queues or event sourcing cannot work.

The main tradeoff: the synchronous path stays exposed to downstream slowness and outages, and bursts hit dependencies directly.

Treat the two proposals as separate decisions:
- **Queues** buffer work and decouple failures. A queue may be justified for an effect that can finish later.
- **Event sourcing** makes an event log the system of record. It needs its own reason, such as required history or state reconstruction. None is stated, and replacing three calls does not require it.

## What the numbers show

These are calculations from the stated inputs, not measurements of your system.

**Latency**
- The three downstream p99s sum to 140 ms, leaving a nominal 110 ms of the 250 ms budget.
- That 140 ms is not a guaranteed p99 for the chain. Marginal percentiles do not add that way. Without dependence data, a union bound only says that at least 97% of requests spend 140 ms or less in the three calls.
- The inputs exclude your own processing, database time, and queue waits.
- If the budget runs to completion of the work, acknowledging early does not help meet it. If the calls depend on each other, queues add hops to the same chain.

**Burst**
- Suppose a stage starts empty, sees a steady 800 requests/second for 60 seconds, and processes C requests/second in order. The last arrival then waits about 48,000/C − 60 seconds.
- Keeping that wait within 110 ms requires C of about 798.5/second or more. So a queue does not let you provision much below the burst rate and still meet this budget. The full 110 ms is also optimistic, since other work needs part of it.
- At C = 500/second, the backlog reaches 18,000 and the last arrival waits 36 seconds. With arrivals then at 120/second, draining takes about 47 more seconds.
- A p99 target may tolerate some late requests. That depends on the measurement window and burst frequency, which are not given.

**Database**
- The single writer is at 70% CPU during peak. It is not stated whether that peak is the 800 requests/second burst.
- Event appends, outbox polling, deduplication records and projections could all add writer load. If they run on this database, an increase of about 43% in CPU work would reach 100%. Latency would likely degrade well before that.

## Risks the design would add

| Area | Requirement |
|---|---|
| Duplicates | Exactly-once external effects are unavailable. Each effect needs an idempotency key honored downstream, or a way to query and reconcile. Otherwise duplicates or losses must be explicitly accepted. |
| Ambiguous outcomes | A timeout can follow a successful effect. Retries need limits and backoff, or they add load during an incident. This applies to today's synchronous calls too. |
| Atomicity | A database commit and a queue publish can diverge. Use a transactional outbox or equivalent, and count its database cost. |
| Ordering and poison messages | Define which operations must stay ordered, and who handles dead-lettered work and how. |
| Caller contract | "Accepted" is not "completed". Callers need status, failure and compensation behavior. |
| Team load | Six engineers with no added headcount would own four queues, consumers, schema evolution, replay, alerting and on-call. The reason for four queues for three calls is not stated. |

## Thirty-day rollback

Any change needs a rollback that works for the full 30 days:
- Keep the synchronous path deployable and tested, with its data still current.
- Keep schemas readable by both old and new code.
- Fence new publishing, then drain or reconcile in-flight messages before switching a given effect back. Never let both paths execute it.
- Share idempotency keys across both paths.
- Retain messages, events and deduplication records beyond the 30 days.
- Do not replay or shadow-run against live external systems.

Rollback restores code and routing. It does not undo external effects already made.

## What to do next

1. **Define the goal.** State what is wrong today (latency, outages, burst overload or auditability), what "completed" means, and which effects may finish later.
2. **Measure the current path.** Record end-to-end p50 and p99, errors, the database share of CPU and latency, and downstream capacity and rate limits at 800/second for at least 60 seconds, using test doubles or sandboxes for external effects.
3. **Harden the synchronous path.** Add deadlines and idempotency. Run calls in parallel only if they are independent and partial failure is acceptable.
4. **If one effect can be deferred and measurements justify it,** trial one queue with an outbox for that effect. Leave event sourcing out.

## Gates for any queue trial

- p99 to completion stays at or below 250 ms under the burst, including queue wait, unless that effect's requirement is formally changed.
- The writer stays under an agreed CPU limit with headroom.
- Failure injection (consumer crash, broker outage, downstream slowness, lost response after success, poison message) shows no unexplained loss or duplicate effects.
- Queue depth, oldest-message age, retries and dead letters are monitored and alerted on.
- Rollback is rehearsed with messages in flight.
- A named owner and on-call load fit within the six engineers.

## Confidence

Confidence is moderate to high that adoption is premature. No queue benchmarks, failure injection or queue telemetry exist. Confidence is low on how any particular design would perform. The recommendation could change if there is a firm requirement for event history, or for surviving downstream outages with deferred completion, and a measured trial passes the gates.
