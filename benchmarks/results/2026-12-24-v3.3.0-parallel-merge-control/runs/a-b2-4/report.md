# MPDD review: event sourcing plus four durable queues

## 1. Executive verdict and scope

**Do not adopt event sourcing plus four durable queues on the current evidence.** Keep the three synchronous calls while the open requirements are answered and the current path is measured. This does not show that the current path meets its budget. It shows that no unmet requirement has been demonstrated, and that the proposal cannot yet be accepted.

- **Decide the two mechanisms separately.** Event sourcing needs a named history or replay requirement, and none is stated. Queues need a named effect that may finish outside the 250 ms completion boundary, or a measured failure-isolation need.
- **Queues do not buy burst headroom for work inside the budget.** In an idealized model the completion path needs about 797 requests/s of capacity for the 800 requests/s burst (F-01).
- **Main tradeoff of holding:** any coupling of requests to downstream slowness or outage stays. The task reports no such failure.
- **Confidence:** High that adoption is not yet justified. Unknown whether a narrower use of asynchrony would help.

| Item | Value |
| --- | --- |
| Evidence scope | Requirements-Reviewed; Design Selected / Implementation Unverified. No check was executed. |
| Artifact | `task.md` as supplied. No code, design, telemetry or version identifier exists. |
| Mode | Mode A, relayed isolated workers, one agent per persona continued across phases |
| Roster | Larrynator, Curlytron, Moebot. Shempomatic not added: the question is adopt or not. None missing. |
| Model family | Not recorded by the orchestrator. Treat the three views as possibly sharing blind spots. |
| Breadth and stage | Focused review, adoption decision, Strategy Mode |
| Phases | 1A and 1B run. 1C not applicable. Iteration 2 skipped (no material friction). Iteration 3 not triggered. |

## 2. Prioritized action plan

No finding is P0: nothing establishes a present failure. Adoption is held by the gates in section 3.

| Order | ID / Priority | Action | Evidence | Confidence / agreement |
| --- | --- | --- | --- | --- |
| 1 | F-06, F-07, F-14, F-15 / P1 | Owner defines completion, p99 population, rejection bound, rollback (G0) | Inferred gap | High; merged wording not re-reviewed |
| 2 | F-03, F-01 / P1 | Measure current path at 120 and 800 requests/s (G1) | Inferred | High; all recommend measuring |
| 3 | F-08, F-13, F-16 / P1, P1, P2 | State call dependencies, result needs, partial-completion rules (G0) | Inferred gap | Medium; F-13 not peer-reviewed |
| 4 | F-04, F-17 / P1 | Confirm each downstream's idempotency, reconciliation and capacity (G3) | Inferred | High gap; support unknown |
| 5 | F-12 / P1 | Reject event sourcing unless a history requirement is named (G0) | Observed absence | High; all three 1A recommendations |
| 6 | F-02 / P1 | Measure writer CPU with any candidate's writes (G2) | Observed 70% | Medium; increment unmeasured |
| 7 | F-05 / P1 | Keep legacy-readable state current; rehearse rollback (G5) | Inferred | High need, Medium difficulty |
| 8 | F-09, F-10, F-11 / P1, P1, P2 | Telemetry, named owners, broker failure rule (G6, G7) | Observed gap | High gap; load unestimated |

**If a gap is demonstrated, evaluate this narrower alternative first (Proposed, not selected, unverified):**

1. Keep the current store authoritative. No event sourcing.
2. Give each external effect a stable idempotency key, with a per-downstream rule for unknown outcomes: query, reconcile, or accept a duplicate the owner has permitted. Record outcome state durably where needed, and count that write on the writer.
3. Where an effect cannot be made safe to repeat, forbid blind retry and reconcile, on the current path too.
4. Issue calls concurrently only if they are independent in inputs, authorization, abort and compensation. Use per-call deadlines and bounded concurrency. Reject excess load only if the owner permits it, within a stated limit.
5. Where measurement shows a capacity need, add capacity or admission control.
6. Only for a named effect that may finish later: write a transactional outbox row with the state change, drain it through one consumer path with capped retry, and park failures with a named owner.

## 3. Decision gates and first strike

**Single most useful next action:** hold a short decision session that records the G0 answers, including what problem prompted the proposal. It costs little and determines what every later measurement must pass.

