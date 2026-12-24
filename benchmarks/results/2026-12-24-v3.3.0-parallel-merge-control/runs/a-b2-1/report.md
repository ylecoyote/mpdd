# MPDD review: event sourcing plus four durable queues

## 1. Executive verdict and scope

**Do not adopt the bundle now.** Keep the three synchronous calls in place while you answer the questions in gate G1 and measure the current path (G2). This is a hold on the evidence, not proof that the design cannot work, and not proof that the current path is good enough.

The reasons:

1. **The stated budget counts completed work, so a queue cannot hide the burst.** If the 250 ms p99 applies to burst requests, every required stage has to sustain about 797 requests/second against an 800 peak. The usual load-levelling benefit mostly disappears.
2. **No stated input needs event sourcing or queues.** Event sourcing and queueing are two separate decisions, and neither has a requirement behind it here.
3. **The design adds work where there is least room.** The single database writer is already at 70% CPU at peak.
4. **Rollback and duplicate effects have no rule.** Thirty-day rollback with no exactly-once effects is a design problem, not a feature flag.
5. **Six engineers, no added headcount, no benchmarks and no queue telemetry.** Whether the team can run this is unknown.

**What would change the verdict:** a written requirement for event history (audit, temporal query, rebuild), or for work that may complete after the caller's 250 ms and must not be lost, plus measured writer headroom and an accepted rule for duplicates and rollback. These two needs are separate: the first argues for event history, the second for a queue. Neither alone justifies the whole bundle.

**Scope**

| Item | Value |
|---|---|
| Mode | A, isolated relayed workers, one continuing agent per persona |
| Personas | Larrynator, Curlytron, Moebot. None missing. Shempomatic not activated |
| Model mix | Not reported to the orchestrator; treat as possibly one family |
| Artifact | task.md, as supplied |
| Breadth and stage | Focused decision review; adoption |
| Phases | 1A, 1B, adjudication, synthesis. Iterations 2 and 3 not run |
| Evidence | Requirements-Reviewed. No code, design or runtime. No check executed |

Isolation was by separate contexts and written read restrictions, not by an enforced sandbox. Agreement between personas is not independent verification.

## 2. Prioritized action plan

No finding is P0: none is an established blocker. Adoption is held by the gates. All remediations are Proposed. Support for every finding is Requirements-Reviewed.

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
|---|---|---|---|---|
| F-13 / P1 / 1A | p99 window and population undefined | Define per-burst or daily measurement | G1; Inferred | High; raised by two, third endorsed |
| F-19 / P1 / 1B | Late, refused or failed work has no counting rule | Decide late versus refuse; cap rejections | G1, G2; Observed | High; not cross-critiqued |
| F-06 / P1 / 1A | No requirement calls for event sourcing or queues | Justify each separately, or drop it | G1; Observed | High; all three raised |
| F-08 / P1 / 1A | Call order, dependencies, response contract unspecified | Document per-call contract | G1; Observed | High for absence |
| F-18 / P1 / 1B | Current path not shown to meet SLO | Load test it first | G2; Observed | High; not cross-critiqued |
| F-01 / P1 / 1A | Backlog counts against p99; queues cannot absorb burst | Size required stages for peak, or redefine completion | G2; Inferred | High arithmetic; applicability open |
| F-02 / P1 / 1A | New writes and reads on a 70% writer | Measure CPU per request, rollback writes on | G2, G4; Inferred | Medium |
| F-03 / P1 / 1A | Redelivery and replay can repeat external effects | One operation key; per-downstream unknown-outcome rule | G4; Inferred | High that rule is needed |
| F-04 / P1 / 1A | Rollback has no rule for state or in-flight work | Define semantics; drill it | G5; Inferred | High that mechanism is needed |
| F-14 / P1 / 1A | Database write plus publish can lose or orphan work | Outbox or equivalent, counted in writer load | G4 K3; Inferred | Medium |
| F-16 / P1 / 1B | Parallel calls can remove a serial guard | Parallelize only with independent failure semantics | G4 K7; Assumed | Medium; all three raised it in 1B |
| F-17 / P1 / 1B | Partly completed synchronous operations have no owner | Record operations; assign retry and reconciliation | G4 K4, K5; Inferred | Medium; not cross-critiqued |
| F-12 / P1 / 1A | Repeat bursts and retries have no overload policy | Admission, backoff, expiry, backlog-age limit | G2 L3, G4 K10; Assumed | Medium |
| F-15 / P1 / 1A | Downstream capacity at peak unstated | Get each owner's capacity and concurrency limit | G3; Assumed | Low |
| F-05 / P1 / 1A | 140 ms sum is not the chain's p99 | Measure end to end; budget no assumed slack | G2; Inferred | High |
| F-09 / P1 / 1A | No capacity or on-call allocation for new surface | Named owners, effort ceiling, drill | G7; Inferred | Medium |
| F-10 / P1 / 1A | No queue benchmarks, fault tests or telemetry | Add telemetry and fault tests before cutover | G4, G6; Observed | High |
| F-07 / P2 / 1A | Fourth queue has no stated purpose | Name purpose and owner, or remove | G1; Observed | High |
| F-11 / P2 / 1A | Retention and replay time unknown | Size events; time a replay | G5; Inferred | Medium |

