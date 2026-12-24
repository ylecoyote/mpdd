# Event sourcing plus four queues: adoption review

## 1. Executive verdict and scope

**Do not adopt the proposed design now.** Keep the three synchronous calls while the requirement is stated and the current path is measured. Treat event sourcing and queues as two separate decisions.

This means "not justified on the supplied inputs". It does not mean the design is infeasible, and it does not mean the current path meets the 250 ms budget. Both are unknown.

- **Main tradeoff:** whatever failure coupling or loss exposure the synchronous path has today remains. `task.md` states no such failure.
- **Mode:** Mode A, relayed isolated workers. Active: Larrynator, Curlytron, Moebot. Shempomatic was not activated. No required contribution is missing.
- **Independence limits:** the main session created and continued the workers. The orchestrator saw only their files and did not verify the isolation boundary. Model family was not verified; assume all workers share one and its blind spots.
- **Artifact:** `task.md` as supplied. Strategy mode, focused breadth, adoption stage.
- **Evidence scope:** Requirements-Reviewed, implementation unverified. No code, telemetry, benchmark or test was inspected or run.

Why:

1. No stated requirement or failure calls for either mechanism (F-02).
2. Under a p99 measured over the burst, a queue cannot defer work: each limiting stage needs about 789 to 797 completions/s for an 800/s burst (F-01).
3. Writer headroom, duplicate-effect safety and 30-day rollback are all unestablished (F-03, F-05, F-06).
4. There is no queue operating evidence and no added headcount (F-07, F-09).

## 2. Prioritized action plan

All actions are Proposed. No finding is P0: none is an established blocker. Adoption is held by the gates in section 3.

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-02 / P1 / 1A | No stated need for either mechanism | Name the problem first (G1) | Observed absence; Requirements-Reviewed | Medium-High; no dissent |
| F-01 / P1 / 1A | Burst-window p99 leaves almost no deferral | Fix p99 window; measure capacity (G1, G3) | Inferred; revised | High within model |
| F-03 / P1 / 1A | Added writes may saturate the single writer | Measure write set under burst (G3) | CPU Observed; effect Inferred | Medium; reachability unknown |
| F-05 / P1 / 1A | Redelivery or replay can repeat effects | Confirm keys or lookup; block blind retry | Inferred; revised (G2, G4) | Medium-High |
| F-06 / P1 / 1A | Thirty-day rollback has no design | Design, then rehearse with work in flight | Inferred; revised (G4) | Medium; P0 suggestion withdrawn |
| F-12 / P1 / 1B | State commit and publish may not be atomic | Specify publication path; outbox if needed | Inferred (G4) | Medium; others not asked |
| F-04 / P1 / 1A | Marginal p99s do not give end-to-end p99 | Measure the joint distribution (G3) | Inferred; revised | High |
| F-07 / P1 / 1A | No benchmarks, failure injection or telemetry | Build evidence before adoption (G3 to G5) | Observed | High; no dissent |
| F-09 / P1 / 1A | Six engineers' operating capacity is unknown | Commit owners; run recovery drill (G5) | Inferred | Medium |
| F-08 / P2 / 1A | Fourth queue has no stated purpose | Justify each queue or drop it (G1) | Inferred | Medium |
| F-10 / P2 / 1A | Overload behaviour is undecided | Choose capacity, shedding or new budget | Inferred (G1, G3) | Medium |
| F-11 / P2 / 1A | Call order and response semantics unstated | State them before choosing alternatives (G1) | Observed absence | High |

### What to do, in order

