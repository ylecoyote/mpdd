# Moebot, phase 1A (independent analysis)

Mode: Strategy. Stage: adoption. Evidence scope: Requirements-Reviewed; implementation unverified. No check was executed. No prompt-injection content seen in task.md.

**Provisional position:** do not adopt the combined design now. This rests on missing justification and evidence, not on proof that it cannot work.

## Expanded findings

### M-1: A queue can absorb the burst and still miss the completed-work budget
Basis: Inferred (figures Observed). Confidence: High on the mechanism, Unknown on reachability. Suggested priority: P1, gated.

- **Anchor:** task.md:7-9, 800 rps for 60 s (48,000 requests) against 120 rps average and a 250 ms completed-work p99. No downstream capacity is stated.
- **Failure mode:** The budget covers completion, so queue wait counts. If any stage drains slower than 800 rps, lag grows for the whole burst. Illustration only (Assumed: one stage, constant 600 rps capacity, empty at start): backlog reaches 12,000, the last burst arrival waits about 20 s, and drain takes about 25 s more with arrivals back at 120 rps. A durable queue stores the overload; it does not add capacity.
- **Blast radius:** Enqueue latency and error rate can look healthy while completed work is far over budget. With no queue telemetry (task.md:15), on-call may not see it. Retries during lag add load.

### M-2: Event sourcing adds write and replay work to the component with the least known headroom
Basis: Inferred. Confidence: Medium. Reachability: Unknown. Suggested priority: P1, gated.

- **Anchor:** task.md:11, single-writer database at 70% CPU during peak. task.md:13, thirty-day rollback.
- **Failure mode:** Event appends, projection updates, any outbox or consumer deduplication records, and dual-written legacy state for rollback may all land on that writer. It is unknown which are additive, whether the event store shares this database, and whether the 70% was measured at the 800 rps burst. A projection rebuild or replay would compete with live writes. CPU should not be extrapolated linearly into a throughput ceiling.
- **Blast radius:** Writer saturation stops every request path, and consumers then lag (M-1). The new design would concentrate failure rather than isolate it.

### M-3: Thirty-day rollback and at-least-once effects collide
Basis: Inferred. Confidence: High that both obligations must be designed; Medium on the failure outcome. Suggested priority: P1, gated.

- **Anchor:** task.md:13-14.
- **Failure mode:** A consumer performs an external effect, then crashes or times out before recording it. Redelivery, event replay, or switching back to the synchronous path repeats the effect. Rolling back also needs: legacy state kept current for every event accepted since cutover, one declared owner of each in-flight item (drain, hand over, or cancel), and old code that tolerates what new code wrote. A code revert alone does none of this.
- **Blast radius:** Duplicated or lost external effects, found after the fact, with manual reconciliation by the same six engineers. Whether the three downstreams accept idempotency keys or offer status lookup is unknown.

## Compact entries

| Alias | Finding | Basis / confidence / priority |
| --- | --- | --- |
| M-4 | No problem statement: task.md gives no failure rate, coupling incident, audit or history need, or current end-to-end p99. Nothing stated requires event history (event sourcing) or deferred execution (queues), and they are two separate decisions bundled as one. | Observed (absence) / High / P1 |
| M-5 | Six engineers, no headcount (task.md:3,12) would own an event store, four queues, dead-letter handling, replay, schema evolution, projections and reconciliation, plus on-call. No build or run capacity is allocated. Ownership proposed; operational feasibility unknown. | Inferred / Medium / P1 |
| M-6 | No benchmarks, failure injection or queue telemetry (task.md:15), so sizing, recovery time and loss/duplication behaviour are all unevidenced. | Observed / High / P1 |
| M-7 | The 35/45/60 ms marginal p99s (task.md:10) do not give an end-to-end p99; their 140 ms sum is not a p99 bound. Call topology (serial or parallel), correlation and overhead are unknown, so neither the current design nor the queued one is shown to meet 250 ms. | Observed figures, Inferred consequence / High / P1 |
| M-8 | Whether callers need downstream results in the response, and whether the three calls have ordering or all-or-nothing dependencies, is unstated. Queuing them can silently change the API contract, break read-your-writes and require compensation. | Assumed / Medium / P1 |
| M-9 | Poison messages, retry storms, consumer outage beyond retention, and queue disk or quota exhaustion have no stated limits, backpressure, admission control or owner. One bad message can stall an ordered partition. | Assumed / Medium / P1 |
| M-10 | Events outlive code. Without versioning and upcasting rules, a replay or rollback within 30 days can fail on, or misread, newer event shapes. | Inferred / Medium / P1 |
| M-11 | Loss across a commit/publish boundary (database commit succeeds, publish fails, or the reverse) has no stated mechanism or reconciliation oracle. Accepted requests need independent identities recorded before acknowledgment. | Assumed / Medium / P1 |
| M-12 | An append-only log may conflict with deletion or retention duties and hold sensitive payloads. task.md states no data class or policy. | Assumed / Low / P2 |
| M-13 | "Four queues" for "three calls": the fourth queue's role is unstated, so its failure and ownership cannot be reviewed. | Observed / High / P2 |

## Alternatives (First Principles / SRP / DRY)

**Reject for now: event sourcing plus four queues as one change.**
- First Principles: no stated requirement needs either mechanism (M-4). Queues tolerate a short mismatch in rates; they do not remove duplicate effects or writer load.
- SRP: authority over "is this request complete" would spread across event store, queues, projections and, during rollback, legacy state. No owner is named.
- DRY: retry, deduplication and completion rules risk being restated in each consumer and again in the rollback path. There is no code to confirm this.

**Select for now: keep the three synchronous calls, measure, then fix the demonstrated bottleneck.** Candidate containment: end-to-end deadlines, bounded concurrency with explicit overload rejection, and idempotency keys where downstreams support them. Parallelise calls only if they prove independent.
- First Principles: targets latency and overload directly. It does not decouple downstream outages; if that is the real requirement, this choice should be revisited.
- SRP: the request handler stays the single owner of completion.
- DRY: one place for deadline and retry policy, assuming one handler.
- Residual: it is not shown that the current design survives 800 rps either. Rejecting load may be unacceptable; that is a product decision.

**Next option if measurement shows one call is slow, fragile and safely deferrable:** one transactional outbox and one queue for that call, without event sourcing. It still adds writer load (M-2), lag (M-1) and duplicates (M-3), so it needs the same gates.

## Checks I would gate on (all Proposed; thresholds open)

1. Requirement decision: name the problem, which effects may complete later, and whether 250 ms covers them.
2. Measure current end-to-end p99 and errors, per-downstream sustainable rate, and writer CPU at 800 rps for 60 s.
3. Before any adoption: a burst and crash/redelivery test with identity-level accounting of every accepted request, a rollback drill with in-flight work, and a named capacity allocation from the six engineers.
