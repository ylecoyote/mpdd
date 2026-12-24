# Event sourcing and four durable queues: decision review

# Part 1: Decision brief

## Recommendation

Do not adopt event sourcing plus four durable queues now. Keep the three synchronous calls while you establish what problem the change would solve and measure the current path. This means "not justified by what was supplied", not "shown to be unworkable". The tradeoff is that any weakness of today's synchronous path stays in place, although the request does not describe one.

## Why

1. **No stated need calls for either mechanism.** The request names no required history, audit, replay, durability or decoupling, and no failure of the current calls. Event sourcing and queues are also two separate decisions, each of which needs its own reason.

2. **Queues cannot soak up the burst within your response budget.** The budget is that 99% of completed work finishes within 250 ms. If that is judged over the burst (48,000 requests arriving at 800 per second for 60 seconds), each limiting step must complete at least about 789 requests per second. At 700 per second with first-in, first-out processing, 6,000 requests would be waiting at the end and the last would wait about 8.6 seconds. A queue would keep that work but miss the budget. This comes from a simplified constant-rate calculation, not a test. It applies only to work that must finish inside 250 ms, measured over a window about as short as the burst.

3. **The database may not have room.** Its single writer is at 70% CPU at peak. Events, pending messages, derived state and duplicate records could all add writes. How much they would add is unknown.

4. **Repeated external actions and rollback are unsolved.** Exactly-once effects are unavailable, so a redelivered or replayed message can repeat an external action. No method is defined for rolling back within 30 days. If the event log became the authoritative record, rolling back would need the old data kept current, unfinished work resolved and no actions re-sent.

5. **There is no operating evidence and no added staff.** There are no queue benchmarks, failure tests or queue monitoring data. Six engineers would take on running the queues, replay, data format changes and a period of running both designs. Whether they can is unknown.

