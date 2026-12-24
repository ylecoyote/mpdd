# Packet 1B: informed critique (curlytron)

Same review contract, rules and read limits as w/curlytron/packet-1A.md. Your specification: skill/agents/curlytron.md.

## Task
1. Critique Moebot's contribution (challenge conservative operational bottlenecks with lateral bypasses). One or two sharp sentences per material challenge. Name the finding ID and state what would change. Challenging other findings is allowed where material.
2. Confirm that the registry below kept the meaning of your own findings; report any change.
3. Submit any new material finding compactly with a local alias and basis. Do not manufacture disagreement; concessions are welcome.

Write your reply to: w/curlytron/reply-1B.md

## Registry after 1A
| id | parent_id | originating_round | mechanism | evidence_state (basis; support) | confidence | reachability | priority | status (adjudication; disposition) |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A (L-1, C-1, M-1) | If completed work includes a queued effect and p99 applies during the burst, a stage draining below about 797 req/s builds a backlog that breaks 250 ms; a queue does not remove the capacity need | Inferred; Requirements-Reviewed | High in model, Medium applicability | Unknown | P1 (M suggested P0) | Pending; Unresolved |
| F-02 | - | 1A (L-2, C-2 writer, M-2) | Event append, publish, dedup and projection writes (plus redelivery or replay) may saturate the single writer at 70% CPU | Inferred; Requirements-Reviewed | Medium | Unknown | P1 | Pending; Unresolved |
| F-03 | - | 1A (L-3, C-2 effects, M-3) | Redelivery, replay or redrive repeats an external effect unless each effect is safe under repeat with a stable identity | Inferred; Requirements-Reviewed | High hazard, harm unknown | Unknown | P1 | Pending; Unresolved |
| F-04 | - | 1A (L-5, C-2 rollback, M-4) | 30-day rollback has no mechanism: old-path state must be kept current or reverse-projected, and in-flight or dead-lettered work drained without repeating or losing effects | Inferred; Requirements-Reviewed | High / Medium | Unknown | P1 | Pending; Unresolved |
| F-05 | - | 1A (L-6, C-4, C-7, M-7) | No stated problem or requirement needs event sourcing (or the change as a whole); event sourcing and queues are separable | Observed (absence in task.md); Requirements-Reviewed | High | Not applicable | P1 | Pending; Unresolved |
| F-06 | - | 1A (L-4, C-3 step 1, M-7) | End-to-end p99 is unknown: marginal p99s do not add, omit local work and load conditions; current compliance and slack are unknown | Inferred; Requirements-Reviewed | High | Not applicable | P1 | Pending; Unresolved |
| F-07 | - | 1A (L-7, C-6, M-5) | Six engineers, no added headcount, no queue telemetry, benchmarks or failure injection would own broker, dead-letter, schema, projection, replay, on-call and the old path | Inferred; Requirements-Reviewed | Medium | Unknown | P1 | Pending; Unresolved |
| F-08 | - | 1A (C-8, M-6) | Ordering, read-your-writes or multi-effect dependencies would produce reordering, stale reads or partial completion with no compensation owner | Assumed; Requirements-Reviewed | Low | Unknown | P1 | Pending; Unresolved |
| F-09 | - | 1A (C-5, L-6, M-6) | Four queues for three calls: the fourth has no stated role; each adds its own backlog, retry, poison and ordering policy | Observed; Requirements-Reviewed | High | Not applicable | P2 | Pending; Unresolved |
| F-10 | - | 1A registration (orchestrator) | The p99 evaluation window and burst frequency are unstated. 48,000 burst requests are under 1% of a day at 120 req/s (about 10.4 million), so a day-long p99 could pass while every burst request misses. F-01's applicability depends on this | Observed (absence); Requirements-Reviewed | High | Not applicable | P1 | Pending; Unresolved |
| F-11 | - | 1A (C-3, L-8, M alternative) | Smaller alternative: keep synchronous and measure; run independent calls concurrently under a deadline and limits; defer at most one permitted call through an outbox and one queue | Assumed (independence); Requirements-Reviewed | Low | Unknown | P2 | Pending; Unresolved |

