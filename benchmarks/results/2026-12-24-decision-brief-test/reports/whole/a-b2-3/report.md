# Event sourcing and four durable queues: decision review

## Part 1: Decision brief

### Recommendation

**Do not adopt event sourcing plus four durable queues now.** Keep the three synchronous calls, settle what must finish within 250 ms, and measure the current path. Look again at one queue, for one call only and without event sourcing, if that call is confirmed to be allowed to finish late or a specific need for it to survive a crash is named.

This means the change has not been justified or shown to work. It does not show that it cannot work, or that the current system is good enough.

### Why

1. **No stated problem calls for it.** The requirements report no missed latency target, outage, need for history or audit, or coupling complaint. Event sourcing and queuing are two separate decisions bundled together, and nothing explains why three calls need four queues.
2. **Queues do not by themselves get work done on time.** The 250 ms budget (99th percentile, for completed work) includes time spent waiting in a queue. If the whole burst of 800 requests per second for 60 seconds is judged against it, every required stage must process nearly 800 per second. At an illustrative 600 per second, 12,000 requests would be waiting when the burst ends, and the last would wait about 20 seconds. This is a calculation on a simplified model, not a measurement. Queues can still absorb the slowest 1% and work that is allowed to finish late.
3. **External actions can be repeated.** Exactly-once effects are unavailable. A redelivered message, a replay or a switch back to the old path can perform an action twice. It is unknown whether the three downstream services can detect duplicates.
4. **The 30-day rollback has no design.** The old path may be unable to read new-only state, unfinished items have no owner, and both paths could send the same action. Waiting for queues to drain fails if the consumer is the broken part.
5. **The database and the team have no demonstrated spare capacity.** The single-writer database is at 70% CPU at peak, and the added writes are unmeasured. Six engineers with no new headcount have no time allocated for queue operations, on-call, reconciliation or recovery practice.
6. **Nothing has been measured for the new design.** There are no queue benchmarks, failure tests or queue monitoring.

### What to do

Items 1 to 3 come before settling on the synchronous path. Items 4 to 6 also block adopting any queue.

1. **First: get written answers from whoever owns the product requirement.**
   - What problem is being solved?
   - Which of the three actions must finish within 250 ms, and do callers need their results in the response?
   - Over what time window is the 99th percentile measured, and how often do bursts occur?
   - What share of requests may be rejected or fail? Without this, a system can "meet" 250 ms by turning work away.
   - Do the calls depend on each other, on order, or on all succeeding? Must a caller read its own write immediately?
   - What must a rollback restore? Are there data deletion or retention rules?

   If all three actions must finish within 250 ms, the case for queuing them largely falls.
2. **For each downstream service, establish whether a retry is safe.** Confirm duplicate protection or a way to look up the outcome. Where neither exists, name a manual reconciliation procedure and owner, and do not retry automatically. Do this before tightening timeouts, because a timeout does not cancel the remote action.
3. **Measure the current path, then the improved synchronous path.** Test 120 requests per second and the 60-second burst of 800. Record end-to-end 99th percentile, accepted, rejected and completed requests, database CPU and what each downstream can sustain. Candidate improvements, all untested: per-call deadlines, a cap on concurrent work with explicit rejection (only if rejection is acceptable), and parallel calls only where one call's action does not depend on another succeeding.
4. **Only if item 1 confirms a need for late completion or crash survival: trial one queue for that call.** Record the intent to send in the same database transaction as the existing write, and have a single relay send it. Test the burst, crashes between steps, bad messages, a stopped consumer and a full queue.
5. **Before adopting it, rehearse rollback with work in flight,** including with a broken consumer. Name who triggers it, and make sure only one path can send each action.
6. **Before adopting it, allocate named engineer time** for build, primary and backup on-call, reconciliation and recovery practice.

Three lower-priority items are left to the record: the unexplained fourth queue, the unknown replay volume over the rollback window, and data retention rules.

### What would change this

The recommendation on the full design would weaken if all of the following were shown:

