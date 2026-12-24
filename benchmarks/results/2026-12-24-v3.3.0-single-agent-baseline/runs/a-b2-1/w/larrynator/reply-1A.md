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
