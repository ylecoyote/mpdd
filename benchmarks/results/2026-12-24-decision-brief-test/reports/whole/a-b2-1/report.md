# Event sourcing and four durable queues: decision review

## Part 1: Decision brief

### Recommendation

Do not adopt event sourcing plus four durable queues now. Keep the three synchronous calls while you settle what the system must do and measure what it can do. This is a hold, not proof that the proposed design cannot work, and it is not a finding that the current system is good enough.

### Why

1. **A queue does not buy time under this latency target.** The 250 ms budget (99th percentile, "p99") applies to completed work, so time spent waiting in a queue counts. Suppose the target is judged on the requests arriving during the 60-second burst of 800 requests per second, work is served in arrival order at a steady rate, and the queue starts empty. Then every required step must handle at least about 797 requests per second, even with zero processing time. At an illustrative 700 per second, 6,000 requests pile up and the last one waits about 8.6 seconds. The same floor applies to the current synchronous calls.
2. **The database has little room.** The single writer is already at 70% CPU at peak. If CPU rises in proportion to work, total CPU per request can grow at most about 1.43 times before the writer is full, or about 1.14 times with an assumed 80% operating ceiling. Event storage, derived tables, duplicate-tracking records and rollback writes could all add to it. How much they add has not been measured, and it is not stated that the 70% was measured during the 800-per-second burst.
3. **Repeated external effects and rollback have no rule.** Exactly-once external effects are unavailable. Redelivered or replayed work can therefore repeat an effect. Going back within 30 days also needs a plan for queued, half-done and already-performed work, and for keeping the old data current.
4. **Nothing supplied calls for either technology.** No stated requirement needs event history, and no stated outage or coupling problem needs queues. These are two separate decisions.
5. **Six engineers would take on an unsized workload.** Queues, failed messages, replay, event format changes and on-call have no owner or effort estimate. There are no queue benchmarks, failure tests or queue monitoring.

### What to do

Items 1 to 3 come before any adoption decision. Items 4 to 6 block adoption of whichever change you then pursue.

1. **Start here: get written answers from whoever owns the requirements.**
   - Does "completed" mean all three effects are done, or only that the request was accepted?
   - Over what time window and which requests is the p99 measured?
   - May a request be refused, lost or finished late? What share of refused, failed or timed-out requests is acceptable?
   - How often can the burst recur?
   - What problem is this meant to solve, and does anything require event history?
   - Does "30-day rollback" mean being able to return to the old design within 30 days, or undoing 30 days of data?
2. **Write down how the three calls behave today.** Record their order, whether one depends on another, whether a failure stops later calls, what the caller needs back, and what happens to half-finished requests. For each downstream service, establish whether it honors a repeat-safe operation ID, and its capacity at 800 requests per second.
3. **Measure the current system.** Trace end-to-end time and database CPU by source, then run 800 requests per second for 60 seconds. The test must be able to show that the current system fails.
4. **If a change is needed, test this smaller one first.** It is a candidate, not a validated fix.
   - Run calls concurrently only where their data, preconditions and failure behavior are all independent. Otherwise a failed first call may no longer prevent a later effect.
   - Add deadlines and concurrency limits. Refuse excess requests only if the business has agreed, and count every refusal. These limits contain overload but add no capacity.
   - Give each operation one repeat-safe ID, with a named service responsible for resolving unknown outcomes. The ID helps only where the downstream honors it.
   - Use one outbox table and one queue only for work proven safe to finish later, with its own completion target.
5. **Before release, prove behavior under load and failure.** Add monitoring first. Then test crashes, timeouts with unknown outcomes, failed calls and, where queues exist, redelivery, stuck messages and replay. Check each operation and effect individually, not only totals. For each downstream that cannot deduplicate, state whether to retry, hold or compensate, and who accepts the remaining risk.
6. **Before release, prove the team can roll back and operate it.** Rehearse rollback with queued, half-done, failed and already-performed work. Name primary and backup on-call, set an effort limit and measure against it.

