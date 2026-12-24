# Larrynator: Iteration 1A (independent analysis)

Mode: Strategy, requirements only. Implementation unverified. No check has been executed. No artifact text attempted to redirect the review.

**1A position:** do not adopt event sourcing plus four queues on these inputs. This is a decision hold, not proof that the design cannot work.

## Expanded findings

### L-1: Queues cannot buffer the stated burst and still meet a completed-work p99 of 250 ms
- **Anchor:** task.md:8 (800 rps for 60 s, 48,000 requests), task.md:9 (completed-work p99 250 ms).
- **Assumptions (falsifiable):** the p99 applies to requests arriving during the burst; each stage is FIFO with constant service rate μ < 800 rps; the queue starts empty; "completed" means all effects are done. This is a fluid model that ignores variance.
- **Invariant violated:** a request arriving at time t waits (800 − μ)·t/μ. The 99th-percentile arrival is at t = 59.4 s. Keeping even that wait within 250 ms, with zero service time, needs μ ≥ 800·59.4/59.65 ≈ **796.6 rps**.
- **Failure state:** any materially slower required stage builds a backlog of (800 − μ)·60 requests and misses the SLO. Each completion-path stage must therefore be provisioned for about the full 800 rps. The queues move the overload into waiting time, which this budget counts.
- **What would falsify it:** the SLO excludes bursts, or is measured over a window long enough that burst requests are under 1%, or the business accepts acknowledgement latency instead of completion latency. None of these is stated.
- **Basis:** Inferred. **Confidence:** High for the arithmetic under the assumptions; Medium for applicability. **Reachability:** Unknown (stage capacities not given). **Suggested priority:** P0.

### L-2: The single writer has little headroom, and the design's write cost is unquantified
- **Anchor:** task.md:11 (70% CPU at peak), task.md:5 topic as stated in task.md:3.
- **Invariant violated:** under a linear CPU model, DB cost per request at the same rate can grow at most 100/70 = **1.43×** before nominal saturation. Saturation is not a safe operating point, so the usable margin is smaller.
- **Failure state:** event appends, outbox rows, consumer dedup records, projection writes and projection reads on the same writer push it to saturation. That raises latency for both old and new paths, including during rollback dual-write.
- **Assumed:** "peak" means the 800 rps burst; the event store and projections use this database; CPU scales with this traffic. A separate store would change the finding and add another component to operate.
- **Basis:** Inferred. **Confidence:** Medium. **Reachability:** Unknown. **Suggested priority:** P0 as a gate on adoption; P1 as an established defect.

### L-3: At-least-once effects, replay and 30-day rollback have no defined correctness rule
- **Anchor:** task.md:14 (no exactly-once external effects), task.md:13 (30-day rollback).
- **Invariant violated:** each external effect must be applied logically once per business operation, through redelivery, consumer crash after effect but before ack, projection replay, and switching between old and new paths.
- **Failure state:** a redelivered message or a replayed event repeats an external effect. After rollback on day N, the synchronous path cannot tell which in-flight or queued effects already happened, so it either repeats or loses them. Reverting code does not revert external effects.
- **Required before adoption:** a stable operation ID honoured by each downstream (or a reconciliation path where one cannot), replay that is structurally unable to call externals, a drain or handoff rule for in-flight messages, and legacy state kept current for the 30 days. Downstream idempotency support is Unknown.
- **Ownership note:** idempotency is needed for any retrying design, including the current synchronous one. It should be one rule, keyed on the business operation, not four per-queue dedup schemes.
- **Basis:** Inferred (from an Observed constraint). **Confidence:** High. **Reachability:** Unknown, though redelivery is a normal property of durable queues. **Suggested priority:** P0.

## Other material findings (compact)

| Alias | Finding | Basis / confidence | Suggested priority |
|---|---|---|---|
| L-4 | The 140 ms sum of downstream p99s (task.md:10) is not the p99 of the chain. Marginals alone give P(sum > 140) ≤ 3%, so they bound about p97, not p99. The apparent 110 ms of headroom is unproven, and queue publish, persist and dequeue hops come out of it. | Inferred / High | P1 |
| L-5 | No input states a problem that needs event sourcing (audit history, temporal query, rebuild) or decoupling (a downstream outage or availability target) (task.md:5-15). No requirement necessitates the mechanism. Event sourcing and queueing are two separate decisions bundled into one. | Observed absence / High | P1 |
| L-6 | Three calls, four queues (task.md:3). The fourth queue's purpose, owner and ordering role are unstated. | Observed / High | P1 |
| L-7 | Ordering, data dependencies among the three calls, read-after-write consistency and what the caller receives are unspecified. If calls depend on each other, the queues form a serial chain; if independent, concurrent synchronous calls may cut latency without any new state. | Assumed / Medium | P1 |
| L-8 | Six engineers with no added headcount (task.md:12) must also own brokers, dead-letter handling, replay, schema evolution, reconciliation and on-call. No allocation or effort estimate is given. Operational feasibility unknown. | Inferred / Medium | P1 |
| L-9 | No queue benchmarks, failure injection or telemetry (task.md:15). Stage capacity, redelivery behaviour and backlog age cannot be checked, and a rollback trigger cannot be observed. | Observed / High | P0 gate |
| L-10 | If the 120 rps average (task.md:7) holds all day, 30 days is about 311 million requests (10.4 million per day). Times an unknown number of events each, this sets retention, replay duration and storage load. Replay time against the rollback window is unknown. | Inferred / Medium | P2 |
| L-11 | Burst recurrence is unstated. If bursts recur before the backlog drains, drain time (800 − μ)·60/(μ − 120) does not protect the next burst. Overload behaviour (admission limit, backlog age limit, shedding) is undefined. | Assumed / Medium | P1 |

## Direction for remediation (Proposed, not verified)
Keep the synchronous path for now. Measure per-stage capacity, end-to-end p99 at 800 rps, and DB CPU per request. Add one operation-ID idempotency rule, and call concurrently only where data dependencies allow. If measurement shows a particular step can finish outside the 250 ms completion contract, move only that step behind an outbox and one queue.

**Principle check:** First principles: the stated invariants are timely completion and non-duplicated effects, and neither requires event sourcing. SRP: one component should own the operation's identity and completion state; splitting it across event log, four queues and projections blurs that ownership. DRY: the dedup rule should be defined once. The current implementation was not available, so existing duplication is unknown.

**Cheapest falsifier of this position:** written requirements showing that completion may exceed 250 ms during bursts and that some requirement needs event history, plus a measurement showing writer headroom.