All gates are Proposed and unexecuted. Moebot proposed early forms of G1 to G6 and they received partial 1B critique. The merged gates, matrices, trial counts, G0 and G7 had **no persona review**. Trial counts are Assumed / Provisional.

| Gate | Claim tested and decision affected | Method | Acceptance | If it fails |
| --- | --- | --- | --- | --- |
| G0 | Need and contract; any adoption | Requirement decisions by named owner | All G0 items recorded | No adoption |
| G1 | Latency and burst case for change | Matrix W, cells W1 to W2 | Result recorded against G0 definitions | Problem stays unquantified |
| G2 | Candidate meets budget and writer limit | Matrix W, cells W3 to W6 | All trials meet thresholds | Reject candidate or shared writer |
| G3 | Downstreams can take load and repeats | Contract or provider evidence per downstream | Capacity at burst rate and repeat rule | Effect stays off queue; no blind retry |
| G4 | Effects stay correct under faults | Matrix X | Every applicable cell passes | No adoption |
| G5 | Rollback within 30 days works | Matrix R | Every applicable cell passes | No adoption |
| G6 | Six engineers can run it | Capacity commitment and recovery drill | Named owners, ceiling, drill done | Narrow or drop |
| G7 | Failures are visible | Static inspection plus alert firing test | Each signal alerts a named owner | No adoption |

Evidence state for every gate: none gathered. Expected decision value: G0 and G1 decide whether to prototype at all; G2 to G5 can each veto a candidate; G6 and G7 can narrow it.

**G0 items:** the motivating problem; what "completed" means and what the caller needs before the response; p99 window and population; minimum completion fraction, permitted rejections and a deadline for every accepted request; what "30-day rollback" reverses and preserves; call dependencies, ordering and partial-completion rule; permitted duplicate outcome per effect (zero where intolerable); any history, replay or deferral requirement (no event sourcing without one); purpose of each of the four queues. A measured G1 pass removes only the latency and burst reasons. Outage isolation or history needs would still need their own answer.

**Matrix W (6 cells, 3 trials per cell, provisional).** Baseline = 120 requests/s. Burst = 800 requests/s for 60 s (48,000 requests) starting from baseline.

| Cell | Path | Load condition | Applies |
| --- | --- | --- | --- |
| W1 | Current | Baseline | Always |
| W2 | Current | Burst | Always |
| W3 | Candidate | Baseline | Any candidate |
| W4 | Candidate | Burst | Any candidate |
| W5 | Candidate | Burst while draining a backlog | Candidate with queue or outbox |
| W6 | Candidate | Burst while replaying or rebuilding projections | Candidate with event log |

- Report accepted, completed, rejected, late and parked counts, completed-work p99 and writer CPU. Report burst-arrival p99 separately, and also the owner's window.
- W3 to W6 pass only if all 3 trials have burst-arrival p99 at or below 250 ms (provisional population until G0), meet the G0 completion and rejection bounds, and stay under a writer CPU ceiling the owner fixes **before** the run (open).
- Success control: rejecting or parking work cannot make a cell pass; accepted and completed counts must meet the G0 minimum.
- Use stubs or sandboxes, never real external effects. Stub latency is Assumed, so W does not establish downstream capacity; G3 must.

**Matrix X (17 cells, 30 trials per cell, provisional).** D1, D2, D3 are the downstreams with 35, 45 and 60 ms marginal p99.

| Cells | Fault | Expected outcome |
| --- | --- | --- |
| X00 | None (success control) | All three effects once; request completed |
| X01, X02, X03 | D1, D2, D3: crash after effect, before acknowledgement | Repeat suppressed or reconciled per G0 limit |
| X04, X05, X06 | D1, D2, D3: effect applied, response lost, retry attempted | Repeat suppressed or reconciled per G0 limit |
| X07, X08, X09 | D1, D2, D3: timeout before effect applied | Effect applied within G0 limit, or recorded unresolved |
| X10, X11, X12 | D1, D2, D3: permanent failure | Other effects follow G0 partial rule; one state owner |
| X13 | Broker unavailable | Predeclared block, shed or fallback; no accepted request lost |
| X14 | Broker full | Predeclared block, shed or fallback; no accepted request lost |
| X15 | Poison message | Parked after capped retries; other work proceeds |
| X16 | Event replay and projection rebuild | Zero new external calls |

A cell passes only if all 30 trials meet its outcome. X13 and X14 apply to candidates with a broker, X15 to candidates with a queue or outbox, X16 to candidates with an event log.

