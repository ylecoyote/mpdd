# Event sourcing and queue adoption: review

## 1. Executive verdict and scope

**Do not adopt event sourcing plus the four queues now. Keep the three synchronous calls, settle five requirement questions, and measure the current path at burst load.**

Three reasons decide it:

- **Queues do not fit the budget as written.** The 250 ms covers completed work, so time in a queue counts. If all three effects must finish and p99 is judged on the burst, completions must run at about 797/s against 800/s arrivals. A queue would absorb almost nothing.
- **Nothing supplied asks for event sourcing.** No audit, replay or history need is stated. Moving authority to an event log would also make the required rollback harder.
- **The team's capacity to run it is unproven.** Six engineers would take on new operating duties with no owners, telemetry or recovery drill.

This does not show that the current path is adequate. Its end-to-end p99 is unknown.

**If one effect may finish later,** consider a prototype for that effect alone, with the current database still authoritative.

| Scope item | Value |
| --- | --- |
| Mode | A: three isolated workers (Larrynator, Curlytron, Moebot), blind first round, then one round of cross-critique |
| Not used | Shempomatic, because this was a decision on a named design. No contributions are missing |
| Model families | Not reported to the orchestrator; assume shared blind spots |
| Artifact | `task.md` as supplied (unversioned); focused, requirements-only |
| Evidence reached | Requirements-Reviewed. Design Selected (keep the current path) / Implementation Unverified |
| Checks executed | None. All checks below are Proposed |

## 2. Prioritized action plan

**P0** means the missing evidence or decision blocks adopting the proposal. It does not mean the current system is failing.

| Order | Action | Findings | Owner (proposed) |
| --- | --- | --- | --- |
| 1 | Answer the five questions in gate G1 | F-01, F-03, F-09, F-10, F-17 | Product owner |
| 2 | Inspect deadlines, retries, concurrency limits and transaction boundaries on the current path | F-05, F-07a, F-16 | Engineering team |
| 3 | Measure the current path with matrix B | F-02, F-07, F-16, F-17 | Engineering team |
| 4 | Fix the measured cause only. If calls are independent, test running them concurrently | F-12 | Engineering team |
| 5 | Only if G1 allows deferral: prototype one deferred effect | F-05, F-06, F-11, F-13 | To be named |

### Main findings

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | Queue wait consumes the completed-work budget | Define completion and p99 window | Inferred; G1, B2 Proposed | High arithmetic, Medium applicability; Larrynator dissents at P1 |
| F-02 / P0 adoption, P1 current / 1A | Separate p99s do not give end-to-end p99 | Trace the whole path at burst | Inferred; B1–B2 Proposed | High; all three raised it |
| F-03 / P0 / 1A | No requirement needs event history or deferral | Reject; reopen per named requirement | Observed omission; G1 Proposed | High; all three raised it |
| F-04 / P0 for event sourcing / 1A | Old state would lack post-cutover facts | Keep current database authoritative | Inferred; E1–E3 Proposed | High mechanism, Medium cost; all three raised it |
| F-05 / P0 queues, P1 current / 1A | Retry after an unknown outcome can repeat effects | Stable identity, one outcome owner, no blind retry | Inferred; B9–B11, D4–D5 Proposed | High mechanism, Low frequency; all three raised it |
| F-08 / P0 / 1A | New operating duties lack owners and capacity | Allocate owners and time; complete a drill | Constraint Observed, burden Inferred; G5 Proposed | High on duties, Low on hours; all three raised it |
| F-16 / P1 current / 1B | A stalled downstream can pile up requests | Set deadlines, retry and admission limits | Inferred; B3–B8 Proposed | Medium–High; Larrynator and Moebot raised it |

Section 5 lists every finding.

## 3. Decision gates and first strike

**First strike: hold G1 with the product owner.** It is the cheapest step and can close the queue path outright. If all three effects must finish within 250 ms, with p99 judged on the burst, queues are ruled out as burst smoothing. If one may finish later, a one-effect prototype becomes reasonable.

### G1. Requirement decisions (blocks every asynchronous design)

The product owner answers in writing:

1. **Completion.** Which of the three effects must finish within 250 ms? What result applies when only some succeed?
2. **p99 window.** Is it judged on the burst, per day, or over another period? Do rejected requests count as misses?
3. **Rollback.** Which meaning of "thirty-day" applies?
   - Able to revert at any time in the 30 days after cutover.
   - Able to restore state from up to 30 days ago.
   - Rollback may take up to 30 days to finish.