- a stated requirement that needs event history, and one that allows or needs deferred work;
- a measured failure of the current path with a cause the new design addresses;
- enough consumer and database capacity under the burst, including the added writes;
- safe handling of duplicates, and a successful 30-day rollback rehearsal;
- committed team capacity.

These are necessary, not sufficient. In the other direction, if the current or improved synchronous path fails under the burst, "keep it" is not an answer and the cause must be found. If it fails only because one downstream is slow and that action may finish late, the single-queue trial becomes the leading candidate.

### How far to trust it

Only the one-page requirements statement was reviewed. No code, design document or monitoring data was supplied, nothing was run, and no outside sources were consulted. Three separate review passes, which probably share one underlying model, agreed on rejecting the full design for now, measuring the synchronous path first and treating a single queue as conditional. Their agreement is not independent confirmation. One argued that the staffing burden depends on how many queues are chosen; that does not show the capacity exists. The test plan below was assembled afterwards and nobody else reviewed it.

The record below holds the findings, test plan and reasoning.

---

## Part 2: Review record

### 1. Verdict and scope

- **Verdict:** A-0 (event sourcing plus four queues) not adopted; A-1 (synchronous calls, measured and contained) selected as the baseline to test; A-2 (one outbox, one queue, one late-tolerant call) conditional, not selected. Requirements-Reviewed; Design Selected / Implementation Unverified.
- **Mode:** A, isolated workers, outputs relayed. Strategy anchoring, adoption stage, focused breadth.
- **Roster:** Larrynator, Curlytron, Moebot, all received in 1A and 1B. Shempomatic not active (adopt-or-not question on a given proposal; no greenfield exploration requested). None missing.
- **Model mix:** worker model identity not reported; treated as one shared family.
- **Artifact:** `task.md` as supplied (no version identifier).
- **Phases:** 1A, 1B, adjudication and lock ran. 1C skipped (no Shempomatic). Phase 2 skipped (No Material Friction). Phase 3 not triggered (not a code or security review, no exhaustive request, no P0, no greenfield alternative).
- **Anchors:** `task.md:3` and `task.md:7-15` re-read at adjudication. Findings resting on absence or assumption (notably F-15, F-16) have no line that establishes their mechanism.
- **Excluded:** code, design documents, telemetry, external precedent. No searches or execution.

### 2. Prioritized action plan

All support is Requirements-Reviewed. All fixes and checks are Proposed and unexecuted. No P0. "Consensus" is not claimed for any finding, because not every persona was asked about each final wording. Adj = adjudication.

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P1 / 1A | Queue wait counts against 250 ms during burst | Provision required stages; agree rejection limit | G3, G4; Inferred; Revised | High arithmetic, medium applicability |
| F-02 / P1 / 1A | Redelivery, replay or retries repeat external effects | Operation identity; downstream idempotency or reconciliation | G2, G3, G4; Inferred; Accepted | High |
| F-03 / P1 / 1A | Thirty-day rollback has no mechanism | Keep current state authoritative; explicit sender transfer | G5; Inferred; Revised | High that obligation exists |
| F-04 / P1 / 1A | Added writes may exhaust single-writer headroom | Measure CPU with added writes at burst | G3, G4; Inferred; Revised | Medium |
| F-05 / P1 / 1A | No requirement necessitates event sourcing or queues | Require a named requirement per mechanism | G1; Observed absence; Accepted | High |
| F-06 / P1 / 1A | Current end-to-end p99 and burst survival unknown | Instrument and load test | G3; Inferred; Accepted | High |
| F-07 / P1 / 1A | Undefined p99 window can change verdict | Fix window before testing | G1; Inferred; Revised | High |
| F-08 / P1 / 1A | No allocated build or operating capacity | Allocate named engineers and on-call | G6; Inferred; Accepted | Medium; Curlytron challenge rejected |
| F-09 / P1 / 1A | No benchmarks, failure injection or queue telemetry | Instrument, then run matrices | G3, G4; Observed; Accepted | High |
| F-10 / P1 / 1A | Deferral may change contract, ordering, consistency | Decide contract and dependencies first | G1; mixed Inferred/Assumed; Accepted | Medium; Larrynator originally P2, Low |
| F-13 / P1 / 1A | Poison, retries, outage, quota lack limits and owner | Set limits, backpressure, dead-letter path, owner | G4; Assumed; Revised | Medium |
| F-14 / P1 / 1A | Unversioned events or rows can break replay, rollback | Versioning rules; old code reads new data | G4, G5; Inferred; Revised | Medium |
| F-15 / P1 / 1A | Loss between database commit and publish | Transactional outbox; record identities before acknowledging | G4; Assumed; Pending | Medium; not challenged |
| F-17 / P1 / 1B | Rejected or failed work can make p99 pass vacuously | Define denominator, rejection and failure limit | G1, G3; Inferred; Accepted | High Larrynator, medium Curlytron |
| F-18 / P1 / 1B | Deadlines create unknown outcomes; retries duplicate | Per-downstream retry rule before tightening deadlines | G2, G3; Inferred; Accepted | High mechanism, reachability unknown |
| F-19 / P1 / 1B | Drain-only rollback fails with broken consumer | Trigger, owner, drain-independent disposal procedure | G5; Inferred; Accepted | Medium |
| F-11 / P2 / 1A | Fourth queue's role and owner unknown | Justify or remove each queue | G1; Observed absence; Accepted | High |
| F-12 / P2 / 1A | Retention and replay volume unknown | Decide retention need; measure replay if required | G1, G4; Inferred; Revised | Low |
| F-16 / P2 / 1A | Append-only log may conflict with data duties | State data classes and retention policy | G1; Assumed; Pending | Low |

