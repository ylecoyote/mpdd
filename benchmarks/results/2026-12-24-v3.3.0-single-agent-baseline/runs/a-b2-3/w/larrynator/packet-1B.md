# Phase 1B: core informed critique (persona: larrynator)

Critique Curlytron's 1A contribution (aliases CU-*, and the registry rows and proposals that cite it). Use one or two sharp sentences per material challenge, anchored to task.md lines or explicit arithmetic. Say so where you concede. Before you support or reject a material proposal (P-A to P-D), apply the Remediation Principle Check (skill/SKILL.md, section 1) once per proposal you have not already assessed.

Also confirm whether the registry kept the meaning of your own 1A findings, and report any change. Register any new material finding as a compact entry with a local alias and evidence basis.

Read permissions are unchanged. No Shempomatic is active. Write your reply to w/larrynator/reply-1B.md.

---

## Finding registry (after 1A)

Columns: id | parent_id | originating_round | mechanism | evidence_state (basis / support) | confidence | reachability | priority | status (adjudication / disposition). Aliases follow each row's mechanism.

| id | parent | round | mechanism | evidence_state | conf | reach | pri | status |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | Queue backlog counts against completed-work latency, so queues do not buy tolerance of the 800 req/s burst: each required stage needs about 797 req/s or the p99 is missed, under a fluid FIFO model and a p99 taken over the burst. The p99 window and population are unstated. (L-1, CU-1, M-1) | Inferred / Requirements-Reviewed | High arithmetic, Medium application | Unknown | P1 | Pending / Unresolved |
| F-02 | - | 1A | No stated requirement or measured failure justifies the change; no current completed-work p99 or error baseline; event sourcing (system of record) is bundled with queuing (transport). (L-2, L-6, CU-2, CU-8, M-6) | Observed absence / Requirements-Reviewed | High | Not applicable | P1 | Pending / Unresolved |
| F-03 | - | 1A | Event appends, outbox, dedup and projection writes may land on the single writer at 70% peak CPU; saturation would slow every path including rollback and replay. Placement and write cost unknown. (L-2, CU-2, M-2) | Inferred (Assumed placement) / Requirements-Reviewed | Medium | Unknown | P1 | Pending / Unresolved |
| F-04 | - | 1A | Redelivery, replay or retry after an ambiguous outcome repeats external effects; no idempotency key, downstream support or reconciliation owner is defined. Applies to synchronous retries too. (L-3, CU-4, M-3) | Observed constraint, Inferred consequence / Requirements-Reviewed | High | Unknown | P1 | Pending / Unresolved |
| F-05 | - | 1A | 30-day rollback has no mechanism: old state representation must stay current or be back-convertible, and queued, in-flight and dead-lettered work needs drain or fence, else duplicated or stranded work. (L-3, CU-2, M-3) | Inferred / Requirements-Reviewed | High obligation, Unknown feasibility | Unknown | P1 | Pending / Unresolved |
| F-06 | - | 1A | Database commit and queue publish form a dual write; a crash between them loses work or emits work for uncommitted state, unless publication is atomic (outbox or equivalent). (L-3, M-8) | Assumed design, Inferred / Requirements-Reviewed | Medium | Unknown | P1 | Pending / Unresolved |
| F-07 | - | 1A | No queue benchmarks, failure injection or telemetry: capacity, lag, redelivery, poison and dead-letter behaviour are unestablished and would be invisible in production. (L-4, CU-5, M-5) | Observed / Requirements-Reviewed | High | Not applicable | P1 | Pending / Unresolved |
| F-08 | - | 1A | Six engineers with no added headcount would own event schema evolution, projections, replay, four queues, dead letters, two paths and on-call; effort unestimated. (L-5, CU-6, M-4) | Inferred / Requirements-Reviewed | Medium | Unknown | P1 | Pending / Unresolved |
| F-09 | - | 1A | Downstream marginal p99s do not compose into end-to-end p99 (neither the 140 ms sum nor the 60 ms maximum), and omit application, database and queue time. (L-2, CU-3, M-7) | Inferred / Requirements-Reviewed | High | Not applicable | P2 | Pending / Unresolved |
| F-10 | - | 1A | Caller-visible completion, call dependencies, ordering, poison-message handling and the reason for four queues against three calls are undefined. (L-7, CU-7, M-9) | Observed gap, Assumed design / Requirements-Reviewed | Medium | Unknown | P2 | Pending / Unresolved |

