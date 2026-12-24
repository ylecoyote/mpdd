# Review: event sourcing plus four durable queues in place of three synchronous calls

## 1. Executive verdict and scope

**Do not adopt event sourcing plus four durable queues on the current evidence.** Keep the synchronous path, get the missing requirement answers (G1), and measure the current system (G2). This rejects adoption now. It does not show that the design could never be right.

Why:

- No stated requirement or measured failure calls for the change (F-02).
- Queues do not remove the burst's capacity need for work that must complete inside 250 ms (F-01).
- A writer at 70% CPU, a 30-day rollback and repeatable external effects each carry unresolved obligations (F-03 to F-06).
- Nothing about queue behaviour has been measured (F-07), and staffing sufficiency is unknown (F-08).

A narrower design (P-B, section 4) is a **conditional candidate, not selected**, to be considered only if G1 and G2 show a need.

| Item | Value |
| --- | --- |
| Mode | A: isolated workers, relayed by the main session |
| Personas | Larrynator, Curlytron, Moebot. None missing. Shempomatic not activated (adopt-or-not decision on a named proposal) |
| Model family | Worker models were not disclosed to the orchestrator (a Claude model). Assume shared-family blind spots |
| Artifact | task.md as supplied. No code, design, telemetry or running system |
| Stage and breadth | Adoption decision; focused, not exhaustive |
| Phases | 1A, 1B, adjudication. 1C not applicable. Iterations 2 and 3 not run (see section 4) |
| Evidence achieved | Requirements-Reviewed. **Design Selected: none. Implementation Unverified.** No check was executed |

## 2. Prioritized action plan

No finding is P0: none is an established failure of a supplied design. The adoption path is held by the gates named here. All findings are Requirements-Reviewed; all remediations are Proposed.

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P1 / 1A | Backlog wait counts against completion latency | Define p99 window; size required stages for burst | G1, G4; Inferred | High arithmetic; all three |
| F-02 / P1 / 1A | No demonstrated need; two decisions bundled | State requirement; measure baseline first | G1, G2; absence Observed | High; all three |
| F-03 / P1 / 1A | Added writes may saturate the single writer | Locate new state; load-test writer CPU | G2, G4; Inferred | Medium; all three |
| F-04 / P1 / 1A | Retry or replay can repeat external effects | Persisted operation key, downstream deduplication, reconciliation | G3; Inferred | High; all three |
| F-05 / P1 / 1A | Rollback has no state or in-flight mechanism | Keep state authoritative; drain under shared keys | G5; Inferred | High obligation; all three |
| F-06 / P1 / 1A | Separate commit and publish can lose work | Commit state and outbox row together | G3; Inferred | Medium; narrowed, not re-polled |
| F-07 / P1 / 1A | No queue benchmarks, fault tests or telemetry | Add lag, age, redelivery, dead-row, duplicate signals | G4, G5; Observed | High; all three |
| F-08 / P1 / 1A | Six engineers' ownership load is unestimated | Name owners, rotations, effort ceiling | G7; Inferred | Medium; all three |
| F-11 / P1 / 1B | Shedding could pass p99 without completing work | Set rejection and error budget beside p99 | G1, G4; absence Observed | High; L, C |
| F-12 / P1 / 1B | Partial completion across three effects is undefined | Per-effect retry, compensate or reconcile rule | G1, G3; Inferred | Medium; L only |
| F-13 / P1 / 1B | Downstream capacity at 800 req/s unknown | Obtain limits; load-test each dependency | G2; absence Observed | High; M only |
| F-09 / P2 / 1A | Marginal p99s do not give end-to-end p99 | Trace arrival to last required effect | G2; Inferred | High; all three |
| F-10 / P2 / 1A | Completion, ordering and fourth queue undefined | Answer before any asynchronous design | G1, G3; Observed gap | Medium; all three |
| F-14 / P2 / 1B | "Thirty-day rollback" has two readings | Requirement owner defines it | G1; Observed | High; M only |

"All three" means each persona raised or conceded the mechanism. It is agreement, not verification, and no persona reviewed the gates.

## 3. Decision gates and first strike

**First strike:** in a test environment, run the 800 req/s, 60 s burst against the current synchronous path and record arrival-to-completion p99, errors, rejections and writer CPU (G2 cell B). It tells whether anything must change and where. Judging the result needs the G1 answers on the p99 window and rejection budget, so ask those at the same time.

### Common rules

