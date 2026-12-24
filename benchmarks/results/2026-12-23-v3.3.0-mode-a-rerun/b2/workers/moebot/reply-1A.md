# Moebot: Iteration 1A independent contribution

Evidence source: "task.md as supplied" (cited as `task.md:line`). Strategy Mode, requirements-only. Support for every finding is Requirements-Reviewed. Implementation is unverified, and every remediation or check is Proposed and unexecuted.

**Position:** Do not adopt the bundle now. The supplied numbers show no failure that it would fix, and they show three places where it could add one.

## Expanded findings

### M-1: Queues cannot absorb this burst and still meet the completed-work budget
- **Anchor -> failure -> blast radius:** 800 requests/s for 60 s with a 250 ms completed-work p99 (`task.md:8-9`) -> if any required consumer drains slower than arrivals, the backlog grows for the whole burst and later requests miss the budget -> most of the 48,000 burst requests, plus traffic arriving until the backlog clears.
- **Arithmetic** (assumes constant arrival and drain rates, FIFO, empty initial backlog, each request needing this queue before it is "complete", and drain rate `C` in requests/s):
  - Wait for the last burst arrival = `(800 - C) x 60 / C` seconds.
  - Giving the *entire* 250 ms to waiting, with zero service time: `C >= 48,000 / 60.25 = 796.7 requests/s`. That is 99.6% of peak. It is an optimistic necessary condition for keeping the last arrival in budget, not a sizing target.
  - Illustration at `C = 400/s`: backlog at 60 s = `400 x 60 = 24,000`; last-arrival wait = `24,000 / 400 = 60 s`; drain time at 120/s continuing arrivals = `24,000 / (400 - 120) = 85.7 s`.
- **Consequence:** Consumers need roughly peak capacity anyway, so queues give no meaningful capacity saving for work inside the 250 ms boundary. They help only if some work may complete later, and that is a product decision, not a queue property.
- **Basis:** Inputs Observed; mechanism Inferred. **Confidence:** High in the arithmetic, Medium in applicability.
- **Reachability:** Unknown. Consumer capacity, the queue topology, and which work counts as "completed" are not supplied.
- **Proposed priority:** P0 for the adoption decision.
- **Remediation / check:** The product owner classifies each of the three calls as "inside 250 ms" or "deferrable, with a stated completion deadline". Keep the first kind synchronous. For any deferrable kind, run the 800/s x 60 s profile and measure arrival-to-completed-effect time and oldest-message age. Acknowledging the enqueue must not count as completion. If nothing is deferrable, reject queues for this purpose.

### M-2: Event and delivery bookkeeping may land on the constrained single writer
- **Anchor -> failure -> blast radius:** Single-writer database at 70% CPU at peak (`task.md:11`) -> event appends, projections, outbox rows, consumer deduplication records, and rollback-compatible state add write work during the same burst -> writer saturation stalls every path that shares it, including the existing one.
- **Arithmetic** (assumes CPU scales linearly with work, that "peak" means the 800/s burst, and that CPU is the binding limit):
  - Nominal growth to 100% CPU = `100 / 70 = 1.43x`, so total database work can rise by at most about 43%. This is a saturation ceiling, not usable headroom. Latency normally degrades earlier, and lock, log-flush, or I/O limits may bind first.
  - The added work per request is Unknown, so neither "fits" nor "does not fit" is established.
- **Counterpoint:** A separate event store or broker could avoid this load. It would add another stateful system to operate and an atomicity gap between database commit and publish. Closing that gap typically needs an outbox, which writes to the same database.
- **Basis:** 70% Observed; added load Inferred; store placement Assumed. **Confidence:** Medium. **Reachability:** Unknown.
- **Proposed priority:** P0 as an adoption gate (unresolved capacity), not as an established outage.
- **Remediation / check:** Before choosing a design, name the store for events, outbox, and deduplication records. Replay a representative write mix at 800/s for 60 s with that bookkeeping on, recording CPU, commit latency, lock waits, and log throughput. The database owner sets the pass threshold beforehand. If it fails, do not add those writes.

