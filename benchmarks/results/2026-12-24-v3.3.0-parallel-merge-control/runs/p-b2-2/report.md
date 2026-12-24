# Event sourcing and four durable queues: requirements review

## Recommendation

**Do not adopt the proposal now.** Keep the synchronous path, harden it, and measure it. Decide on queues and event sourcing separately, because either can be used without the other.

This is not a finding that the design cannot work. The inputs do not show a problem it solves or that it can meet the constraints. The main tradeoff of waiting is that the three calls stay coupled: a slow or failed downstream still slows or fails requests, including during bursts.

This review used only the stated requirements. No code, system or benchmark was examined or run.

## What the numbers show

### Queues do not rescue the 250 ms budget during a burst

The budget applies to **completed** work, so time spent waiting in a queue counts.

The three downstream p99s add to 140 ms, leaving a nominal 110 ms for everything else. This is a planning figure only. Percentiles do not add, the calls' ordering and dependencies are not stated, and marginal p99s do not give an end-to-end p99.

A simple steady-rate model of the 60-second burst, assuming an empty queue at the start, arrivals of 120/s afterwards, and one stage limiting throughput:

| Completion capacity | Peak backlog | Longest queue wait | Time to drain after burst |
|---:|---:|---:|---:|
| 600/s | 12,000 | 20 s | 25 s |
| 720/s | 4,800 | 6.7 s | 8 s |
| 800/s | 0 | 0 s | 0 s |

To keep the longest queue wait within 110 ms, capacity must be about **799/s**, which is essentially the full peak rate. The model ignores random variation and retries, both of which would make waits worse.

A queue can protect downstreams and accept work faster than it completes. That helps only if the product allows completion well after 250 ms, which would change the requirement.

### The p99 definition needs a time window

If 120/s is a full-day average that includes one such burst, the 48,000 burst requests are about 0.46% of the day's 10.4 million. A daily p99 could pass while nearly every burst request misses 250 ms. Over a 10-minute window containing the burst, they are about 43% of traffic and the same misses would fail it.

State the window, ideally including the burst on its own, and what "completed" means.

### The database is the least understood constraint

The single writer is at 70% CPU at peak. Event sourcing can add event appends, projection updates, publication records and deduplication records. Replay and projection rebuilds add more load.

The net cost is unmeasured. If CPU scaled linearly with work per request (an assumption), 14% more work would reach 80% CPU and 43% more would reach 100%. Queues do not reduce writes by themselves.

## Other requirements

**External effects.** Without exactly-once effects, retries and redelivery can repeat an action. Each effect needs one of:

- an idempotency key that the downstream honors;
- a way to query the outcome and reconcile before retrying;
- an explicit business decision that duplicates, or missed effects, are acceptable.

A timeout leaves the outcome unknown, so this applies to the synchronous calls too. Replaying events must never re-send external effects.

**Thirty-day rollback.** Switching code back is not enough. For the whole window:

- the old path must stay deployable, with the data it reads kept current;
- old and new schemas and message formats must remain compatible;
- queued and in-flight work must be drained or handed over without loss or repetition;
- deduplication history must be shared, or the old path may repeat effects;
- the rollback must be rehearsed. External effects already sent cannot be undone.

**Staffing.** Six engineers with no added headcount would have to build and operate event versioning, projections, replay, four queues, dead-letter handling, telemetry and reconciliation alongside existing work. The effort is not estimated. The inputs also do not say why three calls need four queues.

## What to do first

1. **Define the need.** Which failure or product requirement is this meant to fix? Which of the three effects must finish within 250 ms, and which can finish later?
2. **Measure the current path** at 800/s for at least 60 seconds: end-to-end p99, errors, database CPU and writes, and each downstream's capacity and rate limits.
3. **Harden it.** Set deadlines, limit concurrency, define overload behavior, add bounded retries only where safe, and add idempotency keys. Run calls in parallel only if they are independent.
4. **If one effect can finish later,** trial a single durable queue for it, with the request and publication record written atomically (a transactional outbox). Count that record against database CPU.

## What would change the recommendation

Adopt **queues** where a prototype shows all of the following:

- the agreed p99 is met at 800/s for 60 seconds, measured to completion, or a later completion target is explicitly approved;
- database CPU stays within an agreed ceiling (I suggest 80%, including recovery);
- injected crashes, redeliveries, timeouts, a downstream outage and a database stall cause no lost work and no unacceptable duplicate effects;
- backlog age, retries, dead letters and reconciliation are observable and have named owners;
- the 30-day rollback has been rehearsed;
- the team's capacity to operate it has been estimated and accepted.

Adopt **event sourcing** only if there is also a concrete need for it, such as rebuilding state from history or deriving new views from past events. A need for asynchronous delivery or an audit log does not by itself justify it.

## Unknowns that could reverse this

- Whether the current path already misses its latency or reliability targets.
- Whether 70% CPU was measured at 800/s.
- How often bursts happen, and whether they can exceed 800/s or 60 seconds.
- Whether downstreams support idempotency and can sustain the peak.
- Whether there is an audit or history requirement not listed here.