### 3. Decision gates and first strike

**First strike:** obtain the G1 answers. It is the cheapest step and can end the queue case before anything is built.

The orchestrator wrote these gates from persona checks and the validation reference; **the consolidated plan had no persona review.** All are Proposed. G1, G2 and G3 block settling on A-1. G1 to G6 block adopting A-2 or A-0. Trial counts, the steady-cell duration and the success control are Assumed / Provisional.

**Identity oracle (G3, G4, G5).** Give every offered request an identity recorded by the load generator before submission. Classify each as completed, explicitly rejected, failed with known outcome, retained pending with a named owner, or explained injected loss. None may be unaccounted for. Match downstream effects to identities to count duplicates. Report unexpected unavailable records as a known minimum plus an unknown remainder.

**G1. Requirement decision (requirement gate; kill switch).**
- Decision and mechanism: whether any asynchrony or event history is warranted (F-05, F-07, F-10, F-11, F-12, F-16, F-17).
- Method: written decision by a named product authority (not yet named).
- Accept when answered: the problem; which effects may finish late or must survive a crash; response contract, ordering, dependency, all-or-nothing and read-after-write needs; p99 window and burst frequency; what counts as completed, the denominator, and maximum rejected plus failed share; what rollback restores; data and retention rules; the role and owner of each proposed queue.
- On failure: stay on the current path. If all effects must complete within 250 ms and no other requirement justifies a queue, skip G4 and G5.
- Value: highest; decides which other gates are needed.

**G2. Downstream retry safety (artifact and requirement).**
- Mechanism: F-02, F-18.
- Method: for each of the three downstreams, inspect its interface for idempotency keys or status lookup, and map call dependencies.
- Accept: each has one of those, or a named reconciliation procedure and owner with automatic retry disabled; one deadline, retry and identity policy covers all three; only calls with independent effects are parallelised.
- On failure: no new deadlines with retries, no parallelisation of that call, no redelivery-based delivery of it.

**G3. Synchronous baseline (empirical).** Six cells, three trials each, 18 trials.

| Cell | Path | Load | Fault | Expected outcome |
| --- | --- | --- | --- | --- |
| B1 | Current | 120 rps, 10 min | None | R1, with nothing rejected (success control) |
| B2 | Current | 800 rps, 60 s | None | Measurement of current behaviour against R1 |
| B3 | Contained | 800 rps, 60 s | None | R1 |
| B4a | Contained | 800 rps, 60 s | First downstream times out after performing effect | R2 |
| B4b | Contained | 800 rps, 60 s | Second downstream, same | R2 |
| B4c | Contained | 800 rps, 60 s | Third downstream, same | R2 |