## Complete 1A contribution: larrynator

# Larrynator, Phase 1A (independent analysis)

Strategy Mode, requirements-only. Source: task.md "Observed inputs". Everything below is Requirements-Reviewed at most; implementation is unverified.

**Position (suggested):** do not adopt the bundle on the current evidence. Keep the synchronous path, measure it, and decide queues and event sourcing separately. This rejects an unproven case; it does not show that every queue design would fail.

## Assumptions (all Assumed, not in task.md)
- A1: "Completed work" means all three downstream effects are done, not that the request was accepted.
- A2: The 250 ms p99 applies during the 60 s burst.
- A3: "Peak" for the 70% CPU figure is the 800 req/s burst.
- A4: The event store would use the same single-writer database.
- A5: "Thirty-day rollback" means we can return to the synchronous design at any time within 30 days of cutover without losing data.

## Expanded findings

### L-1: Queues do not buy completion latency; a burst backlog spends the budget (suggest P1; holds adoption via gate G1)
- **Anchor:** 800 req/s for 60 s; p99 250 ms for completed work (Observed); A1, A2.
- **Invariant:** For a FIFO stage starting empty with constant arrival 800/s and capacity mu < 800/s (fluid model), a request arriving at time t waits (800 - mu)t / mu. Moving work behind a queue changes where it waits, not how much service it needs.
- **Failure:** That wait alone exceeds 250 ms after t* = 0.25mu / (800 - mu). For no more than 1% of the 48,000 burst requests to arrive after t*, mu must be at least about 797 req/s on that stage, before any service time is counted. So a backlog that "absorbs the burst" is a backlog that misses the deadline. Queueing helps only if some work may finish late, and task.md states no such work. It also adds persist, dispatch and consume steps whose cost is unmeasured.
- Basis: Inferred. Confidence: High for the model; real stage capacities are Unknown.

### L-2: The single writer has limited headroom and the design adds write work (suggest P1; holds adoption via gate G2)
- **Anchor:** single-writer DB at 70% CPU at peak (Observed); A3, A4.
- **Invariant:** Write demand on one writer must stay below its capacity, with margin.
- **Failure:** Event append, publish bookkeeping (outbox or equivalent), projection updates and consumer dedup records add work per request. Even if CPU scaled linearly to 100%, a 43% rise in CPU per request (100/70) would saturate it; the usable margin is smaller. Saturation delays appends and all consumers that depend on the writer, which compounds L-1. A separate event store would remove A4 but adds a second authority and a consistency boundary.
- Basis: Inferred. Confidence: Medium. Added cost per request is Unknown; reachability Unknown.

### L-3: At-least-once delivery and replay make external-effect safety a precondition (suggest P1; holds adoption via gate G3)
- **Anchor:** exactly-once external effects unavailable; no failure injection (Observed).
- **Invariant:** Each external effect must be safe under repeated attempts, keyed by an identity that survives redelivery, replay and rollback.
- **Failure:** A consumer performs the effect, crashes before acknowledging, and redelivery performs it again. A projection rebuild or rollback replay that reaches effect handlers repeats effects in bulk. Synchronous retries have the same ambiguity (Inferred), but queues and replay add new paths that trigger it. Whether the three downstreams accept idempotency keys or support reconciliation is Unknown.
- Basis: Inferred. Confidence: High that the obligation exists; harm depends on the effects, which are unnamed.