Priority note: CU-1 suggested P0 for any claim that queues fix the peak. Registered P1: the p99 window is unstated and no design claiming this was supplied.

## Proposals under comparison (not findings)

- P-A (the task's proposal): event sourcing plus four durable queues replacing the three synchronous calls. No design supplied.
- P-B (CU-3): state tables stay authoritative; run required independent calls concurrently with per-call deadlines and bounded in-flight concurrency with explicit shedding; only for calls allowed to finish later, commit state change plus one outbox row per effect in one transaction, a worker pool calls with a stable idempotency key, bounded retry, then human reconciliation; flag-based rollback to synchronous path, pending rows drain under the same keys.
- P-C (M, alternative): calls stay synchronous; add tracing, deadlines, idempotency keys, admission control, parallelize independent calls; if one effect may complete late, move only it behind one outbox and one durable queue.
- P-D (L, direction): keep synchronous path; define p99 window and endpoint; measure current p99 and writer CPU at the burst; fix only what fails.

---

# Complete 1A contribution: larrynator

# Larrynator: Iteration 1A (independent, Strategy mode, requirements only)

Provisional verdict: **do not adopt on this evidence**. No implementation was inspected. No check was executed. All support is Requirements-Reviewed at most.

## Expanded findings

### L-1. A burst backlog cannot coexist with completion inside 250 ms (suggested P1)

- **Anchor:** 800 req/s for 60 s, 48,000 requests (task.md:8). Completed-work p99 of 250 ms (task.md:9).
- **Model (Assumed):** fluid, FIFO, constant arrival rate, empty backlog at burst start, constant stage capacity μ < 800 req/s, zero service time (favourable to queues), and p99 evaluated over the burst's own requests.
- **Formal result (Inferred):** a request arriving at time t waits t(800 − μ)/μ. Keeping 99% of arrivals (t up to 59.4 s) within 0.25 s requires μ ≥ 800 × 59.4 / 59.65 ≈ **796.6 req/s**.
- **Failure state:** at μ = 700 req/s the backlog reaches 6,000 and the wait at burst end is about 8.6 s. Every required stage must still sustain nearly the full burst rate. Durable queues keep the excess work but do not finish it in budget. "Queues absorb the burst" is therefore not a valid adoption argument for completed-work latency.
- **Boundary that can reverse this:** the p99 window and population are unstated (task.md:9). If p99 is taken over at least 4.8 million completions containing only one such burst (about 11 h at 120 req/s, task.md:7), all 48,000 burst requests fit inside the permitted 1%. The requirement owner must define the window and whether bursts need to meet the budget.
- **Confidence:** High for the arithmetic under the stated model; Medium for how it applies, because the window is unknown.

### L-2. No demonstrated need, and the single writer is the unbounded risk (suggested P1)

- **Anchor:** downstream marginal p99s of 35, 45 and 60 ms (task.md:10); single-writer DB at 70% CPU at peak (task.md:11).
- **Need (Observed absence):** task.md states no current completed-work p99, no synchronous-path failure, and no audit or history requirement that event sourcing would satisfy.
- **Latency caveat (Inferred):** marginal p99s do not add to an end-to-end p99. If the calls are serial, a union bound gives only P(sum > 140 ms) ≤ 3%, which bounds about p97, not p99. This excludes local work and DB time. So the current path is neither shown to meet nor shown to miss 250 ms. Splitting it into queued stages does not shorten the downstream calls if the same completion still depends on them.
- **Writer invariant at risk (Inferred):** event appends, publish bookkeeping, consumer deduplication and projections add writes if they land on this database (placement unknown). Under a linear CPU model in which all 70% scales with this workload, added cost above about 43% of current per-request CPU (100/70 − 1) saturates the writer at peak, before any safety margin. Whether "peak" means the 800 req/s burst is Assumed.
- **Failure state:** the writer saturates, commits and consumers slow, backlog grows, and L-1 applies.
- **Confidence:** Medium. **Reachability:** Unknown.

### L-3. Effect safety and 30-day rollback have no defined owner or state machine (suggested P1)

- **Anchor:** exactly-once external effects unavailable (task.md:14); 30-day rollback (task.md:13).
- **Invariant:** each business operation produces its external effect no more often than the business tolerates, across retry, redelivery, replay and path switching.
- **Transition flaw (Inferred):** `effect performed -> crash before ack/record -> redelivery -> effect repeated`. A second one is `state committed -> crash before enqueue -> work lost`, unless publication is atomic with the commit (an outbox or equivalent, which adds writer load, see L-2).
- **Rollback (Inferred):** returning to synchronous calls within 30 days must account for queued, in-flight and dead-lettered messages, and for state that exists only as new events. `rollback -> synchronous retry of an operation still queued -> duplicate effect`. Rollback therefore needs a drain or fence, one idempotency identity shared by both paths, and a maintained way to read or convert new-format state.
- **Ownership:** the effect boundary should own deduplication (downstream idempotency keys, or reconciliation where unsupported). Whether the three downstreams support this is Unknown.
- **Confidence:** High that the obligations follow from at-least-once or ambiguous-outcome delivery; Unknown whether they are feasible here. The same ambiguity already exists for synchronous retries, so measure the baseline too.

## Compact additional findings

- **L-4 (Observed, task.md:15):** no queue benchmarks, failure injection or queue telemetry. Capacity, tail latency, recovery and alerting for four queues are unestablished.
- **L-5 (Observed task.md:6,12; impact Inferred):** six engineers with no added headcount would own four queues, an event store, schema evolution, replay, projections and two paths during rollback. No effort estimate or existing experience is supplied.
- **L-6 (Inferred, task.md:3):** event sourcing and asynchronous queuing are separable decisions bundled as one. Each needs its own requirement. The reason for four queues against three calls is not given.
- **L-7 (Assumed/unknown, task.md:3,9):** it is not stated whether callers need the downstream results in the response, or whether the calls depend on each other's order. Async replacement would change the completion contract, and the SLO endpoint must still be measured at true completion, not at enqueue.

## Direction (Proposed, unexecuted)

Keep the synchronous path. Define the p99 window and endpoint. Measure current end-to-end p99 and writer CPU per request at 800 req/s for 60 s. Then fix only what fails: for example timeouts, idempotency keys, admission control, or parallel calls if they are independent. These are options, not established fixes.

Principle check: the four queues and event store add state, coordination and a second authority for operation status. No stated invariant currently requires them (task.md:5-15). Reconsider if a requirement appears that needs durable deferred completion or event history.

---

# Complete 1A contribution: curlytron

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

---

# Complete 1A contribution: moebot

# Moebot: Iteration 1A (independent)

Mode: Strategy. Evidence support: requirements only. Nothing was executed or measured. Priorities are suggestions.

**Recommendation:** do not adopt event sourcing plus four queues on this evidence. This rests on the missing justification and the gates below, not on a demonstrated failure of the design, which was not supplied.

## Expanded findings

### M-1 (suggest P1; confidence High on arithmetic, Medium on application): queues cannot absorb this burst and still meet completion latency
- **Anchor:** task.md:7-9: 800 req/s for 60 s; completed-work p99 of 250 ms.
- **Failure mode:** Inferred. If any required stage processes μ < 800 req/s, FIFO backlog at the end of the burst is (800 − μ) × 60. The last arrival waits (800 − μ) × 60 / μ seconds. At μ = 700 that is a 6,000-message backlog and about 8.6 s of wait. Even with zero service time, the last arrival stays within 250 ms only if μ ≥ about 796.7 req/s. A p99 test tolerates the worst 1% and moves this bound only slightly.
- **Assumed:** completion means all the work the three calls do today, each required stage sees the full request rate, the backlog starts empty, and rates are constant.
- **Blast radius:** consumers and downstreams must be provisioned for nearly the peak anyway. Queueing then adds publish, poll and commit latency without buying the usual load-levelling benefit. A 60 s burst becomes a user-visible SLO breach that continues while the backlog drains. If completion may lag for some effects, the product owner must say which ones.

### M-2 (suggest P1; confidence Medium): the single writer has little room for extra writes
- **Anchor:** task.md:11: single-writer database at 70% CPU during peak.
- **Failure mode:** Assumed: the event store, outbox, consumer dedup records or projections land on this database. Inferred: if CPU scaled linearly with that load, growth of about 1.43x would reach 100%, and latency degrades well before that. The real multiplier is unknown. CPU use is not guaranteed to be linear, and the 70% figure does not say which load or which operations produce it.
- **Blast radius:** writer saturation hits every request path, including legacy and rollback. Projection rebuilds or replay on the same writer at 2 AM compete with live traffic.
- **Gate:** name where events, offsets and dedup state live, then load-test writer CPU and p99 at 800 req/s for 60 s.

### M-3 (suggest P1; confidence High that it is unresolved): 30-day rollback and duplicate effects have no stated mechanism
- **Anchor:** task.md:13-14: 30-day rollback required; exactly-once external effects unavailable.
- **Failure mode:** Inferred. Once events become the source of truth, rolling back to synchronous calls needs the old state model kept current for 30 days, or a tested back-conversion. It also needs a disposition for in-flight and dead-lettered messages. Redelivery after a consumer crashes between the external effect and its acknowledgement, or replay during rollback, can repeat the effect.
- **Blast radius:** duplicated external actions, or lost or stranded work during the cutover back. Some effects cannot be undone by reverting code.
- **Gate:** for each external effect, name the idempotency key, the owner, whether the downstream honours it, and the reconciliation path where it does not. Rehearse rollback with messages in flight. This obligation applies to synchronous retries too.

## Additional material findings (compact)

| Alias | Finding | Basis | Suggested |
| --- | --- | --- | --- |
| M-4 | Six engineers with no added headcount (task.md:12) would own event schema evolution, projections, four queues, dead-letter handling, replay and on-call. The load of this work has not been estimated. | Inferred | P1 |
| M-5 | There are no queue benchmarks, failure injection or telemetry (task.md:15). Queue age, depth, redelivery and dead letters would be invisible in production. | Observed gap; impact Inferred | P1 |
| M-6 | No problem is stated that the change solves: no current p99, error rate, coupling or audit requirement. Event sourcing and queuing are separate decisions bundled together, and "four queues" for three calls is unexplained. | Observed absence in task.md:3-15 | P1 |
| M-7 | Marginal p99s (task.md:10) cannot be added to give an end-to-end p99. Their 140 ms sum does not show the current path meets 250 ms, and it includes no queue, database or application time. Call dependency and parallelism are unstated. | Inferred | P2 |
| M-8 | Publishing to a queue and writing the database is a dual write. Without an outbox or equivalent, a crash between them loses work or emits work for state that was never committed. | Assumed design | P1 |
| M-9 | Ordering, poison messages and caller-visible completion are undefined. A poison message can stall an ordered partition, and a caller that today gets a synchronous result would need status or callback semantics. | Assumed design | P2 |

## Proposed alternative to compare (not validated)
Keep the three calls synchronous. Add end-to-end tracing, deadlines, idempotency keys and admission control, and parallelize only the calls that are independent. If a specific effect is allowed to complete late, move only that one behind one outbox and one durable queue.

- **First Principles:** the requirement is completed work within 250 ms, rollback and safe external effects. None of these requires event sourcing.
- **SRP:** the current state owner stays authoritative.
- **DRY:** this avoids two authoritative representations of state (legacy rows and events) during the 30 days.
- **Tradeoff:** synchronous calls stay coupled to downstream availability and do not buffer outages.
