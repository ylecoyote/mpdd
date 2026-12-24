# Larrynator: Iteration 1A (independent analysis)

Basis: task.md only, Strategy mode, Requirements-Reviewed, implementation unverified.

## Recommendation
**Do not adopt event sourcing plus four queues on this evidence.** Keep the three synchronous calls while measuring. Confidence: Medium-High that adoption is unjustified now. This is not a finding that the design is infeasible; its feasibility is unknown. The tradeoff: whatever failure coupling the synchronous path has today stays. task.md states no such failure.

## Findings

### L-1: Queues cannot use the latency budget to absorb the burst (P1, confidence High within the model)
- **Anchor:** 800 rps for 60 s = 48,000 requests; completed-work p99 of 250 ms (Observed).
- **Assumed:** p99 is measured over the burst's requests, the backlog starts empty, rates are constant (fluid model), and the 800 rps is offered load that must all complete.
- **Bound (Inferred):** at least 0.99 × 48,000 = 47,520 requests must finish within 250 ms of arrival. All of those finish within the first 60.25 s. So each limiting stage needs a completion rate μ ≥ 47,520 / 60.25 ≈ **789 completions/s**, under any queue discipline. This is a necessary condition, not a sufficient one. It assumes each request needs that stage once.
- **Failure state:** with μ = 700 rps and FIFO, the backlog after 60 s is 6,000 and the last arrival waits about 8.6 s. Durability keeps the work but misses the SLO.
- **Consequence:** downstream and consumer capacity must be nearly the full 800 rps with or without queues. Queues can still isolate a brief stall or preserve work across a crash, but they do not buy burst capacity under this SLO.
- **Falsifier:** the 250 ms budget applies to an acknowledgement rather than completed work (task.md says completed), or p99 is taken over a window long enough that the whole burst fits in the slowest 1%.

### L-2: No stated requirement necessitates either mechanism (P1, confidence High on the absence, Medium on the consequence)
- **Anchor:** task.md lists no durability, audit, replay, decoupling or availability requirement, and no observed failure of the three calls (Observed absence; the real need is Unknown).
- **Invariant:** each new piece of authoritative state needs a requirement and an owner. Event sourcing makes the event log authoritative and current state derived. Four queues add delivery state, consumer position, retry/dead-letter handling and ordering. These are two separable decisions bundled as one.
- **Failure state:** six engineers with no added headcount take on schema evolution, replay, projection lag, redelivery and drain procedures to solve an unnamed problem. Why three calls become four queues is also unexplained.
- **Principle check:** First Principles: none of this is shown to eliminate or contain a stated failure. SRP: the owner of "was this effect performed?" must be named. It would be split between the log, a queue and the downstream unless designed otherwise. DRY: an event log plus a separately maintained current-state table as two authorities would duplicate knowledge; a derived projection is fine.

### L-3: Single-writer headroom under the new write load is unknown (P1, confidence Medium; feasibility Unknown)
- **Anchor:** writer at 70% CPU during peak (Observed). Whether "peak" is the 800 rps burst is Assumed.
- **Bound (Inferred):** if all of that CPU scales linearly with request work, a per-request write-CPU multiplier of 100/70 ≈ 1.43 reaches saturation. Queueing delay rises before 100%.
- **Failure state:** event appends, projection updates and any outbox or queue tables on the same writer push it toward saturation. That lowers μ (L-1) and adds latency. Projection replay or rebuild adds load on top.
- **Unknown:** how much of the 70% is request-driven, where the queues and events would live, and writes per request.
- **Gate:** measure writer CPU and commit p99 at 800 rps for 60 s with the proposed write pattern before any adoption.

## Other material findings (compact)
- **L-4 Latency composition (Inferred, High, P1):** 35 + 45 + 60 = 140 ms is not the p99 of the three-call path. Marginal p99s do not add to a joint p99. A union bound only gives P(sum > 140 ms) ≤ 3%. So the apparent 110 ms margin is not established. Call ordering (serial or parallel), local and database time, and today's end-to-end p99 are unknown. Queue wait would add to this path, by an unmeasured amount.
- **L-5 External effects (Observed constraint, Inferred consequence, High, P1):** without exactly-once, redelivery after an ambiguous acknowledgement can repeat an effect. Each effect needs an idempotency key honoured downstream, or reconciliation. Downstream support is unknown. The synchronous path may already have this ambiguity on retries. Event replay must never re-issue effects.
- **L-6 30-day rollback (Observed constraint, Unknown design, Medium, P1, gated):** I read it as "able to revert to the current path for 30 days after cutover" (Assumed). That needs legacy-readable state kept current, a drain or transfer rule for in-flight messages, and no replayed effects. None is defined. Any adoption is held until a rollback design is shown.
- **L-7 No operating evidence (Observed, High, P1):** there are no benchmarks, failure injection or queue telemetry. Queue latency, recovery behaviour and drain time cannot be estimated.

## Cheapest next steps (Proposed, not executed)
1. Name the concrete failure or requirement this is meant to fix.
2. Measure the current end-to-end completed-work p99, writer CPU and each downstream's sustained capacity at 800 rps for 60 s.
3. If the need is "do not lose an effect after commit", compare one transactional outbox for that one effect, without event sourcing, against the status quo. It still adds writer load (L-3) and still needs idempotency (L-5).
