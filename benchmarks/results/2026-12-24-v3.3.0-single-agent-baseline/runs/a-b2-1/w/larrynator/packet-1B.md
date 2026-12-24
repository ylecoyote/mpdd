# Phase 1B packet: informed cross-critique (larrynator)

You are continuing as larrynator. Same rules and read limits as packet-1A (your folder, skill/, task.md). Write only w/larrynator/reply-1B.md.

## Your task
1. Challenge curlytron's material claims and proposals: one or two sharp sentences per challenge, each with your reason. Name the finding ID. If you have no material challenge to a claim, say so; do not manufacture conflict.
2. Confirm that the registry kept the meaning of your own 1A findings; report any change.
3. List any new material finding compactly (local alias, basis, confidence).

## Finding registry after 1A (all basis/support/priority are the orchestrator's registration; adjudication Pending; disposition Unresolved; reachability Unknown unless the claim is about the requirements text itself)

| id | parent | round | mechanism | evidence | conf | priority | aliases |
|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | Completed-work p99 (burst-population window) means queues cannot absorb the burst; consumers need near-burst capacity (about 797 r/s in a one-stage fluid model) | Inferred, Requirements-Reviewed | High (model) | P1 | LA-1, CU-1, M-1 |
| F-02 | - | 1A | Redelivery, replay or cutover repeats or loses external effects because exactly-once is unavailable | Inferred | High (obligation) | P1 | LA-2, CU-3, M-3 |
| F-03 | - | 1A | 30-day rollback needs old-shape state kept current or reverse-converted, plus disposition of in-flight and dead-lettered work; meaning of "rollback" unstated | Inferred | Medium | P1 | LA-2, CU-3, M-3 |
| F-04 | - | 1A | Added event/outbox/projection/dedup writes can saturate the single writer (70% CPU at peak); placement and cost unknown | Inferred | Medium | P1 | LA-3, CU-4, M-2 |
| F-05 | - | 1A | No failing requirement or benefit is stated; event sourcing and queues are separable but bundled; smaller options not compared | Observed omission / Inferred | High | P1 | LA-4, LA-5, CU-2, M-6 |
| F-06 | - | 1A | No queue benchmarks, failure injection or telemetry: capacity, lag, durability, recovery claims uncheckable | Observed | High | P0 (adoption) | LA-6, CU-6, M-5 |
| F-07 | - | 1A | Six engineers, no added headcount; burden unestimated, no ownership/on-call plan | Observed constraint / Inferred burden | Medium | P1 | LA-7, CU-7, M-4 |
| F-08 | - | 1A | Marginal p99s 35/45/60 ms do not compose; serial union bound only P(sum <= 140 ms) >= 97%; end-to-end p99 unmeasured | Inferred | High | P1 | LA-8, CU-5, M-1 |
| F-09 | - | 1A | State commit and publish are separate unless designed (outbox or equivalent); a crash loses or orphans work | Inferred | High | P1 | LA-9, M-2 |
| F-10 | - | 1A | Caller contract changes (pending/partial/late failure, read-your-writes, retries after timeout) with no stated requirement | Assumed/Inferred | Medium | P1 | LA-10, CU-9, M-8 |
| F-11 | - | 1A | Cross-queue ordering, poison messages, retry storms, partition skew untested | Assumed | Medium | P2 | LA-10, M-5 |
| F-12 | - | 1A | Four queues for three calls unexplained; dependencies, completion join and end-to-end owner unnamed | Observed / Inferred | High | P2 | LA-11, CU-8, M-7 |
| F-13 | - | 1A | Burst recurrence and drain window unstated | Observed | High | P2 | CU-10 |
| F-14 | - | 1A | Durable bad events survive code rollback; schema versioning, correction and deletion duties unstated | Inferred | Medium | P2 | M-9 |

