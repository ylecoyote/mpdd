# Review: event sourcing plus four durable queues

## 1. Executive Verdict & Scope

**Do not adopt either event sourcing or the four-queue replacement now.** Keep the three synchronous calls, measure them, and settle the open requirements. Treat event sourcing and queuing as two separate decisions.

- Nothing supplied shows that queues would meet the 250 ms completed-work p99. Queues defer work. They do not by themselves add processing capacity.
- No supplied requirement calls for event sourcing: no audit, history, temporal query or replay need is stated.
- A queue for one call could be worth prototyping if that call may finish after the request counts as complete. That is unknown.

This rejects adoption on the present evidence. It does not show that a queued design cannot work.

| Scope item | Value |
| --- | --- |
| Mode | Requirements-only design review; single reviewer, one pass |
| Personas | None. No independent challenge; self-challenges only |
| Model family | One (Anthropic Claude) |
| Artifact | `task.md`, unversioned; line numbers cited as `task.md:N` |
| Breadth | Latency, capacity, correctness, recovery, rollback, ownership |
| Achieved level | Requirements-Reviewed; Design Selected / Implementation Unverified |
| Executed checks | None. No code, system, telemetry or external source inspected |

The selected design is "retain synchronous calls while measuring". That selection is itself unverified.

## 2. Prioritized Action Plan

No finding is P0. Each P1 below could block adoption and is held by its named gate, not by its priority. Every check and fix is Proposed.

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P1 / 1 | Queue wait counts against completed-work latency during bursts | Prove per-stage capacity before queuing | Inferred; Requirements-Reviewed; G-2 | High; single reviewer |
| F-08 / P1 / 1 | Latency target and marginal p99s cannot establish headroom | Define measurement; trace end to end | Inferred; Requirements-Reviewed; G-0, G-1 | High; single reviewer |
| F-09 / P1 / 1 | No stated need justifies event sourcing | Drop it unless a requirement appears | Observed; Requirements-Reviewed; G-0 | Medium; single reviewer |
| F-02 / P1 / 1 | Net load on single writer is unknown | Count writes; load-test the writer | Inferred; Requirements-Reviewed; G-2 | Medium; single reviewer |
| F-03 / P1 / 1 | Redelivery or replay can repeat external effects | Idempotency keys, or hold unknown outcomes | Inferred; Requirements-Reviewed; G-3 | High; single reviewer |
| F-04 / P1 / 1 | State commit and publish can diverge | Atomic outbox with relay | Inferred; Requirements-Reviewed; G-3 | High; single reviewer |
| F-05 / P1 / 1 | Reordering, poison messages, backlog leave work incomplete | Ordering rules, dead-letter owner, admission limit | Inferred; Requirements-Reviewed; G-2, G-3 | Medium; single reviewer |
| F-06 / P1 / 1 | Rollback can strand or repeat work | Rehearsed reverse path and drain procedure | Inferred; Requirements-Reviewed; G-4 | High; single reviewer |
| F-07 / P1 / 1 | Six engineers' capacity to operate this is unknown | Allocate owners; drill recovery | Observed; Requirements-Reviewed; G-5 | Medium; single reviewer |

Actions, in order:

1. Answer the G-0 questions.
2. Instrument the current path (First Strike).
3. Fix what the measurements show in the synchronous path: timeouts, idempotency keys, bounded retries, admission limits, and parallel calls only where the calls are independent. These are candidates, not diagnosed fixes.
4. If a gap remains that only deferral can close, prototype one queue for one deferrable call, then run G-2 to G-5.

Material dissent: none recorded, because no other reviewer took part.

## 3. Decision Gates & First Strike

The decision is about adoption, so these gates block. No persona or second reviewer has examined them. Synthetic numbers are **Assumed / Provisional**.

### First Strike

Trace the existing synchronous path through one real peak. Record, per request ID:

- arrival and completion time;
- each downstream call's start, end and outcome;
- the call dependency order;
- writer CPU and write transactions per second, against the arrival rate.

**Decision value:** shows whether there is a latency or capacity problem at all, which call causes it, and whether any call can be deferred. It is cheaper than building any queue.

### Shared oracle O

Generate request IDs independently, before submission. Each expected ID must end as exactly one of: completed, retained (durably held and visible), or explained injected permanent loss. A downstream test stub records every external effect by ID. Any unaccounted ID fails. Any ID with two or more effects fails. Report unexpected unavailable records as a known minimum plus an unknown remainder.

O sees only instrumented paths and the stub. It does not show what a real downstream system does.

### G-0: requirements (decision owner: product and engineering lead, to be named)

Method: written answers. Acceptance: each question has a named answer. Failure: no candidate can be accepted.

| Item | Question | Affects |
| --- | --- | --- |
| Q1 | Does "completed work" include all three downstream effects? | F-01, F-08 |
| Q2 | Over what window is p99 computed, and how often do bursts occur? | F-08 |
| Q3 | Do the 800 rps burst and the 70% CPU "peak" coincide? | F-02, F-08 |
| Q4 | Is there an audit, history or replay requirement? | F-09 |
| Q5 | What must queues fix: latency, burst loss, or downstream outages? | F-09 |
| Q6 | Which calls depend on each other or must return data to callers? | F-01, F-05 |
| Q7 | Does each downstream accept idempotency keys or allow outcome lookup? | F-03 |
| Q8 | What does 30-day rollback restore: code, data, or both? | F-06 |
| Q9 | What writer CPU ceiling and backlog drain time are acceptable? | F-02, F-05 |
| Q10 | What are the four queues for, given three calls? | F-05 |

### G-1: baseline (empirical)

Tests F-08 and supplies the comparison for G-2. Method: the First Strike trace plus G-2 cells B-L1 to B-L3c. Acceptance: end-to-end p99 is measured directly, not summed, under the Q1 and Q2 definitions, and the writer CPU is tied to a stated arrival rate. Failure: no latency or capacity claim for either design.

### G-2: load (empirical and capacity)

Claim tested: F-01, F-02 and the backlog part of F-05.

Designs: B (current synchronous) and K (candidate). Loads:

- **L1:** 120 requests/s for 30 minutes.
- **L2:** 120 requests/s, then 800 requests/s for 60 s, then 120 requests/s until drained.
- **L3a, L3b, L3c:** L2 with downstream 1, 2 or 3 respectively unavailable for the 60 s burst.

Cross-product: 2 designs × 5 loads = **10 cells** (B-L1 through K-L3c), 5 trials per cell (provisional), 50 trials. Use production-like data volume.

| Cells | Expected outcome, every trial |
| --- | --- |
| K-L1, K-L2 | p99 ≤ 250 ms over that phase's arrivals; every ID completes under O |
| B-L1, B-L2 | Record p99, errors, CPU; this is measurement, not a pass requirement |
| K-L3a to K-L3c | No unaccounted ID; backlog bounded; drains within Q9 limit |
| B-L3a to B-L3c | Record failures and classify every ID with O |

In L2, p99 is taken over burst arrivals alone, so steady traffic cannot hide misses. This is stricter than a long-window p99; Q2 may change it. K also needs writer CPU within the Q9 ceiling in all its cells. Rejecting or shedding all requests fails K-L1 and K-L2. Latency misses in outage cells are recorded and need an accepted degraded-mode rule.

**Failure consequence:** K is not adopted.

### G-3: faults (synchronization)

Claim tested: F-03, F-04, F-05. Per queue Q1 to Q4:

| Fault | Injection | Expected outcome |
| --- | --- | --- |
| X1 | Crash after state commit, before publish | Message is later published; O passes |
| X2 | Publish succeeds, acknowledgement lost | Retry causes no second effect |
| X3 | Consumer crashes after external effect, before ack | No second effect; otherwise held as outcome unknown |
| X4 | Same message delivered twice, concurrently | One effect at most |
| X5 | Two dependent messages delivered in reverse order | Final state matches in-order result, or message held |
| X6 | Permanently failing message | Retained in dead-letter store, alerted; other work continues |