4. **Outages.** Must work be accepted while a downstream is unavailable?
5. **Justification.** Which requirement needs event history, and what is each queue for, including the fourth?

*Pass:* all five are answered, and each proposed mechanism traces to a requirement. *Failure:* event sourcing and queues stay blocked. *Status:* open.

### G2. Current-path baseline (decides whether there is a problem to fix)

**Inspection first.** Record the deadline, retry count and concurrency limit for each call, and whether any call runs inside an open database transaction. *Pass:* every call has an explicit deadline and retry rule, and no transaction stays open across a call. *Failure:* fix the gap before running the stall cells.

**Matrix B: 14 cells.** Use a production-like environment with safe substitutes or approved test endpoints. Live endpoints could cause real, irreversible effects. Substitutes do not prove real downstream capacity.

| Cells | Load | Condition | Trials per cell | Expected outcome |
| --- | --- | --- | --- | --- |
| B1 | 120/s for 10 min | Healthy (control) | 10 | Latency rule and effect rule |
| B2 | 120/s for 60 s, 800/s for 60 s, 120/s for 120 s | Healthy (control) | 10 | Latency rule and effect rule |
| B3, B4, B5 | 120/s for 10 min | Call 1, 2 or 3 respectively stalls for 60 s | 10 | Stall rule and effect rule |
| B6, B7, B8 | Same as B2 | Call 1, 2 or 3 respectively stalls through the 60 s burst | 10 | Stall rule and effect rule |
| B9, B10, B11 | One operation | Call 1, 2 or 3 respectively succeeds but its response is lost | 30 | Effect rule |
| B12, B13, B14 | One operation | Call 1, 2 or 3 respectively returns an error | 30 | Effect rule |

- **Latency rule:** at least 99% of offered requests complete the G1-defined work within 250 ms. Errors count as misses, as do rejections unless G1 says otherwise. In B1, at most 720 of 72,000 may miss. In B2, at most 480 of the 48,000 burst requests and, separately, 144 of the 14,400 requests in the following 120 s may miss. The second count catches lateness that outlasts the burst.
- **Stall rule:** every request ends by its configured deadline, outstanding requests stay within a preset limit, and service returns to the latency rule within a preset recovery time. The deadline, limit and recovery time are open decisions.
- **Effect rule:** each operation's three effects are checked by identity. Each ends as done once, not done with the failure reported, or unknown and held with a named owner. None is repeated. In B1 and B2, "held" is not allowed, and the acceptable rate of explicit failures is an open decision.
- Every trial in a cell must pass. Observe all requests to completion or deadline. Record end-to-end and per-call latency, CPU, lock waits, I/O waits and transaction duration.
- Loads come from `task.md`. Durations and trial counts are Assumed / Provisional. If G1 sets a different p99 window, change the populations before running.

*If B1 and B2 pass:* latency gives no reason to change. *If either fails:* attribute the time before choosing a fix. *If another cell fails:* fix deadlines, retries or partial-failure handling on the current path. No failure here selects queues by itself.

### G3. Concurrent calls (blocks only that change)

Run this only if B1 or B2 fails, and only if the trace shows that call time is the cause.

- *Method:* inspect the calls for ordering or data dependencies, get each downstream owner's confirmation of burst capacity, and rerun all 14 B cells on the concurrent version.
- *Pass:* no dependencies, three confirmations, and every B rule met.
- *Failure:* keep the calls sequential and address the bottleneck another way.

### G4. One deferred effect (blocks any queue or outbox in production)

Run this only if G1 allows that effect to finish later. An outbox is a table row, written in the same transaction as the business change, that records the work still to do.

**Matrix D: 13 cells, 30 trials each,** with one operation identity per trial, registered before the operation is created.

| Cell | Case | Expected outcome |
| --- | --- | --- |
| D1 | No fault (control) | One effect, marked complete; may not be held |
| D2 | Crash before the business change commits | No change, no effect |
| D3 | Crash after commit, before dispatch | One effect after recovery |
| D4 | Crash after the effect, before recording it | One effect, recorded or held; never repeated |
| D5 | Response lost after the effect, worker still running | Same as D4 |
| D6 | Rollback with the effect not yet attempted | One effect through one recorded owner; may not be held |
| D7 | Rollback while the external call is in flight | Same as D4; no reissue before the old worker is fenced |
| D8 | Rollback after the effect, before recording it | Same as D4 |
| D9 | Rollback with the operation set aside after repeated failures | One effect, or held with a named owner and next action |
| D10 | Rollback after a completed, recorded effect | Not repeated; the agreed compensation rule is applied |
| D11 | Rollback with nothing pending, then one new operation (control) | New operation completes with one effect |
| D12 | Consumer stopped while enqueues continue | Completion-age alert fires within a preset limit; all work completes after restart |
| D13 | Broker only: message published, then the business change aborts | No effect |

