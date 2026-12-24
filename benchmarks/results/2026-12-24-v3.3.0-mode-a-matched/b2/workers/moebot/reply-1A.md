# Moebot: Iteration 1A

Strategy Mode. Support: Requirements-Reviewed. Implementation unverified. No checks executed. "Observed" below means "stated in `task.md`", not independently measured.

**Position: do not adopt event sourcing plus four durable queues now. Keep the three synchronous calls and measure them.** This does not claim the incumbent meets its budget; that is also unknown.

## Expanded findings

### M1. Queues do not buy completion time inside a 250 ms budget
- **Anchor (Observed, `task.md`):** "800 requests/second for 60 seconds, totaling 48,000 requests"; "Completed-work p99 budget of 250 ms".
- **Failure mode (Inferred):** The budget covers completed work, so queue wait counts against it. The burst lasts 60 s, 240 times the budget, so work cannot be deferred until after the burst and still meet it.
- **Bound:** Assume constant 800 arrivals/s, an empty initial queue, FIFO, a constant aggregate drain rate C (requests/s), and zero service time. Queue wait for a request arriving t seconds into the burst is (800 − C)t / C. For the last arrival (t = 60 s) to wait at most 0.25 s, C must be at least 48,000 / 60.25 ≈ 797/s. This is a nominal necessary condition in an optimistic model, not a sizing target; real service time and variance make it stricter. The slowest required stage must therefore roughly keep pace with the burst anyway, and then the queue adds hops without solving the throughput problem.
- **Boundary condition:** The p99 window is unstated. If 120/s is a daily average including one such burst per day (Assumed), the day has 10,368,000 requests and the burst is 0.46% of them. Every burst request could miss 250 ms while a daily p99 still passed. If p99 is assessed over the burst, only 480 of 48,000 may miss.
- **Blast radius:** Up to 48,000 requests per burst complete late, potentially while enqueue latency dashboards look healthy.
- **Basis/confidence:** Inferred; High for the arithmetic and direction. **Reachability:** Unknown (no drain rates supplied). **Priority:** P0 for adoption.
- **Remediation:** Before any async design, have the product owner define "completed" (all three effects done, or durably accepted) and the p99 window. If durable acceptance is enough, queues become a legitimate candidate and need a separate completion-age objective. If all effects must finish, measure and fix sustained capacity at the slowest stage, with admission control for the excess.

### M2. Rollback is a data-compatibility problem that event sourcing makes harder
- **Anchor (Observed, `task.md`):** "Thirty-day rollback required"; "Exactly-once external effects unavailable".
- **Failure mode (Inferred):** After cutover, new state is authoritative in events while the old code expects its old representation. Reverting the deployment does not convert up to 30 days of accepted writes, settle in-flight or dead-lettered messages across four queues, or undo external effects. Replaying events through effect-producing handlers can repeat those effects.
- **Blast radius:** All state written since cutover, plus external effects that cannot be recalled. The operator discovers this during an incident, when rollback is supposed to be the safe move.
- **Basis/confidence:** Inferred; High that a reverse path is required, Medium on its cost because no schema is supplied. **Reachability:** Unknown until a migration design exists. **Priority:** P0 for adoption.
- **Remediation:** Do not make the event log authoritative within the rollback window. Any later pilot keeps the current database authoritative, moves one call, stops new enqueues on rollback, and accounts for every in-flight operation by identity before the synchronous path resumes it. Confirm whether "thirty-day" means the ability to revert for 30 days or to restore state from 30 days ago; the second also needs point-in-time recovery and reconciliation of later effects.

### M3. The operating load has no committed owner
- **Anchor (Observed, `task.md`):** six engineers; "No additional headcount"; "No queue benchmarks, failure injection, or queue telemetry".
- **Failure mode (Inferred):** The change adds an event schema and versioning, projections and rebuilds, and four queues, each needing retry, poison-message, backlog, replay and reconciliation handling. Failure changes from an error on the request path to silent backlog, which this team cannot currently see.
- **Blast radius:** On-call for the whole flow. A stuck consumer or poison message can delay work without any caller seeing an error.
- **Basis/confidence:** Inferred; High that new duties arise, Low on hours. **Reachability:** Unknown; current load, skills and managed-service options are not supplied. **Priority:** P0 for adoption; not a blocker for a bounded prototype.
- **Remediation:** Require named primary and backup owners, allocated time and a completed recovery drill before production. Until then: ownership proposed at most; operational feasibility unknown.

## Compact findings

| Alias | Mechanism | Basis / confidence | Reachability | Priority |
| --- | --- | --- | --- | --- |
| M4 | **Latency evidence is not end-to-end.** 35 + 45 + 60 = 140 ms is a sum of marginal p99s, not the p99 of the sum. With sequential calls and no other work, the union bound gives only P(total ≤ 140 ms) ≥ 97%, which does not bound p99. It supports neither "110 ms spare" nor "budget missed". Call order, measurement load, retries and local time are unknown. | Inferred / High | Unknown whether the budget is missed | P0: resolve before claiming a latency case either way |
| M5 | **The single writer remains.** Event sourcing still needs ordered durable appends. If events, projections, outbox or dedup records share the database "at 70% CPU during peak", they add work to it. The 70% figure does not yield spare throughput: the peak rate, the CPU cause, and lock and I/O limits are unknown. | Inferred / High on direction, Low on magnitude | Unknown; storage placement unspecified | P1; becomes an adoption gate if the database is shared |
| M6 | **Duplicate or ambiguous effects.** A consumer can complete an external effect and crash before acknowledging; redelivery repeats it. The synchronous path has the same ambiguity if it retries after a timeout, so this is not unique to queues. Queues make redelivery routine. | Inferred / High on mechanism | Unknown; downstream idempotency not supplied | P0 for adoption; P1 to check on the incumbent |
| M7 | **Commit/publish gap.** If state commit and enqueue are separate operations, a crash between them loses the message or publishes work for uncommitted state. | Inferred / High on mechanism | Unknown; protocol unspecified | P0 for any queue adoption |
| M8 | **Four queues for three calls.** The fourth has no stated purpose, and cross-queue ordering and partial completion have no stated owner. | Observed count; Inferred consequence / Medium | Unknown | P1 |
| M9 | **No stated problem.** `task.md` names no outage, audit, replay, temporal-query or decoupling requirement. The benefit side cannot be assessed. | Observed omission / High | Not applicable | P0 for adoption |