**Recommended order**

1. Answer G1. It costs meetings, not code, and can remove options outright.
2. Instrument and load-test the current path (G2, design S).
3. Only if S fails or a real decoupling need appears, try the smallest change:
   - Keep the existing database as the only state authority.
   - Run calls concurrently only where their data, preconditions and failure outcomes are all independent.
   - Give each call a deadline and bounded concurrency. Refuse overflow only if the business has allowed it.
   - Use one stable operation key, one retry rule and one dedup rule, and name who resolves unknown outcomes.
   - Add one outbox and one queue only for a call proven able to complete late.
4. Consider event sourcing only as a separate proposal with its own history requirement.

The main tradeoff of this path: if work turns out to need late completion without loss, you will add the queue later rather than now, and until then overflow is either late or refused.

## 3. Decision gates and first strike

**First strike:** get a named decision owner to answer two questions in writing: what does "completed" mean for each of the three calls, and may a request that cannot finish within 250 ms finish later, be refused, or neither? The answer decides whether a durable buffer is needed at all, at almost no cost.

The orchestrator consolidated these gates from persona checks and the validation reference. No persona reviewed the consolidated version. All are Proposed and unexecuted. At adoption stage they block. Numbers marked *provisional* are assumptions to be replaced by a decision owner.

### G1. Requirements (affects: whether any change is justified)

Method: written answers signed by a named owner. Criterion: every row answered. Value: removes options before building. On failure: stay on the current path and do not adopt.

| Row | Question | Finding |
|---|---|---|
| R1 | Meaning of "completed" per call | F-01, F-08 |
| R2 | p99 window and population: per burst, hour or day | F-13 |
| R3 | May overflow be late or refused; maximum rejection and error rate; how they count | F-19 |
| R4 | How often can the 60 s burst recur | F-12, F-13 |
| R5 | What problem needs event history; what problem needs decoupling | F-06 |
| R6 | Call order, dependencies, what the caller gets, partial success, read-after-write | F-08, F-16 |
| R7 | Purpose and owner of each of the four queues | F-07 |
| R8 | Rollback: revert the architecture within 30 days, or unwind 30 days of data; maximum rollback duration | F-04, F-11 |
| R9 | Per downstream: idempotency key support, unknown-outcome rule (retry, hold, compensate), who accepts residual duplicate or loss | F-03, F-17 |

On R2: with a steady 120 requests/second and one burst a day, burst requests are about 0.46% of the day, so a daily p99 could pass while every one of them is late. At three bursts they are about 1.39%.

### G2. Load and latency (affects: keep, reshape or replace; empirical)

Designs: **S** the current synchronous path; **C** the reshaped synchronous candidate; **Q** any queued or outbox candidate, including the bundle. Downstreams are stubs or sandboxes that reproduce measured latency and G3 limits.

Loads (*provisional* durations):

- **L1**: 120 requests/second for 10 minutes.
- **L2**: 120 rps, then 800 rps for 60 s, then 120 rps until any backlog is empty.
- **L3**: two L2 bursts, spaced by the R4 answer (*provisional* 5 minutes).

Cells: {S, C, Q} × {L1, L2, L3} = 9 cells: S-L1, S-L2, S-L3, C-L1, C-L2, C-L3, Q-L1, Q-L2, Q-L3. Run C and Q only if they are proposed. Run 5 trials per cell (*provisional*); a cell passes only if all 5 pass.

Expected outcome in every cell:

- Completed-work p99 is 250 ms or less, over the population fixed in R2. Until R2 is answered, use burst-window requests (*provisional*).
- Refused and failed requests count as misses unless R3 says otherwise. Rejection stays within the R3 cap (*provisional* zero).
- Every accepted operation reaches a recorded outcome.
- Writer CPU stays at or below 80% (*provisional* ceiling), with any rollback dual write switched on.
- The measured end-to-end p99 is reported, not the 140 ms sum. Queue hop time and oldest-message age are reported for Q.