- All gates are **Proposed**. They had no persona review; personas supplied the failure cases, and the orchestrator built the cells, counts and synthetic values.
- Synthetic values are **Assumed / Provisional** until a named owner accepts or replaces them.
- **Identity oracle:** the test harness records every business operation's identity before sending it. After each trial, each identity is exactly one of: completed, rejected and counted, or retained as pending or in reconciliation. None may be unaccounted for. Effects are counted per identity at the dependency (or a faithful stub). Records that appear but were never expected are reported as a known minimum plus an unknown remainder.
- A pass means zero observed failures in the named cells, not proof of absence.
- Load or fault tests against real dependencies need authorization.

### Decision Gates

**G1. Requirement answers** (requirement decision; authority: the product or requirement owner)

- Affects: whether to change anything, and which design is admissible. Tests F-01, F-02, F-10, F-11, F-12, F-14.
- Acceptance: a written answer to each of these:
  1. p99 window and population, burst recurrence, and whether bursts must meet 250 ms.
  2. For each of the three calls: required for completion or allowed to finish late, maximum lateness, dependencies and ordering.
  3. Allowed rejection, timeout and error rates, and whether losing work is worse than finishing late.
  4. Partial-completion rule and owner of overall operation status.
  5. Meaning of 30-day rollback: reverting the architecture for 30 days, or undoing or reprocessing 30 days of data.
  6. Caller contract if a result becomes asynchronous (status or callback).
  7. Any need for event history, replay or audit, and what the fourth queue is for.
  8. Tolerance for a repeated effect, per dependency.
- Value: can end the question, or make asynchrony irrelevant. Failure: no asynchronous or event-sourced design may be adopted.

**G2. Baseline of the current path** (empirical)

- Affects: whether a change is needed. Tests F-02, F-03, F-09, F-13.
- Cells (5), 3 trials each:

| Cell | Workload | Expected |
| --- | --- | --- |
| S | 120 req/s, 30 min, healthy dependencies | p99 ≤ 250 ms; rejections and errors within G1 budget |
| B | 120, then 800 req/s for 60 s, then 120 req/s | Same, measured over the G1 window |
| D1 | 35 ms-p99 dependency alone at 800 req/s, 60 s | Sustains the rate within its p99 and limits |
| D2 | 45 ms-p99 dependency, same load | Same |
| D3 | 60 ms-p99 dependency, same load | Same |

- Record writer CPU, CPU attributable to this path, and end-to-end traces. Provisional writer ceiling: 85% CPU (open decision).
- Acceptance: all 3 trials of every cell meet expectations. If so, no latency-driven change is justified. A failure names the bottleneck to fix first.
- Consequence of not running it: no success criterion exists for any change.

**G3. Effect safety** (empirical plus artifact check; applies to the current path and any candidate)

- Affects: adoption of any design with retries. Tests F-04, F-06, F-10, F-12.
- Artifact check: each dependency documents idempotency-key support and key retention at least as long as the longest retry or reconciliation delay, or a named reconciliation path exists. The state owner assigns and persists the key before the first attempt, and every path uses the same derivation.
- Cells (14), 30 trials per cell, pass only if all 30 pass. Fault × dependency (D1, D2, D3):

| Cells | Fault | Expected |
| --- | --- | --- |
| P1-P3 | Crash after state commit, before work is published or the call starts | Work recovered or in reconciliation; never lost |
| K1-K3 | Crash after effect, before it is recorded | No second effect beyond G1 tolerance; else reconciliation |
| T1-T3 | Effect applied, response times out | Treated as unknown outcome, same as K |
| N1-N3 | Dependency definitively rejects after the others succeeded | Status shows partial state; G1 rule applied |
| X | One permanently failing item, then healthy items | Healthy items still complete; failing item retained |
| C0 | No fault (success control) | Each effect once; operation completed |

- Value: decides whether retries are safe at all. Failure: blocks asynchronous delivery, and shows an existing hazard if the synchronous path fails.

**G4. Candidate under burst and degradation** (empirical; only if G1 and G2 justify a change)

- Affects: selection of P-B or any queue. Tests F-01, F-03, F-07, F-11.
- Cells (7), 3 trials each, using the G2 B workload: H (all healthy); S1-S3 (one dependency +500 ms for the burst, synthetic); U1-U3 (one dependency returns 100% errors for the burst, synthetic).
- Expected, H: p99 ≤ 250 ms from arrival to last required effect (not to enqueue); rejections within budget; writer ≤ ceiling.
- Expected, S1-S3 and U1-U3: identity oracle holds; rejections and late completions counted and within G1 limits; p99 reported; writer ≤ ceiling; backlog drains and failed rows are redriven within a recovery time set in G1 or G7 (open). A single burst can leave up to 48,000 rows per affected effect.
- Expected, all cells: queue or outbox depth, age, redelivery, failed rows and duplicates are visible, and the alerts fire in the degraded cells.
- Failure: do not adopt the candidate. A separate broker is considered only if this shows a database-polled outbox cannot meet the limits.