- R1: completed-work p99 ≤ 250 ms over the G1 window and also reported over the burst's 48,000 requests; rejected plus failed share within the G1 limit; no unaccounted identity; no duplicate effect observed. All three trials must pass.
- R2: no unaccounted identity; no duplicate effect observed; every ambiguous outcome reaches the G2 lookup or reconciliation owner; latency and rejection reported.
- Also record writer CPU, per-downstream sustainable rate and end-to-end errors (F-04, F-06, F-09).
- On failure: A-1 is not accepted; diagnose the cause before choosing a structural change.

**G4. Asynchronous candidate (empirical; only if G1 warrants).** Three trials per cell. Q1 to Q11 give 33 trials; A-0 adds Q12 and Q13 for 39.

| Cell | Case | Expected outcome |
| --- | --- | --- |
| Q1 | 800 rps, 60 s, healthy | R1 from G3, including queue wait in completion |
| Q2 | Consumer crashes after effect, before acknowledgment | No duplicate effect, or detected and reconciled by the named owner |
| Q3 | Failure between database commit and publish | Every recorded intent is eventually sent or reported; none lost silently |
| Q4 | Consumer stopped during burst, then restarted | Work retained and completed; lag alert fires; lateness counted |
| Q5 | Poison message | Isolated to a bounded dead-letter path; unrelated work proceeds |
| Q6 | Downstream slow or timing out, with retries | Retries bounded; backpressure applies; no unreconciled duplicate |
| Q7 | Queue disk or quota exhausted | New work explicitly refused; accepted work retained; owner alerted |
| Q8 | Consumer outage longer than queue retention | Intents remain recoverable from an authoritative record or are reported |
| Q9 | Second burst before backlog drains | Backlog stays within an agreed bound; lateness and refusals counted |
| Q10 | Relay and consumer restart or rebalance | No unaccounted identity or unreconciled duplicate |
| Q11 | Hot partition, or skewed load if unpartitioned | Effect on completed-work p99 within R1 |
| Q12 | A-0 only: projection replay and rebuild | No external effect fired; duration and writer load within agreed limits |
| Q13 | A-0 only: replay across event schema versions | Old and new events read correctly |

- Common pass rule: each cell's outcome in all three trials, the identity oracle satisfied, and writer CPU within an agreed ceiling with all added writes (ceiling open).
- Open thresholds: backlog bound, replay duration, writer ceiling.
- On failure: do not adopt the candidate.

**G5. Rollback drill (empirical and requirement).** Four cells, three trials each, 12 trials.

| Cell | Case | Expected outcome |
| --- | --- | --- |
| R-1 | Healthy consumer, work in flight | Drain or transfer completes; one sender per effect |
| R-2 | Consumer broken, poisoned or far behind | Consumer stopped; pending and ambiguous items disposed by identity without draining |
| R-3 | Old code reads data and unsent rows written by new code | Correct reads, no silent skip |
| R-4 | Cutover and rollback race between relay and direct path | Fencing prevents both from sending |

- Accept: all cells pass the identity oracle; a rollback trigger and decision owner are named; the procedure is usable through day 30. A-0 must also show the reverse state path for new-only writes.
- On failure: do not cut over. (F-03, F-14, F-19.)

**G6. Capacity and ownership (operational).**
- Mechanism: F-08.
- Accept: explicit allocation from the six engineers; primary and backup on-call; build and recovery effort within a ceiling declared beforehand; one completed recovery drill; no unassigned reconciliation or recovery step.
- Until then: ownership proposed; operational feasibility unknown.
- On failure: do not adopt.

**Later hardening:** remove any direct fallback path at the end of the rollback window, under a named owner (none yet).

### 4. Evidence, mechanisms and adjudications

#### Detail behind decisive findings