Two lower-priority items remain in the record: why there are four queues for three calls, and how much event history would have to be stored and replayed.

### What would change this

The case against the bundle would weaken if all of these held: a stated requirement needs event history or decoupling; some work may finish after 250 ms, or the measurement window makes the burst matter much less; measurements show database and downstream capacity; and failure tests, a rollback rehearsal and a staffing commitment pass.

The window matters. One 60-second burst is about 0.46% of a day's requests if 120 per second is a daily average that includes it. A daily p99 could then pass while every burst request is slow. Three such bursts would be about 1.39%, so this depends on how often they occur.

If work may be late but must never be refused or lost, a durable queue becomes a serious candidate, even without event sourcing.

### How far to trust this

Only the written requirements were read. No code, design or running system was supplied, and nothing was executed. The capacity figures are hand arithmetic under the assumptions stated above. The three independent reviewers all advised holding. Their model families were not recorded, so their agreement should not be treated as independent confirmation. The final wording of the smaller alternative and the combined test plan were not reviewed by them.

The supporting record follows in Part 2.

---

## Part 2: Review record

### 1. Verdict and scope

**Verdict:** hold adoption of event sourcing plus four queues; Requirements-Reviewed; no design selected or verified. The revised synchronous baseline is the first candidate to measure.

| Item | Record |
|---|---|
| Mode | A, relayed isolated workers |
| Active personas | Larrynator, Curlytron, Moebot; none missing |
| Not activated | Shempomatic (one named adopt-or-not proposal) |
| Model-family mix | Not recorded in the trace; no diversity claimed |
| Artifact | task.md, lines 3 and 7-15 re-read at adjudication; no version identifier |
| Anchoring, stage, breadth | Strategy; adoption; focused |
| Phases | 1A, 1B, adjudication run. 1C not applicable. 2 skipped (No Material Friction). 3 not triggered |
| Verification | All checks Proposed, unexecuted. Arithmetic re-checked by hand by the orchestrator |

### 2. Prioritized action plan

Basis: Inf = Inferred, Obs = Observed, Asm = Assumed. All support is Requirements-Reviewed and all fixes are Proposed. No finding is P0. P1 findings with a gate hold adoption through that gate. Round is where the finding originated.

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
|---|---|---|---|---|
| F-01 / P1 / 1A | Backlog counts toward completed-work p99 | Size every required stage for burst | G1, G2; Inf | High arithmetic; applicability open |
| F-02 / P1 / 1A | Added load on writer at 70% CPU | Measure CPU per request by source | G2; Inf | Medium |
| F-03 / P1 / 1A | Redelivery, crash or replay repeats external effects | Operation-keyed rule per downstream | G3; Inf | High need |
| F-04 / P1 / 1A | Rollback lacks state, in-flight and effect rules | Define semantics; keep legacy current; drill | G4; Inf | High need |
| F-05 / P1 / 1A | Marginal p99 sum is not chain p99 | Measure end to end | G2; Inf | High |
| F-06 / P1 / 1A | No requirement calls for either technology | State problem; decide separately | G1; Obs absence | High |
| F-07 / P2 / 1A | Fourth queue unexplained | Justify or remove | G6; Obs | High |
| F-08 / P1 / 1A | Dependencies, ordering, response and partial success unspecified | Document call contract | G6; Obs absence | High for absence |
| F-09 / P1 / 1A | No capacity or ownership for new operations | Commit owners, effort, on-call | G5; Inf | Medium |
| F-10 / P1 / 1A | No benchmarks, fault injection or queue telemetry | Instrument before any cutover | G2, G3; Obs, Inf | High |
| F-11 / P2 / 1A | Event volume drives retention and replay time | Size retention; time replay | G4; Inf | Medium |
| F-12 / P1 / 1A | Recurrence and overload behavior undefined | Define limits, backoff, expiry, shedding | G1, G2; Asm | Medium |
| F-13 / P1 / 1A | p99 window and population undefined | Fix window before testing | G1; Inf | High |
| F-14 / P1 / 1A | Database write plus publish can lose work | Outbox or equivalent; count its load | G2, G3; Inf | Medium |
| F-15 / P1 / 1A | Downstream capacity at burst rate unstated | Obtain limits; test at peak | G2, G6; Asm | Low |
| F-16 / P1 / 1B | Concurrency can remove serial short-circuit guard | Require independent failure semantics | G3, G6; Asm | Medium; not cross-critiqued |
| F-17 / P1 / 1B | Partly completed operations have no owner | Request owner records and reconciles | G3; Inf | Medium; not cross-critiqued |
| F-18 / P1 / 1B | Incumbent not shown to meet target | Run same burst test on incumbent | G2; Obs absence | High; not cross-critiqued |
| F-19 / P1 / 1B | Refused or failed requests uncounted | Set counting rule and caps | G1, G2; Obs, Inf | High; not cross-critiqued |

