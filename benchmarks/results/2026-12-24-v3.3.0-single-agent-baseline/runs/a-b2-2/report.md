# Should six engineers adopt event sourcing plus four durable queues?

## 1. Executive verdict and scope

**Do not adopt the package now.** Nothing in the request shows a requirement that event sourcing or four queues would meet. Keep the current three synchronous calls while you measure them. They are the incumbent, not a proven design: nothing shows they survive the burst either.

This is not a finding that queues can never work. A durable handoff for one call becomes a real candidate if either of these is true:
- the 250 ms p99 is measured over a long window, so the burst may finish late;
- some accepted work may finish late but must never be lost.

Neither condition supports event sourcing.

**Status:** Requirements-Reviewed. No design selected for build. Implementation unverified. Nothing was executed.

| Item | Value |
|---|---|
| Mode | A: isolated workers, files relayed by the main session |
| Personas | Larrynator, Curlytron, Moebot. None missing. Shempomatic not activated (focused adopt-or-not question) |
| Model family | Treated as one shared family (orchestrator: Claude Sonnet 5.6); worker routing not confirmed. Agreement is not independent corroboration |
| Artifact | task.md as supplied (requirements only) |
| Breadth and stage | Focused; adoption decision |
| Phases | 1A, 1B, adjudication. Iterations 2 and 3 not triggered (No Material Friction) |

## 2. Prioritized action plan

All findings rest on requirements only. All remediations and checks are Proposed. No finding is P0: the blockers depend on unstated semantics, so the gates hold adoption.

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
|---|---|---|---|---|
| F-10 / P1 / 1A | p99 window and burst frequency are unstated | Requirement owner states both, first | G1; Observed | High; raised by orchestrator, accepted in 1B |
| F-13 / P1 / 1B | Overload policy is unstated: reject, finish late, never lose | Decide per effect | G1, G3; Inferred | Medium; others not asked |
| F-05 / P1 / 1A | No stated need for event sourcing or the change | Name the problem and success measure | G1; Observed | High; no dissent |
| F-03 / P1 / 1A | Redelivery, replay or retry can repeat external effects | Callees confirm idempotency or reconciliation before deferring | G2, G3, G4; Inferred | High hazard; harm unknown |
| F-06 / P1 / 1A | Current end-to-end p99 is unknown | Load-test the current path at burst | G3; Inferred | High; no dissent |
| F-12 / P1 / 1B | Latency budget has no completion, rejection or loss target | Account for every request identity | G1, G3 oracle; Observed | High; others not asked |
| F-01 / P1 / 1A | Queues do not remove the burst capacity need | Size every completion stage for the burst, if F-10 applies | G3, G4; Inferred | High in model; P0 withdrawn |
| F-02 / P1 / 1A | Added writes may saturate the single writer | Measure CPU per request with all added writes | G3, G4; Inferred | Medium; no dissent |
| F-04 / P1 / 1A | 30-day rollback has no mechanism | Design and rehearse cutback, including undrained work | G5; Inferred | Medium to High; Curlytron: avoidable without event sourcing |
| F-07 / P1 / 1A | Six engineers, no queue telemetry or failure testing | Name owners, ceiling and recovery drill | G6; Inferred | Medium; no dissent |
| F-08 / P1 / 1A | Ordering or dependencies could cause partial, stale or reordered results | State dependencies and compensation | G1, G3; Assumed | Low; no dissent |
| F-09 / P2 / 1A | Fourth queue has no stated role | Name its role or remove it | G1; Observed | High; no dissent |
| F-11 / P2 / 1A | Smaller alternatives exist, each with preconditions | Hold until G1 and G3 answer | G3, G4; Assumed | Low; variants differ by persona |
| F-14 / P2 / 1B | Audit append could meet a history need | Revisit only if audit is required | G1; Inferred | Medium; only Curlytron assessed |

## 3. Decision gates and first step

**First step (highest value):** get written answers to G1 (b), (a) and (c), and ask the callee owners the G2 question. It costs a short meeting and a few messages. It decides whether any queue is a candidate at all, and whether the 797 req/s bound applies.