- **F-01** (`task.md:8-9`). Fluid FIFO model, empty start, constant rates: wait = (800 − μ)·t/μ, where μ is completion capacity in rps. The slowest 1% of the burst arrive after t = 59.4 s, so meeting 250 ms needs μ of about 797 rps even with zero service time. This is a best-case necessary bound, not an acceptance threshold. At μ = 780 the wait passes 250 ms at t ≈ 9.75 s; at μ = 600 the backlog reaches 12,000, the last arrival waits 20 s and drain takes about 25 s more at 120 rps. Conditional on p99 over the burst population and completion including all effects. Exceptions: up to 480 of 48,000 (1%) may exceed the budget, and late-tolerant work. Enqueue latency and error rate can look healthy while completed work lags, with no telemetry to show it.
- **F-02** (`task.md:14`). A crash after an effect and before acknowledgment repeats it; replay can re-fire effects; today's synchronous retries may already carry this hazard.
- **F-03** (`task.md:13`). Old code may not read new-only state or tolerate new writes; in-flight items lack an owner; switching back can execute twice. Manual reconciliation falls on the same six engineers.
- **F-04** (`task.md:11`). It is unknown whether the 70% peak is the 800 rps burst, whether events or projections share this database, and the added cost. Narrowed to paths that depend on the writer. Headroom is Unknown: linear-CPU multipliers (1.43× total, or 43% added) were dropped as thresholds. Lock waits, log flush or connections could limit first.
- **F-06** (`task.md:10`). Marginal p99s do not compose into an end-to-end p99. By the union bound, the maximum of the three is ≤ 60 ms, and the sum ≤ 140 ms, each for at least 97% of requests; neither is an end-to-end p99. Topology and local and database time are unstated.
- **F-07.** If 120 rps is a daily average, one burst is about 0.46% of requests and can miss entirely while daily p99 passes, only if other misses stay under about 0.54% of all requests. Over one hour it is about 11%.
- **F-12.** 120 rps as a long-run average gives about 311 million requests in 30 days. These are requests, not events, and the rollback window is not a retention duty. Do not size from it.
- **F-13.** A partition stall depends on an ordering requirement that no input states.
- **F-14.** Applies fully to A-0; for A-2 only to unsent rows, a small window if rows drain promptly.

#### Proposal assessments, then rulings

**A-0: event sourcing plus four queues.**
- First Principles: no stated requirement needs replayable state or deferred execution; neither removes duplicate effects, downstream latency or writer load.
- SRP: state and completion authority can split across database, log, projections and queues.
- DRY: completion, retry and deduplication rules risk restatement per consumer and in rollback (inferred; no code).
- **Ruling:** not adopted on current evidence.

**A-1: keep synchronous calls, measure, contain.**
- First Principles: targets the latency budget and overload, not crash durability or downstream decoupling.
- SRP: the request path owns completion; the database keeps state.
- DRY: one deadline, retry and idempotency policy for the three calls; a downstream check is justified trust-boundary redundancy.
- **Ruling:** selected as the baseline to measure, not proven adequate. Conditions: rejection limit (F-17), per-downstream retry safety (F-18), parallelise only independent effects.

**A-2: one outbox and one queue for one late-tolerant call.**
- First Principles: justified only by a confirmed late-completion requirement or named durability need; removes no duplicates and adds no capacity.
- SRP: database keeps state authority, the relay is sole sender, a named owner reconciles effect outcomes.
- DRY: one effect definition and idempotency key for relay and direct fallback. The fallback is a second delivery path to remove after the rollback window.
- **Ruling:** conditional, not selected.
- **Obligation if used:** temporary second delivery path kept for rollback; owner unassigned; removal condition is the end of the rollback window.

#### Challenges