## Compact entries
- **L-4 (P1):** 35 + 45 + 60 = 140 ms is not the p99 of the chain. Marginal p99s do not add to a joint p99: a union bound gives only P(sum > 140) <= 3%, roughly a p97 statement. The figures also lack load conditions and exclude local work. Neither the current design's compliance nor its slack is established, and 140 ms should not be used to size a queueing allowance. Gate: measure end-to-end p99 at 800 req/s. Basis: Inferred; High.
- **L-5 (P1):** 30-day rollback (A5). Once events are authoritative, the old design needs its state kept current (dual write or a tested reverse projection) for the whole window, plus a way to drain or reconcile in-flight messages without repeating effects. Dual writing adds load under L-2; two write paths also create competing owners of state. Gate: rehearsed rollback before cutover. Basis: Inferred; High.
- **L-6 (P1):** No stated requirement needs event sourcing. No audit, temporal query, replay or rebuild need appears in task.md, and event sourcing and durable queues are separable choices. Adopting both joins two sets of failure modes and rollback obligations without a shown benefit for either. The purpose of a fourth queue for three calls is also unstated. Basis: Observed (absence in task.md); High.
- **L-7 (P1):** Six engineers with no added headcount, no queue telemetry, benchmarks or failure injection (Observed). Backlog age, poison messages, dead-letter handling, ordering, schema versioning and replay each need an owner and a signal; none exists. Whether the team already has this experience is Unknown. Basis: Inferred; Medium.
- **L-8 (P2):** If the three calls are independent (Unknown; no dependency is given), running them concurrently is a smaller change that could shorten the path with no new durable state. It still needs measurement and partial-failure handling, and its p99 cannot be read off the marginals either. Basis: Assumed; Low.

## Remediation Principle Check (Proposed: keep synchronous, instrument, gate)
- **First Principles:** The stated invariants are completion latency, safe external effects and rollback. Neither queues nor event sourcing removes a failure class that task.md reports; no current failure is reported at all.
- **SRP:** The existing path keeps one authority for state. An event log plus projections plus rollback copy needs an explicit single authority first.
- **DRY:** Ownership and duplication of rules cannot be inspected (no code). The rollback copy would likely restate state rules in two places (Inferred).

## Decision gates and what would change my view (all Proposed, not executed)
- G0: name the problem the change must solve.
- G1: end-to-end p99 and per-downstream capacity at 800 req/s for 60 s.
- G2: writer CPU per request with the added writes, at burst load.
- G3: duplicate-effect test with a crash between effect and acknowledgement; idempotency support confirmed per downstream.
- A real requirement for deferrable work or downstream outage tolerance would justify evaluating one queue for that one call, not event sourcing by default.

## Complete 1A contribution: curlytron

# Curlytron, Phase 1A (independent; no peer output read)

Strategy Mode. Requirements-only; implementation unverified. Anchors are task.md lines. Priorities are suggestions.

**Position:** do not adopt the package as proposed. The inputs give no evidence that it serves any stated constraint. Measure first, then make the smallest change that targets the measured bottleneck.

## Expanded findings

### C-1: A durable queue cannot absorb this burst inside a completed-work budget (suggest P1; gate)
- **Anchors:** task.md:8 (800 r/s for 60 s), task.md:9 (250 ms completed-work p99).
- **Claim (Inferred, High, within the model):** Model: fluid FIFO, empty initial queue, constant arrival 800 r/s and drain rate μ, and p99 judged over the burst window (Assumed). A request arriving at time t waits (800/μ − 1)·t. At most 1% may exceed 250 ms, so the wait at t = 59.4 s must be ≤ 0.25 s, which gives μ ≥ about 797 r/s. Service time only tightens this.
- **Impact:** every stage that counts toward completion must be provisioned at essentially peak rate, with or without a queue. For example, a stage draining at 700 r/s ends the burst with 6,000 queued and about 8.6 s of wait. The queue preserves that work but misses the budget. An early acknowledgement does not help, because the budget is on completed work.
- **Falsifier:** the budget applies only to acknowledgement, or some of the three calls are outside "completed work". Then queueing those calls can be justified, and the owner of the requirement must say so.

### C-2: Event sourcing chains the single writer, rollback and external effects together (suggest P1; gate)
- **Anchors:** task.md:11 (writer at 70% CPU), task.md:13 (30-day rollback), task.md:14 (no exactly-once).
- **Writer (Inferred, Medium):** if the 70% was measured at 800 r/s and CPU scales with write work (both Assumed), per-request CPU growth of about 43% saturates the writer. The margin to any sensible operating ceiling is much smaller. Event appends, projections and publish bookkeeping could all add to it. The actual cost is unmeasured.
- **Rollback (Inferred, Medium):** once events are authoritative, returning to the old path within 30 days needs the old state kept current. That means writing both forms (more writer load, two authorities) or a tested reverse projection.
- **Effects (Inferred, High as a hazard, reachability Unknown):** replaying or redelivering events, or cutting back to synchronous calls while queues still hold work, can issue a call a second time, or lose it if the queues are discarded. Rolling back code does not retract an external effect.
- **First Principles / SRP / DRY:** the request states no need for history or replay. It would add a second authority for state (events beside current tables). The rule "has this effect already happened" needs one owner, ideally the callee, honouring a stable key derived from the request. It should not be reimplemented per queue.

