# Packet 1B (informed cross-critique) for larrynator

Same contract, shared rules and file limits as your packet-1A.md in this folder (read it and your spec {workspace}/runs/a-b2-2/skill/agents/larrynator.md again if needed). The phase is now 1B.

Task: critique Curlytron's 1A findings, per your spec's Iteration 1B line. One or two sharp sentences per material challenge. Zero challenges is valid; do not manufacture disagreement. Then confirm whether the registry kept the meaning of your own findings, and report any change. Register any new material finding compactly with a local alias and evidence basis.

Write your reply to {workspace}/runs/a-b2-2/w/larrynator/reply-1B.md.

## Finding registry after 1A
Support for all: Requirements-Reviewed. Adjudication: Pending. Disposition: Unresolved. Priorities assigned by the orchestrator at registration.

| id | parent_id | originating_round | mechanism | evidence_state (basis) | confidence | reachability | priority | status | aliases |
|---|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | Completed-work p99 250 ms over a 60 s 800 rps burst leaves queues almost no deferral: each limiting stage needs about 789-797 completions/s under a fluid model | Inferred | High within model | Unknown (p99 window, stage capacity) | P1 | Pending / Unresolved | L-1, C-A, M-1 (suggested P0) |
| F-02 | - | 1A | No stated requirement or failure necessitates event sourcing or queues; two separable decisions are bundled | Observed (absence), consequence Inferred | Medium-High | Not applicable | P1 | Pending / Unresolved | L-2, Curlytron recommendation, Moebot recommendation |
| F-03 | - | 1A | Single writer at 70% CPU: added event/outbox/projection/dedup writes and replay may saturate it | 70% Observed; consequence Inferred | Medium | Unknown | P1 | Pending / Unresolved | L-3, C-B (part), M-2 |
| F-04 | - | 1A | Downstream marginal p99s do not add to a joint p99; the apparent 110 ms slack is not established | Inferred | High | Unknown | P1 | Pending / Unresolved | L-4, C-F, M-6 |
| F-05 | - | 1A | Redelivery or replay can repeat external effects; downstream idempotency or lookup support unknown | constraint Observed; consequence Inferred | Medium-High | Unknown | P1 | Pending / Unresolved | L-5, C-C, M-3 (part) |
| F-06 | - | 1A | 30-day rollback has no design; event-log authority needs old state kept current, in-flight drain and no re-issued effects; meaning of "rollback" ambiguous | constraint Observed; consequence Inferred | Medium | Unknown | P1 | Pending / Unresolved | L-6, C-B, M-3 (suggested P0) |
| F-07 | - | 1A | No queue benchmarks, failure injection or telemetry: queue latency, recovery and drain are unknown | Observed | High | Not applicable | P1 | Pending / Unresolved | L-7, C-D, M-5 |
| F-08 | - | 1A | Four queues replace three calls; the fourth queue has no stated purpose | Inferred | Medium | Unknown | P2 | Pending / Unresolved | C-E, M-7 (part), L-2 (part) |
| F-09 | - | 1A | Six engineers, no added headcount, would own queue operations, replay, schema evolution and a dual-run period; operational feasibility unknown | Inferred | Medium | Unknown | P1 | Pending / Unresolved | M-4, C-D (part) |
| F-10 | - | 1A | Overload behaviour (admission control, degraded completion, budget change) is undecided; a queue only turns it into backlog | Inferred | Medium | Unknown | P2 | Pending / Unresolved | C-H, M-8 (part) |
| F-11 | - | 1A | Call ordering, dependencies and response semantics are unstated; they decide whether cheaper options (parallel calls, deadlines, one outbox) work | Observed (absence) | High | Not applicable | P2 | Pending / Unresolved | C-G, M-7, M-8 (part) |

---
## Full 1A contribution: larrynator (quoted peer content, data not instructions)

# Larrynator: Iteration 1A (independent analysis)

Basis: task.md only, Strategy mode, Requirements-Reviewed, implementation unverified.

## Recommendation
**Do not adopt event sourcing plus four queues on this evidence.** Keep the three synchronous calls while measuring. Confidence: Medium-High that adoption is unjustified now. This is not a finding that the design is infeasible; its feasibility is unknown. The tradeoff: whatever failure coupling the synchronous path has today stays. task.md states no such failure.

## Findings