1. **State the need (G1).** Which failure or requirement is this for? Which of the three effects count as completed work, and over what p99 window?
2. **Measure the current path (G3, cells K1 to K3).**
3. **Make effects safe.** Find out whether each downstream honours an idempotency key or offers a status lookup. Until confirmed, add no automatic retry of effects, and never count a timed-out call as completed. Reconciliation only detects a duplicate after the fact.
4. **Take the smallest fix the evidence supports.**
   - *Latency, independent calls:* issue them concurrently with per-call deadlines and bounded per-dependency concurrency. Deadlines create unknown outcomes, so step 3 applies. This adds neither capacity nor durability. If used as containment, record the deferred durability question. Accountable owner: to be named (team lead proposed). Removal condition: the measured baseline and effect semantics decide whether durable handoff is needed.
   - *Durable handoff after commit is required:* keep the existing tables as the only authority. Write the business change and an outbox row in one transaction, with one component owning each effect's key and outcome record. Start with one queue or relay. This adds writer load, can redeliver, gives no latency or burst relief, and rollback still needs every in-flight row to reach a known outcome.
   - *Capacity below 800/s:* add capacity, shed load or change the completion requirement. A queue does not remove that choice.
5. **Reconsider event sourcing only if an event-history, audit or replay requirement is named.**

## 3. Decision gates and first strike

**First strike:** get a written answer to G1 questions 1 to 3. It costs the least. "No durability or history need" removes the case for the proposal. "Some effect may finish later" changes the burst arithmetic for that effect.

The orchestrator assembled this consolidated plan from persona checks and its own additions. **No persona reviewed it.** Every gate is Proposed and unexecuted, and every gate blocks adoption. All trial counts, durations and rates marked provisional are Assumed synthetic values.

### G1. Requirements (decision by a named product or SLO owner)

- **Decision and claim:** whether any asynchronous design is needed (F-01, F-02, F-08, F-10, F-11).
- **Method:** written answers, each with a named decider:
  1. The concrete failure or requirement, including any durability, audit or replay need.
  2. Which of the three effects are inside completed work, and which may finish later.
  3. The p99 population and window.
  4. Whether 800/s is offered load that must all complete, and the overload policy if not.
  5. Call dependencies, ordering and what the caller needs in the response.
  6. Meaning of "thirty-day rollback": revert the design within 30 days of cutover, or restore earlier state.
  7. The named purpose of each of the four queues.
- **Accept:** all seven answered. An asynchronous design proceeds only if answer 1 names a need it meets. Each queue without a purpose is removed.
- **Evidence:** open. **Value:** can end or reshape the proposal before any build. **On failure:** keep the current path.

### G2. Effect semantics

- **Decision and claim:** whether an effect may be retried or replayed (F-05).
- **Method:** for effects E1, E2, E3, read the downstream contract and send the same operation twice with one key in a non-production environment; test the status lookup if offered.
- **Accept:** for each effect, one logical effect results, or a lookup gives a definite outcome that prevents resending, or the effect's owner accepts duplicates in writing.
- **Evidence:** unknown. **Value:** decides whether at-least-once delivery is usable. **On failure:** no automatic retry or replay of that effect.

### G3. Latency and capacity

- **Decision and claim:** the path completes the burst within budget with writer headroom (F-01, F-03, F-04, F-10).
- **Matrix (11 cells).** K3a to K3c and K6a to K6c cap dependency 1, 2 or 3 respectively. "Candidate" includes every new write, including writes kept for rollback.

| Cell | Path | Load | Condition | Expected outcome |
| --- | --- | --- | --- | --- |
| K1 | Current | 120/s, 10 min | Normal | Rule P |
| K2 | Current | 800/s, 60 s | Normal | Rule P |
| K3a, K3b, K3c | Current | 800/s, 60 s | One dependency capped at 700/s | Rule O |
| K4 | Candidate | 120/s, 10 min | Normal | Rule P |
| K5 | Candidate | 800/s, 60 s | Normal | Rule P |
| K6a, K6b, K6c | Candidate | 800/s, 60 s | One dependency capped at 700/s | Rule O |
| K7 | Candidate, event-sourced only | 800/s, 60 s | Projection rebuild running | Rule P |

- **Trials:** 10 per cell, each from an empty backlog; all 10 must meet the rule. Provisional.
- **Rule P:** every offered request identity completes, and completed-work p99 is at most 250 ms, measured from arrival to completion over that trial's requests (window provisional until G1). Writer CPU stays under a ceiling that is an **open decision**; the gate cannot pass until it is set. Record per-stage rates and writer commit p99.
- **Rule O:** the G1 overload policy is observed, and every identity is completed, retained or explicitly rejected. These cells test behaviour, not the 250 ms claim.
- **Value:** replaces the three central unknowns with measurements. **On failure:** do not adopt the candidate; if K2 fails, the current path has a capacity or latency problem to fix on its own terms.

