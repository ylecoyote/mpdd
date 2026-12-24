# Should the six engineers adopt event sourcing plus four durable queues?

## 1. Executive verdict and scope

**Do not adopt it now.** Keep the three synchronous calls, write down what problem needs solving, and measure the current path under the burst. This is not a finding that the design cannot work: its feasibility is unknown.

Why:

- No stated input says the current system fails at anything, or names a benefit that event sourcing or queues would deliver.
- If the 250 ms p99 is measured over burst requests and "completed" includes the external effects, queues do not absorb the burst. In a simple one-stage model, consumers still need about 797 requests/second.
- There is no queue benchmark, failure injection or telemetry. Duplicate effects, rollback, database headroom and team capacity are all open.

Treat event sourcing (a change of state model) and queues (a change of transport) as two separate decisions.

| Item | Value |
| --- | --- |
| Mode | A: isolated workers, relayed by the main session through files |
| Active personas | Larrynator, Curlytron, Moebot (none missing) |
| Shempomatic | Not activated: the question was adopt or not, not zero-based design |
| Model mix | Worker models not reported to the orchestrator; assume shared-family blind spots |
| Artifact | `task.md` (15 lines), requirements only |
| Breadth | Focused on this adoption decision; not exhaustive |
| Evidence achieved | Requirements-Reviewed. Implementation unverified. No check was executed |

## 2. Prioritized action plan

All actions are proposed, not applied. All findings are Requirements-Reviewed.

| ID / priority | Finding | Action | Gate |
| --- | --- | --- | --- |
| F-06 / P0 | No queue benchmarks, fault injection or telemetry | Hold adoption until measured | G5 |
| F-05 / P1 | No failing requirement; two choices bundled; alternatives uncompared | Write the problem statement; compare A-1 | G0, G1 |
| F-15 / P1 | Current path's burst behaviour unknown | Measure it first | G1 |
| F-01 / P1 | Queues do not absorb completed-work burst | Define "completed" and p99 window; load test | G0, G2 |
| F-17 / P1 | No success or rejection limit | Set goodput floor over offered requests | G0, G2 |
| F-18 / P1 | Overloaded queue hides lateness; no age or admission limit | Set and test both limits | G2, G5 |
| F-02 / P1 | Redelivery, replay or cutover can repeat or lose effects | Declare outcome per downstream; effect record | G3 |
| F-16 / P1 | Timeouts today already leave outcomes unknown | Add unknown state; no blind retry | G3 |
| F-03 / P1 | 30-day rollback undefined and unbuilt | Define it; drill it | G0, G4 |
| F-19 / P1 | Old path may not respect new effect state | Change old path before first cutover | G4 |
| F-09 / P1 | State commit and publish can diverge | Outbox or equivalent; crash test | G3 |
| F-04 / P1 | New writes may saturate the 70% writer | Measure writes and CPU under load | G2, G4 |
| F-07 / P1 | Burden on six engineers unestimated | Allocate owners, rota, effort ceiling | G6 |
| F-08 / P1 | Downstream p99s do not give an end-to-end p99 | Time end to end at burst | G1 |
| F-10 / P1 | Caller contract would change | Decide pending, failure, retry, read-after-write behaviour | G0, G3 |

P2 items (F-11 to F-14) are in section 5.

**Material dissent.** F-06: Curlytron holds it should be P1 held by a blocking gate, not P0, because the missing evidence does not establish a defect. I kept P0 because the absence is established and blocks this decision now. Adoption is blocked either way. Larrynator suggested P0; Moebot did not object.

### What to do after measuring

```
G0 answers + one instrumented run of the current path (G1)
  Meets budget and success rule, and G0 names no unmet need
      -> keep synchronous calls; close the unknown-outcome gap. No queue, no event sourcing.
  Database writer saturates
      -> profile; remove or shorten writes and transactions; rerun.
         A queue kept in the same database adds writes.
  Downstream latency or capacity fails
      -> parallelize independent calls; raise the limit; rerun.
         Still failing: ask the requirement owner which effect may finish late.
         None may -> a queue cannot fix it; change capacity or the SLO.
```

Several failures can occur at once.