The gates below merge the persona checks. The merged plan had no persona review. Rates, delays, trial counts and fault values are **Assumed / Provisional**.

### Decision Gates

| Gate | Decision held and claim tested | Method and acceptance | If it fails | Traces |
|---|---|---|---|---|
| G1 Requirements | Any design choice | Named authority answers (a) to (f) below | No adoption | F-05, F-08, F-09, F-10, F-12, F-13, F-14 |
| G2 Effect safety | Deferring or retrying any effect | Each callee shows idempotency keys or reconciliation, with a request identity stable across retries | Do not defer that effect unless a named decision-maker accepts the risk | F-03 |
| G3 Baseline | Whether anything must change | Matrix M1 on the current path | Fix the measured bottleneck first | F-01, F-02, F-03, F-06, F-08, F-12, F-13 |
| G4 Candidate | Adopting any change | Matrix M2 on the chosen design | Do not adopt | F-01, F-02, F-03, F-04, F-11 |
| G5 Rollback | Cutover | Matrix M3 | Do not cut over | F-04 |
| G6 Capacity | Production adoption | Primary and backup owners; burden ceiling declared in advance; estimate within it; recovery drill including a stalled consumer passes; no unowned reconciliation step | Do not adopt | F-07 |

All gates are unanswered and unexecuted. Expected value: G1 and G2 can rule out options before any build. G3 shows whether there is a problem. G4 to G6 protect cutover.

**G1 questions**
- (a) What counts as completed, for each effect?
- (b) Over what window is p99 measured, and how often does the burst occur?
- (c) Under overload, must work be rejected, finished late, or never lost? State the maximum rejection rate over offered load and the deadline for outstanding work.
- (d) What problem does the change solve, how is success measured, is audit history needed, and what does the fourth queue do?
- (e) Do the calls have data, success or ordering dependencies or read-your-writes needs? What compensates a partial failure?
- (f) What must a rollback within 30 days restore?

**Oracle O1 (used by M1, M2, M3).** The load generator records every offered request identity independently of the system. Each callee records effects by that identity. Every identity ends as exactly one of: completed, rejected, outstanding with a deadline, or explained injected permanent loss. None may be unaccounted for. Aggregate counts are not enough. An accepted identity still outstanding after its deadline fails.

**Matrix M1: baseline, 5 cells, 3 trials each, 15 trials.** Each trial: warm up at 120 req/s, then 800 req/s for 60 s (48,000 requests). All trials in a cell must pass.

| Cell | Injection | Expected outcome |
|---|---|---|
| B1 | None | Completed p99 at most 250 ms over burst requests (until G1(b)); rejections within G1(c); O1 clean; writer CPU per request recorded; no stale read where G1(e) requires read-your-writes |
| B2 | One callee delayed 200 ms for 30 s | O1 clean; outcomes follow G1(c); no duplicate effect; p99, timeouts and retries recorded |
| B3 | One callee unavailable for 30 s | As B2 |
| B4 | 1% of responses lost after the effect | Zero duplicate effects per identity |
| B5 | One callee returns errors for 30 s | Partial results end in the state defined by G1(e); no ordering violation |

The writer CPU ceiling is an open decision. M1 cannot pass until it is set.

**Matrix M2: candidate, 3 trials per cell, all must pass.** Run B1 to B5 plus the cells below, with any rollback-support writes switched on. Writer CPU must stay under the declared ceiling.

| Cell | Applies to | Injection | Expected outcome |
|---|---|---|---|
| C6 | Any deferred design | Worker killed between effect and acknowledgement, mid-burst | No accepted identity lost; zero duplicate effects; recovery within a deadline still to be set |
| C7 | Any deferred design | Dead-letter the items, then redrive them | Each effect occurs once |
| C8 | Event sourcing only | Projection rebuild and replay during the burst | No external effect fires from replay; CPU under ceiling; B1 latency holds |

That is 7 cells (21 trials) for a deferred design and 8 cells (24 trials) with event sourcing. Concurrent calls alone use B1 to B5 (15 trials). A passing one-queue prototype says nothing about event sourcing or the four-queue design. Those need their own named requirement and their own run across every queue.

