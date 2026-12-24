# Decision review: event sourcing plus four durable queues

## Part 1: Decision brief

### Recommendation

**Do not adopt event sourcing plus four durable queues to replace the three synchronous calls on the current evidence.** Keep the existing data store as the record of truth, settle what the system must guarantee, and measure the current path first. Confidence is high that adoption is not yet justified. It is only medium that no narrower use of a queue is warranted, because nobody has said what the three calls do.

### Why

1. **No stated problem needs it.** Nothing asks for audit history, replay or reconstructing past states, which is what event sourcing provides. No failure of today's design is reported, and whether it meets the 250 ms target (the time within which 99% of completed work must finish) is unknown.
2. **Queues do not add capacity for this burst.** A queue moves waiting from the caller into a backlog. In a simplified model (steady 800 requests per second for 60 seconds, one first-in-first-out stage, empty at the start, zero processing time, target judged over the burst's own requests), that stage must handle about 797 requests per second to stay within 250 ms. The conclusion weakens if some work may finish later or the target is measured over a much longer period.
3. **The database may be the limit, and this design could load it more.** The single writer is already at 70% CPU at peak. Writing events, tracking messages, detecting duplicates and replaying could add load. How much is unmeasured.
4. **Repeated external actions are a live risk.** Exactly-once delivery to outside systems is unavailable, so retries, redelivery or replay can perform an action twice unless each receiving system can recognize the repeat or you can check what happened. Today's synchronous retries, if any, have a similar problem.
5. **Going back is harder than redeploying.** You require rollback over 30 days. The old path must be able to read and continue whatever the new one created, including unfinished messages. Actions already sent outside cannot be undone.
6. **Six engineers would carry it with no added help,** and there are no queue benchmarks, failure tests or monitoring. The operating effort has not been estimated.

The given downstream figures (99th-percentile times of 35, 45 and 60 ms) do not add up to a 99th percentile for the whole request, so they show neither that there is spare time nor that there is none.

### What to do

Items 1 to 6 all block adoption. They also apply, where relevant, to any smaller change.

1. **Start here: the decision owner writes down the missing rules.**
   - What problem prompted the proposal, and whether history or replay is required.
   - What "completed" means, and over which requests and time period the 250 ms target is judged.
   - The minimum share of requests that must complete, whether requests may be rejected at peak, and the deadline for each accepted one.
   - What "30-day rollback" means: reverting the design at any time in 30 days, or reversing 30 days of data.
   - For each of the three calls: whether it depends on the others, whether it may finish after the response, whether a repeat is tolerable, and what happens if only some succeed.
2. **Measure the current path** at 120 requests per second and through the 800 per second, 60-second burst: end-to-end times, completed, rejected and failed counts, and database CPU. Use stand-ins or sandboxes so no real external actions fire. Stand-in results do not show that the real downstream systems can take the load, so confirm that separately.
3. **Make external actions safe to repeat.** Find out what each downstream system supports: a stable request key, or a way to look up whether the action happened. Where neither exists, do not retry blindly; define how an unknown outcome is resolved or explicitly accepted. Any record needed for this adds database writes, which must be measured.
4. **Decide the smallest change from the results.** If the current path meets the agreed targets, latency and burst give no reason to change it, though outage isolation or a history need could still. If it falls short, consider, in this order:
   - Added capacity where the measurement shows the need.
   - Running independent calls at the same time, with a limit and a deadline per call. This can cause actions that a one-after-another path would have skipped after an earlier failure.
   - Rejecting excess load, only within the limit set in item 1.
   - For one action allowed to finish later: record it in the same database transaction as the change, and have one worker send it, with capped retries and a holding area for failures.

   None of these has been tested.
5. **Before releasing any change, rehearse failures and rollback,** including unfinished, held and unknown-outcome work. Check request by request, not just totals.
6. **Get a named owner and a real time commitment** for building, on-call and recovery.

What can wait: working out the purpose of the fourth queue and how a shared message broker behaves when full or down matters only if a queue design is still being considered. It must be settled before that design is adopted.

### What would change this

Reconsider if all of these become true: a named requirement the simpler path cannot meet (for example replayable history, or isolation from a downstream outage); agreed completion and measurement rules; measured database and processing capacity with the new design under burst; safe handling of repeats for each external action; a rehearsed 30-day rollback; and committed team capacity. Event sourcing and queues should be decided separately.

The cost of waiting is that any current exposure to bursts or downstream outages stays in place.

### How far to trust it

This is a review of the stated requirements only. No code, design, monitoring data or downstream documentation was examined, and nothing was run. The figure of about 797 requests per second is arithmetic on a simplified model, not a measurement. Three independent first analyses reached the same recommendation and then challenged each other; agreement is not proof. The challenges narrowed several claims, and the reviewers did not see the final wording. The detailed test plan below has not been reviewed by them.

The supporting record follows in Part 2.

---

## Part 2: Review record

### 1. Verdict and scope

- **Verdict:** Do not adopt as proposed (Requirements-Reviewed; no design selected for adoption; implementation unverified).
- **Mode:** A, isolated workers with relayed packets. Strategy anchoring. Stage: adoption. Breadth: focused.
- **Roster:** Larrynator, Curlytron, Moebot. All 1A and 1B contributions received on first attempt. Shempomatic not added (bounded adopt/do-not-adopt question). No missing personas.
- **Model-family mix:** not recorded; assume possible shared-family blind spots.
- **Artifact:** task.md (unversioned).
- **Phases:** 1A, 1B, adjudication and lock. Lock selected zero issues (No Material Friction), so Iteration 2 was skipped. 1C not applicable. Iteration 3 not triggered.
- **Coverage limits:** no code, design, telemetry, downstream contracts or external sources; no searches; no checks executed.
- **Aliases:** L-n (Larrynator), C-n (Curlytron), M-n (Moebot). C-n are finding aliases, not Shempomatic concepts.

### 2. Prioritized action plan

No P0 is established. Gates, not priority, hold the adoption path. All fixes are Proposed. "RR" means Requirements-Reviewed.

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P1 / 1A | Queues add no capacity for in-budget work | Size completion path near peak, or change contract | Inferred; RR; G2 | High within model |
| F-02 / P1 / 1A | New writes may saturate the 70% writer | Measure all added writes, drain, replay | Observed+Inferred; RR; G2 | Medium |
| F-03 / P1 / 1A | End-to-end p99 and benefit unknown | Measure current path first | Inferred; RR; G1 | High; Curlytron, Moebot proposed P2 originally |
| F-04 / P1 / 1A | Redelivery, retry, replay can duplicate effects | Keys or reconciliation; no blind retry | Inferred; RR; G3 | High |
| F-05 / P1 / 1A | Rollback must preserve state and in-flight work | Keep legacy-readable state current and checked | Inferred; RR; G4 | Medium |
| F-06 / P1 / 1A | Undefined p99 window can hide burst misses | Define window and population | Inferred; RR; G0 | High gap; masking conditional |
| F-07 / P1 / 1A | "Completed" undefined; async changes caller contract | Define completion and caller visibility | Inferred; RR; G0 | Medium |
| F-08 / P2 / 1A | Fourth queue and queue mapping unexplained | Require mapping, retry policy, state owner | Observed+Inferred; RR; G5 | Medium |
| F-08a / P1 / 1B | Dependency order and needed results unknown | State call graph | Inferred; RR; G0 | High gap |
| F-09 / P1 / 1A | No benchmarks, fault injection or telemetry | Build evidence and telemetry | Observed; RR; G2, G3, G5 | High |
| F-10 / P1 / 1A | Six engineers absorb unestimated operations | Estimate; commit owners; drill | Observed+Inferred; RR; G6 | Low-Medium |
| F-11 / P2 / 1A | Broker failure or full behavior undefined | Define block, shed or fallback | Assumed; RR; G5 | Medium |
| F-12 / P1 / 1A | No requirement justifies event sourcing | Keep current state authoritative | Observed+Inferred; RR; G0 | High |
| F-13 / P1 / 1B | No partial-completion rule across three effects | Name rule and state owner | Inferred; RR; G0, G3 | High gap |
| F-14 / P1 / 1B | No overload, loss or rejection contract | Set completion floor, rejection limit, deadline | Inferred; RR; G0, G2 | High gap |
| F-15 / P1 / 1B | "Thirty-day rollback" undefined | Owner defines scope and preserved state | Observed+Inferred; RR; G0 | High |
| F-16 / P2 / 1B | Concurrency creates new partial-failure effects | Define abort/compensation before parallelizing | Inferred; RR; G3 | Medium |
| F-17 / P1 / 1B | Stubbed load tests cannot prove downstream capacity | Stub effects; confirm downstream capacity separately | Inferred; RR; G2 | No worker rating; orchestrator: High |

**Proposed alternative (ordered, untested):** (1) keep current state authoritative; (2) stable idempotency keys with a per-downstream unknown-outcome rule (query, reconcile or accept), durably recording what is needed before the call; (3) add capacity where measurement shows need; (4) bounded concurrent calls with per-call deadlines, only if independent in data, authorization and failure semantics; (5) explicit rejection only within the owner's limit; (6) for a named deferrable effect only, a transactional outbox with one consumer path, capped retry and parking. No event sourcing.

### 3. Decision gates and first strike

**First strike (G0):** a one-page decision sheet from the decision owner. Expected value: it costs little, fixes the pass criteria for every later test, and may end the proposal or remove the alternative's concurrency or deferral options.

All gates are Proposed and unexecuted. Moebot proposed G1 to G4 and G6 in outline; the consolidation, matrices, trial counts and G0/G5 as written here had no persona review.

#### Decision Gates (block adoption or release)

| Gate | Claim and method | Acceptance | If it fails |
| --- | --- | --- | --- |
| G0 | Requirements (F-06, F-07, F-08a, F-12 to F-15); written decision | All items below answered | No adoption |
| G1 | Need and baseline (F-03); matrix W, current path | Result recorded against G0 targets | No justified change without it |
| G2 | Capacity (F-01, F-02, F-09, F-14, F-17); matrix W, candidate | Cell criteria below | Reject or redesign candidate |
| G3 | Effect safety (F-04, F-09, F-13, F-16); matrix E | Identity oracle passes every trial | That effect stays unchanged, unqueued, no blind retry |
| G4 | Rollback (F-05); matrix R | Identity oracle passes every trial | No adoption |
| G5 | Queue design, if any (F-08, F-09, F-11); review plus matrix Q | Items below defined and demonstrated | No queue adoption |
| G6 | Capacity of team (F-10); commitment and drill | Named primary and backup; drill within preset effort ceiling | Narrow or drop |

**G0 items:** problem being solved and any history/replay requirement; definition of "completed" and caller visibility; p99 window and population (including how late, rejected and parked work count); minimum completion fraction, rejection limit, per-request deadline; rollback meaning, trigger window, state and in-flight work preserved; call dependency graph, needed results, deferrable effects; permitted duplicate outcome per effect (zero where intolerable); partial-completion rule and its owner; writer CPU ceiling; engineering effort ceiling. Thresholds are open decisions. G1 cannot alone show there is no problem: outage coupling or a history need could survive a passing baseline.

**Identity oracle:** the load generator records every request identity before sending. Each must end as completed, explicitly rejected, parked with an owner, retained pending within its deadline, or an explained injected permanent loss. Stubs record each effect by request and effect identity; duplicates and partial sets must fall within the G0 rules. None unaccounted for. Totals alone do not pass. A duplicate does not pass merely because it is explained.

**Matrix W (workload), 5 cells; 3 runs each (Assumed / Provisional).** Effects go to stubs or sandboxes.

| Cell | Path and load | Expected outcome |
| --- | --- | --- |
| W1 | Current, 120 rps steady | Baseline recorded: end-to-end p99, counts, writer CPU |
| W2 | Current, 120 rps, 800 rps for 60 s (48,000), 120 rps until drained | Same measures recorded and compared with G0 targets |
| W3 | Candidate, 120 rps steady | Meets 250 ms p99, completion floor, CPU ceiling |
| W4 | Candidate, W2 profile including drain | As W3, plus rejection limit and deadlines; accepted/completed/rejected/parked reported |
| W5 | Candidate, W2 profile with concurrent replay or rebuild | As W4; if no replay or rebuild exists, record not applicable |

The candidate includes every added write, including idempotency and outcome records, not only any outbox. Stubbed results do not establish real downstream capacity or latency: G2 also needs each downstream owner's quota or capacity evidence for 800 rps.

**Matrix E (effect faults), 3 downstreams (35, 45, 60 ms) x 4 faults = 12 cells; 30 trials each (Provisional); pass only if all 30 meet the oracle.**

| Cell IDs (downstream 35 / 45 / 60) | Fault | Expected outcome |
| --- | --- | --- |
| E1 / E2 / E3 | Crash after effect, before acknowledgment or response record | Repeat suppressed or reconciled per G0 |
| E4 / E5 / E6 | Timeout with effect applied, followed by retry | No repeat beyond permitted; unknown outcome resolved or parked |
| E7 / E8 / E9 | Downstream unavailable past deadline | Capped retry or explicit failure; parked work owned |
| E10 / E11 / E12 | This call fails, others issued or succeeded | Partial-completion rule applied; no unrecorded partial set |

Success control E0 (outside the 12): 30 no-fault requests must each complete all intended effects once, so a fix that disables work cannot pass.

**Matrix R (rollback to old path), 4 cells; 30 trials each (Provisional).**

| Cell | State at cutover | Expected outcome |
| --- | --- | --- |
| R1 | Completed new-path state | Old path reads and continues it correctly |
| R2 | In-flight or queued work | Drained or transferred; no loss or impermissible repeat |
| R3 | Parked work | Retained, owned, and resolved or visibly pending |
| R4 | Unknown outcomes and keys, then client retry | Old path honors them; no impermissible repeat |

Also required for G4: retention of state, keys and messages demonstrably covers the G0 rollback window (artifact check of configured retention against that window).

**G5 items:** purpose and mapping of each queue including the fourth; ordering; retry and dead-letter policy; single owner of completion state; consumer capacity; telemetry for backlog age, redelivery, dead-letter growth and consumer stall; behavior when full or unavailable. **Matrix Q, 3 cells, 30 trials each (Provisional):** Q1 broker unavailable, Q2 broker full, Q3 consumer stalled. Expected in each: the defined block, shed or fallback occurs, the matching alert fires, and the oracle passes.

Passing finite matrices means no failure was observed in those cells, not that none can occur.

#### Later Hardening

None identified.

### 4. Evidence, mechanisms and adjudications

**Anchors re-read at adjudication:** the observed inputs in task.md (120 rps; 800 rps for 60 s; p99 250 ms; 35/45/60 ms; writer 70%; no headcount; 30-day rollback; no exactly-once; no benchmarks, injection or telemetry). All other mechanisms are inferences or assumptions from these.

**F-01 model.** Assumed: fluid FIFO, one stage, empty start, constant arrivals 800/s and capacity μ < 800/s, p99 over burst requests only, zero service time. Arrival at second t waits t(800−μ)/μ; the 99th-percentile arrival is at about 59.4 s, so μ ≥ 800×59.4/59.65, about 797/s. Illustration at assumed μ = 600/s: backlog 12,000, last wait 20 s, drain 25 s once arrivals fall to 120/s. The bound applies to work inside the completion boundary; changing the boundary is the other branch.

**F-06 qualifier.** Assuming 120/s covers a day, one burst is about 0.46% of roughly 10.4 million requests. A daily p99 could then pass with every burst request late only if off-burst misses are small enough (below about 0.54% with one burst, much less with two); three fully late bursts exceed 1%. Burst frequency is unstated.

**F-03 bound.** If the three percentiles describe the same requests, a union bound gives at most 3% of summed serial latencies above 140 ms (p97), not a p99, and excludes local and database time.

**Principle check (assessed before ruling).**

- **Proposal (event sourcing plus four queues).** First Principles: no stated invariant requires an event log; queues tolerate slowness for deferrable work but neither add capacity nor remove duplicates. SRP: authority for state and "done" would split among log, store, projections and queue position unless a design names owners, or the log wholly replaces the store. DRY: during rollback, transition rules would live in legacy code and event handlers (Inferred). Ruling: not selected.
- **Narrower alternative.** First Principles: addresses repeats and, only if needed, deferral. SRP: existing writer remains the state authority; outcome and partial-completion state need one named owner. DRY: idempotency and retry policy in one component; downstream deduplication is a justified second check. No debt obligation identified. Ruling: proposed for evaluation, gated, not adopted.
- **Incumbent.** First Principles: no unmet requirement has been shown; that it meets the target is not established. SRP: request owner holds completion state. DRY: one state representation, assuming no other exists.

**Challenges.** All 19 were ruled Accepted (upheld). Cu = Curlytron, La = Larrynator, Mo = Moebot.

| # | Challenge | Effect on record |
| --- | --- | --- |
| 1 | Cu: "orders of magnitude" holds only for illustrative C = 400 | F-01 severity generalization dropped |
| 2 | Cu: baseline pass removes only latency/burst case | G1 narrowed |
| 3 | Cu: 311 million is request volume, not reconcilable state | F-05 figure dropped; burden conditional on divergence |
| 4 | Cu: "explained duplicate" must not pass | Per-effect duplicate rule in G0, oracle |
| 5 | Cu: keeping effect off queue does not make it safe | G3 failure branch adds no blind retry |
| 6 | Cu: "likely cliff" exceeds evidence | F-02 stated as unmeasured constraint |
| 7 | La: independence must cover failure and authorization | Alternative narrowed; F-16 related |
| 8 | La: rejection not shown permitted | F-14; rejection limit gate |
| 9 | La: key/outcome writes also load writer | F-02, G2 cover them |
| 10 | La: legacy-authoritative is not the only safe variant | F-05 narrowed to current, checked legacy-readable state |
| 11 | La: switch-back needs keys and unresolved outcomes handled | R4 added |
| 12 | La: baseline question merits P1 | F-03 stays P1 |
| 13 | Mo: daily-masking claim is conditional | F-06 qualified |
| 14 | Mo: rollback burden depends on which store is authoritative | F-05 case-qualified |
| 15 | Mo: writer test lacked pass criterion | G2 p99 plus preset CPU ceiling |
| 16 | Mo: load tests must not fire real effects; stubs limited | F-17; G2 |
| 17 | Mo: durable redelivery differs from synchronous retry | F-04 adds delayed, post-caller, post-rollback repeats |
| 18 | Mo: dependency order is P1 | F-08a split at P1; F-08 stays P2 |
| 19 | Mo: incumbent "meets requirement" not established | Incumbent check reworded |

**Dissent and trade-offs.** Curlytron argued that if events became authoritative, keeping the old model removes much of the reason to adopt event sourcing now; its stronger claim that only a legacy-authoritative design is safe was narrowed (#10), since updating the legacy schema in the same writer transaction could also work at unmeasured writer cost. A separate event store may relieve the writer but adds a second system and dual-write consistency risk. Writer saturation would hit all writes, including a legacy rollback path sharing it. Curlytron held the unexplained fourth queue alone at P2. Larrynator noted asynchronous hops add delay and do not remove serial work. No claim is marked consensus: no persona saw the adjudicated wording.

No challenges were raised after the lock.

### 5. Finding dispositions and coverage

"Action planned" means recommended, not applied. Reachability is Unknown unless stated.

| ID | Parent | Aliases | Adjudication | Disposition and history |
| --- | --- | --- | --- | --- |
| F-01 | - | L-1, C-1, M-1 | Revised | Action planned; contract branch restored |
| F-02 | - | L-2, C-4, M-3 | Revised | Action planned; shared rollback failure domain restored |
| F-03 | - | L-3, C-7, M-7 | Accepted | Action planned; reachability not applicable |
| F-04 | - | L-4, C-5, M-4 | Revised | Action planned |
| F-05 | - | L-5, C-3, M-2 | Revised | Action planned; retention condition restored |
| F-06 | - | L-6 | Revised | Unresolved, owner decision |
| F-07 | - | L-7 | Accepted | Unresolved, owner decision |
| F-08 | - | L-8, C-8 | Revised | Deferred until a queue design exists |
| F-08a | F-08 | M-8 | Accepted | Unresolved; split from F-08 |
| F-09 | - | L-9 (part), C-6, M-5 | Accepted | Action planned; reachability not applicable |
| F-10 | - | L-9 (part), C-9, M-6 | Accepted | Unresolved, needs capacity commitment |
| F-11 | - | M-9 | Accepted | Deferred until a queue design exists |
| F-12 | - | L, C-2, M recommendations | Accepted | Action planned; reachability not applicable |
| F-13 | - | L-10 | Accepted | Unresolved, owner decision |
| F-14 | - | L-11, C-10 | Accepted | Unresolved, owner decision |
| F-15 | - | M-10 | Accepted | Unresolved, owner decision |
| F-16 | - | C-11 | Accepted | Action planned, applies to concurrency option |
| F-17 | - | Mo stub challenge | Accepted | Action planned |

F-13 to F-17 arose in 1B and received no further cross-critique.

**Coverage.** Inspected: task.md and the worker contributions. Excluded: implementation, design documents, telemetry, downstream contracts, staffing data, external precedents. Searches: none. Checks executed: none. Skipped: all of G0 to G6.

### 6. Unresolved disagreements and remaining blind spots

- No open dispute on the verdict. Priority and wording after adjudication were not re-confirmed by personas.
- Unknown: the motivating problem, what the three calls do and depend on, current performance and retry behavior, downstream idempotency support and capacity, burst frequency, write cost per request, and team capacity.
- The model-family mix is unrecorded, so agreement may reflect shared blind spots.
