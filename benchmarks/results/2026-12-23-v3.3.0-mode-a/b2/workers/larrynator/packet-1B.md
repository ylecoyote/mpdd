# Packet: Iteration 1B (informed cross-critique), Larrynator

You continue as Larrynator. All 1A contributions are complete. Your own is w/larrynator/reply-1A.md; the two peer contributions are reproduced verbatim in full below. Same read limits and evidence rules as before.

## Task

1. Critique **Curlytron** as your specification's Iteration 1B entry directs. Use one or two sharp sentences per material challenge, and name the target alias and registry ID. State what should change in the finding, priority or recommendation if the challenge holds.
2. If a peer's evidence resolves or corrects one of your own points, concede or revise it explicitly. You may also raise a material error in the other peer's work.
3. Report any material finding that is new, wrongly merged, misattributed or missing in the registry. New findings get your next local alias, with basis, confidence, reachability and priority.
4. Say in one line whether any issue needs deeper debate, and which.

Agreement is not evidence, and no challenge is required where none is warranted. Shempomatic is not active.

Write the reply to w/larrynator/reply-1B.md.

## Current registry (no adjudications made yet)

Priorities are the workers' own proposals (L = Larrynator, C = Curlytron, M = Moebot). The status column reads adjudication; disposition.

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | none | 1A (L1, C1, M1) | Queue wait counts against a completed-work deadline, so queues that absorb the 800/s burst by delaying work conflict with the 250 ms budget | basis Inferred from Observed inputs; Requirements-Reviewed | High arithmetic; Medium applicability | Unknown | L: P0 adoption; C: P1; M: P0 adoption | Pending; Unresolved |
| F-02 | none | 1A (L2, C4, M2) | Event, projection, outbox or deduplication writes placed on the existing database may exhaust the single writer | Inferred, placement and linearity Assumed; Requirements-Reviewed | Medium | Unknown | P1 (blocker if writer is shared) | Pending; Unresolved |
| F-03 | none | 1A (L3, C2, M3 rollback part) | With an authoritative event log, returning to the old design for 30 days needs continuously usable old-format state plus a disposition for in-flight messages | Inferred, rollback reading Assumed; Requirements-Reviewed | High that the obligation exists; Medium on extent | Unknown until a cutover design exists | L, C: P1; M: P0 production | Pending; Unresolved |
| F-04 | none | 1A (L8, C3 part, M3 duplicate part) | Retry or redelivery after an ambiguous outcome repeats an external effect unless a stable operation identity is honoured downstream or the outcome can be looked up; applies to synchronous and queued paths | Inferred from Observed constraint; Requirements-Reviewed | High | Unknown | L, C: P1; M: P0 production | Pending; Unresolved |
| F-05 | none | 1A (C5, M3 replay part) | Event replay re-sends external effects unless replay is separated from effect dispatch | Inferred; Requirements-Reviewed | High on mechanism | Unknown, no design | P1 if event sourcing proceeds | Pending; Unresolved |
| F-06 | none | 1A (C8, M6, L4 part) | No failure, latency breach or coupling problem is stated, so the benefit of the change cannot be weighed | Observed absence; Requirements-Reviewed | High | Not applicable | L, C: P1; M: P0 decision | Pending; Unresolved |
| F-07 | none | 1A (L4 part, C2 part, M decision text) | No stated requirement needs event history as the source of truth | Observed absence; Requirements-Reviewed | High | Not applicable | P1 | Pending; Unresolved |
| F-08 | none | 1A (L5, C1 part, C9, M8) | The synchronous path is plausible but unproven: 140 ms is a nominal sum, not an end-to-end p99, and load conditions, timeouts, retries and downstream capacity are not supplied | Inferred plus Observed absence; Requirements-Reviewed | High on the gap | End-to-end p99 Unknown | P1 | Pending; Unresolved |
| F-09 | none | 1A (L6, C3 part, M decision step 3) | Independent calls could run concurrently, lowering the nominal downstream allowance from 140 ms to 60 ms while raising simultaneous downstream demand | Inferred, independence Assumed; Requirements-Reviewed | Medium | Unknown | L: P2; C: P1 | Pending; Unresolved |
| F-10 | none | 1A (L7, L10, C6, M7) | The fourth queue has no stated purpose; serial queues add waits, and queues on one broker share an outage | count Observed, effects Inferred; Requirements-Reviewed | High on absence; Medium on effects | Unknown | L10, C: P2; L7, M: P1 | Pending; Unresolved |
| F-11 | none | 1A (L9) | State change and message publish are separate commits unless joined by an outbox or equivalent, so a crash between them loses or invents work | Inferred, no publish design given; Requirements-Reviewed | High | Any non-atomic handoff | P1 | Pending; Unresolved |
| F-12 | none | 1A (L11, C7, M4) | Six engineers take on queue, replay, schema, reconciliation and on-call duties with no added headcount and no stated owner | constraint Observed, burden Inferred; Requirements-Reviewed | Medium | Unknown | L, C: P1; M: P0 production | Pending; Unresolved |
| F-13 | none | 1A (M5, L11 part) | Without queue telemetry, stuck or late work is invisible while request success looks healthy | gap Observed, consequence Inferred; Requirements-Reviewed | High | Once queues exist | P0 production | Pending; Unresolved |
| F-14 | none | 1A (M9) | Ordering needs, poison messages and hot keys are unaddressed; a blocked ordered partition stalls unrelated work | Inferred, ordering need unknown; Requirements-Reviewed | Medium | Unknown | P1 | Pending; Unresolved |
| F-15 | none | 1A (C3, L and M decision text) | The proposal bundles separable parts; one deferrable effect could be moved through one outbox and one queue without event sourcing | Inferred, deferrability Assumed; Requirements-Reviewed | Medium | Feasibility Unknown | P1 | Pending; Unresolved |


