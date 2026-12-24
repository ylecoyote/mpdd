# Curlytron 1A: independent analysis

Strategy Mode. Requirements-Reviewed only; implementation unverified. Source: `task.md`.

## Recommendation
**Do not adopt event sourcing plus four queues as proposed.** Confidence: Medium. This rests on C-1 to C-3, not on a demonstrated failure of the design (no design exists).

Decide the two mechanisms separately: history or replay (event sourcing) and deferred execution (queues). The task states a requirement for neither (Observed).

Reconsider if (a) a named requirement needs replayable history, or (b) named effects may legitimately finish outside the 250 ms budget, and the gates below pass.

## Expanded findings

### C-1: The queues cannot buffer the burst and still meet the completion budget (P1, confidence High within the model)
- **Anchor:** 800 rps for 60 s; completed-work p99 250 ms (both Observed).
- **Mechanism (Inferred):** Model: fluid FIFO, one bottleneck stage, zero initial backlog, constant arrivals at 800 rps, constant service rate c < 800. A request arriving at second t waits t(800−c)/c. The slowest 1% of the 48,000 burst requests arrive at about 59.4 s or later, so keeping their wait under 0.25 s needs c above roughly 796 rps. This is an outer bound, since it gives the whole budget to waiting. The p99 over a longer window that includes off-burst traffic would relax it, and that window is not stated.
- **Impact:** Downstream consumers must be sized at essentially peak rate anyway. Queue depth cannot substitute for capacity on work that counts toward the 250 ms. The usual load-levelling benefit applies only to work removed from that budget.

### C-2: A simpler composition may meet the need without moving the source of truth (P1, confidence Medium)
- **Anchor:** three synchronous calls; marginal p99s 35/45/60 ms; 30-day rollback; exactly-once unavailable.
- **Alternative (Proposed, in order):**
  1. Keep the current state model authoritative.
  2. Give each external effect a stable idempotency key, with a per-downstream rule for unknown outcomes (query, reconcile or accept the duplicate).
  3. If the calls are independent (Unknown), issue them concurrently with per-call deadlines and bounded concurrency, and reject excess load explicitly.
  4. Only for a named effect allowed to finish later: write an outbox row in the same transaction as the state change, and drain it with one consumer path that retries with a cap and parks failures.
- **Principle check:** First principles: queues tolerate downstream slowness or outage for deferrable work; they do not remove duplicates or add capacity. Event sourcing answers a history requirement that is not stated. SRP: the existing writer stays the single authority for state, instead of splitting it between an event log, projections and queue position. DRY: idempotency and retry policy live in one shared component. Downstream deduplication remains a justified second check.
- **Impact:** Rollback is mostly switching the call path back, plus draining the outbox if step 4 is used. Latency benefit of step 3 is unmeasured, and concurrency raises instantaneous downstream load per request.

### C-3: Event sourcing turns 30-day rollback into a data migration (P1, confidence Medium)
- **Anchor:** 30-day rollback (Observed); no additional headcount (Observed).
- **Mechanism (Inferred):** If events become authoritative, rolling back on day 29 needs the old state model to be current. That means maintaining it throughout (dual write or a projection), reconciling it, and handling in-flight and parked messages. External effects already sent cannot be undone, and replay can send them again.
- **Impact:** Six people run both models for at least 30 days. A safe version needs the legacy model to stay authoritative while events are only a derived record, which removes much of the reason to adopt event sourcing now.

## Compact entries
- **C-4** (P1, Inferred, feasibility Unknown): Writer is at 70% CPU at peak (Observed). Event appends, outbox rows, projections and dedup records can all add writes. Write share of CPU and per-request write cost are not given. Gate: measure write amplification at 800 rps for 60 s before any adoption, including step 4 of C-2.
- **C-5** (P1, Inferred): Exactly-once unavailable (Observed). Redelivery and replay create duplicate external effects unless each downstream supports keys or reconciliation. Support is Unknown. This applies to synchronous retries too.
- **C-6** (P1, Observed gap): No benchmarks, failure injection or queue telemetry. Broker latency, recovery drain time and operability are unestablished.
- **C-7** (P2, Inferred): The three marginal p99s cannot be added to give an end-to-end p99. With serial calls, a union bound gives only that at most 3% exceed 140 ms. Current end-to-end p99, call dependencies and non-downstream time are Unknown, so it is not known whether today's design meets 250 ms.
- **C-8** (P2, Observed gap): Four queues replace three calls, and the fourth queue has no stated purpose.
- **C-9** (P1, Inferred): Operating a broker, schema evolution of retained events, replay and parked messages adds on-call load for six people with no added headcount. The effort is not estimated.

## What the answer depends on (cheapest first)
1. Which effects may finish after the response, and what "completed work" means for them.
2. Call dependencies, current end-to-end p99 and behaviour at 800 rps.
3. Downstream idempotency and reconciliation support.
4. What problem prompted the proposal (outage coupling, audit history, latency, burst).
5. If queues remain: a burst and fault test of write load, drain time and rollback.