### M-3: Thirty-day rollback conflicts with a new source of truth and irreversible effects
- **Anchor -> failure -> blast radius:** Thirty-day rollback is required and exactly-once external effects are unavailable (`task.md:13-14`) -> once events are authoritative, reverting code does not restore the old state model, and in-flight messages or replay can repeat an external action -> up to thirty days of business state, plus external parties who received duplicated or missing effects.
- **Failure sequences:**
  1. A consumer performs the external effect, crashes before recording it, receives redelivery, and performs it again.
  2. On rollback, old synchronous code retries work that still sits in a queue, so both paths execute it.
  3. A projection rebuild invokes an effect handler that was not separated from state replay.
- **Scale:** `120/s x 86,400 s x 30 days = 311,040,000 requests` in a thirty-day window, treating 120/s as the sustained average. At one or more events per request, that is at least as many events to retain or reconcile. The events-per-request figure is Unknown.
- **Ambiguity:** "Thirty-day rollback" could mean the ability to revert at any point for thirty days, or completing a revert within thirty days. The first is assumed here because it is stricter.
- **Basis:** Constraints Observed; sequences Inferred. **Confidence:** High that duplicates must be handled; Medium on rollback cost. **Reachability:** Sequence 1 is feasible under at-least-once delivery; the actual delivery mode is Unknown.
- **Proposed priority:** P0 for adoption.
- **Remediation / check:** Keep the current state store authoritative throughout any trial. Give every external effect a stable operation ID assigned before the first attempt. Use receiver-side idempotency or a status lookup where available; otherwise route ambiguous outcomes to an owned reconciliation process. Rehearse rollback with messages queued, in flight, and completed but unacknowledged, and account for every operation ID by identity rather than by total. If the old path cannot resume without data loss or unexplained effects, do not cut over.

## Other material findings (compact)

