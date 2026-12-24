# Event sourcing and four durable queues: requirements-only review

## Recommendation

**Do not adopt the combined change now.** Keep the three synchronous calls, measure them, and harden them. Revisit queues for a specific call, and event sourcing separately, only when a measured problem or a stated requirement calls for it.

The main tradeoff: the calls stay coupled, so a slow or failed dependency still affects the request, and you defer any benefit from history and replay.

This is not a finding that queues or event sourcing cannot work. The inputs do not show that they would, and they state no problem (outage coupling, audit history, replay) that the change is meant to solve.

## Why

### 1. Queues do not buy burst headroom under a completion deadline

The burst is 48,000 requests in 60 seconds, about 6.7 times the average rate. A queue can absorb it, but the 250 ms budget applies to **completed** work, so time waiting in the queue counts.

In a simple model (steady arrivals, first-in first-out, empty queue at the start, fixed processing capacity C requests/second):

| C | Backlog after 60 s | Wait for the last arrival | Time to drain, if arrivals fall to 120/s |
|---|---|---|---|
| 400 | 24,000 | 60 s | about 86 s |
| 600 | 12,000 | 20 s | 25 s |
| 800 | 0 | 0 s | none |

Even if queue wait could use the whole 250 ms, keeping 99% of burst requests in budget needs C of about **797/s**. The consumers, the database and the downstream services must therefore handle nearly the full 800/s anyway.

If p99 is measured over a much longer window, the burst could be diluted. Define the window before relying on that.

Returning "accepted" early would not meet the requirement unless the business redefines "completed".

### 2. The latency budget is unproven, with or without queues

The 35, 45 and 60 ms figures are separate p99s. Their sum, 140 ms, is **not** the p99 of the three calls in sequence, and 110 ms is not a guaranteed remainder. The tail of the total depends on the joint distribution, which is not given. Local processing, database time and tail correlation under load are also unknown.

Queues add publish, delivery and wait time. They can shorten completion only if they let work overlap, and independent calls can often be run concurrently without a queue.

### 3. The database is the most exposed constraint

It is a single writer at 70% CPU during peak. Event appends, projections, outbox rows and deduplication records can all add load, depending on the design.

If CPU scaled linearly and that peak is the 800/s burst, about 43% more CPU work per request would reach 100%. A practical operating ceiling would be hit much sooner. Both conditions are assumptions to test. Queues can slow writes down to protect the database, but the resulting wait counts against the 250 ms.

### 4. Duplicate and uncertain effects remain your responsibility

Exactly-once external effects are unavailable. Durable delivery normally means messages can be redelivered, and a timeout can leave you not knowing whether an effect happened. This is also true of synchronous calls with retries.

For each external effect, decide:

- Does the destination honor an idempotency key, and for how long?
- Can you query the outcome after a timeout?
- Which is worse, a duplicate or a missed effect?
- Who reconciles the cases that cannot be resolved automatically?

Replaying events must never re-issue external effects. A local deduplication table alone cannot close the gap between performing an effect and recording it.

### 5. Thirty-day rollback is a design requirement, not a switch

I read this as "able to return to the synchronous path for 30 days after cutover". Confirm that reading. It requires:

- the old path kept deployable and tested;
- current state kept in a form the old code can read, preferably by leaving the existing tables authoritative;
- additive schema changes only;
- one idempotency identity shared by old and new paths;
- a procedure to stop intake, then drain or fence in-flight messages so nothing runs twice or is lost.

If events become the source of truth, rollback also needs a verified way to rebuild the old state. Effects already sent cannot be rolled back.

### 6. Six engineers would take on a larger operating surface

Four queues bring retries, dead letters, ordering, poison messages, message versioning, lag alerts and replay. Event sourcing adds schema evolution and projection rebuilds. There is no added headcount, queue telemetry, benchmark or failure testing. These inputs do not support an effort estimate, or a claim that the team can or cannot carry the load.

## What to do instead

1. **Baseline the current system.** Measure end-to-end p99, per-call latency, error rate, database CPU and write cost, and in-flight requests, under an 800/s, 60-second test with realistic data and stubbed or sandboxed effects.
2. **Harden the synchronous path.** Set deadlines within the 250 ms budget, bounded retries with jitter, idempotency keys, concurrency limits and explicit overload rejection. Run independent calls concurrently if ordering and failure semantics allow. Rejected requests are not completed work, so report them separately.
3. **Test failures.** Inject a slow dependency, a failed dependency, timeouts after an effect succeeds, and database saturation.
4. **If one call is the problem and may finish later,** get that deadline change approved, then pilot **one** queue with a transactional outbox. Do not add event sourcing to the pilot.

## Conditions for reconsidering

All of these should hold:

- A named problem that the simpler fixes did not solve.
- A benchmark at 800/s for 60 seconds, plus agreed margin, that meets p99 ≤ 250 ms to completion with acceptable database CPU.
- Passing tests for redelivery, consumer crash, broker outage, backlog recovery and uncertain external outcomes.
- Telemetry for queue depth, oldest-message age, retries, dead letters and end-to-end latency.
- A rehearsed rollback with in-flight work.
- A named owner and on-call plan within the six engineers.
- For event sourcing specifically, a requirement for history, audit or reconstruction that ordinary tables plus an audit log cannot meet.

## Questions that could change the advice

- What problem are the queues and event sourcing meant to solve?
- Must all three effects finish within 250 ms?
- Are the calls independent, and are they made in sequence today?
- Does the 70% CPU figure correspond to the 800/s burst, and how often does that burst occur?
- What are the four queues, and does every request pass through all of them?
- Does the current system meet the budget today?

## Limits of this review

This rests only on the listed requirements. No code, architecture or running system was examined, and nothing was benchmarked. The table and the capacity figures are idealized arithmetic, not predictions.