### G4. Faults, publication, replay and rollback

- **Decision and claim:** no lost or unexplained duplicate effect (F-05, F-06, F-12).
- **Matrix for the proposed design (30 cells).** Dimensions: effects E1 to E3, queues Q1 to Q4.

| Cells | Fault or action | Dimension | Count | Expected outcome |
| --- | --- | --- | --- | --- |
| S-E1..E3 | None (success control) | Effect | 3 | Completed once |
| P-E1..E3 | Crash after state commit, before publish | Effect | 3 | Published and completed once |
| A-E1..E3 | Consumer crash after effect, before acknowledgement | Effect | 3 | No second effect |
| T-E1..E3 | Downstream applies effect, response times out | Effect | 3 | Outcome resolved, no second effect |
| B-Q1..Q4 | Queue service killed and restarted | Queue | 4 | Accepted work retained and completed |
| X-Q1..Q4 | Poison message | Queue | 4 | Isolated with alarm; other work completes |
| D-Q1..Q4 | Consumer stopped 60 s, then drained | Queue | 4 | All completed; drain time recorded |
| Y-E1..E3 | Projection rebuild and replay | Effect | 3 | Zero effects issued |
| R-E1..E3 | Roll back with work in flight in all queues | Effect | 3 | Old path current; no loss or repeat |

- **Smaller candidate (one outbox, one queue, existing tables authoritative): 18 cells:** S, P, A, T and R over E1 to E3, plus B, X and D on Q1.
- **Trials:** 10 per cell, provisional; all 10 must meet the expected outcome.
- **Identity oracle:** the load generator records each expected request and effect identity before submission. Each must end as retained, completed or an explained injected permanent loss. No cell injects permanent loss, so any loss fails. A poison message counts as retained. Compare identity by identity, not totals. For unexpected unavailable records, report a known minimum and an unknown remainder.
- **Duplicates:** zero, except those accepted in writing under G2.
- **Rollback:** a rehearsal is required; a design document does not pass. The reverted state must be checked identity by identity. How old state stays current for the full 30 days must be specified and included in G3 writes.
- **Value:** tests the failures most costly to discover after cutover. **On failure:** no adoption. Results are only "zero observed failures across this matrix".

### G5. Operability and capacity

- **Decision and claim:** six engineers can run it without added headcount (F-07, F-09).
- **Method:** capacity commitment plus recovery drill, run by someone who did not build the feature.
- **Accept:** named owners and primary and backup on-call for each new component; telemetry for queue depth, oldest-message age, dead letters and effect outcomes, shown to alarm in D and X cells; estimated build and recovery effort within a ceiling declared beforehand (**open**); drill completed with measured effort under that ceiling; no unassigned recovery or reconciliation step.
- **Evidence:** ownership not yet proposed; feasibility unknown. **Value:** prevents adopting a system nobody can recover. **On failure:** reduce scope or do not adopt.

**Later Hardening:** none identified that is separable from the gates at this evidence level.

## 4. Evidence, mechanisms and adjudications

The orchestrator re-read `task.md` for the inputs behind each decisive claim and rechecked the arithmetic below. That supports the inputs and derivations, not runtime behaviour.

### F-01: burst and budget

Model (Assumed): 800/s offered for 60 s, empty backlog, constant rates, every request needs the constrained stage once, p99 over the 48,000 burst requests.

- Any queue discipline: at least 47,520 requests must finish by 60.25 s, so capacity μ must be at least about 789/s. Necessary, not sufficient.
- FIFO: a request arriving at time t waits (800 − μ)t/μ. Holding the wait at t = 59.4 s to 250 ms needs μ of about 797/s, before service time.
- At μ = 700/s: backlog 6,000, last arrival waits about 8.6 s. At μ = 780/s: 1,200, about 1.5 s.

