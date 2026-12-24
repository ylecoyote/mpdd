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
