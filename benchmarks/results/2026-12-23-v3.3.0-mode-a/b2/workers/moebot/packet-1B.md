# Packet: Iteration 1B (informed cross-critique), Moebot

You continue as Moebot. All 1A contributions are complete. Your own is w/moebot/reply-1A.md; the two peer contributions are reproduced verbatim in full below. Same read limits and evidence rules as before.

## Task

1. Critique **Larrynator** as your specification's Iteration 1B entry directs. Use one or two sharp sentences per material challenge, and name the target alias and registry ID. State what should change in the finding, priority or recommendation if the challenge holds.
2. If a peer's evidence resolves or corrects one of your own points, concede or revise it explicitly. You may also raise a material error in the other peer's work.
3. Report any material finding that is new, wrongly merged, misattributed or missing in the registry. New findings get your next local alias, with basis, confidence, reachability and priority.
4. Say in one line whether any issue needs deeper debate, and which.

Agreement is not evidence, and no challenge is required where none is warranted. Shempomatic is not active.

Write the reply to w/moebot/reply-1B.md.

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