**Matrix M3: rollback, 4 cells, 3 trials each, 12 trials.** Pass: every accepted identity is retained or completed once under O1, and the old path serves traffic afterwards.

| Cell | State at cutback | Expected outcome |
|---|---|---|
| R1 | Idle, after post-cutover writes | All writes visible to the old path |
| R2 | Work in flight | Drained or reconciled; no repeated effect |
| R3 | Callee down, items dead-lettered | Every undrained item has a recorded disposition before rollback counts as complete |
| R4 | Burst load during cutback | As R2, with B1 latency and rejection limits |

A rehearsal cannot show that rollback still works on day 30 with 30 days of data and schema drift. Keep that limit visible, and repeat M3 late in the window.

### Later Hardening
None identified. Every item above affects adoption.

## 4. Evidence, mechanisms and adjudications

**Observed inputs:** 120 req/s average; 800 req/s for 60 s (task.md:7-8); 250 ms completed-work p99 (:9); downstream p99s 35, 45, 60 ms (:10); single writer at 70% CPU at peak (:11); no added headcount (:12); 30-day rollback (:13); no exactly-once effects (:14); no queue benchmarks, failure injection or telemetry (:15).

**F-01, burst arithmetic (Inferred).** Assume a FIFO stage that starts empty, constant arrival of 800 req/s, constant capacity μ below that, completed work including this stage, and p99 judged over the burst. A request arriving at time t waits (800/μ − 1)·t seconds. At most 1% may exceed 250 ms, so the wait at t = 59.4 s must be at most 0.25 s. That needs μ of at least about 797 req/s, before service time. At 700 req/s the burst ends with 6,000 queued and about 8.6 s of wait.
- The bound binds the synchronous path equally. It shows that queues give no relief, not that the queued design is worse.
- It is necessary, not sufficient: waits across several stages add.
- It does not apply under a long p99 window (F-10).

**F-10.** If 120 req/s is the long-run average and there is one burst per window, the 48,000 burst requests are over 1% of a window only when the window is shorter than about 11 hours. Over a day they are 0.46%, so the whole burst could miss 250 ms and the p99 could still pass, given few other misses.

**F-06.** The three p99s do not add to a p99. A union bound gives P(sum over 140 ms) of at most 3%, and only if all three describe the same requests and load. It also omits local, database and network time. So 110 ms is not real headroom, and there is no evidence the current path misses or meets the budget.

**F-02.** If 70% was measured at 800 req/s and CPU scales linearly (both Assumed), about 43% more CPU per request saturates the writer. The usable margin is smaller. Event appends, publish bookkeeping, projections, dedup records, redelivery and replay may add load. The writer is a failure domain shared by the current path and any rollback. Actual cost is unmeasured.

**F-03.** A consumer can perform an effect and die before acknowledging, so redelivery repeats it. Replay, redrive and cutback add more paths. If the current path retries after timeouts, it already has this ambiguity. Rolling back code does not retract an effect.

**F-04.** Once events are authoritative, the old path needs its state kept current, by dual writes or a tested reverse projection. Dual writes add writer load and two competing owners of state. In-flight and dead-lettered work must be drained or reconciled without loss or repetition.

**F-07.** The team would own the broker, dead letters, redrive, event schema versions, projections, backfill, on-call and the old path. Current skills and capacity are unknown. No ownership has been proposed, so operational feasibility is unknown.

**F-11, alternatives (none selected).**
- **F-11a, concurrent calls** under one deadline, with per-call timeouts, in-flight limits and idempotency keys where supported. It *may* reduce latency and adds no persisted state. It requires independence in data, success, order and compensation, because a later effect can now happen when an earlier call failed. It raises simultaneous load on callees. Reverting code does not undo effects already issued.
- **F-11b, outbox row and one worker** for one call that may finish late: written with the business change, stable key, bounded retries, dead-letter state. It assumes such a business change exists and the effect may follow its commit. It adds writer load and needs callee deduplication. Curlytron prefers this.
- **F-11c, outbox plus one queue** for that one effect (Moebot). Same preconditions, one more component.
- **Load shedding** (Moebot) only if G1(c) allows rejection, with the rate capped.