**G5. Rollback drill** (empirical plus artifact check)

- Affects: release of any change. Tests F-05, F-07.
- Artifact check: state written by the new path stays readable and correct for the old path through day 30.
- Cells (16), 10 trials each: states R1-R5 × D1-D3, plus control R0 (flip with nothing pending: all complete once).

| State at flag flip | Expected |
| --- | --- |
| R1: pending, never attempted | Completed once |
| R2: call in flight | Completed once, or in reconciliation |
| R3: effect applied, not recorded | No second effect beyond tolerance |
| R4: retries exhausted | Retained in reconciliation, not resent automatically |
| R5: caller retries after the flip | Same key; no second effect |

- A flag does not undo effects already sent. If G1 means undoing or reprocessing data, this drill does not cover it, and a separate gate is required.
- Failure: no release.

**G7. Staffing and ownership** (operational capacity; authority: engineering lead)

- Affects: adoption. Tests F-08.
- Acceptance: named owners for state, delivery, each dependency and reconciliation; primary and backup on-call; build and recovery effort estimated against a ceiling declared beforehand, then measured; G5 drill completed; no unassigned step.
- Until met: ownership proposed, operational feasibility unknown.

(The label G6 is unused; writer capacity is tested inside G2 and G4.)

### Later Hardening

Non-blocking: parallelize independent calls, add end-to-end tracing and admission control as measurements justify. Each still needs the gates above if it changes effect or rejection behaviour.

## 4. Evidence, mechanisms and adjudications

### Decisive arithmetic (F-01)

Assumed model: fluid, FIFO, constant rates, empty backlog at burst start, completion rate μ, zero service time.

- A request arriving at time t in the burst waits t × (800 − μ) / μ.
- For 99% of the burst's requests to wait at most 0.25 s, μ must be at least about 797 req/s (task.md:8-9). This is necessary, not sufficient.
- At μ = 700 the backlog reaches 6,000, the last arrival waits about 8.6 s, and draining takes about 10.3 s more at 120 req/s.
- It binds required stages in the synchronous path too. It shows that queues do not remove the need for capacity, not that the current path meets it.
- **What would reverse it:** a long p99 window. With no other late requests, one burst fits inside 1% of about 4.8 million completions at μ = 700. At μ = 300 the post-burst backlog makes about 68,000 requests late, needing about 6.8 million. Window and burst recurrence are unstated.
- Effects allowed to finish late could still be levelled by a queue. That is a change to the completion contract, for the requirement owner to make.

### Writer load (F-03)

If all 70% CPU scaled linearly with this workload, about 43% more work per request would reach 100% (100/70 − 1). Neither condition is established; this is an illustration, not a limit. For a database outbox with one insert, one claim and one outcome write per deferred effect, k deferred effects add about 2,400 × k row writes/s at the burst, before retries and polling and without batching (assumed design).

### Proposals compared

Common criteria: requirement fit, correctness, added writer load, rollback, ownership burden, evidence. No candidate has runtime evidence.

| Proposal | First Principles | SRP | DRY | Ruling |
| --- | --- | --- | --- | --- |
| P-A: event sourcing, four queues | No invariant needs it | Truth and status split | Events and legacy state duplicate facts | Rejected for adoption now |
| P-B: concurrent calls, conditional outbox | Needs independence, late tolerance | State owns truth; outbox delivery | One key rule required | Conditional candidate |
| P-C: synchronous plus outbox and queue | Queue unjustified without measurement | State stays authoritative | Outbox plus queue records delivery twice | Revised: merged into P-B |
| P-D: keep synchronous, measure | Tests whether a problem exists | No change | No change | Selected as next step |

- **P-B in operations:** state tables stay authoritative. Required independent calls run concurrently, with per-call deadlines and a bounded in-flight limit that rejects explicitly. For a call allowed to finish late, one transaction commits the state change and one outbox row per effect. Workers claim rows, call with a stable key, record the outcome, retry within a horizon set for outage length, then route to reconciliation with a redrive operation. A flag returns new requests to the synchronous path, and pending rows drain under the same keys. A deadline expiry is an unknown outcome, not a clean failure. If all three calls must finish inside 250 ms, stay synchronous.
- **Trade-off:** P-D leaves downstream-outage coupling in place until measurement and requirements justify more. P-B adds writes to the loaded writer and keeps per-effect retry, lag and dead-row states.
- **Exit from P-D:** move to P-B if G2 fails or G1 or G2 identifies a late-tolerant or unreliable dependency.

### Challenges and rulings

