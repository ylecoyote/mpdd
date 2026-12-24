# Larrynator: Iteration 1A (independent analysis)

Mode: Strategy, requirements-only. Implementation unverified. Source for all anchors: `task.md`.

**Position:** do not adopt the event-sourcing plus four-queue design on the supplied evidence (confidence High that adoption is not justified yet; Unknown whether a narrower queue design could later work).

## Expanded findings

**L-1. Queues do not buy burst capacity under a completed-work deadline** (suggested P0, confidence High within the model)
- **[Anchor]** `task.md:7-9`: 800 req/s for 60 s; "Completed-work p99 budget of 250 ms".
- **[Invariant]** In a FIFO fluid model (empty at t=0, constant arrival λ=800/s, constant bottleneck capacity μ<λ), the arrival at time t waits (λ−μ)t/μ. Assumed: p99 is judged over the burst window, so the p99 arrival is at t=59.4 s. A queue wait of at most 0.25 s then needs μ ≥ 800·59.4/59.65 ≈ 796.6 req/s, even with zero service time.
- **[Failure state]** Any bottleneck materially below 800/s accepts work and completes it late. With μ=700/s (illustrative), backlog at 60 s is 6,000 and the last arrivals wait about 8.6 s. The design must provision for about the full burst rate anyway, so buffering does not replace capacity. If completion includes several queued stages, their waits add and the requirement is tighter.
- **Basis:** Inferred (arithmetic on stated inputs). If the SLO window is long enough that the burst is under 1% of requests, this bound does not apply. The window is unstated.

**L-2. Event sourcing adds work to the one resource with a stated limit** (suggested P1; gate-blocking, confidence Medium)
- **[Anchor]** `task.md:11`: single-writer database at 70% CPU during peak.
- **[Invariant]** Under an assumed linear CPU model, a new design that multiplies writer CPU per request by m needs 0.70·m < 1.0, so m < 1.43. This is an optimistic ceiling, not a safe target, because latency degrades before saturation.
- **[Failure state]** Event append plus projection updates, publish/outbox records and consumer dedup state on the same writer push m past the ceiling. The writer then becomes the μ<λ bottleneck of L-1.
- **Basis:** the 70% is Observed. m is unknown. It is also unknown whether "peak" means the 800 req/s burst, and whether the new records would share this writer.

**L-3. At-least-once delivery turns retries into duplicate external effects, and dual writes can lose work** (suggested P1; gate-blocking, confidence High for the mechanism)
- **[Anchor]** `task.md:14`: exactly-once external effects unavailable. `task.md:15`: no failure injection.
- **[Invariant]** For each intent ID, the external effect is applied once in business terms. A committed state change and its publication are either both eventually true or neither.
- **[Failure state]** A consumer performs the effect, crashes before acknowledging, and redelivery repeats it. Separately, a commit succeeds and the publish fails (or the reverse), leaving state and queue divergent.
- **Basis:** Inferred. Reachability depends on whether downstreams accept idempotency keys, which is unknown. The same hazard may already exist with synchronous retries, which is also unknown.

## Compact entries

- **L-4 (rollback).** `task.md:13`. A 30-day rollback needs the old synchronous path to read state written by the new one, in-flight messages drained or transferred, and no re-issue of completed effects. Event-sourced state as the source of truth breaks this unless the old representation is kept current, and that costs writer CPU (L-2). Inferred. Suggested P1.
- **L-5 (latency evidence).** `task.md:10`. 35+45+60=140 ms is not the p99 of the chain. Marginal p99s only give P(sum > 140) ≤ 3% by the union bound, a p97 bound. They also exclude local work and queue hops. Calls may or may not be parallelizable; dependencies are unstated. Neither the current nor the proposed design is shown to meet 250 ms. Observed inputs, Inferred consequence. Suggested P1.
- **L-6 (response contract).** `task.md:3,9`. If the caller needs downstream results, queues keep the same causal dependency and add hops and correlation state. If it does not, the meaning of "completed work" must be redefined before any latency claim. Unknown. Suggested P1.
- **L-7 (no necessitating requirement).** `task.md:5-15`. No stated need for history, replay, audit, downstream-outage buffering or independent scaling. First Principles: nothing supplied requires event sourcing, and event sourcing and queuing are separable decisions. SRP: ordering, dedup, replay and projection correctness become new responsibilities with no owner. DRY: event log, projections and queue state can become competing authorities. The fourth queue has no stated role against three calls. Inferred. Suggested P1.
- **L-8 (team capacity).** `task.md:3,12,15`. Six engineers, no added headcount, no estimate of build or operating load for four queues and an event store, and no queue telemetry. Operational feasibility unknown. Suggested P1.

## Recommended direction (Proposed, unexecuted)

Keep the synchronous path. Measure end-to-end p99 and per-request writer CPU at 800 req/s for 60 s. Check whether the three calls are independent (then parallelize) and whether downstreams accept idempotency keys. Reconsider one queue for one deferrable effect only if a named requirement allows it to finish outside the 250 ms budget. Main tradeoff: this defers any outage isolation that queues could give.

## Inspected and skipped

Inspected `task.md`, the Larrynator spec, the named SKILL sections and the evidence and validation references. No code, telemetry or external sources. Nothing was executed.