- **Bar for one queue:** an effect the owner declares may finish late, with a stated deadline of D seconds. In the fluid model consumers need at least 48,000 / (60 + D) requests/second, and must exceed the post-burst arrival rate to drain.
- **Bar for event sourcing:** a separate requirement that history be the authoritative state, which an audit record written in the same transaction cannot satisfy.

### Alternative A-1 (a candidate to measure, not a safe default)

Keep synchronous calls and the current authoritative tables. Add per-call deadlines, bounded concurrency per downstream, idempotency keys where honoured, parallel calls only where independent, and end-to-end telemetry. Limits:

- It adds no capacity. It must pass the same burst and database gates as the proposal.
- Load shedding is allowed only if rejection is permitted and counted.
- A deadline does not stop the downstream completing the effect, so A-1 needs the unknown-outcome state too. Parallel calls can leave more partial combinations.
- An audit record is added only if audit or replay is required, in the same local transaction, not as source of truth.
- A single outbox-backed queue is a separate, separately gated proposal.

## 3. Decision gates and first strike

**First strike:** get a named decision owner to answer G0, starting with "what fails today?" and "what does completed include?". It costs no build and can end the question or change which test matters. Then run G1.

Stage is adoption, so every gate blocks. Run G0, then G1, then the rest only if a need survives. If G1 passes and G0 names no unmet need or benefit, stop.

All checks are **Proposed**. Rates, durations, delays and trial counts are **synthetic and provisional**. Gates and matrices W, K (K1 to K5), Q and R come from Moebot's phase 3 reply, which the other personas did not review. Items marked (+) are orchestrator additions with **no persona review**.

### Gates

| Gate and type | Claim / decision | Method | Accept when | If it fails |
| --- | --- | --- | --- | --- |
| G0 requirement | There is a problem and a pass definition | Owner answers in writing | All items in the list below stated | No adoption |
| G1 baseline | Current path meets budget through burst | Matrix W, design S | W criterion | Fix needed; not proof E is it |
| G2 capacity | Candidate meets budget and database headroom | Matrix W, designs A and E | W criterion | Reject that candidate |
| G3 effects | Faults give only declared outcomes | Matrix K | Every trial of every cell matches | No effectful traffic |
| G4 rollback | Return works within 30 days | Matrices R and C (+) | Every cell matches | No cutover |
| G5 operability | Loss, lag, overload visible and bounded | Matrix Q; inspect telemetry | Every cell matches | No adoption |
| G6 team capacity | Six engineers can carry it | Allocation record and timed recovery drill | Signed commitments; drill within predeclared effort ceiling | Reject or shrink scope |

Each gate's value is that its failure changes the decision as shown in the last column.

**G0 items:** the failing requirement or benefit, separately for event sourcing and queues; what "completed" includes; the p99 window; the rejection or failure limit; burst recurrence and drain deadline; the meaning of "thirty-day rollback"; allowed outcome per downstream (deduplicated, reconciled within a named time by a named owner, or accepted duplicate or loss). (+) Also: call dependencies and ordering needs; the caller contract (pending and partial states, late failure, client retry, read-after-write); and, if events become authoritative, schema versioning, correction of bad events and any deletion duty.

**G6 items:** primary and backup on-call, an owner of each request's end-to-end outcome and of reconciliation, a purpose for each of the four queues, and a build and recovery effort ceiling declared beforehand (open).

**Method rules:** drive load at a fixed arrival rate (open loop) and time each request from its intended send to completion. The oracle is a list of request IDs written by the client before sending, joined to each downstream's effect ledger. A stub ledger counts only if its duplicate behaviour matches the confirmed downstream contract. (+) Stubbed downstreams do not show real downstream latency or capacity at 800 requests/second, so G1 and G2 also need a documented downstream limit or an authorized load test against it.

### Matrix W: workload, 18 cells, 5 trials each, all 5 must pass

Designs: S current path, A = A-1, E = proposal. Loads: L1 = 120 req/s for 600 s. L2 = 120 req/s for 120 s, 800 req/s for 60 s, then 120 req/s until drained. L3 = two L2 bursts, spacing set by G0. N = downstreams normal. Dn = downstream n delayed 2 s during the burst.