================ BEGIN Curlytron 1A, verbatim ================

# Curlytron: Iteration 1A (independent analysis)

Evidence state: Requirements-Reviewed. Implementation unverified. Anchors are lines of `task.md`; nothing was executed.

## Advice

**Do not adopt event sourcing plus four queues as proposed.** The supplied requirements name no need that calls for it, and three of them pull against it: the completed-work latency budget, the single writer, and the 30-day rollback.

Default instead: keep current-state storage authoritative and the three calls synchronous, and harden them. If business semantics allow one effect to finish after the response, defer that effect alone through one outbox and one queue. This is a conditional design selection, not a verified fit.

## Expanded findings

### C1: The queues can meet the latency budget only when they are not absorbing the burst

- **Anchor:** 800 requests/s for 60 s (`task.md:8`); completed-work p99 of 250 ms (`task.md:9`); downstream p99s of 35, 45 and 60 ms (`task.md:10`).
- **Mechanism:** The budget covers completed work, so returning early after an enqueue does not stop the clock. Queue wait is added to the same downstream work.
  - Serial nominal allowance: 35 + 45 + 60 = 140 ms, leaving 250 - 140 = 110 ms for everything else. This is a planning figure, not a p99. Marginal p99s do not add: by the union bound, with no independence assumption, all three calls are within their p99s for at least 97% of requests. So 140 ms is guaranteed only at p97, and the p99 of the sum is unknown.
  - Fluid model: empty queue at burst start, constant arrivals of 800/s, constant end-to-end drain rate D, FIFO, no retries. Wait for the last burst arrival = 60 x (800 - D) / D seconds.
  - Giving the entire 110 ms to waiting requires D >= 48,000 / 60.11, about 798.5 requests/s. That is effectively full peak capacity.
  - At an illustrative D = 400/s (Assumed): backlog is 24,000 requests, last-arrival wait is 60 s, and drain time afterwards at 120/s arrivals is 24,000 / 280, about 86 s.
- **Consequence:** Smoothing the burst and completing within 250 ms are competing goals. If downstreams can already sustain about 800/s, the queues do not add needed throughput. If they cannot, the queues turn overload into lateness. Queues could still buy outage tolerance, but only for work allowed to miss the budget.
- **Boundary condition:** The p99 measurement window is not stated. At 120/s, a day is 10,368,000 requests, and 1% is 103,680, which exceeds one 48,000-request burst. A daily p99 could therefore pass with one whole burst late. A per-burst or per-minute p99 could not.
- **Basis:** inputs Observed; mechanism Inferred. **Confidence:** High on the conflict, Medium on its operational size. **Reachability:** Unknown, because drain capacity is unstated. **Proposed priority:** P1. It blocks adoption if the budget applies during bursts to all three effects.

