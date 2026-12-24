# MPDD review: event sourcing plus four durable queues, replacing three synchronous calls

## 1. Executive verdict and scope

**Do not adopt the event-sourcing plus four-queue design now.** Nothing supplied requires event history, and nothing shows that queues help meet the 250 ms completion budget. Keep the synchronous path as the no-adopt baseline. That is not a finding that it passes: it has not been shown to survive the burst either.

- **Event sourcing:** leave it out unless a named requirement needs event history. It is a separate decision from queuing.
- **Queues:** reconsider one queue for one effect only if the requirement owner lets that effect finish outside the 250 ms budget, and the gates below pass.
- **Operation record (a local row tracking an external effect):** not a default. Add it only for an effect whose downstream cannot safely absorb a repeat, and only before automatically retrying or queuing that effect.

**Main tradeoff:** declining defers any outage isolation or burst deferral that queues might give.

| Item | Value |
|---|---|
| Execution mode | Mode A, relayed isolated workers, one continuing agent per persona |
| Active personas | Larrynator, Curlytron, Moebot. None missing |
| Shempomatic | Not activated: one stated proposal to judge; core lenses offered simpler alternatives |
| Model families | Not reported to the orchestrator; treat as possibly shared. Agreement is not independent corroboration |
| Artifact | task.md as supplied; no code, design or telemetry |
| Breadth and stage | Focused; adoption |
| Evidence scope | Requirements-Reviewed. Decision: not adopted. Implementation unverified; no check executed |
| Phases | 1A, 1B, adjudication and lock, 2, synthesis. 1C skipped (no Shempomatic). 3 not triggered |

Worker isolation was set by instruction in each packet; the orchestrator did not verify enforcement.

## 2. Prioritized action plan

No P0: no established blocker. Adoption is held by the gates, not by priority. All fixes are Proposed.

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
|---|---|---|---|---|
| F-08 / P1 / 1A | No stated need for event sourcing or queues | Decline; state the problem first (G-1) | Requirements-Reviewed; fix Proposed | High; all three raised |
| F-01 / P1 / 1A | Queues do not remove near-burst-rate capacity need in budget | Define completion and window; test (G-1, G-3) | Inferred model; Proposed | High within model |
| F-14 / P1 / 1B | Shedding could pass latency while work goes undone | Count every offered request (G-1, G-3) | Inferred; Proposed | High; raised by two |
| F-17 / P1 / 1B | Downstream capacity at 800/s unstated | Get limits from owners (G-2) | Inferred; Proposed | High absence |
| F-06 / P1 / 1A | Marginal p99s give no end-to-end p99 | Measure the whole path (G-3) | Requirements-Reviewed; Proposed | High; all three raised |
| F-02 / P1 / 1A | Added writes may saturate the single writer | Measure CPU, I/O, locks, connections (G-3) | Inferred; Proposed | Medium |
| F-03 / P1 / 1A | Redelivery or replay can repeat external effects | Stable keys; unknowns never auto-resent (G-4) | Inferred; Proposed | High mechanism; reachability Unknown |
| F-20 / P1 / 2 | Downstream key retention may expire before a late retry | Confirm retention exceeds retry age (G-2, G-4) | Inferred; Proposed | Medium; all three raised |
| F-04 / P1 / 1A | Commit and publish can diverge | Durable publish intent if deferring (G-4) | Inferred; Proposed | High mechanism |
| F-05 / P1 / 1A | Thirty-day rollback with in-flight work is unsafe unplanned | Ship changes to old path first; drill (G-5) | Inferred; Proposed | Medium |
| F-07 / P1 / 1A | Asynchrony changes what callers get and when | Decide caller contract (G-1) | Inferred/Assumed; Proposed | Medium |
| F-19 / P1 / 1B | Concurrent calls can leave partial completion | Define compensation before parallelizing (G-4) | Inferred; Proposed | Medium; others not asked |
| F-09 / P1 / 1A | Several stores could each claim "done" | One authority per fact (G-1) | Inferred; Proposed | Medium |
| F-15 / P1 / 1B | Claims can be doubled or stranded | Unique claim; no takeover (G-4) | Inferred; Proposed | Medium; revised in 2 |
| F-16 / P1 / 1B | Record writes load the writer and add latency | Record only where needed; measure (G-3, G-5) | Assumed; Proposed | Medium |
| F-18 / P1 / 1B | Unavailable or full queue behaviour undefined | Define block, reject or fallback (G-4) | Assumed; Proposed | Medium; one raised |
| F-11 / P1 / 1A | Six engineers' capacity to build and run unknown | Commit owners and effort ceiling (G-6) | Inferred; Proposed | Medium |
| F-12 / P1 / 1A | No queue benchmarks, fault tests or telemetry | Measure before any queue (G-4, G-6) | Requirements-Reviewed; Proposed | High |
| F-21 / P1 / synthesis | "Not found" status may race an in-flight call | No resend until call cannot land (G-4) | Inferred; Proposed | Medium; no persona review |
| F-10 / P2 / 1A | Four queues, three calls, no stated roles | Justify each queue or drop (G-1) | Requirements-Reviewed; Proposed | High |
| F-13 / P2 / 1A | Event log retention, growth and restore unaddressed | State requirements; drill restore (G-1, G-6) | Assumed; Proposed | Low |