| Load and state | S | A | E |
| --- | --- | --- | --- |
| L1, N | W01 | W02 | W03 |
| L2, N | W04 | W05 | W06 |
| L3, N | W07 | W08 | W09 |
| L2, D1 | W10 | W11 | W12 |
| L2, D2 | W13 | W14 | W15 |
| L2, D3 | W16 | W17 | W18 |

**W criterion, N cells:** p99 of completed requests at most 250 ms over the G0 window; every offered ID is completed, rejected, failed, dead-lettered or pending; the non-completed share of offered IDs is within the G0 limit; backlog returns to pre-burst level by the G0 deadline; database CPU and latency recorded (CPU ceiling open).

**D cells:** expected behaviour with a slow downstream is an open G0 decision. Minimum: every ID classified, waiting work bounded by a declared limit, other work not stalled beyond a declared limit. The D cells cannot pass until those are declared.

### Matrix K: effect faults, 48 cells, 10 trials each

Faults: K1 crash after effect, before acknowledgement or result record. K2 timeout after effect applied. K3 timeout before effect applied. K4 crash after state commit, before publish (E) or downstream call (S, A). K5 rebuild or replay (E only). K6 (+) client retries the same request after a timeout.

| Cells | IDs | Count | Expected |
| --- | --- | --- | --- |
| K1 to K4 x downstream d1 to d3 x S, A, E | `K<fault>-d<n>-<design>` | 36 | The downstream's declared outcome |
| K5 x d1 to d3 | `K5-d<n>-E` | 3 | Zero external calls |
| K6 (+) x d1 to d3 x S, A, E | `K6-d<n>-<design>` | 9 | The downstream's declared outcome |

The declared outcome is one of: one applied effect (deduplicated); marked unknown and reconciled within the declared time by the named owner; or an accepted duplicate or loss that is detected and counted. K3 and K4 must not report success without an effect or a pending record. Control: a request with no fault produces exactly one effect on each downstream.

### Matrix Q: queue faults, 16 cells, 5 trials each at 120 req/s

Applies to E and to any optional queue. Q1 broker restart; Q2 broker unavailable 60 s; Q3 one poison message; Q4 consumer stopped 60 s; each on queues q1 to q4 (`Q<fault>-q<n>`). Expected: every accepted ID accounted for; depth and oldest-age alerts fire within a declared time; new work is refused past the declared maximum age or depth; in Q3 other messages still complete.

Not covered by any cell: retry storms, partition skew and cross-queue ordering (F-11). Path E stays blocked on them until cases are added.

### Matrix R: rollback, 10 cells, 3 trials each

States: R1 queues empty; R2 work in flight; R3 dead-lettered items; R4 unknown-outcome effects; R5 rollback during an L2 burst. Each with data written on day 1 and day 30 of the new path, age simulated (`R<state>-day1`, `R<state>-day30`). Expected: every ID retained, completed or an explained injected loss; no repeated effect beyond the declared outcome; the old path reads correct state within a declared recovery time. Reverse conversion is tested only if new state becomes authoritative. Any planned dual-run or projection rebuild must also run during L2 and meet the W criterion.

### (+) Matrix C: forward cutover, 2 cells, 3 trials each

C1 switch to the new path with old-path calls in flight. C2 switch with old-path calls whose outcome is unknown. Expected: same identity accounting and effect outcomes as R.

### Later hardening (non-blocking)

None identified beyond the gates.

## 4. Evidence, mechanisms and adjudications

### Burst model (F-01, F-17, F-18). Inferred; high confidence in the arithmetic, real capacity unknown

One stage, fluid, arrival rate 800 req/s for T = 60 s (48,000 requests), constant completion rate μ below 800, queue empty at the start, first in first out, no retries. W = the part of 250 ms available for waiting.

- A request arriving at time t waits t(800 − μ)/μ.
- For the burst's p99 to meet the budget with W = 0.25 s (generous, no service time): μ ≥ 800 × 59.4 / 59.65, about 797 req/s.
- At μ = 700: the last arrival waits about 8.6 s, and an unbounded queue finishes only about 2.9% of burst requests within 250 ms. Ideal rejection of excess work would finish about 87.5% and reject the rest. Neither passes without a stated success floor.

Boundaries: a long p99 window could hide a late burst, since 48,000 requests are under 1% of more than 4.8 million. That is necessary, not sufficient: all other late requests share the same 1%. Acknowledging on enqueue changes the requirement rather than meeting it. Additional serial stages share the 250 ms. The inputs do not say the current path meets the burst either (F-15).