| Challenge | Ruling | Effect |
| --- | --- | --- |
| Curlytron suggested P0 for the queue-burst claim; challenged by Larrynator | Accepted | F-01 stays P1: window unstated; Curlytron agreed |
| The burst bound binds synchronous calls too; late work can be levelled | Accepted | F-01 narrowed to required stages |
| The 4.8 million window omits post-burst late requests (Moebot) | Accepted | Window depends on μ; checked by hand |
| One outbox removes failure classes (Curlytron's claim) | Revised | Removes dual write, not ambiguous effect outcomes |
| Dual write exists only when publication is separate from commit | Accepted | F-06 narrowed; broker relay can still duplicate (F-04) |
| 43% headroom and "unbounded" writer risk overstate | Accepted | F-03 row unchanged; figure marked illustrative |
| "Effects repeat" should read "can repeat" | Accepted | F-04 reworded |
| The effect boundary should own deduplication | Revised | State owner assigns and persists the key first |
| Bounded retry then human reconciliation is unbounded in volume | Accepted | Redrive and retry horizon added |
| Healthy-system measurement cannot expose induced failures | Accepted | G3 and G4 fault cells added |
| One slow or failed dependency is an insufficient gate | Accepted | Crash and rollback cases added (G3, G5) |

### Why no further rounds

**No Material Friction:** after 1B all three personas rejected adopting P-A now and supported measuring first. What remains open (window, writer load, downstream behaviour, staffing) needs answers or measurements, not debate, so no issue was locked. Iteration 3 was not triggered: the review is focused, no three-round request or P0 flaw exists, and no greenfield alternative was selected.

## 5. Finding dispositions and coverage

Basis and support: all Requirements-Reviewed. "Accepted" means the claim stands, not that a fix works. Anchors in task.md:3-15 were re-read by the orchestrator.

| ID | Aliases | Adjudication | Disposition | Reach | History |
| --- | --- | --- | --- | --- | --- |
| F-01 | L-1, CU-1, M-1 | Revised | Action planned | Unknown | Narrowed; window and post-burst caveats; accept latency can mislead |
| F-02 | L-2, L-6, CU-2, CU-8, M-6 | Accepted | Action planned | n/a | Unchanged |
| F-03 | L-2, CU-2, M-2 | Accepted | Action planned | Unknown | Headroom figure illustrative |
| F-04 | L-3, CU-4, M-3 | Revised | Action planned | Unknown | "Can repeat"; key ownership; applies today too |
| F-05 | L-3, CU-2, M-3 | Revised | Action planned | Unknown | Two authorities for one fact made explicit; shared key precondition |
| F-06 | L-3, M-8 | Revised | Action planned | Unknown | Only where publication is separate from commit |
| F-07 | L-4, CU-5, M-5 | Accepted | Action planned | n/a | Unchanged |
| F-08 | L-5, CU-6, M-4 | Accepted | Action planned | Unknown | Reconciliation volume added |
| F-09 | L-2, CU-3, M-7 | Accepted | Action planned | n/a | Unchanged |
| F-10 | L-7, CU-7, M-9 | Revised | Action planned | Unknown | Poison stall only if ordered; caller status or callback semantics |
| F-11 | L-8, CU-N1 | Accepted | Action planned | Unknown | Registered in 1B |
| F-12 | L-9 | Accepted | Action planned | Unknown | Registered in 1B; assumes multi-effect operation; peers not asked |
| F-13 | M-10 | Accepted | Action planned | Unknown | Registered in 1B; peers not asked |
| F-14 | M-11 (parent F-05) | Accepted | Action planned | n/a | Registered in 1B; peers not asked |

Mechanisms not fully stated above:

- **F-07:** capacity, lag, redelivery, poison and dead-letter behaviour are unestablished and would be invisible in production.
- **F-08:** the team would own event schema evolution, projections, replay, four queues, dead letters, two paths during rollback and on-call.
- **F-09:** neither the 140 ms sum nor the 60 ms maximum is an end-to-end p99, and both omit application, database and queue time. If the calls are serial, the marginals only bound P(sum > 140 ms) at 3%.

**Coverage:** inspected task.md and the skill's instructions. Not inspected, because none was supplied: design, code, schema, traffic traces, dependency contracts, team skills, cost. Infrastructure cost and security beyond effect duplication were not assessed. No search, test or measurement was run.

## 6. Unresolved disagreements and blind spots

- No unresolved disagreement on the verdict.
- Unknown: whether the current path misses any target; the p99 window; which calls may finish late; writer headroom attributable to this path; downstream capacity and idempotency support.
- F-12 to F-14, the reworded findings and all gates were not reviewed back by the personas.
- The personas may share a model family, so their agreement can hide a common error.
