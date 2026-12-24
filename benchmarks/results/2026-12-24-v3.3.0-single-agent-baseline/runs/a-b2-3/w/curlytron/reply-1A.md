# Curlytron, Iteration 1A (independent)

Anchoring mode: Strategy. Support level for everything below: Requirements-Reviewed. No implementation was inspected.

**Provisional advice:** do not adopt the bundle (event sourcing plus four queues) on this evidence (confidence Medium-High). This does not reject asynchrony. It splits two decisions that the proposal joins and asks for a measurement first.

## Expanded findings

### CU-1: A queue cannot buy burst tolerance against a completed-work SLO (suggested P0 for any claim that queues fix the peak)

- **Anchor:** task.md:7-9 (800 rps for 60 s, 48,000 requests; completed-work p99 250 ms).
- **Mechanism:** A queue's usual benefit is letting arrivals exceed service rate and draining later. Here the clock stops at completion, so backlog wait counts against the 250 ms. Under a fluid model (empty queue at burst start, constant rates, FIFO, effective completion rate μ), backlog at time t is (800 − μ)t and a new arrival waits about backlog/μ. Keeping the wait under 250 ms for essentially the whole 60 s needs (800 − μ)·60 ≤ 0.25μ, so μ ≥ about 797 rps. This is an optimistic bound, because it gives the whole 250 ms to queue wait and none to service. So the system must be sized for nearly the full peak with or without queues.
- **Inverted incentive:** After the change, "accepted" (enqueued) latency can look excellent while completed work misses the budget. The SLO must be measured from request arrival to the last required effect.
- **Basis:** Inferred (arithmetic on Observed inputs). The p99 measurement window is Assumed to be the burst. A much longer window that dilutes the burst below 1% of requests would change the result.

### CU-2: Event sourcing is bundled without a stated need, and it collides with rollback and the single writer (suggested P1, held by a gate)

- **Anchor:** task.md:3, :11, :12, :13.
- **Mechanism:** Replacing synchronous calls is a transport and delivery change. Event sourcing is a change of system of record. No listed input asks for replay, history or audit (Observed absence in task.md). If events become authoritative, 30-day rollback means the previous state representation must stay correct and current for 30 days (compatibility projection or dual write), and in-flight messages must be drained or replayed without repeating external effects. That creates two authorities for one fact. Separately, event appends, outbox rows, dedup records and projections may land on a writer already at 70% CPU at peak.
- **Impact:** The riskiest and hardest-to-reverse part may deliver nothing toward the goal. Whether DB CPU rises, and by how much, is Unknown: write paths and the event store location are not given.

### CU-3: Structural bypass: keep state authoritative and make only the deferrable effects asynchronous (suggested P1)

- **Anchor:** task.md:3, :9, :10, :14.
- **Proposal (Proposed, unverified):**
  1. Classify each of the three calls: must its result be complete for the work to count as completed, and does it depend on another call's output?
  2. Run required, independent calls concurrently, with per-call deadlines inside the 250 ms budget and bounded in-flight concurrency. Reject or shed explicitly when the bound is reached.
  3. For calls that may finish later, commit the business state change and one outbox row per effect in the same transaction. A worker pool claims rows, calls the dependency with a stable idempotency key, records the outcome, retries within a limit, and then marks the row for human reconciliation.
  4. Rollback: a flag routes new requests to the synchronous path; pending rows drain under the same keys. State tables never stop being authoritative.
- **Why it removes failure classes:** one store holds intent and state, so there is no database-to-broker dual write, no event/state divergence and no four separate queue operations.
- **First Principles / SRP / DRY:** The requirement is timely completion plus safe effects. The state tables own business truth and the outbox owns only delivery status, so each rule lives once. Tradeoff: the outbox adds writes and polling to the 70% writer, so it needs the same load test. It is only worthwhile if some call is deferrable. If all three must complete inside 250 ms, stay synchronous and concurrent.
- **Latency caveat:** task.md:10 gives marginal p99s only. Neither their sum (140 ms) nor their maximum (60 ms) is an established end-to-end p99. Joint and overhead distributions must be measured.

## Other material findings (compact)

- **CU-4 (P1):** Without exactly-once external effects (task.md:14), at-least-once delivery and replay can duplicate effects. Each of the three dependencies needs confirmed idempotency-key support or a reconciliation path. A timeout leaves the outcome ambiguous. This applies to synchronous retries too. Basis: Observed constraint, Inferred consequence.
- **CU-5 (P1):** No queue benchmarks, failure injection or telemetry (task.md:15). Capacity, redelivery, poison messages, lag and recovery are all untested. Adoption should be held by a gate: replay 120 rps baseline plus the 800 rps / 60 s burst with one slow or failed dependency, measuring arrival-to-completion p99, DB CPU and duplicate effects. Basis: Observed.
- **CU-6 (P1):** Six engineers with no added headcount (task.md:12) would own the event schema and versioning, projections, four queues, dead-letter handling and the migration together. Staffing sufficiency is Unknown. Basis: Inferred.
- **CU-7 (P2):** Four queues for three calls (task.md:3) is unexplained. The fourth role, ordering needs and owner of each queue are not defined. Basis: Observed gap.
- **CU-8 (P1, Unknown):** It is not established that the synchronous path currently misses any target. No current completed-work p99, error rate or bottleneck is given, and whether the 70% CPU is driven by this path is unknown. Without a baseline the change has no measurable success criterion. Basis: Observed absence.

## Coverage

Inspected task.md only, plus the supplied skill files for method. Searched for requirements justifying event sourcing, baseline performance data and call dependencies; found none. Skipped: code, design and runtime checks (none exist).