Value: decides whether there is a latency or load problem to solve, and whether a candidate solves it. On failure: that design is not acceptable as is. A failing S is a reason to fix capacity, not automatically to adopt Q.

### G3. Downstream capacity (affects: all designs; capacity commitment)

Method: each downstream owner states sustained rate and concurrency limit, checked against a representative test where permitted. Criterion: each supports 800 requests/second for 60 s, including the planned retry volume, at latency compatible with G2 (or the R1 answer removes that call from the budget). Value: stubs cannot prove this. On failure: no design meets the completion budget for that call without changing the requirement.

### G4. Faults and correctness (affects: adopting C or Q; empirical, identity oracle)

Oracle: the load generator records each operation ID **before** submitting it. Downstream stubs record every effect independently. Each expected identity must end as completed, retained for later completion, or an explained injected permanent loss. None may be unaccounted for. Counts alone do not pass. Unexpected unavailable records are reported as a known minimum plus an unknown remainder.

| Cell | Designs | Injected condition | Expected outcome |
|---|---|---|---|
| K0 | S, C, Q | None | All complete once; proves the test is not passing by refusing work |
| K1 | Q | Consumer crash after effect, before acknowledgement | No duplicate effect, or the R9 disposition applies and is recorded |
| K2 | Q | Visibility timeout expires while consumer still works | Same as K1 |
| K3 | Q | Crash between database commit and publish | Work published later; no orphan |
| K4 | S, C, Q | Downstream times out with effect outcome unknown | Recorded as unresolved; R9 rule applied by a named owner |
| K5 | S, C, Q | Request process crashes mid-operation | Partial effects detected and resolved |
| K6 | Q | Event replay and projection rebuild | Zero new external effects |
| K7 | C, Q | Earlier call in today's order fails | No later effect fires that the current path would have prevented |
| K8 | Q | Poison message reaches dead letter | Retained, alerted, redriven without duplicate |
| K9 | Q | Rebuild or post-outage catch-up during 120 rps live load | Live and legacy paths stay within G2 limits |
| K10 | C, Q | One downstream slows during an L2 burst | Retries and backlog stay bounded; R3 overload policy holds |

The base list is 19 design-cell combinations: S has 3 (K0, K4, K5), C has 5 (K0, K4, K5, K7, K10) and Q has 11 (K0 to K10). If C gains an outbox or queue, treat it as Q and run all 11. Run 30 trials per combination (*provisional*); pass only if all 30 pass. A pass means zero observed failures in this matrix, not that failure is impossible.

S results establish the baseline and expose existing gaps (F-17).

### G5. Rollback and retention (affects: adopting any design with new state)

Method: define rollback per R8, then drill it with in-flight, dead-lettered and already-effected items, using the G4 oracle. Time a replay or rebuild at the projected 30-day volume (about 311 million requests if 120 rps holds all day, times the measured events per request). Criterion: the old path serves correct current state, every identity is accounted for, no effect repeats outside R9, and duration is within the R8 maximum. Test a rollback point at the end of the window. On failure: no adoption.

### G6. Observability (affects: cutover)

Method: inject each G4 condition and check that it is visible. Criterion: queue depth, oldest-message age, redeliveries, dead letters, unresolved outcomes and writer CPU are measured, each injected fault raises an alert to a named responder, and rollback triggers have agreed thresholds. On failure: no cutover.

### G7. Team capacity (affects: production adoption)

Criterion: named owners for brokers, outbox, event schema versioning, replay, reconciliation and rollback; primary and backup on-call; a build and recovery effort range within a ceiling declared in advance; a completed recovery drill with measured effort; no unassigned step. Current state: **ownership not proposed with names; operational feasibility unknown.** On failure: do not adopt.

### Later hardening

None identified that is non-blocking.

## 4. Evidence, mechanisms and adjudications

The orchestrator re-read every input behind the verdict at adjudication (task.md lines 3 and 7 to 15).

### Burst arithmetic (F-01)

Assumptions: the budget applies to burst requests; each stage is first-in-first-out with constant service rate μ below 800; the queue is empty when the burst starts; service time itself is ignored.

