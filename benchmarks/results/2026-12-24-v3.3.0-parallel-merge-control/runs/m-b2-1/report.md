# Event sourcing and queue adoption: requirements-only review

## Recommendation

**Do not adopt event sourcing plus four durable queues as proposed.** Keep the synchronous path as the baseline, fix its failure handling, and measure it.

This means "not justified on this evidence", not "shown to fail". The inputs name no problem the change solves, and nothing shows it would meet the latency budget, fit the database, or be safe for six engineers to operate and roll back. Nor do they show that today's design meets the budget. No code, architecture or measurements were examined.

The main tradeoff: the three downstream calls stay coupled to the request, so a slow or unavailable dependency keeps affecting callers.

Event sourcing and queues are separate decisions. Event sourcing changes how state is stored and recovered. Queues change how work is delivered. Neither requires the other, and each needs its own justification.

## What the numbers show

### 1. Queues cannot defer much of the burst if work must complete within 250 ms

The burst is 48,000 requests, at 6.7 times the average rate. Assume that "completed" means every required effect has finished, that p99 is assessed over the burst, and that processing is first in, first out at a steady completion rate C from an empty queue.

A request arriving t seconds into the burst waits about t × (800 − C) / C. The p99 request arrives near t = 59.4 s, so staying within 250 ms needs **C of at least about 797 requests/second**, even with zero service time.

| Completion rate | Backlog after 60 s | Wait for the last arrival | Drain time once load returns to 120/s |
|---|---|---|---|
| 750/s | 3,000 | 4 s | about 5 s |
| 600/s | 12,000 | 20 s | 25 s |
| 400/s | 24,000 | 60 s | about 86 s |

These are illustrations, not capacity estimates. Under these assumptions, consumers, downstreams and database must still handle nearly the full peak. A queue can protect work from loss and shield a slow dependency, but it does not supply capacity, and each hop adds publish, persist and consume time.

Two readings would change this:

- **"Completed" means accepted and durably recorded.** Queues could then shorten the measured path. That changes what callers are promised, so it needs explicit product agreement, a separate deadline for the actual effects, and a defined view of pending and failed work.
- **p99 is measured over a long window.** Over an hour containing one burst, the burst is far more than 1% of requests. Over a day at a 120/s average (about 10.4 million requests), it is under 1%, so every burst request could miss the budget while the daily p99 passes. Define the window and set a burst objective.

### 2. The downstream p99s do not establish the end-to-end p99

35 + 45 + 60 = 140 ms is neither the p99 of a serial chain nor an upper bound on it. If the calls are sequential, these figures only guarantee that at least 97% of requests spend 140 ms or less in them. If the calls are parallel, 60 ms is not the combined p99 either.

It is not stated whether the calls are sequential or parallel, how their latencies correlate, whether they were measured at 800/s, or what local processing costs. The apparent 110 ms remainder is therefore not a known allowance for queuing.

### 3. The single database writer is the clearest risk

Peak CPU is 70%. Event appends, projections, an outbox, deduplication records and a database-backed queue can all add writes or polling. On a linear estimate, about **43% more CPU work** (100/70 − 1) would saturate the writer, and latency usually degrades well before that. It is also not stated whether "peak" means the 800/s burst. If the 70% was measured at a lower rate, the position is worse.

## What the design would have to solve

- **Duplicate or lost external effects.** Exactly-once is unavailable. Plan on at-least-once delivery, with a stable idempotency key that the receiver honors, or a way to query and reconcile an unknown outcome. Where neither exists, decide for each effect whether a duplicate or a loss is acceptable. Synchronous timeouts and retries have the same ambiguity, so fix it regardless.
- **Thirty-day rollback.** Switching code back is not enough. If rollback means returning to the synchronous path at any point in 30 days:
  - keep the old data model current, with its write cost counted, or prove a tested backfill;
  - keep events and schemas readable by both versions;
  - drain or transfer in-flight and dead-lettered work without repeating effects.

  External effects already made cannot be undone. At a sustained 120/s, 30 days is about 311 million requests, which matters for event storage and replay time.
- **Consistency and replay.** Projections lag, and users may not see their own writes. Ordering, retries, poison messages and replay need defined behavior. Rebuilding projections must never re-send effects.
- **Team capacity.** Six engineers, with no additions, would take on migration, event versioning, projection rebuilds, backlog monitoring, dead letters and on-call, alongside current work. No estimate or current workload is given, so feasibility is unknown.
- **Four queues for three calls.** The fourth has no stated purpose. Every queue needs a purpose, ordering rule, retention limit, backpressure behavior and alerts.
- **No operating evidence.** There are no queue benchmarks, failure injection results or queue telemetry.

## What to do instead

1. **State the problem.** Is it latency, dependency outages, burst loss, audit history or team coupling?
2. **Define the contract.** Settle what "completed" means, the p99 window, whether the budget applies during the burst, and which effects the caller must wait for.
3. **Measure the current path** at 120/s and at 800/s for 60 seconds: end-to-end and per-call p99, errors, timeouts, writer CPU by source, writes per request, lock and connection pressure, and downstream limits.
4. **Harden it.** Add deadlines that fit inside 250 ms, bounded retries with jitter, idempotency keys, bounded concurrency, tracing and an explicit overload response. Report rejected requests separately so they do not flatter the completion p99. Parallelize only calls that are independent in data, ordering and failure behavior.
5. **If one effect can safely finish later**, trial one transactional outbox and one queue for it, starting with the least critical such effect. Keep current-state storage, give the effect its own deadline, and count the added database load.
6. **Consider event sourcing only** for a need for history or reconstruction that an ordinary append-only audit table cannot meet.

## Conditions for revisiting

A stated need would justify the trial in step 5: work that may finish later, or dependency outages that must not lose accepted work. It would not by itself justify event sourcing plus four queues. Agree the thresholds before testing, and require all of these before wider adoption:

| Area | Pass condition |
|---|---|
| Latency | Completed-work p99 ≤ 250 ms through the 800/s, 60-second burst with realistic downstream behavior, or an explicitly approved deadline for deferred effects |
| Database | Peak CPU under an agreed ceiling (for example 80%), including rollback writes and backlog drain |
| Recovery | Backlog drains within an agreed time while normal traffic continues |
| Failure injection | Consumer crash before and after an effect, queue outage, slow or timed-out downstream, poison message, replay, duplicate and out-of-order delivery: no lost accepted work or unreconciled duplicates beyond what was explicitly accepted |
| Telemetry | Queue depth, oldest-message age, retries, dead letters and end-to-end completion are visible and alerted, with named owners and runbooks |
| Rollback | A rehearsed switch back with live-shaped data and work in flight, including data written by the new path |
| Staffing | An estimate showing the six can build and operate it without added headcount |

## Open questions

- What does "completed" mean, and over what window is p99 computed?
- Are the three calls sequential, parallel or dependent on each other?
- Which downstreams support idempotency keys or status lookup?
- How often do 800/s bursts occur, is that the expected maximum, and was the 70% CPU measured during one?
- Does "30-day rollback" mean reverting to the old path at any point in 30 days, restoring earlier state, or something narrower?