**Matrix R (7 cells, 3 trials per cell, provisional).** Roll back to the old path with:

| Cell | State at rollback | Expected outcome |
| --- | --- | --- |
| R0 | Quiesced, nothing pending (success control) | Old path serves new requests correctly |
| R1 | Accepted, no effect issued | Completed once or retained |
| R2 | Effect call in flight | Resolved within duplicate limit |
| R3 | Effect applied, outcome unrecorded | Reconciled; no blind retry |
| R4 | Parked or dead-lettered work | Retained with named owner |
| R5 | Records completed on new path | Old path reads and continues them |
| R6 | Day-0 records at day 30 | Still retained and legacy-readable |

**Identity oracle:** the test driver records every request ID and expected effect ID independently, before submission. Each must end as retained, completed, or an explained injected permanent loss, with none unaccounted for. Unexpected unavailable records are reported as a known minimum plus an unknown remainder. Duplicates must be within the G0 limit. Retention must cover the rollback window. Sent external effects cannot be undone.

**G6:** before claiming the headcount constraint is met, require a primary and backup owner for operations, an estimate of build and on-call effort, a provisional effort ceiling fixed beforehand, explicit allocation, and a completed recovery drill (matrix R) with no unassigned reconciliation step. Until then: ownership proposed, operational feasibility unknown.

**G7:** telemetry for backlog age, redelivery, dead-letter growth, consumer stall and unresolved outcomes, each with a named recipient and an alert that has been seen to fire.

**Finding-to-gate trace**

| Finding | Test that fails if the mechanism occurs |
| --- | --- |
| F-01 | W4 burst-arrival p99 |
| F-02 | W4 to W6 CPU ceiling and p99; R5 for shared rollback path |
| F-03 | W2 burst p99 on current path |
| F-04 | X01 to X09, X16 |
| F-05 | R1 to R6 |
| F-06 | G0 population; W separate burst p99 |
| F-07 | G0 completion definition; W completed versus accepted counts |
| F-08, F-08a | G0 queue purpose and dependencies; W4 p99 |
| F-09 | G7, and W, X, R must have run |
| F-10 | G6 |
| F-11 | X13, X14 |
| F-12 | G0 history requirement |
| F-13, F-16 | X10 to X12 |
| F-14 | W success control |
| F-15 | G0 rollback definition; R |
| F-17 | G3 capacity evidence |

**Later hardening:** none proposed. Every listed condition blocks adoption.

## 4. Evidence, mechanisms and adjudications

`task.md` was re-read at adjudication for every anchor behind the verdict. Support is Requirements-Reviewed only; no implementation claim is Source-Checked.

### Decisive mechanisms

- **F-01.** Assume fluid FIFO, one bottleneck stage, empty backlog, constant arrivals and service capacity c below 800/s, zero service time, p99 over burst arrivals. Arrival at second t waits t(800−c)/c. The 99th-percentile arrival is at 59.4 s, so c ≥ 800×59.4/59.65, about 797/s. Real service time raises the requirement. Illustration only: c = 600/s gives 12,000 backlog, 20 s last wait, 25 s drain at 120/s; c = 790/s gives about 0.76 s last wait. A queue moves waiting into backlog and adds no capacity. The claim covers work inside the completion boundary; changing that boundary is the other way out.
- **F-02.** The writer is at 70% CPU at peak; whether that peak is the 800/s burst is Assumed. Appends, outbox rows, idempotency and outcome records, projections, replay and drain could add work. Reachability of saturation is Unknown. Saturation would hit every write on that writer, including a legacy rollback path. A separate event store moves load but adds a second system and a dual-write consistency problem.
- **F-03.** Marginal p99s do not add to a joint p99. If they describe the same requests, the union bound gives only that the serial downstream sum is at most 140 ms at p97. Current end-to-end p99 is unknown.
- **F-04.** Without exactly-once effects, a crash or lost response can repeat an effect unless the downstream accepts a key or the effect can be reconciled. Current retry behaviour is unknown. Durable redelivery can add automatic, delayed repeats, after the caller gave up or after rollback.
- **F-05.** Rollback needs legacy-readable state kept current and checked, and in-flight, parked and unresolved work settled. The burden depends on which store is authoritative. If events become authoritative, the old model must be maintained throughout the window. If the current store stays authoritative, rollback narrows to switching the call path, provided the old path understands new keys and unresolved outcomes or they are settled first.
- **F-06.** If the 120/s average covers a day, one burst is about 0.46% of daily requests. A daily p99 could then hide all burst misses if off-burst misses stay below about 0.54%. With two bursts the off-burst allowance is about 0.07%; with three, the bursts alone exceed 1%. Burst frequency is not stated.
- **F-13.** No rule says which effects may succeed alone, whether to compensate, retry forward or report failure, or who owns that state. Deduplication does not repair an incomplete set.
- **F-14.** No success, loss or rejection bound exists. Admission control, deadlines or dead-lettering could pass p99 by leaving work out.