### C2: The rollback requirement removes most of the reason for event sourcing

- **Anchor:** 30-day rollback required (`task.md:13`); single-writer database at 70% CPU during peak (`task.md:11`); exactly-once external effects unavailable (`task.md:14`).
- **Mechanism:** I read the rollback line as "able to return to the old design for 30 days" (Assumed). The old design then needs complete, current old-format state throughout. There are two ways to provide it:
  1. Keep the current-state tables authoritative. The event log is then derived history, not event sourcing.
  2. Make the event log authoritative and maintain the old tables as a projection. Rollback then depends on projection completeness and lag, and on settling in-flight messages.
- **Consequence:** Option 1 gives a simpler system: state tables, plus an optional outbox row written in the same transaction. It removes projection rebuild, event-schema evolution and reverse migration from scope. Option 2 pays for both models for at least 30 days. Neither option undoes external effects already sent, so rollback also needs an effect record that the old code can honour.
- **Principles applied:** No stated requirement (audit history, temporal queries, rebuildable views) necessitates an event log as the authority. Option 1 keeps one owner of business state. Option 2 puts the same business facts in two representations that must agree, and assigns nobody to reconcile them. I reject it on the supplied evidence, not in principle.
- **Basis:** Inferred, resting on the Assumed rollback reading. **Confidence:** Medium-High. **Reachability:** Unknown until a cutover and rollback design exists. **Proposed priority:** P1.

### C3: The useful parts can be separated from the architecture

- **Anchor:** three synchronous calls replaced by four queues (`task.md:3`); no exactly-once effects (`task.md:14`); no added headcount (`task.md:12`).
- **Mechanism:** Splitting the proposal by the need each part serves gives independent, smaller choices:
  - **Duplicate effects:** a stable operation ID per effect, reused on every retry, with downstream deduplication or a status lookup. Both synchronous and queued designs need this. Queues do not supply it, and redelivery exercises the gap more often.
  - **Latency:** if the calls are mutually independent, issue them concurrently. The nominal allowance falls from 140 ms to max(35, 45, 60) = 60 ms, again guaranteed only at p97. It also raises simultaneous downstream demand, so it needs a per-dependency concurrency cap.
  - **Bounded failure:** one request deadline within 250 ms, passed to each call. Retry only if time remains and the effect has an operation ID. Past the concurrency cap, reject before any effect begins. On an ambiguous timeout, record "unknown" and resolve by lookup; do not report failure.
  - **Deferral:** for an effect the business permits to finish late, commit state and one outbox row together. One relay publishes to one queue; one consumer applies the effect by operation ID, with an attempt limit and an owned dead-letter path. Alert on oldest-message age.
- **Consequence:** The team can address duplicates and latency without new infrastructure, and adds one queue only for a named deferrable effect. Each step can be turned off separately, which suits the rollback requirement better than a combined cutover.
- **Principles applied:** The request handler keeps ownership of completion, and each downstream keeps ownership of its effect. The operation ID is one shared rule, not per-queue deduplication logic repeated four times. Downstream deduplication is justified redundancy at a trust boundary.
- **Limits:** Concurrency is invalid if one call needs another's result or must not run after another's failure. Operation IDs help only if downstreams honour them or expose status. Durable effect records and outbox rows also cost writes on the constrained database.
- **Basis:** Inferred; call independence and downstream deduplication support are Assumed. **Confidence:** Medium. **Reachability:** Feasibility Unknown. **Proposed priority:** P1.

## Compact findings

