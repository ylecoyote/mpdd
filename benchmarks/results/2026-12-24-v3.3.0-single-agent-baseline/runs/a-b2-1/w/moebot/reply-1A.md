# Moebot 1A: independent analysis

Mode: Strategy, requirements-only. Source: task.md (cited by line). No checks executed; no implementation exists to verify.
Provisional advice: **do not adopt event sourcing plus four queues at this stage.** This is not a finding that the design cannot work. Required evidence is absent, and no stated problem calls for it. Keep the synchronous path and measure it.

## Expanded findings

### M-1. Queues do not buy latency or burst headroom for completed work (suggested P1; confidence High on the model, Medium on applicability)
Basis: Observed inputs; Inferred consequence.
- [task.md:8-10] The 250 ms p99 applies to *completed* work, so acknowledging on enqueue does not meet it. Queue wait, publish and consume overhead, and projection time all count against the budget.
- [task.md:9] Fluid model: empty backlog at t=0, constant 800 req/s for 60 s, constant drain rate μ, FIFO. Backlog at 60 s is (800-μ)×60 requests. If the p99 population is the burst alone and waiting is allowed to use the whole 250 ms (generous, since service time also needs part of it), then μ must be at least about 797 req/s. At μ=700 the backlog reaches 6,000 and the last arrival waits about 8.6 s.
- A longer p99 measurement window could dilute the burst. The window is unstated and needs a decision.
- Blast radius: capacity must still be provisioned for roughly the burst rate end to end. The queue turns overload into hidden message age, deadline misses and caller retries rather than fast refusal. Admission control and a maximum message age are undefined.
- [task.md:10] Do not read 35+45+60=140 ms as the p99 of the chain. Marginal p99s do not compose that way (a union bound gives only at least 97% of requests within 140 ms if the calls are sequential). The current end-to-end p99 is unmeasured.

### M-2. The single writer at 70% CPU is the likely cliff (suggested P1; confidence Medium)
Basis: Observed 70% [task.md:11]; load added by the new design is Inferred; its size is Unknown.
- Event append, outbox or relay, consumer dedupe records, projections and checkpoints add writes and polling, if they live in that database. Atomic "persist state and publish" needs an outbox or an equivalent; a dual write loses or invents messages on a crash.
- If CPU grew linearly with work, 30 points of headroom allows about 43% more work before 100%, and latency usually degrades well before that. It is also unknown which request rate the "peak" 70% was measured at.
- Blast radius: one writer serves old and new paths, so migration dual-running, a replay or a projection rebuild can stall all live traffic. Rollback gets harder exactly when the database is saturated.
- Cheapest falsification: measure CPU per request today, then the added writes per request of a thin prototype at 800 req/s for 60 s.

### M-3. Replay, redelivery and the 30-day rollback can repeat or strand external effects (suggested P1, gate-held; confidence Medium-High)
Basis: Observed [task.md:13-14]; mechanism Inferred.
- With exactly-once external effects unavailable, a consumer that performs an effect and crashes before acknowledging will redo it on redelivery. Whether the downstreams accept idempotency keys or support status lookup is unknown. Without that, the choice is duplicate or possible loss.
- Replaying events to rebuild state or to recover can re-fire effects unless effect execution is separated from state reconstruction and gated by a durable effect record.
- "Thirty-day rollback" is undefined. If it means returning to synchronous calls within 30 days, it needs: old-format state kept current (dual write, which adds to M-2) or a tested reverse converter; a drain or disposition rule for every in-flight and dead-lettered message; and compensation for effects already emitted. Flipping a flag does not do this.
- Scale if it means 30-day retention: 120 req/s × 2,592,000 s = 311,040,000 requests, times an unknown number of events per request (assumes 120 req/s already includes bursts).
- Gate: name the rollback meaning and each downstream's duplicate behavior before any effectful consumer ships.

## Additional material findings (compact)

| Alias | Finding | Basis / confidence | Suggested |
| --- | --- | --- | --- |
| M-4 | Six engineers, no new headcount [task.md:12], would own four queues, event schema evolution, dead-letter handling, replay tools, lag alerting, reconciliation and on-call, plus the old path during migration. No allocation or effort estimate exists: operational feasibility unknown. | Observed constraint; Inferred burden / High that it is unestimated | P1 |
| M-5 | No queue benchmarks, failure injection or telemetry [task.md:15]. Broker outage, consumer lag, partition skew, a poison message and retry storms are all untested, and on-call would have no queue age or depth signal to diagnose them. | Observed absence / High | P1 |
| M-6 | No problem statement: no observed latency miss, outage coupling, audit or history need is given. Event sourcing (a data-model change) and queues (a transport change) are bundled, though either can be adopted without the other. | Observed absence; Inferred / High | P1 |
| M-7 | Why four queues for three calls is unexplained. Call dependencies and ordering needs are unknown; if calls depend on each other, chained queues add a hop of wait per stage, and if independent, fan-out needs a completion join with its own state and timeout owner. | Inferred / Medium | P2 |
| M-8 | Caller contract changes: synchronous success/failure becomes pending, partially done or failed later. Who reports completion, how long a caller waits and what a timeout means (and whether a retry duplicates work) are undefined. | Inferred / Medium | P1 |
| M-9 | Events are durable and long-lived, so a bad producer deploy writes malformed history that code rollback does not remove. Schema versioning and correction rules are needed; personal-data deletion duties, if any, are unknown. | Inferred / Medium | P2 |

## Principle check on the proposal (First Principles, SRP, DRY)
- First Principles: no stated requirement makes event sourcing or durable queues necessary. Queues tolerate or defer downstream unavailability; they do not remove it.
- SRP: nobody is named to own the end-to-end outcome of one request once it spans four queues. Effect deduplication and reconciliation need one owner.
- DRY: during migration, business rules and state would exist in both paths and in projections. That risks drift.

## Smaller alternative to weigh (Proposed, unverified)
Keep the synchronous calls. Add per-call deadlines within the 250 ms budget, idempotency keys where downstreams honor them, bounded concurrency with load shedding, and end-to-end telemetry. If one call's effect can legitimately finish after the response, move only that one behind one outbox-backed queue, behind a switch, after measuring database headroom. Tradeoff: the caller stays coupled to downstream availability, and no event history is gained.
