# Larrynator, Phase 1A (independent analysis)

Strategy Mode, requirements-only. Source: task.md "Observed inputs". Everything below is Requirements-Reviewed at most; implementation is unverified.

**Position (suggested):** do not adopt the bundle on the current evidence. Keep the synchronous path, measure it, and decide queues and event sourcing separately. This rejects an unproven case; it does not show that every queue design would fail.

## Assumptions (all Assumed, not in task.md)
- A1: "Completed work" means all three downstream effects are done, not that the request was accepted.
- A2: The 250 ms p99 applies during the 60 s burst.
- A3: "Peak" for the 70% CPU figure is the 800 req/s burst.
- A4: The event store would use the same single-writer database.
- A5: "Thirty-day rollback" means we can return to the synchronous design at any time within 30 days of cutover without losing data.

## Expanded findings

### L-1: Queues do not buy completion latency; a burst backlog spends the budget (suggest P1; holds adoption via gate G1)
- **Anchor:** 800 req/s for 60 s; p99 250 ms for completed work (Observed); A1, A2.
- **Invariant:** For a FIFO stage starting empty with constant arrival 800/s and capacity mu < 800/s (fluid model), a request arriving at time t waits (800 - mu)t / mu. Moving work behind a queue changes where it waits, not how much service it needs.
- **Failure:** That wait alone exceeds 250 ms after t* = 0.25mu / (800 - mu). For no more than 1% of the 48,000 burst requests to arrive after t*, mu must be at least about 797 req/s on that stage, before any service time is counted. So a backlog that "absorbs the burst" is a backlog that misses the deadline. Queueing helps only if some work may finish late, and task.md states no such work. It also adds persist, dispatch and consume steps whose cost is unmeasured.
- Basis: Inferred. Confidence: High for the model; real stage capacities are Unknown.

### L-2: The single writer has limited headroom and the design adds write work (suggest P1; holds adoption via gate G2)
- **Anchor:** single-writer DB at 70% CPU at peak (Observed); A3, A4.
- **Invariant:** Write demand on one writer must stay below its capacity, with margin.
- **Failure:** Event append, publish bookkeeping (outbox or equivalent), projection updates and consumer dedup records add work per request. Even if CPU scaled linearly to 100%, a 43% rise in CPU per request (100/70) would saturate it; the usable margin is smaller. Saturation delays appends and all consumers that depend on the writer, which compounds L-1. A separate event store would remove A4 but adds a second authority and a consistency boundary.
- Basis: Inferred. Confidence: Medium. Added cost per request is Unknown; reachability Unknown.

### L-3: At-least-once delivery and replay make external-effect safety a precondition (suggest P1; holds adoption via gate G3)
- **Anchor:** exactly-once external effects unavailable; no failure injection (Observed).
- **Invariant:** Each external effect must be safe under repeated attempts, keyed by an identity that survives redelivery, replay and rollback.
- **Failure:** A consumer performs the effect, crashes before acknowledging, and redelivery performs it again. A projection rebuild or rollback replay that reaches effect handlers repeats effects in bulk. Synchronous retries have the same ambiguity (Inferred), but queues and replay add new paths that trigger it. Whether the three downstreams accept idempotency keys or support reconciliation is Unknown.
- Basis: Inferred. Confidence: High that the obligation exists; harm depends on the effects, which are unnamed.

## Compact entries
- **L-4 (P1):** 35 + 45 + 60 = 140 ms is not the p99 of the chain. Marginal p99s do not add to a joint p99: a union bound gives only P(sum > 140) <= 3%, roughly a p97 statement. The figures also lack load conditions and exclude local work. Neither the current design's compliance nor its slack is established, and 140 ms should not be used to size a queueing allowance. Gate: measure end-to-end p99 at 800 req/s. Basis: Inferred; High.
- **L-5 (P1):** 30-day rollback (A5). Once events are authoritative, the old design needs its state kept current (dual write or a tested reverse projection) for the whole window, plus a way to drain or reconcile in-flight messages without repeating effects. Dual writing adds load under L-2; two write paths also create competing owners of state. Gate: rehearsed rollback before cutover. Basis: Inferred; High.
- **L-6 (P1):** No stated requirement needs event sourcing. No audit, temporal query, replay or rebuild need appears in task.md, and event sourcing and durable queues are separable choices. Adopting both joins two sets of failure modes and rollback obligations without a shown benefit for either. The purpose of a fourth queue for three calls is also unstated. Basis: Observed (absence in task.md); High.
- **L-7 (P1):** Six engineers with no added headcount, no queue telemetry, benchmarks or failure injection (Observed). Backlog age, poison messages, dead-letter handling, ordering, schema versioning and replay each need an owner and a signal; none exists. Whether the team already has this experience is Unknown. Basis: Inferred; Medium.
- **L-8 (P2):** If the three calls are independent (Unknown; no dependency is given), running them concurrently is a smaller change that could shorten the path with no new durable state. It still needs measurement and partial-failure handling, and its p99 cannot be read off the marginals either. Basis: Assumed; Low.

## Remediation Principle Check (Proposed: keep synchronous, instrument, gate)
- **First Principles:** The stated invariants are completion latency, safe external effects and rollback. Neither queues nor event sourcing removes a failure class that task.md reports; no current failure is reported at all.
- **SRP:** The existing path keeps one authority for state. An event log plus projections plus rollback copy needs an explicit single authority first.
- **DRY:** Ownership and duplication of rules cannot be inspected (no code). The rollback copy would likely restate state rules in two places (Inferred).

## Decision gates and what would change my view (all Proposed, not executed)
- G0: name the problem the change must solve.
- G1: end-to-end p99 and per-downstream capacity at 800 req/s for 60 s.
- G2: writer CPU per request with the added writes, at burst load.
- G3: duplicate-effect test with a crash between effect and acknowledgement; idempotency support confirmed per downstream.
- A real requirement for deferrable work or downstream outage tolerance would justify evaluating one queue for that one call, not event sourcing by default.