Global cases:

| Fault | Injection | Expected outcome |
| --- | --- | --- |
| X7 | Broker restart during load | No unaccounted ID |
| X8 | Full replay of projections or events | Zero new external effects |
| X9 | Queue storage at its configured limit | New work explicitly refused; accepted work retained |
| S | No fault (success control) | Every ID completed with exactly one effect |

Cells: 6 faults × 4 queues (X1-Q1 to X6-Q4) = 24, plus X7, X8, X9, S = **28 cells**. 30 trials per cell (provisional), 840 trials. A cell passes only if all 30 meet its outcome and O. A cell may be marked not applicable only with a written reason, for example a queue with no external effect. If X8 is not applicable because event sourcing was dropped, say so.

**Failure consequence:** K is not adopted. A passing run means zero observed failures in these cells, not that loss or duplication is impossible.

### G-4: rollback

Claim tested: F-06. Conditions: **R1** queues empty; **R2** backlog in flight; **R3** dead-letter and outcome-unknown entries present. Ages: **D1** one day and **D30** thirty days of production-shaped data. 3 × 2 = **6 cells** (R1-D1 through R3-D30), 3 trials each (provisional).

Expected in every trial: traffic returns to the synchronous path; O passes across the switch; no effect repeats; old code reads all state created by the new design; a success request completes afterwards. Also roll forward once after R2-D1 with no repeated effect. Recovery time limit: open decision.

**Failure consequence:** no production cutover.

### G-5: ownership and capacity

Claim tested: F-07. Method: named allocation and a recovery drill by someone who did not build the component. Acceptance:

- primary and backup owner for broker, relay, consumers, dead-letter handling, reconciliation and projections;
- build and weekly operating effort within a ceiling declared beforehand (value open);
- the G-4 and dead-letter recovery drills completed with measured effort;
- no unassigned reconciliation or recovery step.

**Failure consequence:** adoption blocked. Until then: ownership proposed; operational feasibility unknown.

### Later Hardening

None proposed. It would be premature before G-1.

## 4. Evidence, Mechanisms & Adjudications

### Remediation Principle Check (written before the rulings)

The supplied files name this check but do not define it. I applied it as: prefer the simplest design that removes the failure mechanism over one that adds state to handle it.

The full proposal adds an event log, projections, four queues, delivery state and replay. No supplied requirement needs that state. Keeping synchronous calls avoids the new dual-write, replay and rollback mechanisms. It does **not** remove the ambiguity of a timed-out external call, which exists today, and it does not absorb bursts or downstream outages. That is its main tradeoff. An outbox is justified only if publishing is justified.

### F-01: burst latency (Inferred)

Anchors: `task.md:8`, `task.md:9`, `task.md:15`.

Model: one stage, constant arrival rate 800/s, constant service capacity μ, empty queue at burst start, first-in first-out, deterministic flow. A request arriving at time t waits (800/μ − 1) × t.

Even if queue wait could use the whole 250 ms (service time ignored), the last arrival at 60 s needs μ ≥ 800 × 60 / 60.25 ≈ **796.7 requests/s**. Taking p99 over burst arrivals barely changes this (about 796.6). So every required stage must run at essentially the peak rate. This is a necessary condition, not a sufficient one; real budgets are tighter.

The synchronous path also needs that capacity. Queuing changes where excess work waits, not whether it meets the deadline. Early acknowledgement helps only if Q1 excludes the deferred effect from completed work.

Challenge: "Durable queues absorb the 48,000-request burst." Ruling: **Rejected** for completed-work latency. Absorption protects against loss or refusal, which is a different goal (Q5). Finding Accepted.