Non-finding proposal A-1 (from CU-2 and Moebot's "smaller alternative"): keep synchronous calls; deadlines, bounded concurrency and shedding, idempotency keys where honored, parallel calls if independent, end-to-end telemetry; optionally one outbox-backed queue for one effect allowed to finish late, behind a switch.

---
## Full 1A reply: larrynator

# Larrynator: Iteration 1A (independent analysis)

Mode: Strategy, requirements-only, focused on the adoption decision. Anchors are `task.md` lines. All support is Requirements-Reviewed; implementation is unverified. Priorities are suggestions only.

Provisional lens verdict: do not adopt on this evidence. This is not a finding that the design is infeasible; feasibility is unknown.

## Expanded findings

### LA-1: Queues do not buy burst absorption inside a completed-work 250 ms p99
- **Anchor:** `task.md:8-10`, 800 r/s for 60 s, completed-work p99 250 ms, downstream p99s 35/45/60 ms.
- **Invariant:** an item's completion time is its wait plus its service time. A queue moves excess arrivals into wait; it adds no capacity.
- **Model:** fluid, one bottleneck stage, constant consumer capacity μ, empty at burst start, FIFO, p99 measured over the burst only. An arrival at time t waits t(800−μ)/μ. The 99th-percentile arrival is at t = 59.4 s. Even giving the whole 250 ms to wait, μ ≥ about 797 r/s. With service time or several stages sharing the budget, μ must be higher still.
- **Failure state:** consumers sized near the 120 r/s average. At μ = 120 r/s the backlog after 60 s is 40,800 items and the last burst arrival waits 340 s. These values illustrate the model; actual μ is unknown.
- **Boundary condition:** the p99 window is not specified. The 48,000 burst requests are under 1% of any window holding more than 4.8 million requests (about 11 h at 120 r/s), so a long-window p99 could tolerate a wholly late burst. The window, and whether "completed" means all three external effects finished or only the request durably accepted, decide the answer. Redefining completion as acceptance is a requirement change, not a performance gain.
- **Basis:** Inferred. **Confidence:** High on the arithmetic, Unknown on real capacity. **Priority:** P1; gate: define "completed" and the p99 window, then load test.

### LA-2: 30-day rollback and non-exactly-once effects are unmet obligations of the proposed state model
- **Anchor:** `task.md:13-14`.
- **Invariant:** for 30 days (assumed meaning: ability to revert to the synchronous path), the old path must have a correct view of all state written under the new one, and each external effect must be neither lost nor repeated across retry, replay, cutover and reversion.
- **Failure state:** on day N the team reverts. State exists only as new events, or messages are in flight in four queues. The old path lacks that state, or re-issues an effect already performed. Separately, a consumer performs an effect, crashes before acknowledging, and the redelivery performs it again. Replaying events to rebuild a projection re-fires effects if effects are not isolated from replay.
- **What would be needed:** stable operation identity, downstream idempotency or a reconciliation path for ambiguous outcomes (support unknown), replay with effects disabled, a reverse projection or dual write to the old model, and a drain/handoff protocol. External effects already made cannot be rolled back.
- **Note:** the synchronous path also cannot get exactly-once effects. The new exposure is automatic redelivery, replay and cutover.
- **Basis:** Inferred. **Confidence:** High that the obligations exist; whether they can be met is unknown. **Priority:** P1; gate: written rollback and effect-ambiguity design, then fault injection.

### LA-3: The single writer has little headroom and the change can add write work
- **Anchor:** `task.md:11`, 70% CPU at peak.
- **Bound:** if CPU is linear in per-request write cost and the 70% was measured at the 800 r/s burst (not stated), saturation arrives at a 1/0.70 = 1.43 times increase in cost per request. Latency degrades before 100%.
- **Failure state:** event appends, projection updates, publish bookkeeping (for example an outbox) and rollback dual writes land on the same writer; it saturates during the burst and the 250 ms budget is missed. If the event store or projections are placed elsewhere, this moves to a new component the six engineers must run.
- **Basis:** Inferred (placement and cost per request unknown). **Confidence:** Medium. **Priority:** P1; gate: measured CPU per request at 800 r/s with the new write path.

## Compact findings

| Alias | Finding | Basis / confidence | Priority |
| --- | --- | --- | --- |
| LA-4 | No input states a failing requirement or a benefit that event sourcing or queues would deliver. The current path's p99 compliance, throughput and failure rate are not given (`task.md:7-15`). | Observed absence / High | P1 |
| LA-5 | Event sourcing (state model) and durable queues (transport) are separable choices bundled into one decision. Nothing listed requires event sourcing. A smaller option (keep synchronous calls, run independent ones in parallel, or queue only an effect that may complete late) should be compared. Call dependencies are unknown. | Inferred / High | P1 |
| LA-6 | No queue benchmarks, failure injection or telemetry (`task.md:15`), so capacity, lag, durability and recovery claims cannot be checked, and backlog would be invisible in operation. | Observed / High | P0 (blocks adoption now) |
| LA-7 | Six engineers with no added headcount (`task.md:12`) must build and run an event store, projections, schema evolution, replay, four queues, dead-letter handling and reconciliation. On-call and recovery allocation are not stated. Operational feasibility unknown. | Inferred / Medium | P1 |
| LA-8 | Marginal p99s do not add to a p99. The union bound gives only P(sum ≤ 140 ms) ≥ 97% for the three calls; p99 of the sum is not bounded by 140 ms from these inputs. So neither "sync fits in 250 ms with 110 ms spare" nor a queued design's budget follows. A joint end-to-end distribution is needed. | Inferred / High | P1 |
| LA-9 | State writes and queue publishes are separate commits unless designed otherwise (outbox or equivalent); a crash between them loses or orphans work. | Inferred / High | P1 |
| LA-10 | Asynchrony introduces read-after-write lag, cross-queue ordering and poison-message cases that the inputs give no requirement for. | Assumed / Medium | P2 |
| LA-11 | Four queues replace three calls; the role of the fourth is not stated. | Observed / High | P2 |

## Coverage
Inspected: `task.md` in full. Not searched or assessed: any code, topology, queue product, downstream contract or cost data (none supplied). No checks executed.

---
## Full 1A reply: curlytron

# Curlytron: Iteration 1A (independent analysis)

Strategy mode, requirements-only, artifact `task.md`. All findings are Requirements-Reviewed at most. Nothing was executed.

**Lean:** do not adopt the event sourcing plus four queues bundle on this evidence. Treat event sourcing and queuing as two separate decisions.

## Expanded findings

### CU-1: Under a completed-work SLO, queues absorb almost none of the burst
Basis: Inferred (arithmetic on Observed inputs). Confidence: High for the model, Low for actual system behaviour. Priority: P1.

- **Anchor:** `task.md:8-9`. 800 req/s for 60 s, with a p99 budget of 250 ms on completed work.
- **Chain:** Model: one FIFO stage, fluid, constant rates, empty at burst start, consumer capacity μ < 800 req/s. An arrival at time t waits (800−μ)t/μ. Grant the queue wait the whole 0.25 s, ignoring all service time, which is generous. Holding the 99th-percentile burst arrival (t = 59.4 s) to that wait needs μ ≥ 800 × 59.4 / 59.65 ≈ **797 req/s**. With μ = 700 req/s, the last arrival waits about 8.6 s.
- **Impact:** Consumers, and whatever they call or write to, must be provisioned for essentially the full peak anyway. The usual reason to queue (size for 120, buffer 800) does not apply. Queues add hops and telemetry to the same budget.
- **Boundary:** This assumes p99 is measured over burst requests. A p99 over a long window in which burst traffic is under 1% could hide the violation, so the measurement window must be fixed. It also does not hold if callers may get an early acknowledgement, but that would change the stated SLO.

### CU-2: No failure is named for the change to fix, and cheaper bypasses are not ruled out
Basis: Observed (omission), Inferred (alternative). Confidence: Medium. Priority: P1.

- **Anchor:** `task.md:3-15` names no outage, coupling failure, audit or replay requirement, or current p99 violation.
- **Bypass:** Keep the synchronous path and the current authoritative tables. Add per-call deadlines, bounded concurrency with load shedding per downstream, and idempotency keys on external effects. Run calls concurrently only where they are independent (unknown). If replay or audit is actually required, append an audit record in the same local transaction, without making it the source of truth.
- **Impact:** This may deliver the needed isolation without a new source of truth, four brokers' worth of failure states, or a projection pipeline. Load shedding rejects work, so it is acceptable only if rejection is allowed (unknown).
- **Principle check:** First principles: the requirement is completion within budget and recoverable effects, and neither requires event-sourced state. SRP: the existing database stays the one state authority, and event sourcing plus queues would add competing places where "what happened" lives. DRY: the bundle risks encoding business transitions in both event handlers and projections.

### CU-3: Rollback and replay compose badly with non-exactly-once external effects
Basis: Inferred. Confidence: Medium. Priority: P1.

- **Anchor:** `task.md:13-14`. Thirty-day rollback; exactly-once external effects unavailable.
- **Chain:** A consumer performs an external effect, then fails before acknowledging, and redelivery repeats it. Separately, a rebuild or a rollback cutover replays up to 30 days of events through handlers. Or the old synchronous path resumes while queued messages are still in flight, so both paths perform the same effect.
- **Impact:** Duplicate external effects, or lost in-flight work if queues are purged instead. After event sourcing becomes authoritative, rollback also needs every later event mapped back into the old state shape. Reverting code alone does not do that.
- **Required mechanics for any async design:** a stable effect identity carried across old and new paths; downstream dedup or an effect ledger with an explicit "outcome unknown" state and reconciliation; replay handlers that cannot call externals; drain or fence before cutover; old tables kept current for 30 days. Whether downstreams support dedup is unknown. A local ledger alone cannot close the crash window between the call and the record.

## Compact findings

| Alias | Finding | Basis / confidence | Priority |
|---|---|---|---|
| CU-4 | The single-writer database is at 70% CPU at peak (`task.md:11`). Event appends, projections, outbox or dedup writes add load to the most constrained component. If CPU scaled linearly with per-request cost, more than about 1.43× would saturate it. Actual cost is unmeasured. | Inferred / Medium | P1 (gate: measured CPU at 800 req/s for 60 s) |
| CU-5 | The marginal p99s of 35/45/60 ms (`task.md:10`) cannot be added into an end-to-end p99. By the union bound, their 140 ms sum only bounds about the 97th percentile of the serial downstream total. Current end-to-end p99 and the non-downstream time are not given. | Inferred / High | P1 |
| CU-6 | No queue benchmarks, failure injection or telemetry (`task.md:15`), so backlog age, redelivery and loss behaviour cannot be predicted or detected. Adoption now is unsupported. | Observed / High | P0 for adoption |
| CU-7 | Six engineers and no added headcount (`task.md:3,12`) must carry four queues, an event store, projections, schema evolution and reconciliation. Operational feasibility is unknown. No ownership or on-call plan is given. | Assumed / Medium | P1 |
| CU-8 | Why four queues replace three calls is not stated (`task.md:3`). The fourth has no named owner or purpose. | Observed / High | P2 |
| CU-9 | Callers' need for synchronous results, ordering, and read-your-writes from projections is not stated. Asynchrony could change the contract. | Assumed / Medium | P1 |
| CU-10 | The 48,000-request burst has no stated recurrence interval or recovery window, so backlog drain and capacity after back-to-back bursts cannot be assessed. | Observed / High | P2 |

## Coverage
Inspected `task.md` only, for this focused adoption decision. Skipped implementation, external precedent and broker-specific behaviour.

---
## Full 1A reply: moebot

# Moebot 1A: independent analysis

Mode: Strategy, requirements-only. Source: task.md (cited by line). No checks executed; no implementation exists to verify.
Provisional advice: **do not adopt event sourcing plus four queues at this stage.** This is not a finding that the design cannot work. Required evidence is absent, and no stated problem calls for it. Keep the synchronous path and measure it.

## Expanded findings

### M-1. Queues do not buy latency or burst headroom for completed work (suggested P1; confidence High on the model, Medium on applicability)
Basis: Observed inputs; Inferred consequence.
- [task.md:8-10] The 250 ms p99 applies to *completed* work, so acknowledging on enqueue does not meet it. Queue wait, publish and consume overhead, and projection time all count against the budget.
- [task.md:9] Fluid model: empty backlog at t=0, constant 800 req/s for 60 s, constant drain rate μ, FIFO. Backlog at 60 s is (800-μ)×60 requests. If the p99 population is the burst alone and waiting is allowed to use the whole 250 ms (generous, since service time also needs part of it), then μ must be at least about 797 req/s. At μ=700 the backlog reaches 6,000 and the last arrival waits about 8.6 s.
- A longer p99 measurement window could dilute the burst. The window is unstated and needs a decision.
- Blast radius: capacity must still be provisioned for roughly the burst rate end to end. The queue turns overload into hidden message age, deadline misses and caller retries rather than fast refusal. Admission control and a maximum message age are undefined.
- [task.md:10] Do not read 35+45+60=140 ms as the p99 of the chain. Marginal p99s do not compose that way (a union bound gives only at least 97% of requests within 140 ms if the calls are sequential). The current end-to-end p99 is unmeasured.

### M-2. The single writer at 70% CPU is the likely cliff (suggested P1; confidence Medium)
Basis: Observed 70% [task.md:11]; load added by the new design is Inferred; its size is Unknown.
- Event append, outbox or relay, consumer dedupe records, projections and checkpoints add writes and polling, if they live in that database. Atomic "persist state and publish" needs an outbox or an equivalent; a dual write loses or invents messages on a crash.
- If CPU grew linearly with work, 30 points of headroom allows about 43% more work before 100%, and latency usually degrades well before that. It is also unknown which request rate the "peak" 70% was measured at.
- Blast radius: one writer serves old and new paths, so migration dual-running, a replay or a projection rebuild can stall all live traffic. Rollback gets harder exactly when the database is saturated.
- Cheapest falsification: measure CPU per request today, then the added writes per request of a thin prototype at 800 req/s for 60 s.

### M-3. Replay, redelivery and the 30-day rollback can repeat or strand external effects (suggested P1, gate-held; confidence Medium-High)
Basis: Observed [task.md:13-14]; mechanism Inferred.
- With exactly-once external effects unavailable, a consumer that performs an effect and crashes before acknowledging will redo it on redelivery. Whether the downstreams accept idempotency keys or support status lookup is unknown. Without that, the choice is duplicate or possible loss.
- Replaying events to rebuild state or to recover can re-fire effects unless effect execution is separated from state reconstruction and gated by a durable effect record.
- "Thirty-day rollback" is undefined. If it means returning to synchronous calls within 30 days, it needs: old-format state kept current (dual write, which adds to M-2) or a tested reverse converter; a drain or disposition rule for every in-flight and dead-lettered message; and compensation for effects already emitted. Flipping a flag does not do this.
- Scale if it means 30-day retention: 120 req/s × 2,592,000 s = 311,040,000 requests, times an unknown number of events per request (assumes 120 req/s already includes bursts).
- Gate: name the rollback meaning and each downstream's duplicate behavior before any effectful consumer ships.

## Additional material findings (compact)

| Alias | Finding | Basis / confidence | Suggested |
| --- | --- | --- | --- |
| M-4 | Six engineers, no new headcount [task.md:12], would own four queues, event schema evolution, dead-letter handling, replay tools, lag alerting, reconciliation and on-call, plus the old path during migration. No allocation or effort estimate exists: operational feasibility unknown. | Observed constraint; Inferred burden / High that it is unestimated | P1 |
| M-5 | No queue benchmarks, failure injection or telemetry [task.md:15]. Broker outage, consumer lag, partition skew, a poison message and retry storms are all untested, and on-call would have no queue age or depth signal to diagnose them. | Observed absence / High | P1 |
| M-6 | No problem statement: no observed latency miss, outage coupling, audit or history need is given. Event sourcing (a data-model change) and queues (a transport change) are bundled, though either can be adopted without the other. | Observed absence; Inferred / High | P1 |
| M-7 | Why four queues for three calls is unexplained. Call dependencies and ordering needs are unknown; if calls depend on each other, chained queues add a hop of wait per stage, and if independent, fan-out needs a completion join with its own state and timeout owner. | Inferred / Medium | P2 |
| M-8 | Caller contract changes: synchronous success/failure becomes pending, partially done or failed later. Who reports completion, how long a caller waits and what a timeout means (and whether a retry duplicates work) are undefined. | Inferred / Medium | P1 |
| M-9 | Events are durable and long-lived, so a bad producer deploy writes malformed history that code rollback does not remove. Schema versioning and correction rules are needed; personal-data deletion duties, if any, are unknown. | Inferred / Medium | P2 |

## Principle check on the proposal (First Principles, SRP, DRY)
- First Principles: no stated requirement makes event sourcing or durable queues necessary. Queues tolerate or defer downstream unavailability; they do not remove it.
- SRP: nobody is named to own the end-to-end outcome of one request once it spans four queues. Effect deduplication and reconciliation need one owner.
- DRY: during migration, business rules and state would exist in both paths and in projections. That risks drift.

## Smaller alternative to weigh (Proposed, unverified)
Keep the synchronous calls. Add per-call deadlines within the 250 ms budget, idempotency keys where downstreams honor them, bounded concurrency with load shedding, and end-to-end telemetry. If one call's effect can legitimately finish after the response, move only that one behind one outbox-backed queue, behind a switch, after measuring database headroom. Tradeoff: the caller stays coupled to downstream availability, and no event history is gained.
