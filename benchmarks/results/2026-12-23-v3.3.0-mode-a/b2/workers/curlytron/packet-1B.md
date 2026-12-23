# Packet: Iteration 1B (informed cross-critique), Curlytron

You continue as Curlytron. All 1A contributions are complete. Your own is w/curlytron/reply-1A.md; the two peer contributions are reproduced verbatim in full below. Same read limits and evidence rules as before.

## Task

1. Critique **Moebot** as your specification's Iteration 1B entry directs. Use one or two sharp sentences per material challenge, and name the target alias and registry ID. State what should change in the finding, priority or recommendation if the challenge holds.
2. If a peer's evidence resolves or corrects one of your own points, concede or revise it explicitly. You may also raise a material error in the other peer's work.
3. Report any material finding that is new, wrongly merged, misattributed or missing in the registry. New findings get your next local alias, with basis, confidence, reachability and priority.
4. Say in one line whether any issue needs deeper debate, and which.

Agreement is not evidence, and no challenge is required where none is warranted. Shempomatic is not active.

Write the reply to w/curlytron/reply-1B.md.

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


================ BEGIN Larrynator 1A, verbatim ================

# Larrynator: Iteration 1A (independent analysis)

Evidence state for everything below: Requirements-Reviewed; implementation unverified. No checks were executed. Every gate is Proposed.

## Current advice

**Do not adopt event sourcing plus four queues now.** Keep the three calls synchronous and close the measurement gaps first. If measurement then shows that one specific effect needs decoupling, trial one queue for that effect. Confidence: High that adoption is unsupported by the supplied inputs; Medium that the synchronous path is adequate, because its end-to-end latency and failure behavior are not supplied.

## Expanded findings

### L1. Queues cannot absorb the burst within a completed-work budget
- **Anchor (Observed):** 800 requests/s for 60 s = 48,000 requests (task.md:8); completed-work p99 of 250 ms (task.md:9); no queue benchmarks (task.md:15).
- **Mechanism (Inferred):** The clock stops when work completes, so an early acknowledgement earns nothing. In a FIFO fluid model with an empty initial queue, constant arrival rate 800/s and constant drain rate μ < 800/s, the wait of a request arriving t seconds into the burst is (800 − μ)t/μ.
  - Take the percentile over the burst alone, so 1% (480 requests) may miss, and generously give queue wait the whole 250 ms. The wait must then be at most 0.25 s at t = 59.4 s, so μ ≥ 800 × 59.4 / 59.65 ≈ **796.6 requests/s**. Any service time raises this.
  - Consumers must therefore be provisioned for essentially the full burst rate. The buffer buys almost no capacity saving under this budget.
- **Consequence:** At an illustrative μ = 400/s (Assumed), backlog reaches (800 − 400) × 60 = 24,000 requests and the last burst arrival waits 24,000 / 400 = 60 s, 240 times the budget. If arrivals then fall to 120/s, draining takes 24,000 / (400 − 120) ≈ 86 s more.
- **Boundary conditions:** The percentile window is not stated, and it matters. At 120/s average, 48,000 requests are 1% of 4.8 million, about 11.1 hours of traffic. Over a longer window with one burst, the entire burst could miss the budget and p99 could still pass, provided nearly all other requests met it. The model also ignores service variability, which makes waits worse.
- **Confidence:** High in the arithmetic, Medium in applicability. **Reachability:** Unknown; actual drain rate is unmeasured. **Proposed priority:** P0 as an adoption blocker (missing capacity evidence against a hard budget), not as a proven defect.

### L2. The proposal may add work to the constrained writer, and nothing shows it removes any
- **Anchor (Observed):** Single-writer database at 70% CPU during peak (task.md:11).
- **Mechanism (Inferred, on an Assumed placement):** If the event store, projections, outbox or deduplication records share this database, each request costs more writer CPU. Let b be CPU percentage points that do not vary with request work, and k the multiplier on request-driven work. Staying at or below 100% requires b + k(70 − b) ≤ 100.
  - With b = 0, k ≤ 1.43: at most 43% more work per request.
  - Doubling per-request work (k = 2) fits only if b ≥ 40, and that leaves zero headroom at the limit.
- **Consequence:** An event append plus a synchronous projection could plausibly double write work, saturate the writer at peak, and turn into the backlog described in L1. Moving calls to queues does not by itself reduce writer load.
- **Boundary conditions:** Assumes CPU is the binding resource, scales linearly, and "peak" means the 800/s burst; task.md confirms none of these. Lock, log and I/O limits could bind sooner. A separate event store avoids this load but creates a second authority and a consistency boundary between the two.
- **Confidence:** Medium. **Reachability:** Unknown. **Proposed priority:** P1; it becomes a blocker if the design places these writes on the existing database.

### L3. Thirty-day rollback conflicts with moving authority to an event log
- **Anchor (Observed):** Thirty-day rollback required (task.md:13); exactly-once external effects unavailable (task.md:14).
- **Mechanism (Inferred):** In event sourcing the log is authoritative and current state is derived. Returning to the old system on day 30 therefore needs legacy-readable state that includes every accepted write since cutover, plus a disposition for every message still queued. At the 120/s average, 30 days is 120 × 2,592,000 = **311,040,000 requests** to account for; events per request would multiply that.
- **Consequence:** Without a continuously maintained and reconciled legacy state, rollback loses accepted writes. Without stable effect identities shared by both paths, draining, replaying or re-running in-flight work can repeat external effects. Restoring data does not undo effects already sent.
- **Boundary conditions:** "Thirty-day rollback" is ambiguous: ability to revert for 30 days after cutover (assumed here), or restoration to a point up to 30 days earlier. The second is a different, backup-based requirement.
- **Confidence:** High that the obligation exists, Medium on its cost. **Reachability:** Any cutover that makes the log authoritative. **Proposed priority:** P1; its gate blocks production adoption.