### F-08: latency evidence (Inferred)

Anchors: `task.md:7`, `task.md:9`, `task.md:10`.

- Marginal p99s of 35, 45 and 60 ms do not add to the p99 of the total. Their 140 ms sum is not the path's p99, and 110 ms is not proven headroom. Without knowing the dependence between calls, a union bound shows only that the three call times total at most 140 ms in at least 97% of requests.
- Load conditions for those marginals are not stated. Sequential versus parallel execution is not stated.
- The p99 window is undefined. As an illustration only, if traffic averaged 120/s for a day outside one burst, the 48,000 burst requests would be under 1% of the day's requests. A daily p99 could then pass while every burst request missed.

Challenge: "140 ms fits inside 250 ms, so current latency is fine." Ruling: **Rejected**; current compliance is Unknown. Finding Accepted.

### F-09: event sourcing justification (Observed absence)

Anchors: `task.md:3`, `task.md:5-15`. The list contains no audit, history, temporal-query or replay requirement. The absence is observed; that none exists in the organisation is not established. Hence Medium confidence and gate G-0 (Q4).

Challenge: "An event log would make 30-day rollback easy." Ruling: **Rejected** as unsupported. A log does not by itself let old synchronous code read new state, and replay does not undo external effects. Finding Accepted.

### F-02: single writer (Inferred)

Anchor: `task.md:11`. Event appends, outbox rows, deduplication records, consumer checkpoints and projections can add writes to the writer. How many depends on the unchosen design and on where queue and projections are stored. The 70% figure has no stated arrival rate, so no headroom in requests/s can be derived.

Challenge: "Queues smooth the burst and relieve the writer." Ruling: **Accepted** in part for the claim's direction: smoothing could lower peak write rate, but delaying writes may break the deadline (F-01). The finding is **Revised**.

History (round 1): original claim "the design will overload the writer"; revised to "net writer load is unknown and must be measured".

### F-03: external effects (Inferred)

Anchor: `task.md:14`. A consumer performs an external effect, then crashes before acknowledging. Redelivery repeats it. A projection rebuild or event replay can also re-run effect handlers. If a downstream system supports idempotency keys or outcome lookup (Q7), duplicates can be suppressed or resolved within that system's limits. If it supports neither, the choice is possible duplication or possible omission; a named owner must decide which, per effect. Until then, hold the outcome as unknown and do not retry blindly.

Challenge: "Durable queues guarantee delivery, so this is covered." Ruling: **Rejected**; redelivery is the mechanism. Finding Accepted.

### F-04: dual write (Inferred)

Anchor: `task.md:3`. If state commit and message publish are separate operations, a crash between them loses the message or publishes one for uncommitted state. An outbox written in the same database transaction, plus a relay that may publish twice, addresses omission but adds writes (F-02) and needs deduplication (F-03). With event sourcing, publishing from the committed event log serves the same purpose. No design was supplied, so whether the gap exists is Unknown. Self-challenge raised none decisive; anchor re-read; Accepted.

### F-05: ordering and incomplete work (Inferred)

Anchors: `task.md:3`, `task.md:8`. Three mechanisms, each tested separately:

| Mechanism | Failure | Test |
| --- | --- | --- |
| Reordering between queues or retries | Later step applies before its prerequisite | X5 |
| Poison message | Work stalls or is discarded unnoticed | X6 |
| Unbounded backlog or full storage | Late completion or refused writes | L3a-L3c, X9 |

Reads may also see incomplete state while work is queued. Whether callers depend on immediate results is unknown (Q6); G-0 holds the path until answered. No decisive challenge; anchors re-read; Accepted.

### F-06: rollback (Inferred)

Anchor: `task.md:13`. After cutover, new state exists as events and in-flight messages. Switching back can strand queued work, run it again synchronously, or leave old code unable to read new records. The meaning of "30-day rollback" is assumed to be the ability to revert safely at any time within 30 days (Q8). Accepted.