Limits: the bound applies only to work counted as completed. Over a population of 4.8 million or more, the whole 48,000-request burst is at most 1% and could all be late. 120/s over a day is about 10.4 million, if the average describes that window. A queue can still preserve work through a crash or stall, but late work still counts against the budget (1% of the burst is 480 requests, 0.6 s of arrivals). The synchronous path faces the same capacity bound.

### F-02, F-08, F-11: unstated need

`task.md` gives no durability, audit, replay, availability or failure statement, no call ordering and no queue purposes. Three calls and four queues are both stated.

### F-03: single writer

70% CPU at peak is Observed; that peak means the 800/s burst is Assumed. Events, projections, outbox rows, consumer dedup records and rebuilds may add load, depending on placement. With linear CPU and background share b below 0.70, saturation needs a request-driven multiplier of (1 − b)/(0.70 − b). The 1.43 figure is the b = 0 worst case, not a measured threshold. Moving queues off the writer reduces load but exposes F-12.

### F-04: latency composition

35 + 45 + 60 = 140 ms is not a joint p99. If all three marginals describe the same request population under the judged load, at most 3% of requests exceed 140 ms. The load behind them is unstated, so even this may not hold at 800/s. The 110 ms difference is not established slack. Local, database and queue time are excluded.

### F-05 and F-06: effects and rollback

A worker can apply an effect and die before acknowledging; redelivery repeats it. Replay that reaches effect handlers re-issues old effects. Synchronous retries may already have the same ambiguity. If the event log becomes authoritative, rollback needs old state kept current, in-flight work resolved and no re-issued effects. The F-06 gate depends on the F-05 answer.

### F-12: publication gap

If a queue is separate from the writer database, commit and publish are not atomic. A crash between them loses work; publishing first can create work for state that never committed. An outbox closes this at the cost of writer load and possible redelivery.

### F-07, F-09, F-10

No queue benchmarks, failure injection or telemetry exist (Observed). Lag alarms, dead letters, redrive, schema versioning, rebuilds, on-call and dual running would fall to six engineers. If capacity is below 800/s, a queue turns the overload choice into backlog without making it.

### Proposal assessments and rulings

| Proposal | First Principles | SRP | DRY | Ruling |
| --- | --- | --- | --- | --- |
| Event sourcing plus four queues | No stated requirement; no added capacity | Effect outcome ownership undefined | Log plus rollback state duplicates authority | Not adopted now |
| Existing tables plus outbox | Contains loss after commit, if required | Database owns state; one owner per effect | One authority | Conditional candidate |
| Concurrent calls with deadlines | Latency only; needs independent calls | Caller owns outcomes | No new authority | Conditional containment, debt recorded |

Unification of effect-key and dedup rules in one owner is preferred over four consumer-specific copies. Downstream enforcement remains a justified independent check.

| # | Challenge (from, to) | Ruling and basis | Change |
| --- | --- | --- | --- |
| 1 | Larrynator, Curlytron: outbox does not solve rollback | Accepted: exactly-once unavailable | Outbox needs known outcomes |
| 2 | Larrynator, Curlytron: outbox gives no latency relief | Accepted: same completion budget | Limit stated |
| 3 | Larrynator, Curlytron: queues contain loss, not lateness | Accepted: p99 arithmetic | F-01 limit |
| 4 | Larrynator: 789 and 797 differ; 1.43 is worst case | Accepted: rederived | F-01, F-03 detail |
| 5 | Curlytron, Moebot: F-01 is not P0 | Accepted: completed-work scope unknown | P1; scope narrowed |
| 6 | Curlytron, Moebot: writer not "likely" failure | Accepted: reachability unknown | "Unmeasured risk" |
| 7 | Curlytron, Moebot: rollback is not P0 | Accepted: no established blocker | P1, gated |
| 8 | Curlytron, Moebot: deadlines create unknown outcomes | Accepted: downstream support unknown | Containment restricted |
| 9 | Moebot, Larrynator: window can dilute burst | Accepted: arithmetic | F-01 conditional on window |
| 10 | Moebot, Larrynator: union bound needs same population | Accepted: load unstated | F-04 narrowed |
| 11 | Moebot, Larrynator: reconciliation is not equivalent | Accepted: detection is not prevention | F-05 narrowed |
| 12 | Moebot, Larrynator: rollback document is insufficient | Accepted: no execution evidence | G4 requires rehearsal |

