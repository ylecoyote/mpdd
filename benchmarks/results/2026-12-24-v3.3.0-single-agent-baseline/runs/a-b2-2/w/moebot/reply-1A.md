# Moebot, Phase 1A (Strategy Mode, requirements-only; implementation unverified)

**Provisional verdict:** Do not adopt event sourcing plus four queues on this evidence. This is not a finding that queues can never work. No requirement in task.md is shown to need them.

## Lead findings

### M-1. Queues do not buy burst headroom under a 250 ms completion budget (suggested P0 for adoption; confidence High on arithmetic, Medium on applicability)
- **Anchor:** 800 req/s for 60 s; completed-work p99 250 ms (task.md). Assumed: the budget applies during the burst and "completed" includes all downstream work.
- **Failure:** With constant arrivals, FIFO, an empty initial queue and stage capacity μ < 800/s, backlog at burst end is (800−μ)×60 and the last arrival waits about that divided by μ. Hypothetical μ=600/s: 12,000 queued and about 20 s of wait. Even a whole-budget wait of 0.25 s needs μ ≥ 48,000/60.25 ≈ 797/s. About 1% of the burst may exceed p99, but that does not change the conclusion materially.
- **Blast radius:** Downstreams and the writer must be provisioned for nearly 800/s anyway. Otherwise accepted requests miss the budget while the front door still looks healthy.
- **Falsifier:** The product accepts an acknowledgement as completion for some effect, or the budget excludes bursts. Either changes the requirement, so it needs an explicit decision.

### M-2. Single-writer database is the likely cliff (suggested P1; confidence Medium)
- **Anchor:** 70% CPU at peak (Observed). Added event appends, outbox or publish bookkeeping, consumer dedup records and projection updates are Inferred from the proposal; their cost is unknown.
- **Failure:** If CPU scaled linearly (Assumed), about 1.43× the current CPU per request reaches 100%, and queueing degradation starts earlier. Redelivery and projection rebuild or replay add load on top of a backlog.
- **Blast radius:** All writes, including the current path and any rollback, share this failure domain.
- **Unknown:** Whether "peak" means the 800/s burst, what consumes the CPU, and where events would be stored.

### M-3. Duplicate and replayed external effects (suggested P1; confidence Medium)
- **Anchor:** "Exactly-once external effects unavailable"; durable queues (assume at-least-once delivery).
- **Failure:** A consumer performs the effect, dies before acknowledging, and redelivery performs it again. A 2 AM projection rebuild or dead-letter redrive re-fires effects unless replay is structurally separated from effect execution.
- **Blast radius:** Irreversible customer-visible duplicates; rolling code back does not undo them.
- **Proportion:** Synchronous calls with retries already have an ambiguous-timeout case. Queues and replay widen it. Downstream idempotency-key support is Unknown.

## Compact entries
- **M-4 (P1, Inferred).** The 30-day rollback has no defined mechanism. After cutover, the old path needs state for everything written as events, plus an answer for in-flight and dead-lettered messages. Old synchronous code and schema must stay runnable and tested for 30 days, with no double-firing of effects while both exist.
- **M-5 (P1, Inferred).** Six engineers with no headcount would own four queues, dead-letter and redrive handling, event schema versioning, projections, backfill and on-call, while keeping the old path. With no queue telemetry or failure injection (Observed), a stalled consumer can go unnoticed. Capacity is not estimated.
- **M-6 (P1, Assumed).** If callers read their own writes or the three effects have an order, four queues and async projections introduce stale reads, reordering and partial completion with no stated compensation owner. The mapping of four queues to three calls is not specified.
- **M-7 (P1, Observed/Inferred).** The latency baseline is unknown. 35+45+60 = 140 ms is a sum of marginal p99s, not the p99 of the sum, and it omits local, database and network time. 110 ms is therefore not real headroom. It is also not known that the current path misses 250 ms or fails in the burst, so the problem being solved is unstated.

## Proposal check (First Principles, SRP, DRY)
- **Proposed mechanism:** No stated requirement needs event history or replay. It tolerates downstream slowness by deferring work, which the completion budget largely forbids. It splits one request's outcome across several consumers with no named completion owner. Event log and current state would need one declared authority. Keeping the old path for rollback adds a temporary second implementation of the business rules.
- **Recommended alternative:** Keep synchronous calls, and first measure end-to-end p99 and writer headroom under an 800/s, 60 s load. Then add only what the data calls for: per-call deadlines, bounded concurrency with load shedding, idempotency keys where downstreams support them, and parallel calls if independent. If one effect is explicitly allowed to finish later, use a transactional outbox and one queue for that effect only. Tradeoff: a downstream outage still fails or delays requests, and no replayable history is gained.

## Decision gates that would change the answer (all Proposed, unexecuted)
| Gate | Method | Accept when | If it fails |
|---|---|---|---|
| G1 completion semantics | Product decision | Each of the three effects is marked inline or deferrable, with a deadline for deferred ones | No async for that effect |
| G2 baseline | Load test current path, 800/s for 60 s, 3 trials | Every trial: completed p99 ≤ 250 ms and no dropped work; writer CPU recorded (acceptable ceiling is an open decision) | Identifies the actual bottleneck to fix first |
| G3 candidate | Same load on a one-queue prototype, 3 trials with no fault and 3 with a consumer killed mid-burst | No-fault trials meet G2; fault trials lose no accepted request and duplicate no effect (identity-level accounting); the recovery deadline is an open decision | Do not adopt |
| G4 rollback | Rehearse cutback after writes and with messages in flight | Every accepted ID is retained or completed once | Do not cut over |