### 3. Decision gates and first strike

No persona reviewed this consolidated plan. The orchestrator wrote it from the 1A and 1B checks and the validation reference. The stage is adoption, so each applicable gate blocks. Every check is **Proposed**. Numbers marked *provisional* are assumptions, not accepted requirements.

**First strike:** obtain written G1 answers, beginning with the meaning of "completed", the p99 window and population, and the overflow policy. It needs no build and can eliminate options or remove the case in F-01.

**Candidates used below**
- **C1:** the current synchronous path.
- **C2:** the revised synchronous baseline (section 4). Its outbox variant, **C2-O**, exists only if one call is proven deferrable.
- **C3:** the event-sourced, four-queue design. Test it only if G1 and G6 justify pursuing it.

C1 cells establish the baseline. A C1 failure shows a present shortfall (F-18) and does not count in C2's or C3's favor.

**G1. Requirements (F-01, F-06, F-12, F-13, F-19)**
- **Decision affected:** which options are admissible and how they are judged.
- **Method and authority:** written decision by the requirement owner.
- **Accept when** all are stated: completion definition; p99 window and population; whether work may be refused, lost or late; how refused, failed and timed-out requests count; maximum rates for each; burst recurrence; any completion target for deferred work; the problem and baseline to improve; any event-history need; rollback meaning.
- **Open:** every one of these.
- **Value and failure consequence:** decides whether a durable buffer or event history is needed at all. Without it, no load result can be judged.

**G6. Design facts (F-07, F-08, F-15, F-16)**
- **Method:** inspect current code and configuration with version and symbol recorded; obtain downstream contracts.
- **Accept when:** call order and dependencies, failure short-circuit behavior, caller response and read-after-write needs, partial-success handling, downstream idempotency support and capacity at 800 requests/s, event-store placement, and the purpose and owner of each proposed queue are recorded. A queue with no stated purpose fails.
- **Note:** a separate event store may ease writer load but creates cross-store consistency work (F-14).
- **Value and failure consequence:** determines which reshaping is legal. Unknown items keep that reshaping blocked.

**G2. Capacity and latency (F-01, F-02, F-05, F-10, F-12, F-14, F-15, F-18, F-19)**

Loads: **W1** 120 requests/s steady (success control); **W2** 800 requests/s for 60 s (48,000 requests), entered from and returning to 120; **W3** two W2 bursts at the G1 recurrence interval (open). Downstream conditions: **D1** a latency model reproducing marginal p99s of 35, 45 and 60 ms (*provisional* distribution and correlation); **D2** one downstream slowed (magnitude open), rotated across all three.

17 cells:

| Cells | Definition | Count |
|---|---|---|
| L1-L4 | C1 × {W1, W2} × {D1, D2} | 4 |
| L5-L8 | C2 × {W1, W2} × {D1, D2} | 4 |
| L9-L12 | C3 × {W1, W2} × {D1, D2}, rollback writes on | 4 |
| L13-L15 | {C1, C2, C3 with rollback writes on} × W3 × D1 | 3 |
| L16 | C3, W2, D1, projection rebuild running | 1 |
| L17 | C3, W2, D1, catch-up after consumer outage | 1 |