### Effects and rollback (F-02, F-03, F-09, F-16, F-19). Inferred

A consumer or caller can apply an external effect and fail before recording it; redelivery or retry then repeats it. Without idempotency or status lookup, the choice is possible duplicate or possible loss. A 30-day rollback must keep old-path state correct and dispose of in-flight and dead-lettered work. Effects already emitted stay emitted.

Candidate mechanism if a gate justifies building it (Proposed, tested by G3 and G4): one durable record per (operation, effect) in the authoritative database, inserted with the business write.

```
PLANNED   -> IN_FLIGHT      atomic claim with current route epoch, committed BEFORE the call
IN_FLIGHT -> SUCCEEDED      confirmed
IN_FLIGHT -> NOT_APPLIED    definitive refusal; -> PLANNED only under a bounded retry rule
IN_FLIGHT -> UNKNOWN        timeout, crash, lease expiry, or failure to record
UNKNOWN, key honoured       -> IN_FLIGHT, same key, only within the downstream's dedup retention
UNKNOWN, lookup only        found -> SUCCEEDED; final absence -> PLANNED; otherwise HELD
UNKNOWN, neither            -> HELD: no automatic retry
HELD (named owner, deadline open) -> accept duplicate risk (retry) | accept loss (abandon)

redelivery: only PLANNED may be claimed; finished records are acknowledged; IN_FLIGHT never re-calls
replay:     rebuilds state only; cannot call downstreams
cutover/rollback: advance epoch (old claimants refused) -> drain or mark UNKNOWN ->
            other path resumes from the SAME records
```

An epoch blocks new claims, not a call already sent. These records add writes and a lease to the 70% writer. Skip them for an effect whose downstream already makes repeats harmless and needs no deferred dispatch.

### Principle check (recorded before the rulings)

| Proposal | First principles | SRP | DRY |
| --- | --- | --- | --- |
| Event sourcing + 4 queues | No input requires it; queues add no capacity | Competing state records; no end-to-end owner | Rules duplicated across old path, handlers, projections |
| A-1 | Targets bounded work and recoverable effects | Database stays the one authority | No new rule copies in core |
| Effect record | Needed because exactly-once is unavailable | One owner of effect state | One dispatch rule for inline and deferred |

### Rulings on challenges

| # | Challenge (by) | Ruling | Change |
| --- | --- | --- | --- |
| R1 | A-1 adds no capacity (Larrynator) | Accepted | A-1 must pass the same gates |
| R2 | Deadline expiry leaves outcome unknown (Larrynator, Curlytron) | Accepted | A-1 needs reconciliation; F-16 |
| R3 | Audit append adds writes (Larrynator) | Accepted | Only if required, and measured |
| R4 | Keeping old tables current is one rollback option (Larrynator) | Accepted | Mechanism follows rollback's meaning |
| R5 | "Likely cliff" outruns database evidence (Curlytron) | Accepted | F-04 is a gated risk, unranked |
| R6 | Old tables authoritative means smaller rollback (Curlytron) | Accepted | F-03 narrowed |
| R7 | 311,040,000 retention figure has no basis (Curlytron) | Accepted | Dropped; Moebot wanted it conditionally |
| R8 | Shedding and optional queue need separate conditions (Curlytron) | Accepted | A-1 limits restored |
| R9 | Under-1% window is not sufficient (Moebot) | Accepted | F-01 boundary narrowed |
| R10 | "Neither lost nor repeated" can be unattainable (Moebot) | Accepted | Declared outcome per downstream |
| R11 | 1.43x database multiplier is illustrative (Moebot) | Accepted | No gate uses it |
| R12 | Queuing a late effect needs owner approval (Moebot) | Accepted | Option made conditional |
| R13 | Downstream p99s may not hold at burst (Moebot) | Accepted | F-08 extended |
| R14 | F-06 should be P1 (Curlytron) | Rejected | Priority unchanged; dissent kept |

Rulings on material raised after the lock:

| Item | Ruling | Reason |
| --- | --- | --- |
| Old path must honour shared effect state (Larrynator, F-19) | Revised | Applies when in-flight, unknown or retried work crosses the switch; Larrynator not asked about this wording |
| "Meets budget, so keep synchronous" (Curlytron) | Revised | Also requires that G0 names no other unmet need |
| Single effect record (Curlytron, Larrynator) | Accepted as candidate | Uses Larrynator's fuller states; not approval to build |
| Matrices and gates (Moebot) | Revised | Added K6, C, downstream evidence, G0 items; Moebot not asked |

The anchors behind the verdict (`task.md` lines 3 and 7 to 15) were re-read at adjudication. Reading requirements supports no implementation claim.

## 5. Finding dispositions and coverage

| ID | Basis | Priority / confidence | Adjudication | Disposition |
| --- | --- | --- | --- | --- |
| F-01 queues do not absorb burst | Inferred | P1 / High (model) | Revised | Action planned: G0, G2 |
| F-02 repeated or lost effects | Inferred | P1 / High | Revised | Action planned: G3 |
| F-03 rollback undefined, state compatibility | Inferred | P1 / Medium | Revised | Action planned: G0, G4 |
| F-04 writer saturation, shared by old and new | Inferred | P1 / Medium | Accepted | Action planned: G2, G4 |
| F-05 no need stated; bundled; uncompared | Observed omission, Inferred | P1 / High | Accepted | Action planned: G0, G1 |
| F-06 no benchmarks, injection, telemetry | Observed | P0 / High | Accepted | Action planned: G5 |
| F-07 team burden unestimated | Observed, Inferred | P1 / Medium | Accepted | Action planned: G6 |
| F-08 p99s do not compose | Inferred | P1 / High | Revised | Action planned: G1 |
| F-09 commit and publish diverge | Inferred | P1 / High | Accepted | Action planned: G3 (K4) |
| F-10 caller contract changes | Assumed, Inferred | P1 / Medium | Accepted | Action planned: G0, G3 |
| F-11 ordering, poison, retry storms, skew | Assumed | P2 / Medium | Pending | Unresolved: only poison tested |
| F-12 four queues for three calls; join owner | Observed, Inferred | P2 / High | Pending | Action planned: G0, G6 |
| F-13 burst recurrence unstated | Observed | P2 / High | Accepted | Action planned: G0, L3 |
| F-14 bad events outlive rollback; schema, deletion | Inferred | P2 / Medium | Pending | Deferred: G0 question if events authoritative |
| F-15 current burst behaviour unknown | Observed omission | P1 / High | Accepted | Action planned: G1 |
| F-16 timeouts leave unknown outcomes today | Inferred | P1 / High mechanism | Accepted | Action planned: G3 |
| F-17 no success or rejection limit | Observed omission | P1 / High | Accepted | Action planned: G0, W criterion |
| F-18 no queue age or admission limit | Inferred | P1 / High mechanism | Accepted | Action planned: G2, G5 |
| F-19 old path ignores new effect state | Inferred | P1 / High mechanism | Revised | Action planned: G4 |

Aliases: F-01 LA-1, CU-1, M-1. F-02 and F-03 LA-2, CU-3, M-3. F-04 LA-3, CU-4, M-2. F-05 LA-4, LA-5, CU-2, M-6. F-06 LA-6, CU-6, M-5. F-07 LA-7, CU-7, M-4. F-08 LA-8, CU-5, M-1. F-09 LA-9, M-2. F-10 LA-10, CU-9, M-8. F-11 LA-10, M-5. F-12 LA-11, CU-8, M-7. F-13 CU-10. F-14 M-9. F-15 LA-12. F-16 CU-11. F-17 M-10. F-18 M-1. F-19 LA-13.

**Coverage:** inspected `task.md` in full. Not inspected, because none was supplied: code, topology, queue product, downstream contracts, traffic data, cost, staffing plan. No browsing and no executed checks.

## 6. Unresolved disagreements and blind spots

- F-06 priority (section 2) is the only disagreement left open.
- Unknown and able to change the verdict: the real problem being solved, the meaning of "completed" and "rollback", the current path's burst behaviour, and downstream support for idempotency or lookup.
- The rate at which the database reads 70% is not stated.
- Operational feasibility for six engineers is unknown; no capacity was allocated.
- The personas likely share a model family, so their agreement is not independent verification.