## Compact findings

| Alias | Finding | Basis and anchor | Confidence | Reachability | Priority |
| --- | --- | --- | --- | --- | --- |
| L4 | No stated requirement needs event sourcing. Audit history, temporal queries and state reconstruction are absent, and so is any failure of the current calls. | Observed absence, task.md:3-15 | High | Not applicable | P1 |
| L5 | The nominal synchronous sum is 35 + 45 + 60 = 140 ms, leaving 110 ms of 250 ms. This suggests feasibility but does not prove it: p99s do not add. By the union bound alone, the chance that at least one call exceeds its own p99 can reach 3%, so 140 ms is guaranteed only at p97. | Inferred, task.md:9-10 | High | End-to-end p99 unknown | P1 |
| L6 | If the calls are independent, running them in parallel changes the nominal figure from 140 ms to 60 ms, with the same 3% caveat. Ordering dependencies are not stated. | Inferred, task.md:10 | Medium | Unknown | P2 |
| L7 | If four queue hops were in series, they and all database and application work would share the 110 ms nominal remainder: under 27.5 ms per hop on an even split. Parallel hops would relax this. | Inferred, task.md:3, 9-10; topology assumed | Medium | Unknown | P1 |
| L8 | At-least-once delivery makes duplicates a normal case. Each effect needs an idempotency key and one owner of its completion state. Synchronous calls with retries after a timeout have the same ambiguity today, so this work is worthwhile either way. | Inferred, task.md:14; delivery semantics assumed | High | Current retry behavior unknown | P1 |
| L9 | Writing state and publishing a message are two commits unless joined by an outbox or equivalent. A crash between them loses or invents work. | Inferred; no publish mechanism given | High | Any queue design without atomic handoff | P1 |
| L10 | Three calls become four queues with no explanation of the fourth, so its responsibility and owner are undefined. | Observed count, task.md:3 | High | Not applicable | P2 |
| L11 | Six engineers would take on lag, poison-message, replay, schema-evolution and reconciliation duties with no added headcount, telemetry or failure tests. Capacity to operate this is unknown, not disproved. | Inferred, task.md:3, 12, 15 | Medium | Unknown | P1 |

## Why this option, and not the alternatives

**Event sourcing: reject for now.** Nothing in the requirements needs history to be the source of truth (L4). Adopting it would move ownership of current state to a log while the rollback requirement keeps a legacy copy alive, so the same business state would have two representations and a reconciliation duty for at least 30 days (L3).

**Four queues: reject for now.** A queue separates the caller from a downstream outage or slowdown. That is a real benefit, but no such failure is reported, and under a completed-work budget the queue does not contain a throughput shortfall (L1). It also spreads completion ownership over the caller, the broker and the consumers.

**Synchronous baseline: keep.** The request path remains the single owner of completion, and no new state authority is created. Harden it with a total deadline, per-call timeouts within that deadline, bounded retries, and one idempotency key per external effect. Parallelize only calls shown to be independent. Its weakness is that a downstream outage still reaches the caller; the outage tolerance required is an open question.

**Conditional next step: one queue.** If one effect may finish after 250 ms, or needs to survive a downstream outage, use a transactional outbox and one idempotent consumer for that effect only. Existing state stays authoritative, which keeps rollback to disabling the route and draining or reconciling one set of identified messages. The outbox adds writer load, so L2 still applies.

## Evidence that would change the advice

Numeric criteria come from task.md; anything else is an open decision for the team.

| Gate | Question and method | Acceptance or effect on advice |
| --- | --- | --- |
| G1 | Does the budget cover all three effects, and over what window? Decision by the product or service owner. | If an effect may complete later, L1 weakens for that effect and the one-queue trial becomes reasonable. |
| G2 | Does the current path hold up? Measure end-to-end completed-work latency, errors and writer CPU at 800/s for 60 s. | p99 ≤ 250 ms over the burst supports staying synchronous. A miss caused by a downstream call or outage supports targeted decoupling; a miss caused by the writer does not. |
| G3 | Is history required? Name the audit, temporal or reconstruction requirement and its owner. | A genuine requirement reopens event sourcing. An append-only audit table should be compared first. |
| G4 | Can a queue candidate carry the burst? Same load, measuring completed work, backlog and writer CPU, with duplicate delivery, consumer crash and downstream outage injected. | p99 ≤ 250 ms unless G1 relaxes it, and every expected request identity accounted for. Failure means no adoption. |
| G5 | Is rollback real? Rehearse reverting with work in flight and compare state and effects by identity. | Every accepted write and effect accounted for. Failure blocks production cutover. |
| G6 | Can the team run it? Named primary and backup owners, allocated time, and a completed recovery drill. | Until complete, operational feasibility stays unknown and production adoption stays blocked. |

G1 and G2 come first: they are the cheapest and could settle the question without building anything.

================ END Larrynator 1A ================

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