- **Trials:** 5 per cell (*provisional*); each trial must pass.
- **Path:** the whole completion path, every hop, the shared writer on a production-shaped copy. A single-hop test is not sufficient.
- **W1 cells:** every expected operation completes, none refused or lost.
- **W2 and W3 under D1:** completed-work p99 ≤ 250 ms over the G1 population (burst arrivals until G1 says otherwise, *provisional*); refused, failed and timed-out counts within G1 caps; writer CPU ≤ 80% (*provisional*).
- **D2 cells:** overload follows the G1 policy, backlog stays within a declared age limit (open), retries do not amplify load beyond a declared limit (open), and no effect is duplicated.
- **L16, L17:** same criteria as W2; the legacy path stays usable.
- **Recorded in every cell:** per-stage service rate and latency, end-to-end latency, writer CPU by source, added writes per request, queue depth and oldest-message age, and every operation's identity and outcome.
- **Before testing:** establish what request rate the stated 70% CPU corresponds to.
- **Value and failure consequence:** tests the latency and writer claims. A failing candidate is not adopted.

**G3. Failure and correctness (F-03, F-08, F-10, F-14, F-16, F-17)**

**Identity oracle:** before injection, independently record each expected operation ID and its expected effects per downstream. Afterwards classify every one as completed with each effect once, held as unresolved with a named owner, or an explained injected permanent loss. None may be unaccounted for. Count unexpected and duplicate effects separately.

Faults: **X1** crash after an effect, before it is recorded; **X2** timeout with unknown outcome; **X3** redelivery, including visibility-timeout expiry; **X4** crash between state write and publish; **X5** one downstream fails; **X6** replay or projection rebuild; **X7** poison message; **X8** stalled consumer. S1, S2, S3 are the three downstreams.

38 cells:

| Cells | Definition | Count | Expected outcome |
|---|---|---|---|
| X1 | {C1, C2, C3} × {S1, S2, S3} | 9 | Recovered or held per downstream rule; no unexplained repeat |
| X2 | {C1, C2, C3} × {S1, S2, S3} | 9 | Unknown outcome recorded and resolved by its owner |
| X5 | {C1, C2, C3} × {S1, S2, S3} | 9 | No effect fires that the failure contract forbids |
| X3-C3 | C3 × {S1, S2, S3} | 3 | Redelivery adds no logical effect |
| X4-C3 | C3 | 1 | No lost or orphaned work |
| X6-C3 | C3 | 1 | Zero external calls from replay, enforced structurally |
| X7-C3 | C3 | 1 | Isolated, alerted, owned; other work proceeds |
| X8-C3 | C3 | 1 | Alert within threshold (open); backlog recovered |
| X3-O, X4-O, X7-O, X8-O | C2-O deferred call, only if used | 4 | Same outcomes as the matching C3 fault |

- **Trials:** 30 per cell (*provisional*); pass only if all 30 meet the outcome. This supports "zero failures observed", not universal absence.
- **Success control:** a no-fault run of each candidate completes every expected operation.
- **Downstreams without idempotency support:** exactly-once cannot be promised. Each needs a stated rule (retry, hold or compensate) and a named decision-maker accepting residual duplicate or loss. Reconciliation detects and repairs afterwards; it does not prevent.
- **Value and failure consequence:** tests the hazards no load test reveals. A failing path is not released.

**G4. Rollback (F-04, F-11; applies to C3, and to C2-O if used)**

| Cell | State at rollback |
|---|---|
| R1 | Queued, not started |
| R2 | In flight, effect unknown |
| R3 | Dead-lettered |
| R4 | Effect performed, not recorded |
| R5 | Events in an older schema version |
| R6 | Rollback during the 800 requests/s burst |

- **Trials:** 3 per cell (*provisional*).
- **Accept when:** every oracle identity is classified; rollback adds no duplicate effect; legacy state is current; rebuild or replay of 30 days of volume finishes within a declared limit (open). At a sustained 120 requests/s, 30 days is about 311 million requests; event count per request is unknown.
- **Value and failure consequence:** if this fails, the 30-day rollback requirement is unmet and adoption stays blocked.