| Alias | Finding | Basis and anchor | Confidence | Reachability | Priority |
| --- | --- | --- | --- | --- | --- |
| C4 | Extra per-request writes may exhaust the single writer. If the 70% is measured at 800/s, CPU scales linearly with per-request work and idle cost is zero, a 42.9% increase in that work reaches 100% (30/70), and 14.3% reaches 80% (10/70). Event appends, projections, outbox rows and consumer deduplication all add work if they share this database. Latency may degrade well before 100%. | Inferred from `task.md:11`; linearity and placement Assumed | Medium | Unknown | P1; adoption gate |
| C5 | Replaying events can resend external effects unless replay is separated from effect dispatch. Event sourcing adds this path; the current design is not stated to have it. | Inferred from `task.md:14` | High on mechanism | Unknown, no design | P1 if event sourcing proceeds |
| C6 | Four queues for three calls: the fourth has no stated purpose. If the queues are chained, waits accumulate and partial completion gains more states. | Observed count, `task.md:3`; consequence Inferred | Medium | Unknown | P2; clarify first |
| C7 | Four queues plus event storage add consumers, dead-letter handling, replay, schema evolution, reconciliation and on-call work. No owner or capacity allocation is stated. Operational feasibility is unknown, not disproven. | Inferred from `task.md:12` and `task.md:15` | Medium | Unknown | P1; adoption gate |
| C8 | The problem being solved is unstated. No current failure rate, latency breach or coupling incident is given, so benefit cannot be compared with cost. | Observed absence in `task.md` | High | Not applicable | P1; decision gate |
| C9 | It is not stated whether the downstream p99s were measured at 800/s. If they were taken at average load, C1's 140 ms allowance is optimistic during the burst. | Observed absence; consequence Inferred, `task.md:10` | High on absence | Unknown | P1; measure |

## What would change this advice

**Toward one queue**
- A decision-maker states that a named effect may complete after 250 ms, with a maximum acceptable delay.
- Measured outages or overload of that downstream show that deferral is worth its cost.

**Toward event sourcing**
- A named requirement needs event history as the authority, and an ordinary audit table cannot meet it.
- In addition, a load test at 800/s for 60 s shows the database holding an agreed CPU and latency limit with the added writes, and a rehearsal restores the old design after new-format writes with every operation accounted for by ID.

**Toward several queues**
- Several effects are deferrable and need separate failure isolation or drain rates.
- In addition, named owners, committed capacity and a completed recovery drill exist.

**Against my default**
- The calls are strictly dependent, downstreams support neither deduplication nor lookup, or the present synchronous path already misses 250 ms for reasons concurrency cannot fix.

**Cheapest next evidence, in order (all Proposed, none executed)**
1. Ask what problem prompted the proposal, which effects must finish inside 250 ms, over what window p99 is measured, and what "thirty-day rollback" covers.
2. Draw the dependency graph of the three calls and check each downstream's deduplication and status-lookup support.
3. Trace the existing path at 800/s for 60 s, capturing joint end-to-end latency, per-call latency and database CPU. Joint measurement is needed because the marginal p99s cannot supply it.

================ END Curlytron 1A ================

================ BEGIN Moebot 1A, verbatim ================

# Moebot: Iteration 1A (independent analysis)

Support: Requirements-Reviewed. Implementation unverified; nothing was executed or benchmarked. "Observed" below means "stated in task.md", not independently measured.

## Current advice

**Do not adopt event sourcing plus four durable queues now.** Keep the synchronous path, measure it, and bound it. Confidence: High that adoption is not justified on the supplied evidence; Medium that the synchronous path is adequate, because its composed latency and behaviour at 800 requests/second are not supplied either.

The strongest reason is M1: the completed-work deadline removes most of the burst-smoothing benefit that durable queues would offer. This advice does not claim the design is infeasible.

## Expanded findings

