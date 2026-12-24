# Curlytron, Iteration 1A (independent)

Scope: `task.md` only. Requirements-Reviewed, implementation unverified. Priorities are suggestions. No peer material seen.

**Position:** do not adopt the five-part change (event sourcing plus four queues) on this evidence. Keep the current state model authoritative, tune the synchronous path first, and add asynchrony only for an effect the business confirms may finish outside the 250 ms budget. Confidence: Medium.

## Expanded findings

### CUR-1: The completion budget removes most of the queues' burst-buffering value
- **Anchor:** task.md:8 (800 rps for 60 s), task.md:9 (completed-work p99 of 250 ms).
- **Chain:** A queue helps a burst by letting work wait. Completed work includes that wait (assumption: "completed" means all downstream effects are done). So consumers and downstreams must still keep pace with about 800 rps. Illustration with an Assumed drain rate μ = 780 rps: backlog grows 20 requests/s, and waiting time alone passes 250 ms at about t = 9.75 s of the 60 s burst. This assumes an empty queue at the start, constant rates and FIFO order, and it ignores service time.
- **Impact:** The design can accept requests quickly and still miss the budget. An enqueue acknowledgement could be mistaken for completion.
- **Limits:** A queue can still absorb very short jitter, up to the 1% tail, and protect work that is allowed to finish late. A p99 over the burst alone allows 480 of 48,000 requests to exceed 250 ms. The measurement window is unstated.
- Basis: Inferred. Confidence: High, conditional on the meaning of "completed". Priority: P1.

### CUR-2: Event sourcing inverts the safe direction of dependency for rollback
- **Anchor:** task.md:13 (30-day rollback), task.md:14 (no exactly-once external effects), task.md:11 (single writer).
- **Chain:** The event log becomes authoritative → the old synchronous path needs current state that only projections now produce → rollback on day N needs N days of new-only writes to be readable by the old path, including in-flight queue items → a naive replay or re-drive during that rollback repeats external effects already sent.
- **Unification:** Invert it. The existing current-state write stays the single authority. If history or async is needed, derive it from that write (one outbox row in the same transaction). Rollback then means stopping the consumer and resuming the direct call, with a recorded per-effect ownership marker and idempotency key so that only one path sends each effect. The handover still has an ambiguous window for any effect sent but not yet recorded.
- **Impact:** This deletes the reverse migration and dual-authority class. It does not delete duplicate external effects.
- Basis: Inferred. Confidence: Medium (what "rollback" must restore is unstated). Priority: P1.
- **First Principles:** the stated inputs name no requirement for replayable history or event-sourced state. **SRP:** one authority owns business state; a relay owns delivery only. **DRY:** state has one definition, not a table plus an event fold that must agree. A downstream idempotency check is justified redundancy at a trust boundary.

### CUR-3: Bypass: treat this as a latency and overload problem on three calls, not a storage-model change
- **Anchor:** task.md:10 (marginal p99s 35, 45, 60 ms), task.md:9, task.md:11.
- **Chain:** If the three calls are independent (Assumed; unknown), run them concurrently under one deadline, with per-downstream concurrency limits and explicit overload rejection. No new durable state, no new writes on the single writer.
- **Bounds:** By the union bound, the maximum of the three is at most 60 ms for at least 97% of requests, and the sequential sum is at most 140 ms for at least 97%. Neither figure is an end-to-end p99; marginal p99s do not compose into one, and local work and database time are not given.
- **Impact:** A candidate that may meet the budget at a fraction of the operational surface. It does not give durability for effects that must survive a crash. Rejecting work during overload needs a product decision. Concurrency also raises the simultaneous load on downstreams.
- Basis: Inferred. Confidence: Medium. Priority: P1.
- **First Principles:** addresses the stated latency budget directly. **SRP:** the request handler keeps orchestration; each downstream keeps its own effect. **DRY:** deadline and idempotency-key policy should be defined once and used by all three calls. If any effect needs durable retry, the single outbox in CUR-2 is the next step, not four queues.

## Compact entries

- **CUR-4: No problem statement or baseline.** No current end-to-end p99, error rate, outage or coupling complaint is stated (task.md:5-15). Adoption benefit is therefore unmeasurable. Observed (absence in artifact). High. P1. Gate: name the failing requirement and measure the current path at 120 and 800 rps.
- **CUR-5: Single-writer headroom.** Event appends, outbox rows, consumer checkpoints, deduplication records and projections can add writes to a database at 70% CPU (task.md:11). If CPU scaled linearly (Assumed), more than about 43% extra database CPU per peak request would reach 100%, and latency would likely degrade earlier. Actual added cost and whether 70% was measured at 800 rps are unknown. Inferred. Medium. P1.
- **CUR-6: Redelivery and replay duplicate external effects.** Durable at-least-once delivery (Assumed semantics) plus no exactly-once effects (task.md:14) requires idempotency or reconciliation per downstream. Downstream support for idempotency keys is unknown. A crash after the effect and before the acknowledgement is the concrete case. Today's synchronous retries may already have this hazard. Inferred. High. P1.
- **CUR-7: Six engineers, no added headcount (task.md:12).** Four queues bring dead-letter handling, replay tooling, event schema evolution, projection rebuild, lag alerting and on-call. Capacity and ownership are unproven, not disproven. Inferred. Medium. P1.
- **CUR-8: Four queues for three calls is unexplained (task.md:3).** The fourth queue's owner and purpose are unknown; no queue topology, ordering or partitioning rule is given. Observed (absence). High. P2.
- **CUR-9: Response contract change.** If callers now receive a result synchronously, queuing needs a pending state, status lookup or callback, and partial-failure semantics for one of three effects succeeding. Inferred. Medium. P1.
- **CUR-10: No evidence for the new mechanism.** No queue benchmarks, failure injection or telemetry (task.md:15). This holds adoption through gates; it does not show the design would fail. Observed. High. P1.
- **CUR-11: Retention and replay volume.** If 120 rps is the long-run average (Assumed), 30 days is about 311 million requests; event count and size per request are unknown, as are replay and rebuild time. Whether rollback needs any of this retained is open. Inferred. Low. P2.

## Cheapest falsification steps (Proposed, not executed)

1. Confirm which of the three effects must complete within 250 ms and which need their result returned. If all must, the case for queuing them largely falls (CUR-1).
2. Load test the concurrent or current synchronous path at 800 rps for 60 s with realistic downstream latency. Accept if completed-work p99 ≤ 250 ms with no lost or duplicated effects observed in the test.

## Coverage

- **Inspected:** `task.md` (all 15 lines); the assigned skill files.
- **Searched:** no searches or code execution.
- **Skipped:** code, design documents, telemetry and external precedents (none supplied; browsing not permitted). No historical precedent is cited.