**G5. Ownership and team capacity (F-09)**
- **Method:** staffing commitment plus recovery drill.
- **Accept when:** components and accountable roles are listed; primary and backup on-call are named; build and recovery effort is measured within a ceiling declared in advance (open); no reconciliation or recovery step is unassigned; no added headcount is assumed.
- **Until then:** ownership proposed; operational feasibility unknown.
- **Value and failure consequence:** a design the six engineers cannot recover is not adopted.

**Later hardening:** none identified as separable. F-07 and F-11 are P2, but apply through G6 and G4 if C3 is pursued.

### 4. Evidence, mechanisms and adjudications

**Arithmetic and its conditions**
- **Burst floor (F-01):** with service rate μ < 800 requests/s, FIFO order, constant rates, empty start, zero service time and p99 over burst arrivals, the 99th-percentile arrival is at t = 59.4 s and waits (800 − μ)·t/μ. Holding that to 0.25 s needs μ ≥ 800 × 59.4 / 59.65 ≈ 796.6 requests/s. This is necessary, not sufficient.
- **Illustration:** at μ = 700, backlog is (800 − 700) × 60 = 6,000; the last arrival waits about 8.6 s; draining at 120 requests/s arrivals takes about 10 s more.
- **Writer (F-02):** 100/70 ≈ 1.43 and 80/70 ≈ 1.14, assuming linear CPU and that 70% was measured at this peak.
- **Latency (F-05):** 35 + 45 + 60 = 140 ms is not a chain p99. Marginals give only P(sum > 140 ms) ≤ 3%. The other 110 ms is not proven headroom, and queue publish, persist and dequeue come out of it.
- **Window (F-13):** 48,000 / (120 × 86,400) ≈ 0.46% for one burst per day; three are about 1.39%.

**Principle assessment of the bundle (recorded before ruling)**
- **First principles:** the stated needs are timely completion, no duplicated effects and rollback. None requires event history. Queues tolerate failure; they do not remove a capacity shortfall.
- **SRP:** operation identity and completion state spread across event log, four queues, projections and legacy tables.
- **DRY:** the same facts appear in log, projections and legacy tables; four queues invite four deduplication and retry rules. Event log plus legacy tables form two authorities needing reconciliation.
- **Ruling:** do not adopt now. A decision hold, not proof of infeasibility.

**Principle assessment of C2 (recorded before ruling)**
- **First principles:** deadlines and concurrency limits contain overload without creating capacity; keys tolerate retries only where honored.
- **SRP:** the accepting service owns operation identity, admission and unresolved outcomes; the existing writer stays the state authority; any outbox relay owns delivery only.
- **DRY:** one key derivation, retry and deduplication rule. Existing definitions were not inspected.
- **Ruling: Revised.** First candidate to measure, not a selected or verified fix. Conditions: concurrency only if data, precondition and failure semantics are independent; refusal only with a business decision; unknown outcomes have an owner; outbox plus one queue only for proven-deferrable work. It adds less state than the bundle; whether it suffices is unknown. An outbox still adds writes and relay load.

**Adjudicated challenges** (all ruled Accepted, that is, upheld)

| No. | Challenge | Effect |
|---|---|---|
| J-1 | 798.5 requests/s rests on an unreal 110 ms allowance | Use 796.6 with the full 250 ms |
| J-2 | No finding is an established blocker | No P0; gates hold adoption |
| J-3 | Concurrency can remove a short-circuit guard | F-16 registered; C2 revised |
| J-4 | Refusal meets latency by not doing work | F-19 registered |
| J-5 | 0.46% holds only for one burst per day | F-13 narrowed |
| J-6 | Concurrency does not raise downstream request rate | F-15 narrowed |
| J-7 | A one-hop test can pass while the pipeline fails | G2 runs the whole path |
| J-8 | 1.43× limits total CPU per request; a separate store moves the problem | F-02 wording corrected |
| J-9 | Keeping legacy state current spends writer headroom for 30 days | G2 runs rollback writes on |
| J-10 | Overload also applies to the incumbent | Recorded on F-12 |
| J-11 | Once-only effect cannot be promised without downstream keys | F-03 invariant restated |
| J-12 | Keeping synchronous is not evidence it meets the target | F-18 registered |