- A request arriving at time t waits (800 − μ) × t / μ.
- The 99th-percentile arrival is at t = 59.4 s. Keeping that wait at or under 0.25 s needs μ ≥ 800 × 59.4 / 59.65 ≈ 796.6 requests/second. This is necessary, not sufficient.
- At μ = 700, the backlog after 60 s is 6,000, the last arrival waits about 8.6 s, and draining takes about 10 s more while 120 rps keeps arriving.

The bound applies to the synchronous path too, unless it refuses work. It does not show the bundle is slower; it shows that queueing does not buy the headroom. It does not apply to work that is allowed to complete late.

### Latency composition (F-05)

The 35, 45 and 60 ms figures are each a separate p99. Their 140 ms sum is not the chain's p99: from these alone, one can say only that the sum exceeds 140 ms at most 3% of the time. The remaining 110 ms is therefore not a proven allowance, and queue hops must come out of it.

### Writer (F-02, F-14)

If CPU is linear in this traffic and "peak" means the 800 rps burst, total writer CPU per request can grow at most about 1.43 times before 100%, or 1.14 times under an assumed 80% ceiling. Event appends, projection writes and reads, outbox rows, dedup records, rollback dual writes and rebuilds may all land there. Moving events to a second store relieves it but creates a cross-store consistency problem and another system to run.

### Effects and rollback (F-03, F-04, F-17)

A consumer that performs an effect and fails before acknowledging will see the message again. A replay can fire effects again unless dispatch is separated from replay. A downstream that honours no key cannot be made once-only from your side; reconciliation detects and repairs afterwards. Rolling back with work still queued means draining it (which needs the possibly broken consumers) or abandoning it. An event log beside legacy tables kept for rollback gives two sources of truth. The current path has its own version of this gap when a call times out or the process dies.

### Alternatives and principle assessment

| | Bundle | Reshaped synchronous baseline |
|---|---|---|
| First principles | No stated need requires event history; queues add tolerance, not capacity | Limits contain overload; they do not add capacity |
| Single responsibility | State and completion spread across log, queues, projections, legacy tables | Accepting service owns operation; existing writer owns state |
| Single definition | Several representations of the same facts; risk of four retry rules | One key, retry and dedup rule; existing code not inspected |
| Ruling | Not adopted on current inputs | Revised: first candidate to measure, not verified |

### Challenges and outcomes

| Challenge | Outcome | Effect on recommendation |
|---|---|---|
| Capacity figure of 798.5 rps used an unproven 110 ms allowance | Accepted | Use 796.6 rps |
| Suggested P0 ratings lacked established failure | Accepted | All P1 or P2, held by gates |
| Parallel calls can fire effects a failed earlier call prevented | Accepted | Concurrency made conditional; F-16 |
| Refusing overflow meets latency by dropping work | Accepted | Business decision required; F-19 |
| A daily p99 hides the burst only if bursts are rare | Accepted | F-13 narrowed |
| Concurrency does not raise downstream request rate | Accepted | F-15 narrowed |
| Testing one queue hop can pass while the pipeline fails | Accepted | G2 runs the whole path |
| The 1.43 limit is on total CPU, and a second store moves the problem | Accepted | Wording corrected |
| Keeping legacy state current costs writer headroom for 30 days | Accepted | G2 runs with rollback writes on |
| Overload also applies to the current path | Accepted | G2 and G4 test it |
| Once-only effects cannot be promised without downstream support | Accepted | F-03 restated per downstream |
| "Keep synchronous" is not proof it meets the SLO | Accepted | F-18; S is tested first |

**Preserved position (Curlytron):** if work may be late but must never be refused or lost, that is the strongest case for a durable queue, and the synchronous path does not win by default. This report agrees, with one condition: that work needs its own completion target, because late work still misses a 250 ms completed-work p99.

## 5. Finding dispositions and coverage

Columns follow the registry. Basis / support: RR means Requirements-Reviewed. Status is adjudication / disposition. Reachability "N/A" means not applicable.