The three downstream figures (35, 45 and 60 ms, each the time 99% of that service's calls finish within) do not add up to a 140 ms figure for the whole path. Do not treat the remaining 110 ms as spare time for queueing.

## What to do

All of the first five block adoption.

1. **Start here: have the decision owner answer these.** What failure or requirement is this meant to fix? Which of the three calls must finish within 250 ms? Over what time window and set of requests is the 99% judged? Are the calls ordered or independent, and what must the caller get back? Does "thirty-day rollback" mean returning to the old design within 30 days, or restoring data from up to 30 days ago? What does each of the four queues do? What should happen when demand exceeds capacity?

2. **Measure the current path** at 120 requests per second and through the 800 per second burst: end-to-end completion time, database CPU, and what each downstream service can sustain. Measure any candidate design the same way before choosing it. The acceptable database CPU limit still has to be set.

3. **For each external action, find out whether the receiving service accepts a repeat-safe request key or lets you look up the outcome.** Until it does, do not automatically retry or replay that action unless its owner accepts duplicates. Give one component responsibility for each action. Then test crashes, timeouts and replays, including a crash between saving a change and publishing its message.

4. **Rehearse rollback with work still in progress** before any cutover. Every expected request must be accounted for, with no unexplained duplicate action. A written design is not enough.

5. **Before committing to queues, test their failures and staff them:** consumer crash, queue system loss, a message that always fails, and clearing a backlog. Name primary and backup on-call owners, set an effort limit in advance, and run a recovery drill.

If a real need appears, test smaller changes first. If an action must not be lost after a change is saved, consider a single "outbox": the change and a pending message are saved together in the existing database, without event sourcing. It still adds database writes, can still send twice, and gives no relief on the 250 ms budget. If the calls are independent, try running them at the same time with time limits and a cap on calls in progress. A call that times out has an unknown outcome and does not count as completed. Both options are untested.

## What would change this

- A stated need for event history or replay would reopen the event sourcing question.
- Work that may finish after 250 ms, or a budget judged over a long window, would weaken the burst argument. Over a full day at the 120 per second average (about 10.4 million requests, if the average holds all day), the whole burst could be late and still pass.
- Adoption could be reconsidered if measurements show enough capacity and database room, repeat-safe external actions, a rehearsed rollback and a team able to run it.
- If the current path cannot sustain 800 per second, you need more capacity, rejection of some requests, or a changed budget. Queues alone would not fix it.

## How far to trust it

This review read only the requirements and did simple calculations. No code, architecture, configuration or live system was examined, and nothing was run. The recommendation not to adopt now is reasonably firm; claims about what the database, services or team could bear are not. Three separate reviewers reached the same recommendation, but they were probably the same kind of model (not checked), so their agreement is weak support. The test plan below was assembled afterwards and none of them reviewed it. Three lower-priority points (the unexplained fourth queue, overload behaviour and unstated call behaviour) are covered by the first action.

The supporting record follows.

---

# Part 2: Review record

## 1. Verdict and scope

**Verdict:** Do not adopt the bundle now. Requirements-Reviewed. No design selected for adoption; outbox and concurrent calls are conditional candidates. Implementation Unverified.

| Item | Value |
| --- | --- |
| Artifact | task.md as supplied (requirements only; no version identifier) |
| Anchoring mode | Strategy |
| Breadth / stage | Focused / adoption |
| Execution mode | Mode A, isolated workers, relayed by the orchestrator |
| Active | Larrynator, Curlytron, Moebot |
| Not activated | Shempomatic (go/no-go on a given design; no zero-based exploration asked) |
| Missing contributions | None |
| Model families | Same family assumed; not independently checked |
| Phases | 1A, 1B, adjudication; 1C not applicable; 2 skipped; 3 not triggered |
| Achieved evidence | task.md inputs re-read; arithmetic rechecked; no checks executed |
| Not examined | Code, schema, topology, queue products, downstream contracts, telemetry, staffing detail |

## 2. Prioritized action plan

No P0. All findings have support Requirements-Reviewed and disposition Action planned. All remedies are Proposed.

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P1 / 1A | Burst leaves queues almost no deferral | Define completed work and window; measure stage capacity | Inferred; Revised; G1, G2 | High within model; revised wording not re-polled |
| F-02 / P1 / 1A | No requirement necessitates event sourcing or queues | Name each mechanism's requirement; decide separately | Observed absence; Accepted; G1 | Medium-High; same recommendation from all |
| F-03 / P1 / 1A | Added writes may saturate the single writer | Measure writer CPU with proposed write set | Inferred; Revised; G2 | Medium; revised wording not re-polled |
| F-04 / P1 / 1A | Marginal p99s do not give joint p99 | Measure end-to-end distribution under load | Inferred; Revised; G2 | High; revised wording not re-polled |
| F-05 / P1 / 1A | Redelivery or replay repeats external effects | One effect owner; downstream key or status lookup | Inferred; Revised; G3 | Medium-High; revised wording not re-polled |
| F-06 / P1 / 1A | Thirty-day rollback undefined | Define meaning; rehearse with work in flight | Inferred; Revised; G1, G4 | Medium; revised wording not re-polled |
| F-07 / P1 / 1A | No benchmarks, fault injection or queue telemetry | Instrument and inject faults before commitment | Observed; Accepted; G5 | High; no dissent |
| F-08 / P2 / 1A | Fourth queue has no stated purpose | Justify each queue or drop it | Inferred; Accepted; G1 | Medium; no dissent |
| F-09 / P1 / 1A | Operating load on six engineers unknown | Assign owners, on-call, ceiling, recovery drill | Inferred; Accepted; G5 | Medium; no dissent |
| F-10 / P2 / 1A | Overload behaviour undecided | Choose capacity, shedding, degraded completion or budget change | Inferred; Accepted; G1, G2 | Medium; no dissent |
| F-11 / P2 / 1A | Call ordering and response semantics unstated | State them before comparing cheaper options | Observed absence; Accepted; G1 | High; no dissent |
| F-12 / P1 / 1B | Commit and publish may not be atomic | Specify publication path; outbox if justified | Inferred; Accepted; G3 | Medium; others not asked |

## 3. Decision gates and first strike

**First strike (Proposed):** put the G1 questions to the decision owner. It costs little and can remove the case for either mechanism, or remove the burst bound for deferrable work, before anything is built. Then run G2 cell C2.

The orchestrator assembled G1 to G5. No persona reviewed them. All are Proposed and unexecuted, and all block adoption. At prototype selection they only advise. Trial counts and synthetic rates below are Assumed / Provisional. No decision authority is named in task.md; naming one is part of G1.

### G1: Requirements (requirement gate)

- **Tests:** F-02, F-08, F-11, and the applicability of F-01, F-06, F-10.
- **Method:** written answers from a named decision owner.
- **Accept when:** (a) each of event sourcing and queuing has a named failure or requirement it addresses, or is dropped; (b) each proposed queue has a stated purpose or is dropped; (c) each of the three calls is marked inside or outside completed work; (d) the p99 window and population are stated; (e) ordering, dependencies, response semantics and durability need are stated; (f) "thirty-day rollback" is defined; (g) an overload policy is chosen; (h) whether 800 rps must all be admitted is stated.
- **Value:** can end or narrow the proposal. **On failure:** the unjustified mechanism is not adopted.
- If rollback means restoring data from up to 30 days ago, G4 does not test it. That path stays blocked until a restore check is defined.

### G2: Latency and capacity (empirical and capacity gate)

- **Tests:** F-01, F-03, F-04, F-10.
- **Method:** load test in a representative environment. S1, S2, S3 are the three downstream calls. 9 cells, 3 runs each, 27 runs. Cells for a candidate apply to each candidate still under consideration.

| Cell | Setup | Expected outcome |
| --- | --- | --- |
| C1 | Current path, 120 rps steady | Success control: all admitted and completed; p99 at most 250 ms |
| C2 | Current path, 800 rps for 60 s | All 48,000 completed, p99 at most 250 ms |
| C3 | Candidate, 120 rps steady | Success control: same as C1 |
| C4 | Candidate, 800 rps for 60 s | Same as C2, with writer CPU under ceiling |
| C5 | Event-sourced candidate, 800 rps plus projection rebuild | p99 at most 250 ms; writer CPU under ceiling |
| C6 | S1 alone, 800 rps for 60 s | Sustained rate and p99 recorded against agreed share of budget |
| C7 | S2 alone, 800 rps for 60 s | Same rule as C6 |
| C8 | S3 alone, 800 rps for 60 s | Same rule as C6 |
| C9 | Candidate, 800 rps, one dependency capped at 700 rps | Chosen overload policy occurs; no late work counted successful |

- **Accept when:** every run of each applicable cell meets its expected outcome. Record writer CPU, commit p99, writes per request, end-to-end p99 and backlog drain time.
- **Open thresholds:** writer CPU ceiling; each dependency's share of the budget. If G1 (d) or (h) sets a different population or admission rule, restate C1 to C5 before running.
- **Value:** tells whether any design fits the budget. **On failure:** add capacity, shed load or change the requirement; do not adopt on the assumption that queues will absorb it.

### G3: External effects and publication (static and empirical gate)

- **Tests:** F-05, F-12.
- **Static part:** for each effect E1 to E3, record the owning component, whether the downstream accepts an idempotency key or offers a reliable status lookup, and whether automatic retry is allowed. Without a key or reliable lookup, no automatic retry or replay unless the effect owner accepts duplicates. Also record the authoritative record and publication path.
- **Matrix:** 12 cells, 30 trials each (360 trials).

| Cells | Setup | Expected outcome |
| --- | --- | --- |
| A1, A2, A3 | E1, E2, E3: crash after effect, before acknowledgement | No unexplained duplicate effect |
| T1, T2, T3 | E1, E2, E3: response times out, outcome unknown | Not counted complete; resolved by key or lookup, or held |
| R1, R2, R3 | E1, E2, E3: replay or projection rebuild | No effect re-issued |
| P1 | Crash after state commit, before publish | Work is retained and later published |
| P2 | Publish attempted, state commit fails | No external effect for nonexistent state |
| S | No fault, all three effects | Success control: each expected effect occurs exactly once |

- **Identity oracle:** the load driver records every expected request identity independently of the system under test. Each must end as completed, retained, or an explained injected permanent loss. A downstream record of effects per identity is compared against it. Unexpected unavailable records are reported as a known minimum plus an unknown remainder.
- **Accept when:** all 30 trials of every cell meet the outcome. This shows zero observed failures in these cells, not that duplication or loss cannot happen.
- **Value:** decides whether any asynchronous or retrying design is safe. **On failure:** keep that effect synchronous without automatic retry, or obtain explicit duplicate acceptance.

### G4: Rollback rehearsal (empirical gate; depends on G3)

- **Tests:** F-06. Assumes rollback means returning to the current path within 30 days of cutover.
- **Matrix:** 3 cells, 3 trials each (9 trials).

| Cell | Setup | Expected outcome |
| --- | --- | --- |
| B1 | Roll back with queued or outbox work in flight | All identities accounted for; no unexplained duplicate |
| B2 | Roll back with an ambiguous downstream result outstanding | Result held or resolved, never blindly re-sent |
| B3 | Roll back with data representing 30 days after cutover | Old path reads correct state and resumes new work |

- **Accept when:** all trials pass under the G3 identity oracle, and the old path completes new requests afterwards (success control).
- **On failure:** no cutover.

### G5: Operations and team capacity (empirical and operational capacity gate)

- **Tests:** F-07, F-09.
- **Matrix:** for each queue or relay actually proposed, four cells: consumer crash (expected: work redelivered without unexplained duplicate effect), broker or relay-store loss (expected: acknowledged work recovered), poison message (expected: isolated and alerted, other work continues), backlog drain (expected: drains within a declared limit while new traffic meets budget). Four queues give 16 cells; one outbox gives 4. 3 trials per cell. A healthy run is the success control.
- **Also required:** lag and failure telemetry; named owners; primary and backup on-call; estimated build and recovery effort under a ceiling declared in advance; explicit capacity allocation; a completed recovery drill; no unassigned recovery or reconciliation step. Schema evolution and dual-run work must be in the estimate.
- **Open thresholds:** drain time limit, effort ceiling.
- **Until met:** ownership proposed; operational feasibility unknown. **On failure:** do not adopt the queued design.

### Later hardening

None identified as separate from the gates.

## 4. Evidence, mechanisms and adjudications

### Decisive mechanisms

**F-01.** Assumes empty backlog, constant rates, p99 over the burst's requests, all offered load must complete, and each request needs the limiting stage once. At least 47,520 of 48,000 requests must finish within 250 ms, so within 60.25 s: completion rate μ ≥ 47,520 / 60.25 ≈ 789/s under any discipline. Under FIFO the figure is about 797/s. Necessary, not sufficient. Service time and serial stages tighten it. At μ = 700/s the backlog is (800 − 700) × 60 = 6,000 and the last wait about 8.6 s; at 780/s, 1,200 and about 1.5 s. Queues can still preserve work across a crash.

**F-03.** 70% is Observed. That it was measured at the 800 rps burst is Assumed. If all CPU scaled linearly with request work, a per-request multiplier of about 1.43 would saturate. With a fixed background share b below 0.70, the saturating multiplier is (1−b)/(0.70−b), which is higher. So 1.43 is the most pessimistic linear case, not an estimated threshold. Placement of events, outbox and queues is unknown.

**F-04.** 35 + 45 + 60 = 140 ms is not a joint p99. The union bound gives P(sum > 140 ms) ≤ 3%, only if all three marginals describe the same request population under the load judged. task.md does not say they were taken at 800 rps. Local, database and queue time are excluded.

**F-05.** An effect can succeed and the worker fail before acknowledging; redelivery repeats it. Replay into effect-emitting handlers re-issues old effects. Synchronous retries may share the ambiguity today.

**F-06.** With an authoritative event log, returning needs old state kept current, in-flight drain and no re-issued effects. It depends on the F-05 answer.

**F-12.** If a queue is a separate system from the writer, a crash between commit and publish loses work, or publishing first creates work for state that never existed. An outbox closes the gap but adds writes (F-03) and allows redelivery (F-05).

### Proposal assessments and rulings on them

**Event sourcing plus four queues.**
- First Principles: the stated needs (250 ms completed work, the burst, rollback) do not require event history. Queues hold work through a dependency outage but create no capacity, and late work still misses the budget.
- SRP: responsibility for "was this effect performed?" would split across log, queue and downstream unless assigned.
- DRY: an event log beside separately maintained legacy tables gives two definitions of current state. A purely derived projection does not.
- **Ruling:** not adopted now.

**Single transactional outbox, existing tables authoritative.**
- First Principles: addresses only durable handoff after commit, a need not yet stated. No latency relief.
- SRP: the database keeps business state; one calling component owns each effect.
- DRY: one definition of current state.
- **Ruling:** retained as a conditional candidate (G1, G2, G3, G4, G5). Rollback is smaller, not solved.

**Concurrent calls with deadlines, concurrency limits and overload rejection.**
- First Principles: may cut latency if calls are independent; adds no capacity or durability.
- SRP: the caller owns deadlines, limits and effect outcome.
- DRY: no new authoritative state.
- **Ruling:** retained as a conditional candidate. A timeout is an unknown outcome; no automatic effect retry until downstream support is confirmed.
- **Debt, if used as containment:** the durability question is deferred. Obligation: decide whether an outbox is needed. Owner: team lead, to be named. Removal condition: baseline measurement and downstream effect semantics settle that decision.

### Challenges

All 12 were upheld. An upheld challenge ruled "Accepted" may refine a claim without opposing the recommendation.

| No. | Challenge (by, target) | Ruling | Effect |
| --- | --- | --- | --- |
| 1 | Curlytron: burst bound is no P0; deferrable work escapes it | Accepted | F-01 narrowed; stays P1 |
| 2 | Curlytron: writer "likely failure point" unsupported | Accepted | F-03 restated as unmeasured saturation risk |
| 3 | Curlytron: old-state upkeep applies to event-log authority only | Accepted | F-06 scoped; P1, not P0 |
| 4 | Curlytron: deadlines create unknown outcomes | Accepted | F-05 containment forbids unconfirmed automatic retry |
| 5 | Larrynator: outbox drain ignores ambiguous in-flight results | Accepted | F-06 outbox rollback not solved |
| 6 | Larrynator: outbox relay gives no latency relief | Accepted | F-01 applies to relayed completed work |
| 7 | Larrynator: queues contain loss, not SLO violation | Accepted | F-01 and queue assessment clarified |
| 8 | Larrynator: 1.43 is pessimistic linear case only | Accepted | F-03 threshold claim narrowed |
| 9 | Moebot: long p99 window voids burst bound | Accepted | F-01 conditional on window |
| 10 | Moebot: union bound needs same population and load | Accepted | F-04 condition added |
| 11 | Moebot: reconciliation does not undo duplicates | Accepted | F-05 reconciliation not an equal safeguard |
| 12 | Moebot: a rollback document cannot clear the gate | Accepted | F-06 requires rehearsal (G4) |

Challenge 7 in detail: at 800 rps, 1% of the burst is 480 requests, or 0.6 s of arrivals.

**Priority changes.** Moebot suggested P0 for the burst bound (F-01) and rollback/effects (F-05, F-06). All were registered P1: no established blocker, and the gates hold the path. Moebot accepted this on condition that the F-01, F-05 and F-06 gates block adoption; G2, G3 and G4 do.

**Effect on the recommendation:** none. The challenges narrowed reasons and tightened gates.

**Materiality lock:** No Material Friction. Phase 2 skipped. Phase 3 not triggered (focused review, no P0, no greenfield selection).

## 5. Finding dispositions and coverage

"Action planned" means a recommendation exists, not that work was applied.

| ID | Aliases | Basis | Reachability | Adjudication | Disposition |
| --- | --- | --- | --- | --- | --- |
| F-01 | L-1, C-A, M-1 | Inferred | Unknown | Revised (1, 6, 7, 9) | Action planned |
| F-02 | L-2, Curlytron and Moebot recommendations | Observed absence; consequence Inferred | Not applicable | Accepted | Action planned |
| F-03 | L-3, C-B (part), M-2 | 70% Observed; consequence Inferred | Unknown | Revised (2, 8) | Action planned |
| F-04 | L-4, C-F, M-6 | Inferred | Unknown | Revised (10) | Action planned |
| F-05 | L-5, C-C, M-3 (part) | Constraint Observed; consequence Inferred | Unknown | Revised (4, 11) | Action planned |
| F-06 | L-6, C-B, M-3 | Constraint Observed; consequence Inferred | Unknown | Revised (3, 5, 12) | Action planned |
| F-07 | L-7, C-D, M-5 | Observed | Not applicable | Accepted | Action planned |
| F-08 | C-E, M-7 (part), L-2 (part) | Inferred | Unknown | Accepted | Action planned |
| F-09 | M-4, C-D (part) | Inferred | Unknown | Accepted | Action planned |
| F-10 | C-H, M-8 (part) | Inferred | Unknown | Accepted | Action planned |
| F-11 | C-G, M-7, M-8 (part) | Observed absence | Not applicable | Accepted | Action planned |
| F-12 | C-I | Inferred | Unknown | Accepted | Action planned |

All originate in 1A except F-12 (1B). No duplicates or splits after registration.

**Coverage:** focused review of task.md's proposal and listed inputs. No searches or checks were executed. No claim of exhaustive coverage.

## 6. Unresolved disagreements and remaining blind spots

- No persona dissented from the recommendation. Revised wording and F-12 were not put back to every persona, so none is labelled consensus.
- Unknowns that could change the answer: the reason for the proposal; current end-to-end latency and failures; p99 window; call dependencies; downstream capacity and idempotency; need for durable accepted work; writer cost of new writes; queue product and placement.
- Security, data retention, event schema privacy and monetary cost were not raised by any contribution and should not be read as cleared.
- Shared model family (assumed) limits the weight of agreement.