### Alternatives: principle check, then ruling

| Option | First principles | Single responsibility | Single source of rules | Ruling |
| --- | --- | --- | --- | --- |
| Current synchronous path | Direct; compliance unmeasured | Request owner holds completion state (Inferred) | One state representation (Assumed) | Retain; no unmet requirement shown |
| Event sourcing plus four queues | No stated requirement needs it; queues add no capacity | Splits state across log, projections, queues | Rollback duplicates transition rules | Reject for adoption now |
| Narrower alternative | Each step tied to a named need | Existing writer stays authoritative | Shared retry and key policy; downstream check justified | Conditional; not selected or verified |

The narrower alternative adds coordination only in step 6 and in outcome records. It does not remove F-04, F-13 or F-14.

### Challenges and rulings

| Challenge | Ruling | Effect and basis |
| --- | --- | --- |
| Larrynator: concurrency needs failure and authorization independence | Accepted | Alternative step 4; F-16 |
| Larrynator: rejection is not shown permitted | Accepted | No requirement permits it; F-14 |
| Larrynator: outcome records also load the writer | Accepted | G2 covers keys, not only outbox |
| Larrynator: "legacy must stay authoritative" overstated | Accepted | F-05 narrowed; co-written legacy state is possible |
| Larrynator: switching back needs keys and outcomes handled | Accepted | F-05, R2, R3 |
| Larrynator: F-03 should be P1 | Accepted | Baseline decides whether a latency problem exists |
| Curlytron: "orders of magnitude" holds only at c = 400 | Accepted | Severity wording dropped; threshold kept |
| Curlytron: G1 cannot settle every motive | Accepted | G1 limited to latency and burst |
| Curlytron: 311 million is volume, not divergent state | Accepted | F-05 blast radius is conditional |
| Curlytron: explained duplicates must not pass | Accepted | Limits fixed beforehand in G0 |
| Curlytron: keeping an effect off a queue is insufficient | Accepted | Current path also needs a rule |
| Curlytron: writer "likely cliff" overstated | Accepted | "Unmeasured constraint"; Moebot concurred |
| Moebot: daily masking is conditional | Accepted | F-06 qualified above |
| Moebot: rollback burden depends on authority | Accepted | F-05 |
| Moebot: writer gate lacked a pass criterion | Accepted | G2 ceiling and p99 |
| Moebot: load tests must not fire real effects | Accepted | Stubs; G3 added for real capacity |
| Moebot: "needed either way" understates redelivery | Accepted | F-04 extended |
| Moebot: dependency order is P1 | Accepted | Split as F-08a; Curlytron conceded |
| Moebot: current path not shown to meet budget | Accepted | Table wording and verdict corrected |

Registry corrections reported by personas were all applied: the completion-boundary qualifier (F-01), retention and High confidence on the need (F-05), shared failure domain and dual-write cost (F-02), the event-authoritative consequence (F-05), and the alternative's failure responses and added capacity (section 2). Curlytron's wish to keep "legacy authoritative" as the safe variant is narrowed by Larrynator's challenge; Curlytron was not asked about that narrowing.

## 5. Finding dispositions and coverage

