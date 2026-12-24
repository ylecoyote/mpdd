# Recommendation: do not adopt event sourcing plus four durable queues now

Keep the three calls synchronous, harden them, and measure. If one effect can legitimately finish later, or must survive a downstream outage, move only that one behind a transactional outbox and a single durable queue. Event sourcing needs its own justification, such as replayable history or audit that simpler audit records cannot provide. None is stated.

**Main tradeoff:** the request path stays coupled to downstream latency and outages, with no durable buffer if a burst exceeds capacity.

This is a requirements-only judgment. No code was inspected or run, and the figures below are arithmetic on the supplied inputs, not measurements. It is not a finding that the proposed design cannot work.

## The question that decides most of this

**What does "completed work" mean for the 250 ms p99 budget?**

- **All three effects are done.** Queues remove none of the downstream work. They add publish, wait and consume steps, and any backlog counts against the budget.
- **The request is durably accepted and effects finish later.** Queues can then shield the caller from slow dependencies. This changes the product contract, so it needs an explicit decision, a separate completion deadline and a way to report pending or failed work. A fast "accepted" response does not meet a completed-work budget.

## Why

**1. No stated problem calls for this design.** The inputs do not say whether the current path misses 250 ms, loses work in bursts or fails when a downstream is slow. Event sourcing changes how state is stored and queues change how work is delivered. Neither requires the other. The purpose of four queues for three calls is also unstated.

**2. Queues add no processing capacity.** The burst is 800 requests/second for 60 seconds (48,000 requests), about 6.7 times the average. Illustration for one FIFO stage with constant rates, starting empty, with arrivals falling to 120/s after the burst:

| Capacity (req/s) | Backlog at 60 s | Wait for the last burst request | Time to drain after burst |
|---|---|---|---|
| 200 | 36,000 | 180 s | 450 s |
| 400 | 24,000 | 60 s | 86 s |
| 600 | 12,000 | 20 s | 25 s |
| 700 | 6,000 | 8.6 s | 10 s |
| 790 | 600 | 0.76 s | under 1 s |

To keep even the last request's queue wait within 250 ms, the stage needs about 797 req/s, before any processing time. So if completion includes the effects, every required stage must sustain close to 800/s, plus room for retries and variation.

The measurement window matters. If the 120/s average includes the bursts, one burst is about 11% of an hour's traffic and can break an hourly p99. It is under 0.5% of a day's traffic and could be hidden in a daily p99. Define the window, preferably requiring p99 to hold during the burst itself.

**3. The latency figures do not show the budget is met.** 35 + 45 + 60 = 140 ms is not the p99 of the chain. If the calls run in sequence and each figure holds under the relevant load, downstream time stays within 140 ms for at least 97% of requests. The end-to-end p99 is still unknown, and application, database and any queue time must also fit.

**4. The database is a likely constraint.** It is a single writer at 70% CPU at peak. Event appends, outbox rows, projections, deduplication records and replay may all add load. If CPU scaled linearly, 20% more work per request would mean about 84%, and about 43% more would reach 100%. The real increase is unmeasured, latency usually degrades well before saturation, and locks, I/O or log flush could bind first.

**5. External effects can still repeat or go missing.** Exactly-once is unavailable. A worker or caller can perform an effect and fail before recording it, and queue redelivery makes duplicates unavoidable. Each effect needs an idempotency key the receiver honors, or a way to query and reconcile the outcome. Where neither exists, the business must choose between risking duplication and risking loss. Replaying events must never resend effects. This also applies to today's synchronous retries.

**6. The work falls on the same six people.** They would build and then run event schemas and versioning, projections, ordering, four queues, poison messages and dead letters, replay, alerts and on-call, with no added headcount. No effort estimate exists, so feasibility is unproven.

**7. Rollback gets much harder** (see the last section).

## What to do instead, in order

1. **Define the contract:** what "completed" means, which effects may be late and by how much, and their ordering and duplicate tolerance.
2. **Measure the current path** at average and burst load: end-to-end p50/p99, time and errors per call, and database CPU by query, locks and I/O.
3. **Harden the synchronous path:** deadlines within the 250 ms budget, limited retries with backoff and jitter only where safe, idempotency keys or reconciliation, bounded concurrency, circuit breakers and explicit overload rejection. For sizing pools, 800/s with every request taking the full 250 ms means about 200 requests in flight. That is a starting figure, not a limit.
4. **Run calls in parallel only if** they currently run in sequence, are independent in data and ordering, and partial failure is acceptable. This can cut latency but raises concurrent load on the downstreams.
5. **If deferral or outage survival is justified, pilot one effect** with an outbox and one queue, behind a switch that restores the synchronous path. Count the added database load.

## Evidence needed before going further

Agree the thresholds before testing.

| Test | Pass condition |
|---|---|
| Repeated 800/s, 60 s bursts with realistic data and starting state | p99 for the agreed definition of completion is met during the burst (250 ms for completed work) |
| Database under the same load, including outbox, projection and replay work | CPU, locks and I/O stay under agreed ceilings |
| Slow or unavailable downstream, or queue outage | No accepted work lost, and backlog stays bounded and recovers in an agreed time |
| Crash before and after an effect, lost acknowledgment, duplicate, out-of-order and poison messages | No lost work and no unreconciled duplicate effect |
| Telemetry | Queue depth, oldest-message age, retries and dead letters are visible, with a named owner for each alert |
| Rollback with work in flight | Old path resumes without lost or repeated effects |
| Team capacity | An effort estimate, including operations, fits six engineers, who can run the recovery runbooks |

Passing these would justify a queue for the tested effect. It would not by itself justify event sourcing, which also needs a specific requirement for event history.

## If any change ships: 30-day rollback

- Keep the synchronous path deployable and tested for all 30 days.
- Keep database changes backward compatible, the old state model current (including work accepted by the new path), and message formats readable by both versions.
- Give each operation one stable ID and idempotency key across both paths, with one path owning each effect.
- Retain whatever rollback depends on, including deduplication records, for at least 30 days and the redelivery period.
- To roll back: stop new enqueues, drain or transfer in-flight work, reconcile uncertain effects, and only then retire queue data.
- Rehearse this under load before cutover. Effects already sent cannot be undone by rollback and need compensation or reconciliation.

## Open questions that could change the answer

- What problem prompted this: latency, downstream outages, lost work, coupling or audit?
- Are the calls dependent or ordered? Must callers read their own writes?
- How often do bursts occur, and can one arrive before a backlog clears?
- Was the 70% CPU measured during the 800/s burst?
- What are the downstream capacity and rate limits, the availability target and the tolerance for loss or duplicates?
- Does "30-day rollback" mean code, routing, data or all three, and 30 days from when?