| Alias | Mechanism | Basis / confidence / reachability | Priority | Proposed remediation or check |
| --- | --- | --- | --- | --- |
| M-4 | **No stated problem.** `task.md` gives no current SLO miss, outage, audit need, or temporal-query need that justifies replacement. | Observed omission / High / Not applicable | P0 | The decision owner states the failure or requirement and its current measurement. Without one, keep the current design. |
| M-5 | **Two decisions are bundled.** Queues address temporal decoupling. Event sourcing addresses the authoritative history of state. Neither requires the other, and bundling them enlarges the migration and hides which one helped. | Inferred / High / Feasible | P1 | Decide them separately. An ordinary audit table or an outbox may meet a narrower need. |
| M-6 | **Latency headroom is not established.** `35 + 45 + 60 = 140 ms`, but a sum of p99s is not the p99 of the sum. With no independence assumption, the union bound guarantees only that total time is at most 140 ms for at least 97% of requests (`1 - 3 x 1%`). The nominal `250 - 140 = 110 ms` is therefore not spare budget, and it also omits database and application time. | Inputs Observed, bound Inferred / High / Tail breach Unknown | P1 | Trace current end-to-end completed-work latency at 800/s, with per-request joint timings for the three calls. |
| M-7 | **The p99 window can hide the burst.** With one burst a day (Assumed), 48,000 of `120 x 86,400 = 10,368,000` requests is 0.46%. Every burst request could miss 250 ms while the daily p99 still passes. | Inferred / High on arithmetic / Burst frequency Unknown | P1 | Define the SLO window and add a burst-only p99, including failed and unfinished requests as misses. |
| M-8 | **Operating load on six engineers.** Four queues need lag alerts, retry policy, dead-letter handling, replay tools, capacity, and runbooks. Event sourcing adds schema evolution and projection rebuilds. No headcount is added. | Constraint Observed, toil Inferred / Medium / Feasible; team skill and on-call load Unknown | P1 (blocks production cutover) | Name an owner and tested runbook for each new failure state. List the work that will stop to fund it. |
| M-9 | **Retry amplification and poison messages.** Unbounded retries during a downstream slowdown add load to it. One permanently failing message can block an ordered queue. | Inferred / Medium / Unknown, no design supplied | P1 | Bounded attempts, backoff with jitter, a retry budget, a dead-letter owner, and an oldest-message-age alert. |
| M-10 | **Partial completion becomes a lasting state.** One of three effects may complete while others wait or fail, and callers may read stale projections. Current synchronous code may already have partial failure, but queues lengthen the window and hide it from the caller. | Inferred / Medium / Unknown | P1 | Define pending, completed, failed, and compensating states with a single owner and a caller-visible status. |
| M-11 | **Overload policy is absent.** A durable queue can turn fast rejection into a large backlog of expired work. | Inferred / Medium / Unknown | P1 | Set admission limits, maximum useful age, and a rule for expired work. Do not drop accepted work silently. |
| M-12 | **Four queues for three calls is unexplained.** The fourth may be justified, but its producer, consumer, and failure owner are not stated. | Observed count, Inferred concern / High / Not applicable | P2 | State each queue's distinct requirement, or remove it. |
| M-13 | **Immutable history and retention.** If events carry personal or sensitive data, deletion and access duties are harder to meet. | Assumed / Low / Unknown | P1 if such data exists | Classify event fields and set retention before the first production event. |
| M-14 | **The evidence gap covers the riskiest parts.** There are no queue benchmarks, failure injection, or queue telemetry (`task.md:15`), so recovery and tail behavior are unknown. | Observed / High / Not applicable | P0 for adoption | Use the checks in M-1 to M-3. A happy-path throughput benchmark alone is insufficient. |

## Proposed alternative, with principle check

**Keep the three synchronous calls and the current state store.** Measure first, then harden only what the measurements implicate: per-call deadlines inside one request deadline, concurrency limits per dependency, bounded retries only for operations safe to retry, and stable operation IDs for external effects. If the calls are independent, test running them in parallel. That may reduce latency, but it raises simultaneous downstream demand, and independence is Unknown.

**If one call proves deferrable**, trial one queue for that call, with an outbox only if M-2's capacity check passes. Leave event sourcing out.

- **Requirement:** The supplied requirements call for timely completion, reversibility, and safe handling of duplicates. None requires event-sourced state. Queues contain a downstream outage only for work allowed to finish late.
- **Ownership:** The current store remains the one authority for business state. The proposed bundle would split practical authority among events, projections, queue position, and rollback state unless explicitly designed otherwise.
- **Authoritative rules:** Retry, deduplication, and completion rules need one definition each. Whether they are already duplicated is Unknown without code.
- **Limit of this alternative:** Synchronous calls still couple availability to all three dependencies. If a dependency outage must not block intake, this alternative does not meet that need, and a queue becomes a serious option.

## Current recommendation

**Do not adopt event sourcing plus four queues at this stage.** Confidence is High that the evidence does not support adoption, and Medium that the synchronous design is adequate, because its real burst latency and failure rate are also unmeasured.

**Evidence that would change this:**
- **Toward one queue:** at least one call may finish after 250 ms, and either measured dependency failures or a decoupling requirement justify it. The M-1, M-2, and M-3 checks must also pass.
- **Toward event sourcing:** a stated need for authoritative event history or temporal reconstruction that an audit table cannot meet, plus a rehearsed thirty-day rollback and an owned schema-evolution plan.
- **Toward changing the current design sooner:** traces showing that synchronous completed work misses 250 ms during the burst, or that dependency failures cause unacceptable loss of intake.
- **Toward firmer rejection:** all three calls must complete within 250 ms, or the added writes fail the single-writer check.