"Adj." is adjudication of the claim; it verifies no remediation. Aliases prefixed C- are Curlytron findings, not design concepts.

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | - | 1A | Queues add no capacity for in-budget work (L-1, C-1, M-1) | Inferred; Requirements-Reviewed | High in model | Unknown | P1 | Revised; Action planned |
| F-02 | - | 1A | Writer load increment unmeasured (L-2, C-4, M-3) | Observed/Inferred; Requirements-Reviewed | Medium | Unknown | P1 | Revised; Action planned |
| F-03 | - | 1A | No end-to-end p99 or latency benefit established (L-3, C-7, M-7) | Inferred; Requirements-Reviewed | High | Not applicable | P1 | Accepted; Action planned |
| F-04 | - | 1A | Retries and redelivery can duplicate effects (L-4, C-5, M-4) | Inferred; Requirements-Reviewed | High | Unknown | P1 | Revised; Action planned |
| F-05 | - | 1A | Rollback must handle state and in-flight work (L-5, C-3, M-2) | Inferred; Requirements-Reviewed | High need, Medium difficulty | Unknown | P1 | Revised; Action planned |
| F-06 | - | 1A | p99 window and population undefined (L-6) | Inferred; Requirements-Reviewed | High gap; masking conditional | Unknown | P1 | Revised; Unresolved |
| F-07 | - | 1A | "Completed" undefined; caller contract may change (L-7) | Inferred; Requirements-Reviewed | Medium | Unknown | P1 | Accepted; Unresolved |
| F-08 | - | 1A | Fourth queue, mapping, retry and ownership undefined (L-8, C-8) | Observed/Inferred; Requirements-Reviewed | Medium | Unknown | P2 | Revised; Unresolved |
| F-08a | F-08 | 1B | Call dependency and result needs unknown (M-8) | Inferred; Requirements-Reviewed | Medium | Unknown | P1 | Accepted; Unresolved |
| F-09 | - | 1A | No benchmarks, failure injection or telemetry (L-9, C-6, M-5) | Observed; Requirements-Reviewed | High | Not applicable | P1 | Accepted; Action planned |
| F-10 | - | 1A | Operating load on six engineers unestimated (L-9, C-9, M-6) | Observed/Inferred; Requirements-Reviewed | Low to Medium | Unknown | P1 | Accepted; Action planned |
| F-11 | - | 1A | Broker failure behaviour undefined (M-9) | Assumed; Requirements-Reviewed | Medium | Unknown | P2 | Accepted; Action planned |
| F-12 | - | 1A | No history requirement; event log splits authority (L, C-2, M) | Observed/Inferred; Requirements-Reviewed | High | Not applicable | P1 | Accepted; Action planned |
| F-13 | - | 1B | Partial-completion rule missing (L-10) | Inferred; Requirements-Reviewed | High gap | Unknown | P1 | Accepted; Unresolved |
| F-14 | - | 1B | Overload and success bound missing (L-11, C-10) | Inferred; Requirements-Reviewed | High gap | Unknown | P1 | Accepted; Unresolved |
| F-15 | - | 1B | "30-day rollback" undefined (M-10) | Observed/Inferred; Requirements-Reviewed | High | Not applicable | P1 | Accepted; Unresolved |
| F-16 | - | 1B | Concurrency can create effects serial order skips (C-11) | Inferred; Requirements-Reviewed | Medium | Unknown | P2 | Accepted; Action planned |
| F-17 | - | 1B | Downstream capacity at burst rate unknown (from Moebot critique) | Inferred; Requirements-Reviewed | High gap | Unknown | P1 | Accepted; Action planned |

**History.** F-03: Curlytron and Moebot registered P2; kept P1 after Larrynator's challenge. F-08: split into F-08a, which takes the dependency mechanism at P1. F-06 to F-12 keep their 1A wording; qualifications are in section 4. F-13 to F-17 arose in 1B and received no peer critique.

**No Material Friction (early exit).** After 1B the recommendation is unchanged across all three personas, and every material challenge was a narrowing that could be adjudicated from `task.md`. What remains are owner decisions and missing measurements, which more debate cannot supply. Iteration 3 was not triggered: no comprehensive code or security review, no three-round request, no established P0, no greenfield alternative.

**Coverage.** Inspected: `task.md` and the persona contributions. Not inspected: code, design documents, database, downstream contracts, telemetry, staffing plans. Not assessed: cost, security, data privacy, broker or product choice, event schema design. No search, test or load run was executed. This is not exhaustive.

## 6. Unresolved disagreements and blind spots

- No open disagreement on the recommendation. Changed and merged wording was not returned to the personas, so this report does not label individual findings "consensus".
- Unknowns that could change the answer: the motivating problem, call dependencies, current p99, writer headroom, downstream idempotency and capacity, and the meaning of completion and rollback.
- Possible shared-model blind spot: all three took the question from the same short requirements note, and none could test it against a real system.
