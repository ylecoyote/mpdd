# Event sourcing and queue adoption: decision report

## 1. Executive Verdict & Scope

**Verdict: do not adopt event sourcing plus four durable queues on the present evidence.** Keep the three synchronous calls while you measure the current path and name the problem the change is meant to solve. This declines adoption now. It does not show the design cannot work.

- The 250 ms budget applies to **completed** work. A queue can absorb a burst only by making work wait, and that wait counts against the budget (F-01).
- Exactly-once external effects are unavailable. Redelivery and replay therefore need an explicit duplicate and omission policy (F-02).
- No queue benchmarks, failure injection or queue telemetry exist, so no gate below has been passed (F-07).

**Recommended next move:** instrument and load-test the current synchronous path. Its main tradeoff is that any decoupling benefit is delayed.

| Scope item | Value |
| --- | --- |
| Mode | Single-reviewer requirements-only review (strategy) |
| Personas | None active; no multi-persona debate, so no consensus labels apply |
| Model family | One (Claude); no independent cross-check |
| Artifact | `task.md`, "Event sourcing and queue adoption", unversioned |
| Breadth | Focused adoption advice, not comprehensive |
| Evidence achieved | Requirements-Reviewed. Design Selected / Implementation Unverified |
| Checks executed | None. Arithmetic only |

The selected design is "retain and measure". No code, configuration, topology or product was inspected.

## 2. Prioritized Action Plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-07 / P0 / 1 | No stated problem or queue evidence supports adoption | Hold adoption; state problem; baseline current path | Observed; Requirements-Reviewed; fix Proposed | High; single reviewer |
| F-01 / P1 / 1 | Queue backlog spends the completed-work latency budget | Size every stage for burst; measure completion | Inferred; Requirements-Reviewed; fix Proposed | High; single reviewer |
| F-02 / P1 / 1 | Redelivery or replay can repeat external effects | Per-effect idempotency or reconciliation policy | Inferred; Requirements-Reviewed; fix Proposed | High; single reviewer |
| F-05 / P1 / 1 | State commit and publish can diverge; messages stall | Outbox or single log; ordering and dead-letter owner | Inferred; Requirements-Reviewed; fix Proposed | Medium; single reviewer |
| F-03 / P1 / 1 | Added writes may exhaust the single writer | Measure database cost per request before design | Inferred; Requirements-Reviewed; fix Proposed | Medium; single reviewer |
| F-04 / P1 / 1 | Old path may not absorb new-path state | Define rollback; compatible state; drill it | Inferred; Requirements-Reviewed; fix Proposed | Medium; single reviewer |
| F-06 / P1 / 1 | Six engineers may not carry added operations | Name owners; cap effort; run recovery drill | Assumed; Requirements-Reviewed; fix Proposed | Low; single reviewer |
| F-08 / P1 / 1 | Current end-to-end p99 is unknown | Measure completion latency on current calls | Inferred; Requirements-Reviewed; fix Proposed | High; single reviewer |

### Actions, in order

1. **Write the problem statement.** Say which observed failure or requirement the change addresses: burst rejection, downstream outage isolation, audit history, or something else. The task states none.
2. **Baseline the current path** (G2, G3): completion p99, per-call latency, database CPU, errors and timeouts, at both load levels.
3. **Classify each of the three calls.** Must it finish inside "completed work"? Does it have an external effect? Does the destination accept an idempotency key or offer a status query? Does it depend on another call's result?
4. **Fix the narrowest demonstrated problem first.** Candidates, each conditional on the measurement:
   - Deadlines, bounded retries with idempotency keys, and explicit overload rejection.
   - Running calls in parallel, only if they are independent.
   - One transactional outbox and one queue for a call that need not finish within 250 ms.
5. **Decide event sourcing separately from queuing.** Adopt it only for a named need for reconstructable history or replay. Durable queues do not require it.

## 3. Decision Gates & First Strike

All gates block adoption. They had no persona review, and none has been run. Trial counts below are **Assumed / Provisional**.

**Identity oracle O-1** (used by G2, G4 and G5). Before injection, the load driver records every request ID and its expected effect at each of the three destinations. After the run, each expected (request, destination) identity is classified as one of: completed once; retained and pending with an owner; or explained permanent loss caused by the injection. Unaccounted identities, unexpected effects and duplicate effects are listed individually. Matching totals do not pass. Where a destination cannot be inspected, report a known minimum plus an unknown remainder.

### G1. Requirement and business (covers F-07, F-02, F-04)

- **Decision:** whether any architecture change is justified, and which.
- **Method:** a written decision by the product or system owner.
- **Acceptance:** all of the following are answered.
  - The problem and its measurable success criterion.
  - What "completed work" means, and the window over which p99 is computed.
  - For each effect, whether a duplicate or an omission is the lesser harm, and whether either is tolerable.
  - What "30-day rollback" means: ability to revert for 30 days after cutover, restoring 30 days of state, or both.
  - Peak recurrence, and whether load may be rejected.
- **If it fails:** adoption stays held.

### G2. Latency and burst, empirical (covers F-01, F-08, F-07)