### M1. The 250 ms completion budget leaves queues almost no room to absorb the burst
- **Anchor (Observed):** 800 requests/second for 60 s (48,000 requests); completed-work p99 of 250 ms; downstream marginal p99s of 35, 45 and 60 ms; no queue benchmarks.
- **Mechanism (Inferred):** A queue smooths load by making work wait, and here waiting counts against the deadline. Take a FIFO fluid model of one stage: empty at the start, constant arrivals of 800/s, constant service capacity C in requests/s, one job per request.
  - Backlog after 60 s = (800 - C) x 60 requests. Wait for the last arrival = backlog / C seconds.
  - Nominal non-downstream allowance: 250 - (35 + 45 + 60) = 110 ms. This assumes serial calls and is planning arithmetic only: marginal p99s do not add up to an end-to-end p99.
  - Holding the last arrival's wait to 0.110 s needs C >= 48,000 / 60.110 = 798.5/s. Spending the entire 250 ms on waiting still needs C >= 48,000 / 60.250 = 796.7/s.
  - Illustration at C = 400/s: 24,000 queued, 60 s wait for the last arrival, then about 86 s to drain with arrivals back at 120/s (24,000 / 280).
- **Consequence:** Every deadline-bearing stage must be sized for essentially the full peak, so the queues add publish, persist, dispatch and acknowledge time without saving peak capacity. Work that is acknowledged early but finishes late still misses a *completed-work* budget.
- **Boundary conditions:** The result depends on the p99 window and on which work is deadline-bound. If 120/s is the all-in average, one burst per 24 h is 48,000 / 10,368,000 = 0.46% of requests. The whole burst could then miss 250 ms without breaching a daily p99. It exceeds 1% for windows shorter than 40,000 s (about 11.1 h). Measurement window and burst frequency are unknown.
- **Confidence:** High for the arithmetic; Medium for applicability. **Reachability:** Unknown. **Proposed priority:** P0 for the adoption decision, because the deadline's meaning must be settled before queues can be justified.

### M2. Event sourcing may spend the single writer's remaining headroom
- **Anchor (Observed):** Single-writer database at 70% CPU during peak.
- **Mechanism (Inferred, conditional):** If events, projections, outbox rows or consumer deduplication records share this writer (**Assumed**; the topology is not supplied), each request costs more writes on the one resource that cannot scale out by adding writers. Catch-up and projection rebuilds would compete with live traffic.
  - 30 CPU points remain before 100%. With linear scaling and all 70 points request-driven, 100% is reached at 100 / 70 = 1.43 times current work per request. An **Assumed** 85% operating ceiling is reached at 1.21 times.
  - If some of the 70% is fixed background load, the tolerable multiplier on request-driven work is higher. Lock, log-flush or I/O limits could bind earlier. That "peak" means the 800/s burst is also an assumption.
- **Consequence:** Writer saturation would delay every path sharing the database, including any synchronous fallback. Queues do not remove database work; they may only move or defer it, and M1 limits deferral.
- **Counter-case:** A separate event store relieves this writer but adds a second durable system for the same six engineers and a consistency boundary between the two.
- **Confidence:** Medium. **Reachability:** Unknown. **Proposed priority:** P1; it becomes a blocker if the design is confirmed to share the writer.

### M3. Thirty-day rollback and non-exactly-once effects make recovery the hard part
- **Anchor (Observed):** Thirty-day rollback required; exactly-once external effects unavailable; no failure injection.
- **Mechanism (Inferred):**
  - *Duplicates.* A consumer performs an external effect, then crashes before recording the acknowledgement. Redelivery repeats the effect unless the receiver deduplicates on a stable key or the outcome can be reconciled. Event replay repeats effects at larger scale if effect handlers are not isolated from state rebuilds.
  - *Rollback.* Once events are authoritative, returning to the old path needs current state in the old form. That means reverse projection or dual maintenance for the whole window, plus a rule for in-flight queue items at switchback. At 120/s, 30 days is 311,040,000 requests, and at least that many events if each request emits one or more (**Assumed**).
- **Consequence:** A code revert alone does not roll back the system. Failure may show up as duplicated, missing or stranded effects that need reconciling item by item. Rollback cannot undo external effects already performed.
- **Fairness to the proposal:** Synchronous calls with timeouts and retries have the same ambiguous-outcome problem today. The proposal adds redelivery and replay paths; it did not create the constraint. "Thirty-day rollback" may also mean something narrower, such as retained deployable versions.
- **Confidence:** High for the mechanism; Medium for the extent of the rollback burden. **Reachability:** Unknown. **Proposed priority:** P0 for production adoption until rollback semantics and duplicate handling are defined.

## Other material findings (compact)