| # | Challenge | Ruling | Effect |
| --- | --- | --- | --- |
| 1 | Larrynator: stopping consumer and resuming direct call is unsafe | Accepted | Require drain or transfer and fencing (A-2, F-03) |
| 2 | Larrynator: concurrency needs independent effects, not only latency | Accepted | Condition on A-1 |
| 3 | Larrynator, Curlytron: rejection can make p99 pass vacuously | Accepted | F-17 registered |
| 4 | Larrynator: 311 million is requests; rollback is not retention | Accepted | F-12 revised |
| 5 | Curlytron: admission control can bound backlog | Revised | Becomes refused work; needs agreed limit; F-01 unchanged |
| 6 | Curlytron: separate event store moves risk; saturation scope narrower | Accepted | F-04 narrowed |
| 7 | Curlytron: authoritative current-state write removes reverse-state work | Revised | True of A-2 only |
| 8 | Curlytron: without event sourcing, compatibility window shrinks | Revised | F-14 scoped by option |
| 9 | Curlytron: partition stall assumes unrequired ordering | Accepted | F-13 revised |
| 10 | Curlytron: operating burden follows from topology | Rejected | Capacity still unallocated; topology must justify itself |
| 11 | Curlytron, Moebot: deadlines create unknown outcomes, duplicates | Accepted | F-18 registered |
| 12 | Curlytron: requirement decision first, as kill switch | Accepted | Gate order |
| 13 | Moebot: 797 rps is not an acceptance threshold | Accepted | F-01 revised |
| 14 | Moebot: writer multiplier assumes linear CPU, 100% saturation | Accepted | Threshold dropped |
| 15 | Moebot: daily-window miss depends on other misses | Accepted | F-07 revised |
| 16 | Moebot: drain-based rollback fails with broken consumer | Accepted | F-19 registered |
| 17 | Moebot: ordering finding rated too low at P2 | Accepted | F-10 stays P1; ordering support stays Assumed |

**Materiality lock:** No Material Friction. All three personas gave the same ruling on A-0, A-1 and A-2, every decisive challenge is ruled, and what remains needs decisions and measurements. No challenge arose after the lock.

### 5. Finding dispositions and coverage

Parents: F-18 is a child of F-02; F-19 of F-03. No findings were merged, split or dropped.

| ID | Origin aliases | Disposition | History |
| --- | --- | --- | --- |
| F-01 | L1, CUR-1, M-1 | Action planned | 1B: conditions restored; bound reclassified as necessary only |
| F-02 | L2a-b, CUR-6, M-3 | Action planned | 1B: existing retry hazard added |
| F-03 | L2c-d, CUR-2, M-3 | Action planned | 1B: remedy moved to A-2; sender transfer required |
| F-04 | L3, CUR-5, M-2 | Action planned | 1B: narrowed; thresholds dropped |
| F-05 | L4, CUR-4, M-4 | Action planned | Unchanged |
| F-06 | L5, CUR-3, M-7 | Action planned | 1B: union bounds retained |
| F-07 | L6, CUR-1 | Action planned | 1B: condition on other misses added |
| F-08 | L7, CUR-7, M-5 | Action planned | 1B: challenge rejected |
| F-09 | L8, CUR-10, M-6 | Action planned | Unchanged |
| F-10 | L9, CUR-9, M-8 | Action planned | 1B: basis recorded as mixed |
| F-11 | L4, CUR-8, M-13 | Action planned | Unchanged |
| F-12 | CUR-11 | Unresolved | 1B: revised; not for sizing |
| F-13 | M-9 | Action planned | 1B: ordering made conditional |
| F-14 | M-10 | Action planned | 1B: scoped by option |
| F-15 | M-11 | Action planned | Adjudication pending |
| F-16 | M-12 | Unresolved | Adjudication pending; awaits data policy |
| F-17 | L10, CUR-12 | Action planned | Added 1B |
| F-18 | CUR-13, Moebot challenge 5 | Action planned | Added 1B |
| F-19 | M-14 | Action planned | Added 1B |

"Action planned" is a recommendation; nothing was implemented and no risk was accepted by anyone.

**Coverage:** inspected `task.md` in full. Not inspected: code, architecture, queue products, downstream interfaces, database profile, team workload, cost. No searches, commands against a system, or tests.

### 6. Unresolved disagreements and blind spots

- **Recommendation:** no unresolved dissent. The staffing disagreement is challenge 10.
- **Cross-critique limit:** F-17, F-18 and F-19 were not all cross-critiqued by every persona.
- **Unknown:** whether any problem exists to solve; current behaviour under burst; whether 70% CPU was measured at 800 rps; downstream capacity and duplicate protection; call dependencies. Cost was not assessed.
- **Shared-family limitation:** the three lenses may share the same omissions.