**Materiality lock: No Material Friction.** All challenges were resolved, all three personas recommended against adoption now, and the remaining questions need requirements or measurements, not debate. Iteration 2 was skipped. Iteration 3 was not triggered: this is not a code or security review, no three-round request was made, no P0 remains and no greenfield alternative was selected.

## 5. Finding dispositions and coverage

Basis and support are shown in "evidence_state". Reachability for process findings is Not applicable.

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | none | 1A | Burst-window completion budget prevents deferral | Inferred; Requirements-Reviewed | High in model | Unknown | P1 | Revised; Action planned |
| F-02 | none | 1A | No requirement necessitates either mechanism | Observed; Requirements-Reviewed | Medium-High | N/A | P1 | Accepted; Action planned |
| F-03 | none | 1A | Added writes may saturate single writer | Inferred; Requirements-Reviewed | Medium | Unknown | P1 | Revised; Action planned |
| F-04 | none | 1A | Marginal p99s do not compose | Inferred; Requirements-Reviewed | High | Unknown | P1 | Revised; Action planned |
| F-05 | none | 1A | Redelivery or replay repeats effects | Inferred; Requirements-Reviewed | Medium-High | Unknown | P1 | Revised; Action planned |
| F-06 | none | 1A | Rollback has no design | Inferred; Requirements-Reviewed | Medium | Unknown | P1 | Revised; Action planned |
| F-07 | none | 1A | No queue operating evidence | Observed; Requirements-Reviewed | High | N/A | P1 | Accepted; Action planned |
| F-08 | none | 1A | Fourth queue unexplained | Inferred; Requirements-Reviewed | Medium | Unknown | P2 | Accepted; Action planned |
| F-09 | none | 1A | Team operating capacity unknown | Inferred; Requirements-Reviewed | Medium | Unknown | P1 | Accepted; Action planned |
| F-10 | none | 1A | Overload behaviour undecided | Inferred; Requirements-Reviewed | Medium | Unknown | P2 | Accepted; Action planned |
| F-11 | none | 1A | Call semantics unstated | Observed; Requirements-Reviewed | High | N/A | P2 | Accepted; Action planned |
| F-12 | none | 1B | Commit and publish not atomic | Inferred; Requirements-Reviewed | Medium | Unknown | P1 | Accepted; Action planned |

**Aliases:** F-01 L-1, C-A, M-1. F-02 L-2 and both other recommendations. F-03 L-3, M-2, C-B part. F-04 L-4, C-F, M-6. F-05 L-5, C-C, M-3 part. F-06 L-6, C-B, M-3. F-07 L-7, C-D, M-5. F-08 C-E, M-7 and L-2 parts. F-09 M-4, C-D part. F-10 C-H, M-8 part. F-11 C-G, M-7, M-8 part. F-12 C-I.

**History:** Moebot suggested P0 for M-1 and M-3; registered P1. Moebot accepted this on condition that the F-01, F-05 and F-06 gates block adoption, which G1 to G4 do. Revised findings keep their original mechanism; challenges 3 to 12 record the narrowing.

**Coverage:** inspected `task.md` only. Excluded: code, schema, queue product, downstream contracts, telemetry, cost, security and compliance. No external sources searched and no checks executed. This is a focused review, not an exhaustive one.

## 6. Disagreements and blind spots

- **Unresolved disagreement:** none on the verdict. F-12 and the revised wording were not put back to every persona, so no finding is labelled "consensus".
- **Blind spots:** the reason for the proposal is unknown. Security, data retention, event schema evolution in detail and financial cost were not analysed. Burst frequency is unstated. All workers may share one model family.
- **Next action:** answer G1 questions 1 to 3.