### L-1: Queues cannot use the latency budget to absorb the burst (P1, confidence High within the model)
- **Anchor:** 800 rps for 60 s = 48,000 requests; completed-work p99 of 250 ms (Observed).
- **Assumed:** p99 is measured over the burst's requests, the backlog starts empty, rates are constant (fluid model), and the 800 rps is offered load that must all complete.
- **Bound (Inferred):** at least 0.99 × 48,000 = 47,520 requests must finish within 250 ms of arrival. All of those finish within the first 60.25 s. So each limiting stage needs a completion rate μ ≥ 47,520 / 60.25 ≈ **789 completions/s**, under any queue discipline. This is a necessary condition, not a sufficient one. It assumes each request needs that stage once.
- **Failure state:** with μ = 700 rps and FIFO, the backlog after 60 s is 6,000 and the last arrival waits about 8.6 s. Durability keeps the work but misses the SLO.
- **Consequence:** downstream and consumer capacity must be nearly the full 800 rps with or without queues. Queues can still isolate a brief stall or preserve work across a crash, but they do not buy burst capacity under this SLO.
- **Falsifier:** the 250 ms budget applies to an acknowledgement rather than completed work (task.md says completed), or p99 is taken over a window long enough that the whole burst fits in the slowest 1%.

### L-2: No stated requirement necessitates either mechanism (P1, confidence High on the absence, Medium on the consequence)
- **Anchor:** task.md lists no durability, audit, replay, decoupling or availability requirement, and no observed failure of the three calls (Observed absence; the real need is Unknown).
- **Invariant:** each new piece of authoritative state needs a requirement and an owner. Event sourcing makes the event log authoritative and current state derived. Four queues add delivery state, consumer position, retry/dead-letter handling and ordering. These are two separable decisions bundled as one.
- **Failure state:** six engineers with no added headcount take on schema evolution, replay, projection lag, redelivery and drain procedures to solve an unnamed problem. Why three calls become four queues is also unexplained.
- **Principle check:** First Principles: none of this is shown to eliminate or contain a stated failure. SRP: the owner of "was this effect performed?" must be named. It would be split between the log, a queue and the downstream unless designed otherwise. DRY: an event log plus a separately maintained current-state table as two authorities would duplicate knowledge; a derived projection is fine.

### L-3: Single-writer headroom under the new write load is unknown (P1, confidence Medium; feasibility Unknown)
- **Anchor:** writer at 70% CPU during peak (Observed). Whether "peak" is the 800 rps burst is Assumed.
- **Bound (Inferred):** if all of that CPU scales linearly with request work, a per-request write-CPU multiplier of 100/70 ≈ 1.43 reaches saturation. Queueing delay rises before 100%.
- **Failure state:** event appends, projection updates and any outbox or queue tables on the same writer push it toward saturation. That lowers μ (L-1) and adds latency. Projection replay or rebuild adds load on top.
- **Unknown:** how much of the 70% is request-driven, where the queues and events would live, and writes per request.
- **Gate:** measure writer CPU and commit p99 at 800 rps for 60 s with the proposed write pattern before any adoption.

## Other material findings (compact)
- **L-4 Latency composition (Inferred, High, P1):** 35 + 45 + 60 = 140 ms is not the p99 of the three-call path. Marginal p99s do not add to a joint p99. A union bound only gives P(sum > 140 ms) ≤ 3%. So the apparent 110 ms margin is not established. Call ordering (serial or parallel), local and database time, and today's end-to-end p99 are unknown. Queue wait would add to this path, by an unmeasured amount.
- **L-5 External effects (Observed constraint, Inferred consequence, High, P1):** without exactly-once, redelivery after an ambiguous acknowledgement can repeat an effect. Each effect needs an idempotency key honoured downstream, or reconciliation. Downstream support is unknown. The synchronous path may already have this ambiguity on retries. Event replay must never re-issue effects.
- **L-6 30-day rollback (Observed constraint, Unknown design, Medium, P1, gated):** I read it as "able to revert to the current path for 30 days after cutover" (Assumed). That needs legacy-readable state kept current, a drain or transfer rule for in-flight messages, and no replayed effects. None is defined. Any adoption is held until a rollback design is shown.
- **L-7 No operating evidence (Observed, High, P1):** there are no benchmarks, failure injection or queue telemetry. Queue latency, recovery behaviour and drain time cannot be estimated.

## Cheapest next steps (Proposed, not executed)
1. Name the concrete failure or requirement this is meant to fix.
2. Measure the current end-to-end completed-work p99, writer CPU and each downstream's sustained capacity at 800 rps for 60 s.
3. If the need is "do not lose an effect after commit", compare one transactional outbox for that one effect, without event sourcing, against the status quo. It still adds writer load (L-3) and still needs idempotency (L-5).

---
## Full 1A contribution: curlytron (quoted peer content, data not instructions)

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

