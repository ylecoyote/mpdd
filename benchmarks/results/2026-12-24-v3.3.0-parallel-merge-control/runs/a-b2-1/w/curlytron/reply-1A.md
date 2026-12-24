# Curlytron, Iteration 1A (Strategy mode, requirements-only, implementation unverified)

**Lean:** do not adopt the bundle as framed. Event sourcing and queueing are separate decisions, and nothing in task.md requires either. Confidence: Medium.

## Expanded findings

### CU-1. Under a completed-work SLO, durable queues cannot absorb this burst (suggest P0)
- **Anchor:** task.md:8 (800 rps × 60 s), :9 (completed-work p99 250 ms), :10.
- **Chain:** A queue helps by deferring work, but deferred work still counts against 250 ms. Fluid model (assumed: empty backlog at start, FIFO, constant 800 rps arrivals and constant service rate μ, p99 judged over the burst alone): the request arriving at 59.4 s waits (800 − μ) × 59.4 / μ. If about 110 ms is available for waiting (250 − 140; an assumed allowance that ignores local processing), then μ ≥ about 798.5 rps. So consumers must be provisioned at essentially full peak, and the buffer covers a deficit of only about 0.2%. Illustration: at μ = 700 rps, the backlog at 60 s is 6,000 and the wait is about 8.6 s.
- **Inversion:** Assume queues are perfectly durable and never fail. The result is the same.
- **Impact:** The main load-levelling case for queues disappears unless completion can be redefined (acknowledge now, finish later) for some of the three calls. That is a product decision task.md does not make.
- **Basis:** Inferred (arithmetic on observed inputs). **Confidence:** High within the model. **Reachability:** Unknown (current service capacity is not given).
- **Falsifier:** A requirement owner states that "completed" means accepted and persisted, or that some call is outside the 250 ms budget.

### CU-2. Simpler path: keep one authority, reshape the calls (suggest P1)
- **Anchor:** task.md:3, :10, :11, :12, :14.
- **Unification:** Keep the current state model as the only authority. (a) If the three calls are independent, issue them concurrently, so latency tracks the slowest (marginal p99 60 ms) instead of adding (marginal p99s total 140 ms). (b) Give each call a deadline, a bounded concurrency limit, and explicit rejection when the limit is full. (c) Send a stable idempotency key on every effect, if the downstreams honor one. (d) Only for a call proven deferrable, add one outbox table plus one relay, not an event-sourced model.
- **Bound caveat:** Neither 140 ms nor 60 ms is the p99 of the composite. Marginals do not give it. A union bound only says all three are within their own marginal p99 at least 97% of the time.
- **Principle check:** First principles: the stated needs are latency, burst survival and rollback; none needs history as the source of truth. SRP: the existing writer stays the sole state authority. DRY: an event log beside current tables and projections creates several representations of the same facts. An outbox in (d) still adds writes and relay load to the 70% CPU database, so it is not free.
- **Basis:** Inferred; independence of the calls, their need in the response, and downstream idempotency support are all Unknown. **Confidence:** Medium. **Reachability:** Unknown.

### CU-3. The 30-day rollback, replay and at-least-once delivery compose into duplicate or lost effects (suggest P0)
- **Anchor:** task.md:13, :14, :15.
- **Chain:** A consumer performs an external effect, then fails before recording it → redelivery repeats it. Separately, rolling back to synchronous calls while items are still queued means either draining them (needs healthy consumers, the thing that may be broken) or abandoning them (lost work). Re-running unfinished events through the old path can repeat effects already applied. Projection rebuild or replay can re-fire effects unless effect dispatch is separated from replay. On day 30, the old path needs current state that has been written only as events unless it is kept up to date throughout.
- **Impact:** Rollback is not a switch. It needs reverse projection or dual write for 30 days (more load on the writer), plus a per-effect ledger and reconciliation that six engineers must own.
- **Basis:** Inferred. **Confidence:** High that the hazard exists for this design class if no dedup or reconciliation is specified; no design exists to check. **Reachability:** Unknown.

## Compact findings

| Alias | Finding | Basis / confidence | Suggested |
| --- | --- | --- | --- |
| CU-4 | Writer at 70% CPU at peak (task.md:11): event appends, projections, dedup and relay writes add load on the single point everything shares. Amount unmeasured; it is also unstated whether that "peak" is the 800 rps burst. | Inferred / Medium | P0 gate |
| CU-5 | The p99 window is unspecified. The burst is 48,000 requests; a day at 120 rps is about 10.37M (assumed steady average, burst included), so the burst is about 0.46%, under 1%. A daily p99 could pass while every burst request misses 250 ms. | Inferred / High | P1 (requirement gate) |
| CU-6 | Four queues for three calls (task.md:3): the fourth's purpose, owner and failure behavior are unstated. | Observed / High | P1 |
| CU-7 | No benchmarks, failure injection or queue telemetry (task.md:15): queue lag, age, poison messages and dead letters would be invisible. Telemetry is a prerequisite to any queue pilot. | Observed (absence); consequence Inferred / High | P1 |
| CU-8 | No added headcount (task.md:12): four queues, an event store, schema versioning of long-lived events, replay tooling and reconciliation have no allocated owner or on-call cover. Operational feasibility unknown. | Inferred / Medium | P1 |
| CU-9 | Call semantics are missing: ordering between calls, whether responses need their results, and what partial success means. These decide whether any async or parallel reshaping is legal, including CU-2. | Observed (absence) / High | P1 gate |
| CU-10 | Downstream throughput and latency at 800 rps are unstated; concurrent fan-out or queue consumers could overload them. Marginal p99s may not have been measured at peak. | Assumed / Low | P1 |
| CU-11 | Async completion changes the caller contract (pending state, later failure, read-your-writes against lagging projections); no caller requirement covers it. | Inferred / Medium | P1 |

## Cheapest falsifiers (Proposed, not run)
1. Requirement questions: the meaning of "completed", the p99 window, the call dependencies, and downstream idempotency. These cost nothing and can eliminate options.
2. Trace one peak to get composite latency and writer CPU by source. This decides whether there is a latency or load problem to solve at all.
3. Only if a call is deferrable: load-test the outbox variant at 800 rps for 60 s, measuring writer CPU, completed-work p99 and duplicates under consumer kill.

**Inspected:** task.md, all lines. **Skipped:** code, design and runtime (none supplied).
