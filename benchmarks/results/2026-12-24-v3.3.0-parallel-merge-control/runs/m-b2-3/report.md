# Event sourcing and four durable queues: requirements review

## Recommendation

**Do not adopt event sourcing plus four queues now.** Keep the three synchronous calls, measure the path and harden it. The inputs name no problem that this design solves, and give no evidence that it can meet the latency budget or fit on the database.

This means "not justified yet", not "shown to fail". It rests on the stated requirements alone: no code, architecture or runtime data was examined, and nothing was tested.

The main tradeoff: the calls stay coupled, with limited ability to buffer overload. A slow or failed dependency keeps affecting requests until something else contains it.

Event sourcing and queues are separate decisions. Queues do not require event sourcing. Event sourcing needs its own reason, such as authoritative history, reconstructing past state or rebuilding several read models from events. None is stated.

## Why

### 1. Queues cannot hide the burst inside a 250 ms completion budget

I read "completed work" as all downstream effects finished, not just the request acknowledged. If it means only durable acceptance, the budget and the product promise need restating.

The burst is 800 req/s for 60 s, or 48,000 requests. For one required stage that completes C req/s (C below 800), with constant arrivals and an empty FIFO queue at the start, the backlog after 60 s is (800 − C) × 60:

| Stage capacity | Backlog at 60 s | Wait for the last arrival | Drain time once arrivals fall to 120 req/s |
|---|---|---|---|
| 600 req/s | 12,000 | 20 s | 25 s |
| 700 req/s | 6,000 | about 8.6 s | about 10 s |
| 790 req/s | 600 | about 0.76 s | under 1 s |
| 800 req/s or more | 0 | no growth (variability still queues) | none |

These are illustrative capacities, not measurements. To keep even the queue wait under 110 ms through the whole burst, a stage needs about 798 req/s. So every required stage must handle essentially the peak rate anyway. A durable queue can absorb short jitter and preserve work, but delayed work still misses the budget.

### 2. The latency figures do not establish a budget

35 + 45 + 60 = 140 ms, but percentiles do not add. If the calls run in sequence, all the figures guarantee is that at least 97% of requests spend no more than 140 ms in the three calls. They do not give the p99 of the sum, so the apparent 110 ms of headroom is not assured.

That remainder must also cover application, database and network time, and under the proposal, publishing, queue waits, consumption and redelivery. It is unknown whether the calls run in sequence or in parallel, whether these p99s hold at 800 req/s, and whether today's system meets 250 ms at all.

For sizing concurrency and connection pools: at 800 req/s, each 250 ms of average time in the system means about 200 requests in flight.

### 3. The database is the most visible risk

It is a single writer at 70% CPU at peak. Event appends, publication records, consumer deduplication state and projections can all add load, depending on the design and where each is stored. Replays and projection rebuilds would compete for the same capacity if they use this database.

As a rough linear illustration only, if the whole 70% scaled with this traffic, 21% more CPU per request would reach 85% and 43% more would reach 100%. Latency usually degrades before saturation. The real added cost is unknown, as is how much of the 70% belongs to this path and whether it was measured at 800 req/s. Neither queues nor event sourcing by itself adds write capacity.

### 4. Duplicates and unknown outcomes must be designed for

Exactly-once external effects are unavailable. Durable delivery with retries means a handler can run more than once, for example if it performs an effect and crashes before acknowledging. Each external effect needs one of:

- an idempotency key the receiver honors, retained longer than the longest retry or replay;
- a way to query the outcome before retrying;
- reconciliation or compensation, with a named owner and an accepted risk of duplication or loss.

Replaying events must never repeat external effects. The same ambiguity exists today when a synchronous call times out, so this is worth fixing now.

### 5. Thirty-day rollback is a design constraint

I read this as being able to return to the synchronous path at any point in the 30 days after cutover, including day 29. That requires:

- current state kept correct and authoritative, or maintained by a tested reverse projection (the extra writes count against the database);
- the old code path kept deployable and tested;
- backward-compatible event and database schemas, and data retained for at least 30 days;
- in-flight and dead-lettered messages drained or handed to exactly one owner, so nothing is dropped or performed twice.

Rollback cannot undo external effects already sent. If the requirement instead means rewinding data by 30 days, it needs restating.

### 6. The same six people would carry all of it

They would own publication, retries, poison messages, ordering, schema evolution, projections, replay, reconciliation, alerting, on-call and the migration, with no added headcount. There are no queue benchmarks, failure injection results or telemetry to size that load. It is also unexplained why three calls need four queues. Each queue needs a stated purpose, owner and failure policy.

## What to do now

1. **Define the target.** Name the problem to solve: lost effects, downstream outages reaching users, p99 misses and audit history call for different fixes. Define "completed", the p99 measurement window and how often the burst occurs. The window matters: if the 120 req/s average includes the burst, the 48,000 burst requests are under 1% of traffic in any window longer than about 11 hours, so a long-window p99 can hide the burst entirely. Set a p99 target for the burst itself.
2. **Measure the current path** at 120 req/s and at 800 req/s for at least 60 s, including a slow and a failed dependency: end-to-end latency, per-call time, errors and timeouts, database CPU and writes per request, locks, connection pools and each downstream's capacity.
3. **Harden the synchronous calls:** deadlines that fit the budget, bounded concurrency, limited retries with jitter, idempotency keys, reconciliation and explicit load shedding. Run calls in parallel only where they have no ordering or data dependency (parallel p99 is still not guaranteed to be 60 ms).
4. **Reduce database load** where profiling points.
5. **Agree failure behavior:** what the caller sees when each dependency is slow or down.

## When to reconsider

Pilot **one queue**, without event sourcing, if a measured problem remains and a specific effect is allowed to finish after the request, with its own agreed deadline. This also applies if the problem is downstream outages: a queue helps only where delayed completion is acceptable. Treat that as an explicit change to the requirement. Use a transactional outbox (the message committed in the same database transaction as the state change) or equivalent, and measure its database cost.

Before production, the pilot should pass these gates, which are my proposals and not given requirements:

| Test | Pass condition |
|---|---|
| 800 req/s for 60 s with realistic downstream latency | Required work meets p99 ≤ 250 ms; deferred work meets its own deadline and drains its backlog in an agreed time |
| Database under that load | CPU stays below a ceiling agreed in advance (I suggest 80%, to leave room for replay and variation) |
| Crashes before and after each effect and acknowledgment, broker loss, slow consumer, duplicates, reordering, poison messages | No lost or unaccounted-for work; duplicates suppressed or reconciled; recovery within an agreed time |
| Rollback rehearsal with messages in flight and data representing 30 days | Old path restored with no lost or repeated effects |
| Operations | Alerts on queue depth, oldest-message age, retries and dead letters; named owners; exercised runbooks |

## Questions that could change the answer

- What problem is the change meant to solve?
- Must all three results exist before the work counts as complete, or be returned to the caller?
- Do the calls depend on each other or need ordering?
- Can each downstream sustain 800 req/s, and does it support idempotency keys or status lookup?
- What does the database's 70% consist of?
- Is there an audit or history requirement that justifies event sourcing on its own?

I am confident that adopting the full proposal now is premature. I do not know whether the current design meets the latency budget or survives the burst.
