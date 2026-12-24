# Moebot, Iteration 1A (independent analysis)

Mode A, Strategy anchoring, requirements-only. Evidence support for everything below is Requirements-Reviewed. All checks are Proposed and unexecuted.

**Provisional position:** do not adopt the event sourcing plus four queues bundle on these inputs. This is not a finding that the design cannot work. Nothing supplied shows that it can, or what problem it solves.

## Expanded findings

### M-A: Queues cannot buffer the burst and still meet completed-work p99
- **Anchor:** task.md:8-9 (800 req/s for 60 s; completed-work p99 250 ms), task.md:15 (no benchmarks or telemetry).
- **Failure:** the budget counts completion, so backlog is latency. Fluid model (FIFO, empty queue at burst start, constant rates, zero service time, p99 taken over the burst's own requests): the slowest stage must sustain about 797 req/s or more. This is a necessary condition, not a sufficient one. At an illustrative 700 req/s, backlog reaches 6,000, the last arrival waits about 8.6 s, and draining takes about 10 s more at 120 req/s arrivals.
- **Blast radius:** the SLO is missed for much of the burst while producers still report successful enqueues. Consumers must be provisioned for close to burst rate anyway, so the usual load-levelling benefit does not carry over. Extra queue hops also spend latency budget.
- **Basis / confidence:** arithmetic Inferred from Observed inputs; actual stage capacity unknown. High on the bound, Low on whether it would be violated.
- **Reachability:** the burst is a stated input; a capacity shortfall is Unknown.
- **Suggested priority:** P1, held by a gate. Cheapest check: load-test one representative durable hop plus consumer at 800 req/s for 60 s, measuring end-to-end completion and oldest-message age.

### M-B: The single-writer database is the likely cliff, and the proposal adds writes to it
- **Anchor:** task.md:11 (single writer at 70% CPU at peak), task.md:3 (event sourcing).
- **Failure:** event appends, projection updates, publish bookkeeping (outbox), consumer dedup records and replay can all land on that writer. Assuming linear CPU and that the 70% was measured at this peak, total per-request write cost can grow at most about 1.43x before 100%, and about 1.14x under an assumed 80% operating ceiling. Projection rebuilds or catch-up after an outage compete with live traffic.
- **Blast radius:** writer saturation stalls every request path, including the legacy path kept for rollback if it shares the database.
- **Basis / confidence:** the 70% is Observed; write amplification and database placement of the event store are Assumed. Medium.
- **Reachability:** Unknown until writes per request are measured.
- **Suggested priority:** P1, held by a gate. Check: count added writes per request and replay the peak against a production-shaped database copy. What the 70% peak corresponds to in req/s must be established first.

### M-C: Thirty-day rollback is not a flag flip once events and queues hold the truth
- **Anchor:** task.md:13 (30-day rollback), task.md:14 (no exactly-once external effects).
- **Failure:** reverting on day N needs legacy state that stayed current (dual write or a projection into the old schema), a defined disposition for in-flight and dead-lettered messages, and a way to know which external effects already fired. Replaying or re-driving work during rollback can repeat those effects. At the 120 req/s average, 30 days is about 311 million requests, so rebuilding state at rollback time has an unmeasured and possibly long duration.
- **Blast radius:** during an incident the team must choose between staying on the broken path and risking lost or duplicated external effects.
- **Basis / confidence:** Inferred; High that a mechanism is required, Unknown whether one is feasible. "30-day rollback" is also undefined: the right to revert the architecture within 30 days, or to unwind 30 days of data.
- **Reachability:** any rollback after the first production write.
- **Suggested priority:** P1, held by a gate. Check: define the rollback semantics, then drill a rollback with in-flight, dead-lettered and already-effected items, reconciling each identity against an independently recorded expectation.

## Other material findings (compact)

| Alias | Finding | Basis / confidence | Suggested priority |
| --- | --- | --- | --- |
| M-D | At-least-once delivery, consumer crash between effect and ack, and visibility timeouts make duplicate external effects a routine path (task.md:14). Idempotency keys or a reconciliation route per downstream is needed; whether the three downstreams support either is not stated. | Inferred / High on need | P1, gate |
| M-E | Six engineers with no added headcount (task.md:12) would own four queues, dead-letter triage, redrive, event schema versioning, projection rebuilds, dual paths during rollback and on-call. No owner, rotation or effort ceiling is given. Ownership proposed; operational feasibility unknown. | Inferred / Medium | P1, gate |
| M-F | No benchmarks, failure injection or queue telemetry (task.md:15). Backlog, poison messages and stalled consumers would be invisible at 2 AM. Telemetry is a precondition of cutover, not later hardening. | Observed gap, Inferred consequence / High | P1, gate |
| M-G | The problem is not stated: no current p99, error rate, outage history or coupling pain. Without a baseline, no benefit can be tested. | Observed / High | P1, gate |
| M-H | 35, 45 and 60 ms (task.md:10) are marginal p99s. Their 140 ms sum is not an end-to-end p99, and the remaining 110 ms is not a real queue budget. Joint latency, call dependencies and serial or parallel order are unknown. | Inferred / High | P1 |
| M-I | Why four queues for three calls is unexplained. Each extra queue adds a hop, a failure mode and an ownership surface. Ordering needs between the stages are unstated. | Observed / High | P2 |
| M-J | Publishing to a queue and writing the database is a dual write. A crash between them loses or orphans work unless an outbox or equivalent exists, and that adds load to M-B. | Inferred / Medium | P1, gate |
| M-K | Under downstream slowness, retries with no admission limit, backoff or message expiry can turn a 60 s burst into a longer backlog or retry storm. Overload behavior (reject, shed or defer) is undefined. | Assumed / Medium | P1, gate |
| M-L | The p99 measurement window and population are undefined. Over a window much longer than the burst, the same backlog can fall inside or outside the top 1% differently, so the acceptance test is ambiguous. | Observed gap / High | P1, open decision |
| M-M | Cheaper alternative to evaluate first: keep synchronous calls, run independent ones in parallel, set timeouts and idempotency keys, instrument, and defer asynchronously (outbox plus one queue) only work that does not need to complete inside 250 ms. Applicability depends on dependencies not stated. Event sourcing should be justified separately, by an audit or history requirement if one exists. | Assumed / Medium | Proposal, not a defect |

Principle note on M-M (provisional): it keeps one authoritative state in the existing database and adds no second source of truth. The proposal as framed puts truth in an event log while rollback likely keeps legacy tables, which creates two authorities needing reconciliation.
