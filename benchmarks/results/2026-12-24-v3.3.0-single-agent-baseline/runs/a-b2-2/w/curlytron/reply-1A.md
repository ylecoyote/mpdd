# Curlytron, Phase 1A (independent; no peer output read)

Strategy Mode. Requirements-only; implementation unverified. Anchors are task.md lines. Priorities are suggestions.

**Position:** do not adopt the package as proposed. The inputs give no evidence that it serves any stated constraint. Measure first, then make the smallest change that targets the measured bottleneck.

## Expanded findings

### C-1: A durable queue cannot absorb this burst inside a completed-work budget (suggest P1; gate)
- **Anchors:** task.md:8 (800 r/s for 60 s), task.md:9 (250 ms completed-work p99).
- **Claim (Inferred, High, within the model):** Model: fluid FIFO, empty initial queue, constant arrival 800 r/s and drain rate μ, and p99 judged over the burst window (Assumed). A request arriving at time t waits (800/μ − 1)·t. At most 1% may exceed 250 ms, so the wait at t = 59.4 s must be ≤ 0.25 s, which gives μ ≥ about 797 r/s. Service time only tightens this.
- **Impact:** every stage that counts toward completion must be provisioned at essentially peak rate, with or without a queue. For example, a stage draining at 700 r/s ends the burst with 6,000 queued and about 8.6 s of wait. The queue preserves that work but misses the budget. An early acknowledgement does not help, because the budget is on completed work.
- **Falsifier:** the budget applies only to acknowledgement, or some of the three calls are outside "completed work". Then queueing those calls can be justified, and the owner of the requirement must say so.

### C-2: Event sourcing chains the single writer, rollback and external effects together (suggest P1; gate)
- **Anchors:** task.md:11 (writer at 70% CPU), task.md:13 (30-day rollback), task.md:14 (no exactly-once).
- **Writer (Inferred, Medium):** if the 70% was measured at 800 r/s and CPU scales with write work (both Assumed), per-request CPU growth of about 43% saturates the writer. The margin to any sensible operating ceiling is much smaller. Event appends, projections and publish bookkeeping could all add to it. The actual cost is unmeasured.
- **Rollback (Inferred, Medium):** once events are authoritative, returning to the old path within 30 days needs the old state kept current. That means writing both forms (more writer load, two authorities) or a tested reverse projection.
- **Effects (Inferred, High as a hazard, reachability Unknown):** replaying or redelivering events, or cutting back to synchronous calls while queues still hold work, can issue a call a second time, or lose it if the queues are discarded. Rolling back code does not retract an external effect.
- **First Principles / SRP / DRY:** the request states no need for history or replay. It would add a second authority for state (events beside current tables). The rule "has this effect already happened" needs one owner, ideally the callee, honouring a stable key derived from the request. It should not be reimplemented per queue.

### C-3: Structural bypass that may remove the need for the package (suggest P1)
- **Anchors:** task.md:3 (three synchronous calls), task.md:10 (marginal p99s 35/45/60 ms).
- **Proposal, in order:**
  1. Measure end-to-end p99 and its breakdown at 800 r/s. The marginals cannot be added into a p99 (140 ms is not a bound either way), so current compliance is Unknown.
  2. If latency is the problem and the calls are independent (Assumed, not stated), issue them concurrently under one shared deadline with per-call timeouts and in-flight limits, and reject when a limit is hit. This adds no persisted state and rollback is a code revert. Concurrency raises simultaneous load on the callees, and the joint p99 still needs measurement.
  3. If one specific call may finish late, defer only that call: write one outbox row in the same transaction as the business change, have one worker deliver it with a stable idempotency key, bounded retries and a dead-letter state. Rollback: stop new rows, drain, then restore the direct call. This still costs writer CPU and needs callee deduplication.
- **Why:** step 2 eliminates the sequential-latency cost, if there is one, without new coordination. Step 3 contains a slow callee without making events the system of record.

## Compact findings
- **C-4 (suggest P1, Observed absence, task.md:3):** no problem statement or success measure is given for the change (latency, availability, audit or decoupling). Without one, no option can be accepted.
- **C-5 (suggest P2, Observed, task.md:3):** four queues replace three calls and the fourth has no stated role. Each queue adds its own backlog, retry, poison-message and ordering policy.
- **C-6 (suggest P1, Inferred, task.md:12,15):** six people with no queue telemetry, benchmarks or failure injection would take on broker operation, projections, replay and event-schema versioning. Capacity for this is Unknown.
- **C-7 (suggest P2, Inferred):** if the real need is audit history, an append-only audit record written with the business change meets it more cheaply than event sourcing, though it also adds writer load.
- **C-8 (suggest P2, Assumed):** ordering and idempotency requirements for the three calls are unstated. They decide whether any call can be parallelised or deferred.

## Coverage
Inspected: task.md, evidence.md, SKILL.md lines 35-56, my spec. Not inspected: any code, design or telemetry (none exist). No browsing or execution. Arithmetic was done by hand.