A migration without event sourcing, one call at a time, with old tables remaining authoritative, would likely make this smaller. That is a Proposed design idea, not verified.

### F-07: ownership (Observed constraint, unknown feasibility)

Anchors: `task.md:12`, `task.md:15`. Six engineers must absorb build, on-call, dead-letter handling, reconciliation and rollback with no added headcount. There is no queue telemetry or failure-injection evidence. Six engineers is neither shown sufficient nor insufficient. Existing queue experience and workload are unknown. Accepted as a claim of unknown feasibility.

### Alternatives considered

| Alternative | Ruling | Reason and tradeoff |
| --- | --- | --- |
| Keep synchronous, measure and harden | Selected provisionally | Least new state; no burst or outage buffer |
| One queue for one deferrable call | Conditional prototype | Limits scope; needs Q1, Q5, Q6 |
| Four queues without event sourcing | Deferred | Needs a demonstrated need and G-2 to G-5 |
| Four queues with event sourcing | Rejected for now | Adds most state; no stated benefit |

## 5. Finding Dispositions & Coverage

### Registry

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | — | 1 | Burst queue wait | basis: Inferred; support: Requirements-Reviewed | High | Unknown | P1 | adjudication: Accepted; disposition: Action planned |
| F-02 | — | 1 | Writer load | basis: Inferred; support: Requirements-Reviewed | Medium | Unknown | P1 | adjudication: Revised; disposition: Action planned |
| F-03 | — | 1 | Repeated external effect | basis: Inferred; support: Requirements-Reviewed | High | Unknown | P1 | adjudication: Accepted; disposition: Action planned |
| F-04 | — | 1 | Commit/publish divergence | basis: Inferred; support: Requirements-Reviewed | High | Unknown | P1 | adjudication: Accepted; disposition: Action planned |
| F-05 | — | 1 | Ordering, poison, backlog | basis: Inferred; support: Requirements-Reviewed | Medium | Unknown | P1 | adjudication: Accepted; disposition: Action planned |
| F-06 | — | 1 | Unsafe rollback | basis: Inferred; support: Requirements-Reviewed | High | Unknown | P1 | adjudication: Accepted; disposition: Action planned |
| F-07 | — | 1 | Operating capacity | basis: Observed; support: Requirements-Reviewed | Medium | Not applicable | P1 | adjudication: Accepted; disposition: Unresolved |
| F-08 | — | 1 | Latency evidence insufficient | basis: Inferred; support: Requirements-Reviewed | High | Not applicable | P1 | adjudication: Accepted; disposition: Action planned |
| F-09 | — | 1 | Unjustified event sourcing | basis: Observed; support: Requirements-Reviewed | Medium | Not applicable | P1 | adjudication: Accepted; disposition: Action planned |

All anchors behind the verdict (`task.md:3`, `task.md:7-15`) were re-read.

### Coverage ledger

| Item | Status |
| --- | --- |
| Inspected | `task.md`; `refs/evidence.md`, `refs/validation.md`, `refs/reporting.md` |
| Excluded | Code, schema, broker choice, infrastructure, telemetry: none supplied or permitted |
| Searches | None; no browsing permitted, no external claims cited |
| Checks executed | None |
| Checks skipped | G-0 to G-5, all Proposed |
| Not reviewed | Security, data privacy and retention, monetary cost, event schema evolution in detail |

This is a focused review, not an exhaustive one.

## 6. Unresolved Disagreements & Remaining Blind Spots

No disagreements: there was one reviewer. The verdict therefore has had no independent challenge.

Material unknowns are Q1 to Q10. Those most likely to change the recommendation are Q1 (a deferrable effect would favour a limited queue), Q4 (a real history requirement would reopen event sourcing) and Q5 (an outage-isolation need would favour queuing even without a latency gain).

Security, privacy, retention and cost were not assessed. An event log or durable queue would store request data, so assess these before any adoption.