## 3. Decision gates and first strike

### First strike (Proposed)

Fill in one table for the three calls, with the requirement owner and each downstream owner:

1. Must it finish inside 250 ms?
2. Does it depend on another call?
3. What rate and concurrency can it sustain?
4. Does it deduplicate on a key? For how long, in what scope, and what happens to concurrent duplicates?
5. Does it offer a status query?

**Expected value:** it needs no build. It can show that nothing may be deferred (no case for queues), or that a required downstream cannot take the burst (no design meets the target as stated).

### Decision Gates

All gates block adoption of queues or event sourcing. The consolidated plan and its matrices were assembled by the orchestrator from persona checks and **had no persona review**. Trial counts and cell design are Assumed/Provisional. Every gate is Proposed and unexecuted.

**G-1. Requirements** (F-07, F-08, F-09, F-10, F-13, F-14)
- Method: written decision by the requirement owner.
- Pass: names the problem queues or events solve; which calls define "completed"; the percentile window; the allowed rejection fraction (which may be zero); caller retry policy; whether callers need results or read-your-writes; retention and deletion rules for any event log; one authority for each of "accepted", "effect done" and "request completed"; a named effect, owner and ordering need for each queue.
- If it fails: no adoption. A queue with no named role is not built. Event sourcing with no history requirement is dropped.

