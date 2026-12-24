# Curlytron: Iteration 1A (independent analysis)

Mode: Strategy, focused, adoption stage. Support for all findings: Requirements-Reviewed. Implementation unverified. All checks and remedies below are Proposed and unexecuted. Priorities are suggestions.

## Recommendation

Do not adopt the bundle now. This is "not justified on the supplied evidence", not "shown infeasible". Treat event sourcing and queues as two separate decisions. Keep the current tables as the only authority. Measure the synchronous path first, then fix the specific failure it shows. task.md states no current latency, error rate, availability problem or audit/history requirement that either mechanism would address.

## Expanded findings

### C-A. Queues cannot use deferral to meet a completed-work budget (P1, confidence High for the arithmetic, Medium for applicability)

- **Anchor:** 800 rps for 60 s and completed-work p99 250 ms (task.md, observed). The model is assumed: FIFO, constant rates, empty backlog at burst start, service time ignored, each completion passes the constrained stage, p99 taken over the burst's 48,000 requests.
- **Chain:** with drain rate μ < 800 rps, a request arriving at time t waits (800−μ)t/μ. For at most 1% of burst arrivals to wait more than 250 ms, t=59.4 s must satisfy that bound, so μ ≥ about 797 rps (Inferred).
- **Impact:** the constrained stage must be provisioned at essentially peak rate, so the queue's burst buffering is nearly unusable within this budget. A μ of 700 rps leaves 6,000 queued and about 8.6 s wait for the last arrival. Service time and stages in series only tighten this.
- **What would change it:** the budget excludes some deferrable work, or p99 is measured over a much longer window that dilutes the burst. Neither is stated. Both are owner questions, not assumptions to make silently.
- **Gate:** state which of the three calls must complete inside 250 ms and the p99 population. Then load-test each dependency's sustainable rate at 800 rps.

### C-B. Event sourcing couples rollback, replay and the single writer (P1, confidence Medium)

- **Anchor:** single writer at 70% CPU at peak, 30-day rollback, no added headcount (observed). That events or outbox state land in that writer is Assumed.
- **Chain:** authority moves to an event log. Current state becomes a projection. Returning to the synchronous path inside 30 days then needs the old tables kept current (dual write or reverse projection) plus an in-flight drain plan. That dual maintenance adds load on the writer and a second definition of state.
- **Impact:** if per-request writer CPU rose by more than about 43% (100/70, linear-CPU assumption), the writer would saturate. The actual added cost is unknown. Rollback feasibility is unknown, not disproven.
- **Structural unification:** keep one authority, the existing tables. If durable handoff is later justified, record the business change and an outbox row in one transaction. Rollback then means draining the outbox and switching the call path, with no state reconstruction. The outbox still costs writer CPU and needs measuring.

### C-C. Replay plus redelivery can repeat external effects (P1, confidence Medium; reachability unknown)

- **Anchor:** exactly-once external effects unavailable (observed). Redelivery under durable queues is Assumed, as usual for at-least-once designs.
- **Chain:** effect succeeds → worker dies before acknowledging → redelivery repeats it. Separately, a projection rebuild or rollback replay that reaches effect-emitting handlers re-issues old effects. Both are properties of the composition. Neither queue nor log alone tells you whether the effect already happened.
- **Impact:** duplicate external actions. Four queues add more handoffs where an outcome can be ambiguous. Synchronous retries can have the same ambiguity today, so this is not unique to the proposal.
- **Remediation:** one owner per effect, the component that calls the external system, with a stable idempotency key derived from the business operation, and replay that cannot invoke effects. Whether the three downstreams accept keys or offer status lookup is unknown. That is a gate before any asynchronous or retrying design.

## Other material findings (compact)

- **C-D (P1, Observed):** no queue benchmarks, failure injection or queue telemetry. Operating four durable queues with six people is unevaluated. The gate is one-queue failure injection (consumer crash, broker loss, poison message, backlog drain) before any commitment.
- **C-E (P2, Inferred):** three calls but four queues. The fourth queue's purpose is not stated. Each queue needs a named requirement, or it should be dropped.
- **C-F (P1, Inferred):** 35+45+60=140 ms is not the p99 of the chain. By the union bound it only guarantees at most 3% of requests exceed 140 ms. The 110 ms apparent slack must not be used as a queueing budget. Joint end-to-end latency is unknown.
- **C-G (P2, Assumed):** if the three calls are independent, issuing them concurrently with deadlines and per-dependency concurrency limits is a much smaller change that may cut latency. Independence, ordering and partial-failure semantics are unknown. This does not add durability.
- **C-H (P2, Inferred):** overload behaviour is undecided. If some dependency cannot sustain peak, the choice is admission control, degraded completion or a changed budget. A queue only hides that choice as backlog.

## Principle check on the alternative (brief)

- **First Principles:** the only mechanism-forcing needs stated are the 250 ms completed-work budget, the burst and 30-day rollback. None requires event history. Queues contain dependency unavailability but do not create capacity.
- **SRP:** the existing database owns business state. The calling component owns each external effect.
- **DRY:** an event log plus retained legacy tables creates two definitions of current state. The outbox design keeps one.
- **Debt:** if concurrent calls (C-G) are used as containment, record the durability question as deferred. Owner: the team lead (to be named). Removal condition: the measured baseline and downstream effect semantics decide whether an outbox is needed.

## Unknowns that could change the answer

The reason for the proposal; the current end-to-end p99 and failures; the p99 window; call dependencies; downstream capacity and idempotency; whether durability of accepted work is required; writer cost of event or outbox writes.