*Pass:* all 30 trials in every applicable cell match, and every registered identity is accounted for. D13 does not apply without a broker. The compensation rule and alert limit are open decisions. *Failure:* deferral stays blocked. A pass means zero observed failures in this matrix, not exactly-once delivery.

**Matrix W: 2 cells, 5 trials each,** using the B2 load, the same environment and the same data.

| Cell | Configuration | Expected outcome |
| --- | --- | --- |
| W1 | Current path (control) | B2 latency rule |
| W2 | One effect deferred, worker running | B2 latency rule for the remaining work; deferred work finishes within the owner's completion-age limit |

*Pass:* every trial meets its rule. If W1 fails, fix the current path first. If only W2 fails, that design stays blocked. The completion-age limit is an open decision.

D covers one deferred effect only. Ordering and partial completion **across several queues are untested**, so more than one queue stays blocked until a test for them is defined and passed.

### G5. Operating capacity (blocks production use of any new durable component)

*Pass:* named primary and backup owners, committed time, no unassigned recovery or reconciliation step, and a recovery drill completed by someone other than the builder within an effort ceiling set beforehand. The ceiling is an open decision. *Failure:* no production rollout. *Status:* no owner proposed; operational feasibility unknown.

### G6. Reopening event sourcing (blocks that path)

First, G1 must name a history or replay need that an ordinary audit table cannot meet. G5 must also pass. Then run **matrix E: 5 cells, 10 trials each,** with every accepted operation recorded independently at creation.

| Cell | Case | Expected outcome |
| --- | --- | --- |
| E1 | Normal operation (control) | Event log and old state agree for every operation |
| E2 | Revert after the first day's volume of new writes | Every accepted operation is present in the old state or explained |
| E3 | Revert after 30 days' volume of new writes | Same as E2 |
| E4 | Rebuild state from the full log | State matches; zero external calls |
| E5 | Crash between writing the event and updating the other store | Disagreement is detected and repaired within a preset time |

*Pass:* all 10 trials in every cell match. Also run W with the event writes in place if they share the database; the W2 rule applies. The repair time is an open decision. *Failure:* event sourcing stays rejected.

E2 and E3 test reverting without losing accepted work. If G1 selects one of the other two rollback readings, that reading is untested here. Any change of state authority stays blocked until it has its own restore or timed-rollback test.

**Later hardening:** none proposed.

## 4. Evidence, mechanisms and adjudications

### Queue value under the budget (F-01, F-18)

- **Model (Inferred):** one first-in-first-out queue, empty at the start; 800 arrivals/s for 60 s; constant completion rate C per second; no service or broker time.
- **Result:** the last arrival waits 60 × (800 − C) / C seconds. Keeping that within 0.25 s needs C ≥ 48,000 / 60.25 ≈ 797/s. Using the 99th-percentile arrival (59.4 s) gives about the same. This is a necessary condition in an optimistic model, not a capacity target.
- **After the burst:** if C is between 120/s and 800/s, the leftover backlog of 48,000 − 60C clears in (48,000 − 60C) / (C − 120) seconds. Many requests arriving in that time are late too. At or below 120/s it never clears.
- **What could reverse this:** a long p99 window. An entirely late burst uses the whole 1% allowance in a window of 4.8 million requests, about 11.1 hours at 120/s. A longer window could pass if few other requests are late. The owner must decide whether a slow burst is acceptable.

Rejecting excess traffic protects the system from overload, but it does not rescue the budget. If rejections count as misses, only 480 of the 48,000 burst requests may be rejected or late.

### Latency evidence (F-02, F-12)

35 + 45 + 60 = 140 ms is a sum of separate p99s, not the p99 of the total. For sequential calls it guarantees only that at least 97% finish the three calls within 140 ms, assuming the p99s hold at that load. It proves neither a pass nor "110 ms spare". Call order, measurement load, retries and local time are not supplied.

Running calls concurrently may help without a new durable component. It needs independent calls, defined partial-failure handling and downstream tolerance.

### State, rollback and external effects (F-04, F-05, F-06, F-11, F-14, F-15)