Cross-product of 2 designs (current synchronous C, candidate Q) and 3 loads, giving **6 cells**, 5 repetitions each:

| Cell | Design | Load |
| --- | --- | --- |
| L-1 | C | 120 req/s for 10 minutes |
| L-2 | C | 800 req/s for 60 s from idle (48,000 requests) |
| L-3 | C | 120 req/s, then 800 req/s for 60 s, then 120 req/s |
| L-4 | Q | same as L-1 |
| L-5 | Q | same as L-2 |
| L-6 | Q | same as L-3 |

- **Expected, every cell and repetition:** completion p99 ≤ 250 ms, measured from request arrival to completion of all work G1 includes. In L-3 and L-6, compute it for the burst and recovery periods separately as well as overall.
- **Controls:** every offered request is accepted and reconciled by O-1, so shedding or disabling work cannot pass. Acknowledgement at enqueue is not completion.
- **Consequence:** a failing Q cell rejects the candidate. A failing C cell establishes a current problem to fix.

### G3. Database capacity (covers F-03)

- **Method:** during L-2, L-3, L-5 and L-6, record writer CPU, write rate, commit latency and storage growth, including projection and outbox writes.
- **Acceptance:** writer CPU stays below a ceiling the owner declares before the run (**open decision**), and G2 still passes. Include projection rebuild under live load if event sourcing is proposed.
- **If it fails:** the candidate is rejected or the write path redesigned.

### G4. Effects and faults, empirical (covers F-02, F-05)

10 cases × 3 destinations = **30 cells** (ID `X<case>-D<1..3>`), 30 trials per cell, 900 trials. A cell passes only if all 30 meet its outcome under O-1.

| Case | Injection | Expected outcome |
| --- | --- | --- |
| X1 | Crash before state commit | No effect; request not reported accepted or completed |
| X2 | Crash after commit, before publish | Effect published after recovery; identity completed once |
| X3 | Consumer crash after effect, before acknowledgement | No second effect |
| X4 | Same message delivered twice | No second effect |
| X5 | Destination succeeds, response times out | Status resolved or held for reconciliation; no blind repeat |
| X6 | Poison message | Isolated, alerted, owned; other identities still complete |
| X7 | Related messages delivered out of order | Stale transition rejected or held; final state correct |
| X8 | Queue unavailable for a stated duration | Accepted work retained or request explicitly refused |
| X9 | Replay history or rebuild projections | No external effect emitted |
| X10 | No fault (success control) | Every identity completed once |

- Where a destination supports neither idempotency nor status query, "no second effect" cannot be promised for X3 to X5. The G1 policy must then name the allowed outcome before the run.
- The X8 duration is an open decision.
- A pass means zero observed failures in these cells. It does not prove exactly-once behavior.

### G5. Rollback drill (covers F-04)

**4 cells**, 3 drills each:

| Cell | Condition |
| --- | --- |
| R1 | Revert with all queues empty |
| R2 | Revert with in-flight backlog |
| R3 | Revert with 30 days of accumulated state (synthetic aged data acceptable) |
| R4 | Revert after an event schema change |

**Acceptance:** the synchronous path serves traffic correctly; O-1 accounts for every identity; no effect repeats; recovery time is within a limit declared beforehand (**open decision**). Without a compatible state path, adoption stays held.

### G6. Team capacity (covers F-06)

- **Method:** list new components: event store, projections, outbox or publisher, four queues, dead-letter handling, telemetry. Assign each a primary and backup owner and on-call cover.
- **Acceptance:** owners commit capacity; build and weekly operating effort have predeclared ceilings (**open decision**); G5 and a queue-backlog recovery drill are completed within them; no recovery or reconciliation step is unassigned.
- **Status now:** Ownership proposed; operational feasibility unknown.

### First Strike

**Run cell L-2 against the current synchronous path in a production-like environment, with per-call timing and writer CPU recorded.** Stub or sandbox the external effects. Value: it shows whether there is a latency or capacity problem at all, and supplies the baseline every later gate needs. It requires no new architecture.

## 4. Evidence, Mechanisms & Adjudications

All anchors are entries in the `task.md` input list, re-read for this adjudication.

**F-01. Burst backlog against the completed-work budget.** Inputs: 800 req/s for 60 s; 250 ms p99. Model (**Assumed**): empty initial backlog, constant arrival and service rates, first-in first-out, waiting time only. A stage with capacity μ < 800 req/s holds (800 − μ)·t requests after t seconds, and a new arrival waits that divided by μ. Keeping the wait at 0.25 s through the end of the burst needs μ ≥ 800 × 60 / 60.25, about **797 req/s**. Allowing the last 1% to exceed it barely changes this if p99 is computed over the burst alone. So the slowest stage needs essentially full peak capacity, before any service time is counted. A p99 computed over a longer window could tolerate more, which is why G1 fixes the window. Queues may still isolate failures, but they do not buy burst latency headroom under this budget.

**F-02. Repeated or missing external effects.** Actor: a queue consumer or a replay process. Transition: effect succeeds, acknowledgement is lost, message is redelivered; or history replay re-invokes a handler with an effect. Acknowledging before the effect instead risks omission. Synchronous retries after a timeout carry the same ambiguity today, so this is not unique to queues. Four durable queues add redelivery points. Whether the destinations accept idempotency keys is **Unknown**.

