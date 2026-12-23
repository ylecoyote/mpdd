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