- **State:** after a switch to an event log, the old model lacks new facts unless it is kept updated. Reverting code does not restore them. Delaying the switch does not help if the 30 days start at the switch.
- **Repeated effects:** a worker can perform an effect and fail before recording it. A retry then repeats it. Current synchronous retries may carry the same risk.
- **Rollback order, if any effect is deferred:**
  1. Stop new enqueues.
  2. Fence the old workers and settle calls in flight.
  3. Reconcile each operation by identity.
  4. Hold unknown outcomes unless the receiver removes duplicates by identity.
  5. Re-enable the synchronous path.
- **Lost work:** if saving state and enqueuing are separate steps, a crash between them loses the message. The outbox closes that gap.
- **Irreversible effects:** no rollback undoes effects already completed.

### Principles assessment and rulings

| Option | Why it would be needed | Who owns the state | Where the facts are defined | Ruling |
| --- | --- | --- | --- | --- |
| Current synchronous calls | Match "complete before responding"; performance unproven | Presumably the current database (Assumed) | One current-state model | **Keep and measure** |
| Concurrent calls | Latency only | Unchanged | Unchanged | **Candidate**, if G3 passes |
| Outbox with direct dispatch, one effect | Only if deferral is allowed | Database owns state and intent; worker owns attempts | Pending work recorded once | **Conditional prototype candidate** |
| Outbox plus broker, one effect | Only for a measured need beyond the outbox | Adds a second delivery component | Pending work held in two places | **Not preferred** |
| Event sourcing plus four queues | No stated requirement | Split across log, projections and queues, with no named authority | Two representations during rollback, no declared primary | **Rejected now** |

The outbox still adds writes to the constrained database, so W must pass before it is used.

### Decisive challenges

| Challenge | Ruling | Effect on the result |
| --- | --- | --- |
| Larrynator: a shared identity needs one owner of the recorded outcome | Accepted | Added to F-05 remediation. Build it only if retries or deferral exist |
| Larrynator: rollback must fence workers mid-call | Accepted | Rollback order changed; D7 added |
| Larrynator, conceded by Curlytron: "effect present once" is unattainable for some ambiguous outcomes | Accepted | Tests accept a held unknown outcome |
| Larrynator, conceded by Curlytron: a healthy test cannot select concurrency | Accepted | G3 requires every fault cell |
| Curlytron: Moebot's delay of the authority change does not satisfy rollback | Accepted for the "revert after cutover" reading | E2 and E3 added |
| Curlytron: admission control does not rescue the budget | Accepted if rejections count and p99 is judged on the burst | Treated as overload protection |
| Curlytron: dispatch directly from the outbox before adding a broker | Revised | Preferred candidate, not selected; the other two were not asked |
| Moebot: the 4.8 million boundary ignores requests delayed after the burst | Revised | Kept only as the minimum for an entirely late burst |
| Moebot: tests could cause real external effects | Accepted | Safe endpoints required |

## 5. Finding dispositions and coverage