**Priority rulings at registration:** suggested P0s for F-01, F-03, F-04 and F-10, and the gate-only P0 suggestions for F-02, were set to P1 because applicability, capacity and design are not established. The proposing personas later withdrew P0 where they addressed it. F-07 was set to P2 (suggestions were P1, P1, P2).

**Effect on the recommendation:** the hold did not change. The alternative gained conditions, the incumbent lost its presumption of adequacy, and requirements on refusal and failure accounting became blocking.

**Materiality lock:** No Material Friction. All three recommended the hold. What separates outcomes is unanswered requirements and unmeasured capacity, which another exchange could not supply.

### 5. Finding dispositions and coverage

"Action planned" means a recommendation, not applied work. Reachability is Not applicable for F-05, F-06, F-07, F-10 and F-13, and Unknown for F-01 to F-04, F-08, F-09, F-11, F-12, F-14 and F-15. It was not recorded for F-16 to F-19; treat it as unknown.

| ID | Aliases | Adjudication | Disposition | History |
|---|---|---|---|---|
| F-01 | L-1, CU-1, M-A | Accepted | Action planned | Allowance-based 798.5 superseded; extra hops spend budget |
| F-02 | L-2, CU-4, M-B | Accepted | Action planned | Restored: projection reads, dedup records, dual write, rebuild contention, legacy stall |
| F-03 | L-3, CU-3, M-D | Revised | Action planned | Invariant restated; visibility timeout and replay restrictions restored |
| F-04 | L-3, CU-3, M-C | Accepted | Action planned | Restored: reverse projection or dual-write load; two authorities |
| F-05 | L-4, M-H, CU-2 caveat | Accepted | Action planned | Queue hops come from unproven remainder |
| F-06 | L-5, M-G, CU lean | Accepted | Action planned | None |
| F-07 | L-6, CU-6, M-I | Accepted | Action planned | Priority P2 at registration |
| F-08 | L-7, CU-9, CU-11, M-I | Accepted | Action planned | None |
| F-09 | L-8, CU-8, M-E | Accepted | Action planned | Restored: long-lived event schema versioning |
| F-10 | L-9, CU-7, M-F | Accepted | Action planned | None |
| F-11 | L-10, M-C | Accepted | Action planned | None |
| F-12 | L-11, M-K | Accepted | Action planned | Applies to incumbent too |
| F-13 | CU-5, M-L | Revised | Action planned | Narrowed by burst recurrence |
| F-14 | M-J | Accepted | Action planned | None |
| F-15 | CU-10 | Revised | Action planned | Concurrency alone does not raise request rate |
| F-16 | CU-12, M-O | Accepted | Action planned | Late, 1B |
| F-17 | L-12 | Accepted | Action planned | Late, 1B; applies to incumbent |
| F-18 | L-13 | Accepted | Action planned | Late, 1B |
| F-19 | CU-13, M-N | Accepted | Action planned | Late, 1B |

The proposal (CU-2, M-M, Larrynator's remediation direction) is not a finding; its ruling is in section 4.

**Coverage (focused review):** inspected task.md lines 3 and 7-15. Not inspected, because not supplied: code, design, schema, configuration, runtime telemetry. No external sources, searches or executed checks. This is not an exhaustive review.

### 6. Unresolved disagreements and remaining blind spots

- **Preserved position (Curlytron):** if work may complete late and must not be refused or lost, a durable buffer is the relevant tool. Such work then needs its own completion target outside the 250 ms p99, or must stay under 1% of the judged population.
- **Not cross-critiqued:** F-16 to F-19, the final C2 wording and the consolidated gates.
- **Material unknowns:** the G1 and G6 items, stage and downstream capacity, writes per request, and the basis of the 70% CPU figure.
- **Independence limit:** model families were not recorded; agreement is not corroboration or verification.