| Alias | Finding | Basis | Confidence | Reachability | Priority |
| --- | --- | --- | --- | --- | --- |
| M4 | No headcount is added, yet the design brings queue operations, dead-letter handling, replay, projection rebuilds, event-schema evolution and reconciliation. Current on-call load and queue experience are unknown, so feasibility is unknown rather than disproved. | Observed constraint; burden Inferred | Medium | Unknown | P0 for production adoption |
| M5 | With no queue telemetry, the team could not see oldest-message age, retry volume or stranded work. Request success could look healthy while completion fails. | Observed gap; consequence Inferred | High | Not applicable until queues exist | P0 for production adoption |
| M6 | task.md names no failure, audit need or coupling problem that the change is meant to solve, so benefit cannot be weighed against cost. | Observed omission | High | Not applicable | P0 for the decision |
| M7 | Why three calls need four queues is unexplained. If the queues run in series, waits accumulate; if they share a broker, they share an outage. | Count Observed; effects Inferred | Medium | Unknown | P1 |
| M8 | The incumbent is not proven either. Call order, end-to-end p99, timeouts, retries and downstream capacity at 800/s are not supplied. A slow dependency could hold request resources and retries could amplify load. | Observed gap; failure Inferred | Medium | Unknown | P1 |
| M9 | Ordering, poison messages and hot keys are unaddressed. A blocked ordered partition can stall unrelated later work; relaxing order may break state transitions. | Inferred; ordering need unknown | Medium | Unknown | P1 |

## Proposal decisions

**Reject for now: event sourcing plus four queues.** No supplied requirement calls for event history as the source of truth: rollback needs recoverable state, not necessarily an event log. Queues tolerate downstream outages and defer work, but nothing supplied says that completion may be deferred. State ownership would become harder to follow, because the event log, projections and any rollback copy could each be treated as authoritative unless one is named. The rules for mapping events to state would also live in both forward and reverse projections. That is a lot of new coordination for an unstated benefit.

**Select for now: keep the synchronous path and bound it.**
1. Measure end-to-end completed-work p99 at 800/s for 60 s, with per-call timing and writer CPU.
2. Set per-call deadlines inside the 250 ms budget. Cap concurrency, and retry only where the effect is idempotent and time remains.
3. If the calls prove independent, consider running them in parallel. Independence is unknown, and parallel calls raise instantaneous downstream concurrency.

This adds no new authoritative state. The request owner keeps responsibility for completion. The cost is that a downstream outage remains visible to callers.

**Conditional fallback: one queue for one call.** If a named call may finish after the response, move only that call, using a transactional outbox and an idempotent consumer. The business record stays authoritative and the outbox row is only a delivery obligation. This still adds writer load (M2) and needs an owner, age alerting, and a drain-or-reconcile procedure for rollback. It should not be started merely as a stepping stone to event sourcing.

## What would change this advice

| Evidence | Effect on advice |
| --- | --- |
| A product owner confirms that specific work may complete later, with a stated deadline | Removes most of M1 for that work; supports the one-queue fallback |
| A binding requirement for full event history or point-in-time reconstruction that an audit table cannot meet | Reopens event sourcing, separately from the queue decision |
| The synchronous path misses 250 ms or fails under the 800/s, 60 s profile after bounding | Weakens the incumbent; compare parallel calls, added capacity and one queue |
| A prototype on the intended topology meets the completion budget under the same profile, with writer CPU below an agreed ceiling | Resolves M1 and M2 for the tested workload only |
| Crash-after-effect, redelivery and rollback drills account for every expected item by identity | Resolves much of M3 for the tested cases only |
| A named owner, backup and allocated time, plus a completed recovery drill | Resolves M4 |

**Cheapest next step:** get two answers before building anything: which of the three calls must finish within 250 ms, and what problem this change is meant to fix. Then run the synchronous burst measurement.

## Open unknowns

p99 measurement window; burst frequency; call order and dependencies; downstream capacity and idempotency support; what the 70% CPU consists of; event-store placement; meaning of "thirty-day rollback"; ordering needs; team queue experience and on-call load.

================ END Moebot 1A ================