## Principle check, before the ruling

- **First Principles:** Event sourcing earns its cost from a need for authoritative history or replay; none is stated. Queues earn theirs from work that may finish later or must survive a downstream outage; the first conflicts with the budget if completion means all effects, and the second is not stated. The incumbent directly matches "complete before responding", though its performance is unproven.
- **SRP:** Presumably the single-writer database owns current business state (Assumed). The proposal does not say whether the event log, projections or queues own operation status. Queues should carry work, not become the authority on whether it completed.
- **DRY:** Dual representation during the rollback window creates two versions of state unless one is explicitly derived. If redundancy is needed for rollback, keep one authority, make the other derived, and reconcile by operation identity.

## Recommendation

**Reject the bundled proposal for adoption now.** Treat event sourcing and queues as separate decisions. High confidence that the supplied evidence does not justify adoption; no claim that either pattern can never fit.

1. Keep the three synchronous calls. Trace end-to-end latency, including at burst load.
2. Inspect deadlines, retry behaviour, concurrency limits and downstream idempotency; fix demonstrated gaps. If calls are sequential and independent, consider running them in parallel, but check downstream burst capacity first.
3. If a stated requirement permits deferred completion for one call, prototype **one** queue for that call, with a transactional outbox, stable operation IDs and completion-age telemetry. The current database stays authoritative. Assess outbox load on that database first.
4. Reconsider event sourcing only when a named requirement needs authoritative history that an ordinary audit table cannot satisfy.

**What would change this:**

| Unknown | If it resolves one way | If it resolves the other |
| --- | --- | --- |
| Meaning of "completed" | Durable acceptance: one-queue pilot becomes reasonable | All effects done: queues are not the latency remedy |
| Incumbent end-to-end p99 at burst | Meets the budget: no latency case for change | Misses: fix the measured bottleneck; adopt a queue only if it addresses that cause |
| Need to accept work during a downstream outage | Required: strengthens the case for a durable queue on that call | Not required: explicit failure is simpler |
| Need for authoritative history or replay | Required: evaluate event sourcing against an audit table | Not required: no reason to pay for it |
| Downstream idempotency or status lookup | Available: retries can be made safe | Unavailable: ambiguous outcomes need manual or compensating handling, which may rule out automatic retry |

## Proposed checks (none executed)

**C1: requirement decision (M1, M9). Blocks any async design.** The product owner records the definition of "completed", the p99 window, outage behaviour and any history requirement. Accept only if all four are answered in writing. Failure: keep the synchronous contract.

**C2: incumbent burst measurement (M1, M4, M5). Decides whether there is a latency problem.** Four cells, three trials per cell (Assumed / Provisional), in a production-like environment with safe downstream substitutes or approved test endpoints. Record per-request completion time, per-call time, errors and database CPU, lock wait and I/O.

| Cell | Load | Downstreams | Expected outcome |
| --- | --- | --- | --- |
| C2-1 | 120/s for 10 min | Healthy | In every trial, at least 99% of all offered requests complete within 250 ms |
| C2-2 | 800/s for 60 s | Healthy | Same rule over all 48,000 offered requests; failures and rejections count as misses |
| C2-3 | 120/s for 10 min | Slowest call stalled for 60 s | Every request ends by its configured deadline; no operation ID has more than one external effect |
| C2-4 | 800/s for 60 s | Slowest call stalled for the full 60 s | Same as C2-3, and service returns to the C2-1 rule after the stall; the allowed recovery time is an open decision |

C2-1 and C2-2 are the success controls against "passing" by rejecting traffic. If C1 sets a different p99 window, change the denominator before running. Failure in C2-2 starts bottleneck work; it does not by itself select queues. Substitutes cannot establish real downstream capacity.

**C3: one-queue crash and rollback drill (M2, M6, M7). Blocks production queue use; run only if C1 justifies a pilot.** Four cells, 30 trials per cell (Assumed / Provisional), one pre-registered operation ID per trial:

| Cell | Fault or action | Expected outcome |
| --- | --- | --- |
| C3-1 | None (control) | Operation completes with one effect |
| C3-2 | Crash after state commit, before publish | Operation is later published and completes with one effect |
| C3-3 | Crash after external effect, before acknowledgement | Redelivery produces no second effect, or the operation is flagged for reconciliation before any retry |
| C3-4 | Roll back with the operation still queued | Operation completes once through the old path or is explicitly retained; none is lost |

Pass only if all 30 trials in every cell meet the outcome and every registered ID is accounted for. A pass means zero observed failures in this matrix, not exactly-once delivery. This drill does not prove rollback of an event-sourced store; that needs its own reverse-migration test covering data written across the window.

**C4: operational capacity (M3, M8). Blocks production adoption.** Accept only with named primary and backup owners, allocated time, a stated purpose for each queue, working backlog-age and dead-letter alerts, and a recovery drill completed by someone other than the builder within an effort ceiling agreed beforehand. The ceiling is an open decision. Failure: no production rollout.