**First Principles, SRP, DRY.** The proposal adds history, deferral and coordination that no stated requirement calls for. It puts an event log beside current state with no declared authority and splits a request's outcome across consumers. Rollback may duplicate state rules. F-11 variants keep current tables authoritative; each still needs one named owner of request outcome and one definition of completion and deduplication.

**Main rulings.**
- Moebot's P0 for F-01: challenge Accepted; P1, and Moebot withdrew it.
- "Keep synchronous" as a safe default: Revised. Keep it only while measuring overload behaviour.
- "Concurrency eliminates sequential latency": Accepted challenge; now "may reduce".
- One-queue prototype as a test of the proposal: Accepted challenge; it tests only the alternative.
- Curlytron's view that C-9 largely avoids F-04: Rejected for the proposal, because C-9 is not event sourcing.
- The full table is in out/trace.md.

## 5. Finding dispositions and coverage

"Accepted" means the claim stands, not that anything was verified. Support is Requirements-Reviewed for all.

| ID | Aliases | Adjudication | History | Disposition |
|---|---|---|---|---|
| F-01 | L-1, C-1, M-1 | Revised | Narrowed: binds both designs, conditional on F-10; P0 suggestion declined | Action planned |
| F-02 | L-2, C-2 (writer), M-2 | Accepted | Shared failure domain restored | Action planned |
| F-03 | L-3, C-2 (effects), M-3 | Revised | Added existing retry ambiguity and unstable request identity | Action planned |
| F-04 | L-5, C-2 (rollback), M-4 | Accepted | Dual-write load and ownership restored; C-9 challenge rejected | Action planned |
| F-05 | L-6, C-4, M-7 (part) | Accepted | C-7 remedy now carried by F-14 | Action planned |
| F-06 | L-4, C-3 step 1, M-7 | Revised | Union bound conditioned on same population and load | Action planned |
| F-07 | L-7, C-6, M-5 | Accepted | Re-read; unchallenged | Action planned |
| F-08 | C-8, M-6 | Accepted | Also a precondition on F-11 | Action planned |
| F-09 | C-5, L-6 (part), M-6 (part) | Accepted | Re-read; unchallenged | Action planned |
| F-10 | Orchestrator | Revised | 11-hour condition added; made first decision | Action planned |
| F-11 | C-3, L-8, M alternative | Revised | Split into F-11a, F-11b, F-11c; preconditions added | Deferred until G1 and G3 |
| F-11a | L-8, C-3 step 2 | Revised | "Eliminates" weakened | Deferred until G1 and G3 |
| F-11b | C-3 step 3 | Revised | Assumptions labelled; separated from queue variant | Deferred until G1 and G3 |
| F-11c | M alternative | Revised | Separated from F-11b | Deferred until G1 and G3 |
| F-12 | L-9 | Accepted | New in 1B | Action planned |
| F-13 | M-8 | Accepted | New in 1B | Action planned |
| F-14 | C-9 (and C-7) | Pending | Proposal; only its author assessed it; not challenged on its merits | Deferred until audit need is named |

F-14 deferral: no audit requirement is stated. Obligation: revisit if G1(d) names one, then check writer load and that every write path appends. Owner: requirement authority (unnamed). Remove when G1(d) answers no.

**Coverage.** Inspected: task.md and the skill's rules. Not available: code, design, data model, telemetry, broker choice, callee contracts, cost figures. No browsing or execution. Not examined: security and privacy of stored events, event retention and deletion duties, infrastructure cost, and specific broker products.

## 6. Unresolved disagreements and blind spots

- **Alternative for deferred work:** Curlytron prefers an outbox and worker; Moebot proposed adding one queue. It does not matter until G1 allows deferral.
- **Corrected wording** of F-01, F-02, F-03, F-06, F-11 was not returned to the personas, so no finding is labelled consensus. All three recommended against adoption in 1A.
- **Shared limits:** one model family is likely, and every persona worked from the same nine observed inputs. They may share the same omissions, such as those listed under Coverage.
