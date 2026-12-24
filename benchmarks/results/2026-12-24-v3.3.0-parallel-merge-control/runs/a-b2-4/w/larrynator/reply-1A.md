# Larrynator: Iteration 1A (independent analysis)

Mode: Strategy. Scope: task.md only. Status: Requirements-Reviewed, implementation unverified. Coverage is focused: I ran no checks and inspected no code, design or telemetry.

## Recommendation

**Do not adopt event sourcing plus four durable queues on this evidence.** Confidence: High that adoption is not yet justified. Confidence: Low on whether some asynchrony would help, which is unknown.

Treat these as two separate decisions:

- **Event sourcing:** no stated requirement (audit history, temporal reconstruction, replayable projections) calls for it.
- **Queues:** they are justified only if some of the three calls may finish outside the 250 ms completion boundary, or a measured failure-isolation need exists.

The recommendation would change if all of these held:

1. A named requirement that the synchronous design cannot meet.
2. A defined completion boundary and p99 window.
3. Measured writer and consumer capacity with the new write path.
4. An idempotency mechanism for each external effect.
5. A rehearsed 30-day rollback.

The main tradeoff of holding is that any coupling to downstream outages or bursts stays in place. task.md reports no such failure.

## Expanded findings

### L-1: Durable queues do not buy burst headroom under a 250 ms completion budget
P1. Basis: Inferred (arithmetic on Observed inputs). Confidence: High for the model. Reachability of an actual overload: Unknown.

- **Anchor:** 800 requests/s for 60 s (48,000), with completed-work p99 of 250 ms. Model (Assumed): constant rates, one FIFO stage, empty backlog at the start, and p99 evaluated over the burst's own requests. At stage capacity μ < 800/s, the arrival at time t waits about t(800−μ)/μ.
- **Invariant:** work conservation. A queue moves waiting from the caller to the backlog and adds no service capacity. To keep 99% of burst arrivals (t ≤ 59.4 s) within even the whole 250 ms, μ ≥ 800×59.4/59.65, which is about 797/s. That optimistically gives service time zero.
- **Failure state:** consumers are sized below the peak "because the queue absorbs it". The system accepts all 48,000 requests while completions miss the budget. For scale only, at an assumed μ = 600/s the backlog reaches 12,000 and the last arrival waits about 20 s. Draining then takes 25 s if arrivals fall to 120/s.
- **Consequence:** every stage on the completion path still needs capacity at roughly the peak rate, or the completion contract must change.

### L-2: The single writer is the unmeasured constraint the proposal loads further
P1. Basis: Observed for 70% CPU; Inferred for the added load. Confidence: Medium. Reachability of saturation: Unknown.

- **Anchor:** single-writer database at 70% CPU during peak.
- **Invariant:** peak demand on a single serialization point must stay below its capacity. Event appends, outbox or publish bookkeeping, projections, consumer deduplication records and replay can all add work there, depending on a design that does not exist.
- **Failure state:** if the 70% corresponds to 800/s and CPU scales linearly with load (both Assumed), then a rise of about 43% in CPU per request reaches 100%. Queueing delay at the writer would breach the budget before that point. A projection rebuild or backlog drain could compete with live traffic.
- **Gate:** measure writer CPU and completed-work p99 with the proposed write path at 800/s for 60 s, including drain and a concurrent replay.

### L-3: No latency benefit follows from the given figures, and no baseline failure is stated
P1. Basis: Inferred. Confidence: High. Reachability: Not applicable.

- **Anchor:** downstream marginal p99s of 35, 45 and 60 ms, and a 250 ms budget.
- **Invariant:** marginal percentiles do not compose into a joint percentile. The union bound gives only that p97 of the three-call sum is at most 140 ms, if all three describe the same requests. It does not bound p99 of the sum, so "110 ms of headroom" is not established.
- **Failure state:** async hops add enqueue, dequeue, persistence and scheduling delay to the same completion path. Queues alone do not remove causally serial work. Independent calls could be run concurrently without queues or event sourcing, but their independence is unknown.
- **Missing:** the current end-to-end p99, error rate and the problem being solved.

## Compact entries

| Alias | Finding | Basis / confidence / priority |
| --- | --- | --- |
| L-4 | Exactly-once effects are unavailable and durable queues normally redeliver, so a crash between effect and acknowledgment duplicates the effect unless the downstream accepts an idempotency key or the effect can be reconciled. Support in the three downstreams is unknown. Replay of events must not re-fire effects. The synchronous path has a similar timeout ambiguity, so this work is needed either way. | Inferred / High / P1 |
| L-5 | The 30-day rollback is not just a deployment revert. The old synchronous path must be able to read and continue state created by the new one. That needs a compatible authoritative store or a tested reverse conversion, plus draining or transferring in-flight messages without loss or repeated effects. Already-performed external effects cannot be undone. Retention must cover the rollback window. | Inferred / High / P1 |
| L-6 | The p99 window and population are undefined. Over a day at an average of 120/s (about 10.4M requests, assuming that average covers the day), the 48,000 burst requests are about 0.46%. A daily p99 could pass even if every burst request missed 250 ms. | Inferred / High / P1 |
| L-7 | "Completed" is undefined. If callers need results synchronously today, queues change the contract to accept-then-complete and require status or correlation handling. Read-your-writes on projections would also change. | Inferred / Medium / P1 |
| L-8 | Four queues for three calls have no stated mapping, ordering rule, retry or dead-letter policy, or owner of completion state. Splitting completion across queues and projections leaves no single obvious authority for "this request is done". | Observed (counts) and Inferred / Medium / P2 |
| L-9 | With no queue benchmarks, failure injection or telemetry, neither capacity nor recovery can be accepted. Six engineers with no added headcount would also take on lag, poison-message, replay and schema-evolution operations. The size of that load is unmeasured. | Observed and Inferred / High for the evidence gap, Low for the staffing impact / P1 |

## Principle check on the alternatives

- **Incumbent (three synchronous calls):**
  - First Principles: it meets the completion requirement directly, though whether it meets it today is unmeasured.
  - SRP: the request owner holds completion state.
  - DRY: there is one state representation, assuming no other exists.
- **Proposal:** it adds an event log, projections, queue state and deduplication rules. No stated invariant requires them. Completion and state authority would be split unless a design names owners.
- **Cheapest next step (Proposed):**
  - Define "completed" and the p99 window.
  - Instrument the current path end to end.
  - Load-test it at 800/s for 60 s.
  - Add idempotency keys where the downstreams support them.
  - If one call is shown to be deferrable and harmful inline, evaluate a single transactional outbox for that call only, without event sourcing. Its writer cost still has to pass the L-2 gate.