### C-3: Structural bypass that may remove the need for the package (suggest P1)
- **Anchors:** task.md:3 (three synchronous calls), task.md:10 (marginal p99s 35/45/60 ms).
- **Proposal, in order:**
  1. Measure end-to-end p99 and its breakdown at 800 r/s. The marginals cannot be added into a p99 (140 ms is not a bound either way), so current compliance is Unknown.
  2. If latency is the problem and the calls are independent (Assumed, not stated), issue them concurrently under one shared deadline with per-call timeouts and in-flight limits, and reject when a limit is hit. This adds no persisted state and rollback is a code revert. Concurrency raises simultaneous load on the callees, and the joint p99 still needs measurement.
  3. If one specific call may finish late, defer only that call: write one outbox row in the same transaction as the business change, have one worker deliver it with a stable idempotency key, bounded retries and a dead-letter state. Rollback: stop new rows, drain, then restore the direct call. This still costs writer CPU and needs callee deduplication.
- **Why:** step 2 eliminates the sequential-latency cost, if there is one, without new coordination. Step 3 contains a slow callee without making events the system of record.

## Compact findings
- **C-4 (suggest P1, Observed absence, task.md:3):** no problem statement or success measure is given for the change (latency, availability, audit or decoupling). Without one, no option can be accepted.
- **C-5 (suggest P2, Observed, task.md:3):** four queues replace three calls and the fourth has no stated role. Each queue adds its own backlog, retry, poison-message and ordering policy.
- **C-6 (suggest P1, Inferred, task.md:12,15):** six people with no queue telemetry, benchmarks or failure injection would take on broker operation, projections, replay and event-schema versioning. Capacity for this is Unknown.
- **C-7 (suggest P2, Inferred):** if the real need is audit history, an append-only audit record written with the business change meets it more cheaply than event sourcing, though it also adds writer load.
- **C-8 (suggest P2, Assumed):** ordering and idempotency requirements for the three calls are unstated. They decide whether any call can be parallelised or deferred.

## Coverage
Inspected: task.md, evidence.md, SKILL.md lines 35-56, my spec. Not inspected: any code, design or telemetry (none exist). No browsing or execution. Arithmetic was done by hand.

## Complete 1A contribution: moebot

# Moebot, Phase 1A (Strategy Mode, requirements-only; implementation unverified)

**Provisional verdict:** Do not adopt event sourcing plus four queues on this evidence. This is not a finding that queues can never work. No requirement in task.md is shown to need them.

## Lead findings

### M-1. Queues do not buy burst headroom under a 250 ms completion budget (suggested P0 for adoption; confidence High on arithmetic, Medium on applicability)
- **Anchor:** 800 req/s for 60 s; completed-work p99 250 ms (task.md). Assumed: the budget applies during the burst and "completed" includes all downstream work.
- **Failure:** With constant arrivals, FIFO, an empty initial queue and stage capacity μ < 800/s, backlog at burst end is (800−μ)×60 and the last arrival waits about that divided by μ. Hypothetical μ=600/s: 12,000 queued and about 20 s of wait. Even a whole-budget wait of 0.25 s needs μ ≥ 48,000/60.25 ≈ 797/s. About 1% of the burst may exceed p99, but that does not change the conclusion materially.
- **Blast radius:** Downstreams and the writer must be provisioned for nearly 800/s anyway. Otherwise accepted requests miss the budget while the front door still looks healthy.
- **Falsifier:** The product accepts an acknowledgement as completion for some effect, or the budget excludes bursts. Either changes the requirement, so it needs an explicit decision.