**F-03. Single-writer headroom.** Observed: 70% CPU at peak. Event appends, outbox records and projections may add writes. If "peak" means the 800 req/s burst and CPU scales linearly (both **Assumed**), roughly 43% more CPU per request would reach 100%. That is saturation arithmetic, not a safe ceiling. Actual added cost is **Unknown**, and projections may sit elsewhere.

**F-04. Rollback.** After cutover, facts may exist only as events, or work only in queues. The old path may be unable to read either. Reverting code alone would then lose or repeat work. The 30-day meaning is undefined.

**F-05. Divergence, ordering and stuck work.** Writing state and publishing separately can commit one without the other. Poison or reordered messages can stall or corrupt downstream state. An outbox addresses the first but adds database writes (F-03) and still delivers at least once (F-02).

**F-06. Operating capacity.** Six engineers and no added headcount are Observed. Their current load and queue or event-sourcing experience are not given, so insufficiency is a hypothesis.

**F-07. Missing basis.** Observed: no queue benchmarks, failure injection or queue telemetry. The task also gives no current failure that the change would fix. This blocks an adoption decision, not an experiment.

**F-08. Downstream p99s do not give the end-to-end p99.** 35 + 45 + 60 = 140 ms is neither the end-to-end p99 nor a guaranteed bound on it. With no independence assumption, a union bound supports only that the sum of the three call times exceeds 140 ms in at most 3% of requests. Local processing is also unmeasured. The 110 ms difference must not be treated as spare budget.

### Design alternatives: principle check, then ruling

**Assessment.** The simplest model that avoids new failure states is the current one with no queue backlog, no second source of truth and no replay. Each added mechanism creates state someone must own: events and projections, publication, four backlogs, dead letters. Duplicate handling should have one owner per destination, not a separate rule in each consumer. No input shows a need that offsets these obligations. The synchronous design may have its own faults, such as coupling to downstream outages or retry ambiguity, which are not measured here.

| Alternative | Ruling | Reason |
| --- | --- | --- |
| Event sourcing plus four queues now | Rejected for adoption | No demonstrated need; gates unmet |
| Retain synchronous calls, measure, harden | Selected, provisionally | Reversible; produces the missing evidence |
| One outbox and queue for deferrable work | Deferred | Needs a call that may finish later |
| Event sourcing alone | Deferred | No stated history or replay requirement |

The task does not explain why three calls map to four queues. Treat the fourth as needing its own justification.

No challenges were raised, because this is a single review. Each finding's adjudication is "Accepted" on re-reading its inputs. That accepts the stated claim or risk; it does not show the mechanism occurs in your system.

## 5. Finding Dispositions & Coverage

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | none | 1 | Burst backlog delays completion | basis: Inferred; support: Requirements-Reviewed | High | Unknown | P1 | adjudication: Accepted; disposition: Action planned |
| F-02 | none | 1 | Duplicate or omitted external effects | basis: Inferred; support: Requirements-Reviewed | High | Unknown | P1 | adjudication: Accepted; disposition: Action planned |
| F-03 | none | 1 | Single-writer saturation | basis: Inferred; support: Requirements-Reviewed | Medium | Unknown | P1 | adjudication: Accepted; disposition: Action planned |
| F-04 | none | 1 | Incompatible rollback state | basis: Inferred; support: Requirements-Reviewed | Medium | Unknown | P1 | adjudication: Accepted; disposition: Action planned |
| F-05 | none | 1 | Publish divergence, ordering, poison messages | basis: Inferred; support: Requirements-Reviewed | Medium | Unknown | P1 | adjudication: Accepted; disposition: Action planned |
| F-06 | none | 1 | Operating burden exceeds capacity | basis: Assumed; support: Requirements-Reviewed | Low | Unknown | P1 | adjudication: Accepted; disposition: Action planned |
| F-07 | none | 1 | Adoption lacks problem and evidence | basis: Observed; support: Requirements-Reviewed | High | Not applicable | P0 | adjudication: Accepted; disposition: Action planned |
| F-08 | none | 1 | Current completion p99 unestablished | basis: Inferred; support: Requirements-Reviewed | High | Not applicable | P1 | adjudication: Accepted; disposition: Action planned |

**Covered:** latency, burst behavior, database headroom, external effects, publication and ordering, rollback, staffing, evidence gaps.

**Not covered:** security, privacy, data retention and erasure for an event log, cost, queue product selection, and any implementation. The event-log retention and erasure question should be answered before any event-sourcing prototype; it is untested here.

## 6. Unresolved Disagreements & Remaining Blind Spots

No disagreements: one reviewer. That is a limitation, not corroboration.

Material unknowns that could change the recommendation:

- The problem being solved. A requirement for downstream outage isolation or auditable history could justify a narrower queue or event design.
- Whether any of the three calls may complete after the 250 ms budget.
- Whether the current path already misses the budget or fails under the burst.
- Destination idempotency and status-query support.
- How often the 800 req/s burst occurs, and whether longer or larger bursts happen.