| id | parent_id | originating_round | mechanism (aliases) | evidence_state | confidence | reachability | priority | status |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | Backlog is latency under completed-work p99 (L-1, CU-1, M-A) | Inferred / RR | High arithmetic | Unknown | P1 | Accepted / Action planned |
| F-02 | - | 1A | Added load on single writer (L-2, CU-4, M-B) | Inferred / RR | Medium | Unknown | P1 | Accepted / Action planned |
| F-03 | - | 1A | Redelivery and replay repeat effects (L-3, CU-3, M-D) | Inferred / RR | High on need | Unknown | P1 | Revised / Action planned |
| F-04 | - | 1A | Rollback lacks state and in-flight rules (L-3, CU-3, M-C) | Inferred / RR | High on need | Unknown | P1 | Accepted / Action planned |
| F-05 | - | 1A | Marginal p99s do not compose (L-4, M-H, CU-2) | Inferred / RR | High | N/A | P1 | Accepted / Action planned |
| F-06 | - | 1A | No requirement for either mechanism (L-5, M-G, CU) | Observed / RR | High | N/A | P1 | Accepted / Action planned |
| F-07 | - | 1A | Fourth queue unexplained (L-6, CU-6, M-I) | Observed / RR | High | N/A | P2 | Accepted / Action planned |
| F-08 | - | 1A | Call semantics unspecified (L-7, CU-9, CU-11, M-I) | Observed / RR | High | Unknown | P1 | Accepted / Action planned |
| F-09 | - | 1A | No team capacity allocation (L-8, CU-8, M-E) | Inferred / RR | Medium | Unknown | P1 | Accepted / Unresolved |
| F-10 | - | 1A | No benchmarks, fault tests, telemetry (L-9, CU-7, M-F) | Observed, consequence Inferred / RR | High | N/A | P1 | Accepted / Action planned |
| F-11 | - | 1A | Retention and replay duration unknown (L-10, M-C) | Inferred / RR | Medium | Unknown | P2 | Accepted / Action planned |
| F-12 | - | 1A | No overload or repeat-burst policy (L-11, M-K) | Assumed / RR | Medium | Unknown | P1 | Accepted / Action planned |
| F-13 | - | 1A | p99 window undefined (CU-5, M-L) | Inferred / RR | High | N/A | P1 | Revised / Action planned |
| F-14 | - | 1A | Database and queue dual write (M-J) | Inferred / RR | Medium | Unknown | P1 | Accepted / Action planned |
| F-15 | - | 1A | Downstream peak capacity unstated (CU-10) | Assumed / RR | Low | Unknown | P1 | Revised / Action planned |
| F-16 | F-08 | 1B | Concurrency removes serial guard (CU-12, M-O) | Assumed / RR | Medium | Unknown | P1 | Accepted / Action planned |
| F-17 | F-03 | 1B | Partial synchronous operations unowned (L-12) | Inferred / RR | Medium | Unknown | P1 | Accepted / Action planned |
| F-18 | - | 1B | Current path unproven at peak (L-13) | Observed / RR | High | Unknown | P1 | Accepted / Action planned |
| F-19 | - | 1B | No late, refusal or failure accounting (CU-13, M-N) | Observed, consequence Inferred / RR | High | Unknown | P1 | Accepted / Action planned |

"Accepted" means the claim stands after its inputs were re-read; it does not mean a failure was demonstrated.

**History**

- F-01: the 798.5 rps variant was replaced by 796.6. Extra queue hops also spend latency budget.
- F-02: includes projection reads, dedup records, rollback dual writes, rebuild and catch-up contention, and stalling of the legacy path.
- F-03: restated from "applied logically once" to a rule per downstream for unknown outcomes. Includes visibility-timeout redelivery and replay that must not call externals.
- F-04: dual write adds writer load; event log plus legacy tables are two authorities.
- F-09: includes versioning of long-lived event shapes.
- F-12: applies to the current path too.
- F-13: a daily p99 can hide the burst only when bursts are rare (about two a day or fewer at these inputs).
- F-15: running the same calls concurrently does not raise request rate; extra load needs retries, lost short-circuiting or concurrency limits.
- Priority: suggested P0s for F-01, F-03, F-04 and F-10, and P0 gate labels on F-02, were set to P1.

**Coverage**

- Inspected: every line of task.md.
- Not available: code, architecture or design document, the current call implementation, database schema, traces, downstream contracts, cost data.
- Not done: any search of a codebase, load test, fault injection, cost estimate or external research.
- This is a focused review, not an exhaustive one.

## 6. Unresolved disagreements and remaining blind spots

No ruling is contested. The personas were not asked about the final wording or the consolidated gates, and F-16 to F-19 were raised in the critique round without a further critique, so none of this is labelled consensus.

Blind spots that could change the decision:

- What the three calls do, and whether their effects are reversible.
- Why the change was proposed. A real motive such as an outage or audit obligation is not in the inputs.
- Current latency, error rate and incident history.
- Whether the 70% CPU was measured at the 800 rps burst, and whether the 120 rps average includes it.
- Financial cost of running brokers and an event store.
- All three personas reached the same direction and may share a model family and its habits.