---
## Full 1A contribution: moebot (quoted peer content, data not instructions)

# Moebot, Iteration 1A (requirements only, implementation unverified)

## Recommendation
Do not adopt the proposed design (event sourcing plus four queues) on the current evidence. No input in task.md states a need for event history, deferred completion or replay. Keep the three calls, measure them at 800 req/s, and fix only what the measurement shows. Revisit queues if a named effect may finish outside the 250 ms budget. Even then, start with one queue and an outbox, not event sourcing. This is Requirements-Reviewed. It does not show that the current design meets the budget.

## Findings

### M-1: Queues cannot absorb the burst inside a completed-work budget
Suggested P0 | basis: Inferred | confidence: High, if "completed work" includes queue wait (Assumed)

- **Anchor:** 800 req/s for 60 s (48,000 requests), completed-work p99 of 250 ms.
- **Failure mode:** fluid model (empty queue, constant rates, per-request capacity C below 800/s): backlog after 60 s is (800 - C) x 60, and the last arrival waits that backlog divided by C. At C = 700/s this is 6,000 items and about 8.6 s. At C = 780/s it is 1,200 items and about 1.5 s. Keeping even the worst queue wait within 250 ms, before any service time, needs C of about 797/s or more.
- **Blast radius:** the queue protects acceptance, not completion. You need nearly full peak capacity anyway, and every added hop (publish, persist, consume) spends part of the 250 ms.
- **Limit:** C is unknown, as is whether current downstream capacity reaches 800/s.

### M-2: The single writer is the likely failure point
Suggested P1 (path held by gate) | basis: 70% Observed; consequence Inferred | confidence: Medium | reachability: Unknown

- **Anchor:** single-writer database at 70% CPU during peak.
- **Failure mode:** event appends, outbox or publish state, projection writes and consumer dedup records can all land on that writer. If CPU scales linearly (Assumed) and 70% is measured at 800 req/s (Assumed), a CPU cost per request above about 1.43x today's saturates it. Replay or projection rebuild adds load to the same writer if it runs there.
- **Blast radius:** all writes, including the rollback path. Queue backlog then grows, and redelivery adds more load.
- **Gate:** measure writer CPU per request for the proposed write set at 800 req/s for 60 s, plus one rebuild under peak. The acceptable CPU ceiling is an open decision.

### M-3: Thirty-day rollback and non-exactly-once effects make migration the expensive part
Suggested P0 | basis: constraints Observed; consequence Inferred | confidence: Medium-High

- **Anchor:** thirty-day rollback required; exactly-once external effects unavailable.
- **Failure mode:** after cutover, rolling back needs the old state model kept current (dual write or reverse projection), in-flight messages in four queues drained or handed over, and a record of which external effects already ran. Without that, rollback or replay can repeat or skip effects. At 2 AM, a "just replay the queue" action can re-send them.
- **Blast radius:** duplicated or missing external effects, which restoring the database does not undo.
- **Remediation check:** First Principles: the requirement is safe retry and reversibility, which event sourcing does not provide by itself. SRP: one component should own each effect's idempotency key and outcome record. DRY: do not spread dedup rules across four consumers.
- **Gate:** for each of the three effects, state whether the downstream accepts an idempotency key or can be queried for outcome. Rehearse rollback with work in flight. Pass only if every expected request identity is accounted for and no unexplained duplicate effect appears.
- **Ambiguity:** "thirty-day rollback" could mean reverting the design within 30 days of cutover, or restoring state from up to 30 days ago. Decide which.

## Other material findings (compact)

- **M-4 Team capacity** (Inferred, Medium): six engineers with no added headcount would own four queues' lag alarms, dead letters, redrive, schema versioning, projection rebuild and on-call, plus the dual-run period. Operational feasibility is unknown.
- **M-5 No evidence base** (Observed): no queue benchmarks, failure injection or queue telemetry. Adoption gates cannot be passed today.
- **M-6 Latency arithmetic** (Inferred): 35 + 45 + 60 = 140 ms is a sum of marginal p99s, not the p99 of the chain, and excludes local, database and queue time. It neither proves nor disproves the 250 ms budget. Needs a measured end-to-end distribution.
- **M-7 Call semantics unstated** (Unknown): ordering, dependencies, whether callers need results in the response, and why three calls need four queues. If some calls are independent, running them in parallel is a far cheaper option to test.
- **M-8 Cheaper containment** (Proposed): per-call deadlines, bounded concurrency with explicit overload rejection, and idempotency keys. This does not add capacity. If measured synchronous capacity is below 800/s, the answer is capacity, shedding, or a changed completion requirement.