**G-2. Downstream owners** (F-03, F-17, F-20)
- Method: documented limits and idempotency behaviour from each owner.
- Pass: each call required inside the budget, once per request, sustains the required rate (at least about 796.6 req/s under F-01's assumptions, plus stated retries). Each deduplicating downstream keeps keys longer than the longest permitted retry, redrive or rollback-drain age.
- If it fails: for capacity, raise the limit, reduce required work or change the requirement. For retention, older items go to reconciliation and are never resent automatically.

**G-3. Burst and overload** (F-01, F-02, F-06, F-14, F-16, F-17)
- Precondition: isolated replica of the writer, sandboxed downstreams reproducing owner-stated limits and latency, and a predeclared abort threshold. Stubs cannot establish real downstream capacity; that is G-2.
- Paths: S is the synchronous path with its intended timeouts, retries and admission control. N is a candidate design, run only if one is proposed.
- Cells (12). Each burst is 800 req/s for 60 s after steady 120 req/s.

| Cell | Path | Condition | Expected |
|---|---|---|---|
| S-A | S | Steady 120 req/s, healthy | Outcome H |
| S-B | S | Burst, healthy | Outcome H |
| S-C1 | S | Burst, downstream 1 timing out | Outcome F |
| S-C2 | S | Burst, downstream 2 timing out | Outcome F |
| S-C3 | S | Burst, downstream 3 timing out | Outcome F |
| N-A | N | Steady 120 req/s, healthy | Outcome H |
| N-B | N | Burst, healthy | Outcome H |
| N-C1 | N | Burst, downstream 1 timing out | Outcome F |
| N-C2 | N | Burst, downstream 2 timing out | Outcome F |
| N-C3 | N | Burst, downstream 3 timing out | Outcome F |
| N-D | N | Burst during projection rebuild (if event-sourced) | Outcome H, no replayed effects |
| N-E | N | Consumers stopped 30 s in burst, then resumed | Outcome H for in-budget work; deferred work drains within its age limit |

- Trials: 10 per cell; a cell passes only if all 10 pass.
- **Outcome H:** each unique offered request counts once from first arrival. At least 99% complete within 250 ms (at most 480 misses in a 48,000-request burst). Rejected, timed-out, unknown and unfinished requests are misses, unless G-1 states an allowed rejection rule, which is then reported separately. No duplicate effects. Writer CPU stays under a predeclared ceiling (open decision).
- **Outcome F:** no duplicate effects; every request ID ends completed, not performed, or unknown with an owner; retries stay within the stated policy; shedding happens only before the first effect. The latency and completion target under fault is an open decision.
- Record offered, accepted, rejected, completed, unknown and retried IDs, plus writer CPU, commit I/O, locks and connections.
- Deferred work drains below measured spare capacity, with a stated maximum age.
- If it fails: the path is not accepted for this load.

**G-4. Effect safety** (F-03, F-04, F-12, F-15, F-18, F-19, F-20, F-21)
- Applies before any queue, automatic retry or parallel call is adopted.
- Matrix: 3 effects (E1, E2, E3) x 15 faults = **45 cells**, ID Ei-Hj. A fault that cannot occur in a design is marked not applicable with the reason.

| Fault | Injection | Expected outcome |
|---|---|---|
| H1 | Crash after effect, before acknowledgement | Redelivery adds no second effect |
| H2 | State commits, publish fails | Work is published later from durable intent |
| H3 | All queues unavailable | Defined block, reject or fallback; no duplicate |
| H4 | Queue full | Defined block or reject; nothing silently lost |
| H5 | Publish acknowledgement times out | Ambiguity resolved without duplicate |
| H6 | Redrive older than key retention | Sent to reconciliation, not resent |
| H7 | Two workers take the same ID | One claim or downstream deduplication; one effect |
| H8 | Crash after claim, before call | Retried if deduplicated; otherwise unknown |
| H9 | Crash after call, before outcome write | Retried if deduplicated; otherwise unknown, not resent |
| H10 | Consumer halted | Alert within predeclared time |
| H11 | Poison message | Isolated and alerted; others continue |
| H12 | Unknowns exceed backlog or age limit | New attempts to that downstream halt |
| H13 | Replay or projection rebuild | No external effect fired |
| H14 | One effect fails after others succeed | Defined compensation or reconciliation completes |
| H15 | Status says "not found" while call in flight | No resend until the call cannot land |

- Trials: 30 per cell; pass only if all 30 meet the expected outcome.
- Common rule: at most one effect per intent ID, counted at the sandbox; every expected ID accounted for.
- Success control: a fault-free request applies each required effect exactly once in the test.
- Open decisions: alert time, backlog and age limits, reconciliation owner and throughput.
- If it fails: that effect is not queued or retried automatically.

**G-5. Thirty-day rollback** (F-05, F-16)
- Order: ship key or record support to the synchronous path first, behind an off switch, and measure it at peak before any queue exists.
- Cells (4): R1 empty queue; R2 in-flight backlog; R3 unknown effects outstanding; R4 rollback during an 800 req/s burst. 10 trials each; all must pass.
- Oracle: the load generator registers every expected request ID before sending it. Each ends retained, completed, not performed and safely resubmitted, unknown with an owner, or an explained injected permanent loss. No expected ID is unaccounted for; matching counts are not enough. For unexpected unavailable records, report a known minimum plus an unknown remainder.
- Pass: no duplicate effects, and the old path reads and serves all state written since cutover, including data as old as 30 days.
- If it fails: rollback requirement unmet; no cutover.

**G-6. Team capacity and operations** (F-11, F-12, F-13)
- Method: capacity commitment, queue benchmarks and a recovery drill.
- Pass: named primary and backup on-call; labelled build and run estimate within a predeclared ceiling; measured effort within it; no unassigned reconciliation or recovery step; queue latency, drain and recovery measured; telemetry for backlog age, redelivery and dead letters. Duties counted: broker upgrades, poison handling, redrive, ordering, schema evolution, projection repair. With an event log: restore within a predeclared time and projected storage growth accepted.
- If it fails: ownership proposed, operational feasibility unknown; no adoption.

### Later hardening (non-blocking)
None identified.

## 4. Evidence, mechanisms and adjudications

### Decisive mechanisms

**F-01, burst arithmetic** (Inferred; task.md:8-9). Assume an empty queue at burst start, constant arrival 800 req/s for 60 s, constant drain rate μ, FIFO order, and p99 judged over the burst requests. The request arriving at time t waits (800 − μ)·t/μ seconds. The 99th-percentile arrival is at t = 59.4 s. A wait of at most 0.25 s needs μ ≥ 800 × 59.4 / 59.65 ≈ **796.6 req/s**, with zero service time. At an illustrative μ = 700, 6,000 requests are queued at 60 s and the last waits about 8.6 s. This applies to each stage that every request must cross inside the budget, queued or not.

**Window caveat** (Inferred). If p99 is measured over a much longer window, the burst can fall inside the 1% tail. With one burst in the window and 120 req/s otherwise, that takes a window of roughly 11 hours or more. G-1 must fix the window.

**F-06** (task.md:10). If the calls run in sequence, the union bound gives only P(sum > 140 ms) ≤ 3%, so 140 ms is not their p99. Local, database and queue time are also excluded.

**F-02** (task.md:11). If the 70% was measured at 800 req/s and CPU scales linearly, per-request CPU can grow at most about 1.43 times before 100%. The usable limit is lower, and another resource may bind first. Saturation also stalls the current path during coexistence and rollback.

**F-16, write cost** (Assumed, unbatched, 800 req/s). The original form (pending, attempted, confirmed for three effects) is up to 7,200 row writes/s. The revised form writes nothing for a deduplicating downstream and up to 1,600 row writes/s per effect that needs a record (4,800 for three). Neither counts a publish intent for deferred work. None is measured.

### Alternatives and their principle checks

| Alternative | First Principles | SRP | DRY | Ruling |
|---|---|---|---|---|
| Event sourcing plus four queues | No supplied invariant needs event history | Completion status spread, unowned | Log, queues, projections compete | Not adopted |
| Universal operation record | Contains uncertainty; does not prevent duplicates | Local owner overlaps downstream | Copies downstream status | Revised to per-effect |
| Per-effect minimal form | Record only where repeat is unsafe | Downstream owns deduplication; local owner holds unknowns | Key plus downstream check is justified redundancy | Accepted as conditional design |
| Records in a second store | Loses atomic commit | Splits ownership | Second authority | Rejected as remedy |
| Keep synchronous; maybe parallel calls | No new state; parallelism changes failure semantics | Unchanged | Unchanged | Accepted as baseline, unproven |

**Per-effect minimal form (Proposed).**
- **Downstream deduplicates:** send a deterministic key (caller-stable request ID plus effect) and retry with it. No pre-call record. The ID and the request must survive caller retry, redelivery and rollback drain.
- **Status query only:** commit an intent before the call, and query before any retry (see F-21).
- **Neither:** commit a unique-key claim before the call and write the outcome after. A claim without an outcome past its age limit is read as unknown and goes to manual reconciliation. No lease takeover, no automatic resend. It may strand calls that were never sent.
- **Cost:** a pre-call commit on the old path means a slow or saturated writer stops those effects on the rollback target too.
- **Limit:** none of this provides exactly-once effects.

### Challenges and rulings

After 1B (before the lock):

| Challenge (by) | Ruling |
|---|---|
| Drop the threshold derived from the 140 ms sum (Larrynator) | Accepted |
| Record does not remove uncertainty; no claim or recovery (Larrynator) | Accepted |
| Record writes understated (Larrynator) | Accepted as an Assumed model |
| Record on both paths changes the rollback target (Larrynator) | Accepted |
| P0 not established for burst and duplicate findings (Larrynator) | Accepted; Curlytron conceded |
| Only stages crossed in budget need burst rate (Curlytron) | Accepted |
| Do not move records to a second store (Curlytron) | Accepted |
| Outbox is cheaper only for measured, deferrable work (Curlytron) | Accepted |
| Queue telemetry not needed for today's decision (Curlytron) | Revised: not to decline; still needed to adopt |
| Load test needs isolation, stubs, abort threshold (Moebot) | Accepted |
| Parallel calls and synchronous overload need handling (Moebot) | Accepted |
| Effects need an owned, age-bounded "unknown" outcome (Moebot) | Accepted |
| 1.43 ceiling is conditional; CPU may not bind first (Moebot) | Accepted |

After the lock (phase 2):

| Challenge (by) | Ruling and basis |
|---|---|
| Age limit bounds escalation, not resolution (Larrynator) | Accepted: added backlog limit and stop action |
| Record should not be the default (all three) | Accepted: per-effect form |
| Lease (Larrynator) against no lease takeover (Curlytron) | Revised: expiry may mark unknown, never authorizes resend |
| Downstream stays the authority on effects (Moebot) | Accepted: narrows "one authority replaces several" |
| Pre-call commit burdens the rollback path (Moebot) | Accepted |
| Deferral moves load; shed only before first effect (Moebot) | Accepted |
| Stubs cannot prove downstream capacity (Larrynator, Curlytron) | Accepted: separate G-2 |
| Latency needs a completion denominator (Larrynator, Curlytron) | Accepted: rejections count as misses by default |
| 7,200 is not the cost of every record form (Curlytron) | Accepted |
| Deferred work still needs a durable publish intent (Curlytron) | Accepted |

### Locked issues, outcome
- **A (effect status, rollback, writer cost):** converged on the per-effect form. Open: downstream behaviour, unknown-outcome rate, reconciliation throughput, write cost.
- **B (burst and overload):** converged on one offered-request denominator and on testing the synchronous path too. Open: window, completion definition, rejection allowance, downstream limits.

## 5. Finding dispositions and coverage

Basis/support: O Observed, I Inferred, A Assumed; RR Requirements-Reviewed, U Unreviewed (model or mechanism not tied to a supplied input beyond worker reasoning). Status is adjudication / disposition.

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | Under-rate stage completes burst work late | I / RR | High in model | Unknown | P1 | Revised / Action planned |
| F-02 | - | 1A | New writes saturate single writer | I / RR | Medium | Unknown | P1 | Revised / Action planned |
| F-03 | - | 1A | Redelivery or replay repeats effects | I / RR | High mechanism | Unknown | P1 | Revised / Action planned |
| F-04 | - | 1A | Commit and publish diverge | I / U | High mechanism | Unknown | P1 | Accepted / Action planned |
| F-05 | - | 1A | Rollback cannot reconcile state and in-flight work | I / RR | Medium | Unknown | P1 | Revised / Action planned |
| F-06 | - | 1A | Marginal p99s give no chain p99 | O inputs, I / RR | High | Not applicable | P1 | Accepted / Action planned |
| F-07 | - | 1A | Asynchrony changes caller contract | I, A / RR | Medium | Unknown | P1 | Accepted / Unresolved |
| F-08 | - | 1A | No requirement necessitates the design | O absence, I / RR | High | Not applicable | P1 | Revised / Action planned |
| F-09 | - | 1A | Competing authorities for completion | I / U | Medium | Unknown | P1 | Accepted / Action planned |
| F-10 | - | 1A | Four queues lack stated roles | O / RR | High | Not applicable | P2 | Accepted / Action planned |
| F-11 | - | 1A | Team build and run capacity unknown | I from O / RR | Medium | Unknown | P1 | Accepted / Unresolved |
| F-12 | - | 1A | No benchmarks, fault tests, telemetry | O / RR | High | Not applicable | P1 | Revised / Action planned |
| F-13 | - | 1A | Event log retention, growth, restore open | A / RR | Low | Unknown | P2 | Accepted / Deferred |
| F-14 | - | 1B | Shedding or retries distort latency result | I / RR | High | Unknown | P1 | Accepted / Action planned |
| F-15 | - | 1B | Record claims doubled or stranded | I / U | Medium | Unknown | P1 | Revised / Action planned |
| F-16 | F-02 | 1B | Record writes add load and latency | A / U | Medium | Unknown | P1 | Revised / Action planned |
| F-17 | - | 1B | Downstream capacity at burst unstated | I / RR | High | Unknown | P1 | Accepted / Action planned |
| F-18 | - | 1B | Queue failure behaviour and shared failure domain undefined | A / U | Medium | Unknown | P1 | Accepted / Action planned |
| F-19 | - | 1B | Parallel calls leave partial completion | I / U | Medium | Unknown | P1 | Accepted / Action planned |
| F-20 | - | 2 | Key retention or semantics too weak for late retry | I, A / U | Medium | Unknown | P1 | Accepted / Action planned |
| F-21 | - | synthesis | Status "not found" races in-flight call, then resend | I / U | Medium | Unknown | P1 | Pending / Action planned |

### History and aliases
- **Aliases:** F-01 L-1, CU-1, M-1. F-02 L-2, CU-3, M-2. F-03 L-3, CU-2, M-3. F-04 L-3. F-05 L-4, CU-2, M-3. F-06 L-5, CU-5, M-7. F-07 L-6, CU-9, M-8. F-08 L-7, CU-4, M-4. F-09 L-7, CU-3. F-10 L-7, CU-8. F-11 L-8, CU-7, M-5. F-12 CU-6, M-6. F-13 M-9. F-14 L-9, CU-10. F-15 L-10. F-16 CU-11. F-17 M-10. F-18 M-11. F-19 Moebot 1B. F-20 L-11, M-12, CU-12. F-21 orchestrator.
- **Priority:** L-1 and CU-1 suggested P0, as did CU-2; registered P1.
- **F-01 (1B):** narrowed to stages crossed inside the budget; derived 140 ms variant dropped.
- **F-02 (1B):** ceiling made conditional; current-path stall restored.
- **F-03 (1B, 2):** owned "unknown" outcome added.
- **F-05 (1B, 2):** rollback writer cost added; "old path cannot read state" applies only if new state is sole authority; record dependency on old path added.
- **F-06 (1B):** downstream capacity split out as F-17.
- **F-07 (1B):** added branch: if callers need results, queues keep the dependency and add hops.
- **F-08 (1B):** outbox counts as cheaper only for measured, deferrable work.
- **F-12 (1B):** blocks queue adoption, not the decision to decline.
- **F-15, F-16 (2):** limited to effects needing a record; lease takeover excluded; cost figures revised.
- **F-13 deferral:** relevant only if event sourcing is revived; G-1 and G-6 then test it.

### Coverage
- **Inspected:** task.md (all supplied inputs) and the skill instructions.
- **Searches:** none; no code or external sources.
- **Excluded:** product choice of broker or event store, security and data classification beyond retention, cost in money, code-level design.
- **Checks executed:** arithmetic only (rates, bounds, write counts). G-1 to G-6 not executed.

## 6. Unresolved disagreements and remaining blind spots

No material disagreement remains open. Personas did not review F-21, the consolidated gates, or the final wording of the per-effect form, so none of these is labelled consensus.

Blind spots: what the three calls do; why the change was proposed; current latency and error rate; whether 70% CPU was measured at 800 req/s; how often the burst occurs; the percentile window; downstream behaviour; unknown-outcome rate. Model-family diversity is unknown.