Every finding has support **Requirements-Reviewed**. No remediation has been applied. In the aliases, C is Curlytron, L is Larrynator and M is Moebot.

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | none | 1A | Queue wait counts against the budget | Inferred | High arithmetic, Medium applicability | Unknown | P0 adoption | Accepted; Action planned (G1, B2) |
| F-02 | none | 1A | Separate p99s prove neither pass nor miss | Inferred | High | Unknown | P0 adoption, P1 current | Accepted; Action planned (B1, B2) |
| F-03 | none | 1A | No requirement needs history or deferral | Observed omission | High | Not applicable | P0 adoption | Accepted; Action planned (G1) |
| F-03a | F-03 | 1A, split 1B | Two separable decisions are bundled | Inferred | High | Not applicable | P1 | Accepted; Action planned (G1, separate rulings) |
| F-04 | none | 1A | Old state lacks facts written after cutover | Inferred | High mechanism, Medium cost | Unknown | P0 event sourcing | Revised (depends on rollback reading); Deferred (E2, E3) |
| F-05 | none | 1A | Retry or redelivery repeats an effect | Inferred | High mechanism, Low frequency | Unknown | P0 queues, P1 current | Accepted; Action planned (B9–B11; D4, D5) |
| F-05a | F-05 | 1A, split 1B | Rebuilding from events repeats effects | Inferred | High mechanism | Unknown | P0 event sourcing | Accepted; Deferred (E4) |
| F-06 | none | 1A | Rollback strands or reissues pending effects | Inferred | High | Unknown | P0 queues | Accepted; Deferred (D6–D9) |
| F-07 | none | 1A | New writes load the single writer; 70% CPU is not proven headroom | Inferred | High direction, Low magnitude | Unknown | P1; blocks adoption if the database is shared | Accepted; Action planned (B2; W2 before deferral) |
| F-07a | F-07 | 1A, split 1B | Calls inside an open transaction may hold database resources | Assumed | Low | Unknown | P2 | Accepted as a hypothesis; Action planned (G2 inspection) |
| F-08 | none | 1A | New duties have no owner, capacity or drill | Constraint Observed, burden Inferred | High on duties, Low on hours | Unknown | P0 adoption | Accepted; Deferred (G5) |
| F-09 | none | 1A | "Thirty-day rollback" has three readings | Observed ambiguity | High | Not applicable | P0 adoption | Accepted; Action planned (G1) |
| F-10 | none | 1A | Fourth queue, cross-queue order and partial completion are undefined | Count Observed, consequence Inferred | High on gap, Medium on consequence | Unknown | P1 | Accepted; Action planned (G1); several queues untested and blocked |
| F-11 | none | 1A | Crash between saving state and enqueuing loses or falsely publishes work | Inferred | High mechanism | Unknown | P0 queues | Accepted; Deferred (D2, D3, D13) |
| F-12 | none | 1A | Concurrent calls may cut latency, with conditions | Inferred | Medium | Unknown | P1 | Revised (conditions added); Deferred (G3) |
| F-13 | none | 1A | Failure becomes a silent backlog; fast enqueues can hide late work | Inferred | High | Unknown | P0 production queues | Accepted; Deferred (D12) |
| F-14 | none | 1A, registered 1B | Rollback cannot undo completed external effects | Inferred | High | Unknown | P0 adoption | Accepted; Deferred (D10) |
| F-15 | none | 1A, registered 1B | A separate event store can disagree with current state | Inferred | High mechanism | Unknown | P0 event sourcing with a separate store | Accepted; Deferred (E5) |
| F-16 | none | 1B | A stalled downstream piles up requests: up to 800 × D at burst with a D-second deadline, more without one | Inferred | Medium–High | Unknown | P1 current | Accepted; Action planned (G2, B3–B8) |
| F-17 | none | 1B | The current path can stop with only some effects done | Inferred | High if effects are external | Unknown | P1 current | Accepted; Action planned (G1, B12–B14) |
| F-18 | none | 1B | Lateness continues after the burst while the backlog clears | Inferred | High in the model | Unknown | P0 queues | Accepted; Action planned (B2 post-burst count) |

**Aliases:**

- F-01: C1, L1, M1
- F-02: C4, L2, M4
- F-03: C3, L3, M9
- F-03a: C3, L5
- F-04: C2, L3, M2
- F-05: C2, L4, M6
- F-05a: C2, M2
- F-06: C2, M2
- F-07: C3, C8, L3, L8, M5
- F-07a: C8
- F-08: C6, L9, M3
- F-09: C7, L7, M2
- F-10: C3, L6, M8
- F-11: M7
- F-12: C5
- F-13: M3, with a point from M1
- F-14: C2, L7, M2
- F-15: L3, L10
- F-16: L11, M11
- F-17: C9
- F-18: M10

**Changes after critique:** F-03, F-05 and F-07 were split. F-14 to F-18 were added. Curlytron raised F-01, F-02, F-04, F-05, F-06 and F-09 from P1 to P0 for adoption. Larrynator lowered F-01 from P0 to P1.

**Coverage:** every input in `task.md` was considered. No code, topology, traces, schema or live system was available, and no external sources were searched. No alternatives beyond those in section 4 were explored.

**Phases:** the first round and cross-critique ran. The second-order round was skipped because all three agreed on the verdict and the open questions need answers or measurements. The third round was not triggered: this is a focused requirements review with no new architecture selected.

## 6. Unresolved disagreements and blind spots

- **F-01 priority:** Larrynator rates it P1 because the mechanism depends on unanswered definitions. Curlytron and Moebot rate it P0 because those answers block the decision. This report uses P0 for adoption.
- **Not put to every reviewer:** the final merged gates, the direct-dispatch preference, and findings F-14 to F-18 as worded here. The initial agreement on the verdict was reached separately, but from the same short input. It is not verification.
- **Unknown facts that matter most:** call order and dependencies, the current completion rate, how often bursts occur, whether "peak" CPU was read during the 800/s burst, and whether the downstreams remove duplicates or can report outcomes.