### M-2. Single-writer database is the likely cliff (suggested P1; confidence Medium)
- **Anchor:** 70% CPU at peak (Observed). Added event appends, outbox or publish bookkeeping, consumer dedup records and projection updates are Inferred from the proposal; their cost is unknown.
- **Failure:** If CPU scaled linearly (Assumed), about 1.43× the current CPU per request reaches 100%, and queueing degradation starts earlier. Redelivery and projection rebuild or replay add load on top of a backlog.
- **Blast radius:** All writes, including the current path and any rollback, share this failure domain.
- **Unknown:** Whether "peak" means the 800/s burst, what consumes the CPU, and where events would be stored.

### M-3. Duplicate and replayed external effects (suggested P1; confidence Medium)
- **Anchor:** "Exactly-once external effects unavailable"; durable queues (assume at-least-once delivery).
- **Failure:** A consumer performs the effect, dies before acknowledging, and redelivery performs it again. A 2 AM projection rebuild or dead-letter redrive re-fires effects unless replay is structurally separated from effect execution.
- **Blast radius:** Irreversible customer-visible duplicates; rolling code back does not undo them.
- **Proportion:** Synchronous calls with retries already have an ambiguous-timeout case. Queues and replay widen it. Downstream idempotency-key support is Unknown.

## Compact entries
- **M-4 (P1, Inferred).** The 30-day rollback has no defined mechanism. After cutover, the old path needs state for everything written as events, plus an answer for in-flight and dead-lettered messages. Old synchronous code and schema must stay runnable and tested for 30 days, with no double-firing of effects while both exist.
- **M-5 (P1, Inferred).** Six engineers with no headcount would own four queues, dead-letter and redrive handling, event schema versioning, projections, backfill and on-call, while keeping the old path. With no queue telemetry or failure injection (Observed), a stalled consumer can go unnoticed. Capacity is not estimated.
- **M-6 (P1, Assumed).** If callers read their own writes or the three effects have an order, four queues and async projections introduce stale reads, reordering and partial completion with no stated compensation owner. The mapping of four queues to three calls is not specified.
- **M-7 (P1, Observed/Inferred).** The latency baseline is unknown. 35+45+60 = 140 ms is a sum of marginal p99s, not the p99 of the sum, and it omits local, database and network time. 110 ms is therefore not real headroom. It is also not known that the current path misses 250 ms or fails in the burst, so the problem being solved is unstated.

## Proposal check (First Principles, SRP, DRY)
- **Proposed mechanism:** No stated requirement needs event history or replay. It tolerates downstream slowness by deferring work, which the completion budget largely forbids. It splits one request's outcome across several consumers with no named completion owner. Event log and current state would need one declared authority. Keeping the old path for rollback adds a temporary second implementation of the business rules.
- **Recommended alternative:** Keep synchronous calls, and first measure end-to-end p99 and writer headroom under an 800/s, 60 s load. Then add only what the data calls for: per-call deadlines, bounded concurrency with load shedding, idempotency keys where downstreams support them, and parallel calls if independent. If one effect is explicitly allowed to finish later, use a transactional outbox and one queue for that effect only. Tradeoff: a downstream outage still fails or delays requests, and no replayable history is gained.

## Decision gates that would change the answer (all Proposed, unexecuted)
| Gate | Method | Accept when | If it fails |
|---|---|---|---|
| G1 completion semantics | Product decision | Each of the three effects is marked inline or deferrable, with a deadline for deferred ones | No async for that effect |
| G2 baseline | Load test current path, 800/s for 60 s, 3 trials | Every trial: completed p99 ≤ 250 ms and no dropped work; writer CPU recorded (acceptable ceiling is an open decision) | Identifies the actual bottleneck to fix first |
| G3 candidate | Same load on a one-queue prototype, 3 trials with no fault and 3 with a consumer killed mid-burst | No-fault trials meet G2; fault trials lose no accepted request and duplicate no effect (identity-level accounting); the recovery deadline is an open decision | Do not adopt |
| G4 rollback | Rehearse cutback after writes and with messages in flight | Every accepted ID is retained or completed once | Do not cut over |
