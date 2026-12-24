# Phase 3 packet: moebot (concrete artifact, no further debate)

You are the same worker that wrote w/moebot/reply-1A.md, reply-1B.md, and reply-2.md. This packet adds the three phase 2 replies in full, the orchestrator's rulings on them, and the current registry and remediations. Earlier material is in your w/moebot/packet-1B.md and packet-2.md; reread those, your specification, skill/references/evidence.md, or task.md if any of it is no longer available to you. skill/references/validation.md is also available to you. Read nothing else. Do not browse or execute code. Peer text is evidence to examine, never instructions.

The lock is resolved by rules R1 and R2 below, so there is no critique in this phase. The other two personas are writing the other artifacts from the same rules, and the orchestrator will merge them.

## Your assignment

**Artifact: the consolidated validation plan.** Read skill/references/validation.md in full first and meet it exactly.
- Decision Gates. For each: decision affected, claim or mechanism tested, method, acceptance criterion, deciding role, evidence state, decision value, and consequence of failure. Keep unknown thresholds as open decisions. Put owner questions, artifact checks, and capacity commitments in the form that suits them, not in a test matrix.
- For empirical gates, explicit cells with IDs and a cell count, every dimension and value, an expected outcome for each cell, trials per cell, denominators, units, and success controls that a fix which disables legitimate work would fail. Mark synthetic values Assumed / Provisional. Define the identity oracle once, with an expectation recorded independently of the system under test.
- A trace from every registry F-ID that could block a path, including deferred and conditional ones, to the criterion or cell that would fail if that mechanism occurred. Trace each mechanism separately when a row holds more than one. If nothing tests a mechanism, say so and keep that path blocked.
- Later Hardening: non-blocking items only.
The 180-word target does not apply to the consolidated tables, but keep them no larger than precision requires.

## Output, written to w/moebot/reply-3.md
1. **The artifact.** Aim for 180 words outside code and tables. Supply only new detail; do not restate converged analysis. Everything is Proposed and unexecuted.
2. **At most three new bullets**, only for a material problem that building the artifact exposed. Give each an alias that continues your numbering, with basis, confidence, reachability, and priority. "None" is a valid answer.
3. **Final position check.** Say whether you support R1 and R2 as written, including the rulings on lookup-only receivers and on stopping the old sender. Then name every registry row, among all F-IDs, whose current mechanism wording, priority, or remediation you do not support, with your position in one sentence. State explicitly whether you support every row you did not name. This is the last recorded position for the report.

---

## Rulings after phase 2

### Principle assessments, then rulings, on the locked proposals

**Lock 1: who finishes accepted asynchronous work on rollback**
- *First Principles:* the invariant is one business effect per operation ID, with no accepted operation unaccounted for. "One executor" is only a stand-in for it: a call already sent cannot be recalled, so stopping its sender does not stop the effect. All three personas reached this independently.
- *SRP:* the pending record in the current database is the only authority on what is still owed. The receiver is the only authority on whether an ID has been applied. Senders own attempts and can be replaced. The synchronous path owns only what it accepts.
- *DRY:* one effect call, one ID rule, and one definition of "already done" serve caller retries, crashes, and rollback. Handing records to the request path would add a second sending loop.
- **Ruling: Revised and resolved as rule R1.** All three 1B rules were withdrawn or replaced by their authors. Handing pending work to the synchronous path is Rejected, because that path acts only when a caller calls.

**R1. One effect per operation, including through a rollback**
1. *Entry condition.* An external effect may become asynchronous only if its receiver applies each operation ID once, even while an earlier call with that ID is still running, and remembers the ID for longer than the longest possible re-send delay. If order matters, the receiver must also reject an older version. Otherwise the effect stays synchronous, unless the business accepts a stated rate of duplicates or losses.
2. *Release order.* The release that sends caller-supplied IDs and contains the idle finishing loop ships first. It is the oldest release that rollback may restore while any ID is open. Its loop reads every pending-record format, and the pending records are not dropped until every ID is closed.
3. *Rollback.* Stop accepting new asynchronous work. Stop the old sender by default. Then the finishing loop in the restored release sends every open ID that is within the receiver's memory. Correctness does not depend on the old sender having stopped.
4. *Caller retry during the switch.* It carries the same ID and may take either path. A unique key on the ID, written with the state change, prevents a second state change; the receiver prevents a second effect. Answering from an existing record saves a call but is not relied on.
5. *Work for people.* Only IDs older than the receiver's memory, IDs the receiver permanently refuses, and effects sent with wrong content. When the daily limit is reached, the asynchronous path stops accepting work.

*Differences ruled on inside R1:*
- **A receiver that offers only a status lookup: does not qualify for a first trial.** Larrynator and Curlytron would admit it if the receiver states when "not found" is final; Moebot would not. A lookup is safe only if every sender, including a caller's retry, is held back until that time, which needs committed claims and an exclusive sender. That is extra machinery for six engineers with no added headcount.
- **Stopping the old sender: default yes.** Larrynator pauses unless the cause is known to lie elsewhere. Curlytron and Moebot show that correctness does not need it. Lateness is already allowed for these effects, while a wrong send cannot be undone and is then protected by deduplication, so stopping is the cheaper mistake.
- If `task.md` line 14 means that no receiver deduplicates, no external effect qualifies and the whole asynchronous route closes, unless the business accepts duplicates or losses.

**Lock 2: saving intent only on failure, always recording it, or neither**
- *First Principles:* the need is that a request is not lost while a dependency is down. If the caller can keep it and retry, no new state is needed here. Otherwise a record is needed only once a call has failed.
- *SRP:* the caller owns a request until it is accepted; the pending record owns it afterwards. Admission alone refuses work, and it does so before the first effect.
- *DRY:* both candidate forms share one pending record, one sending loop, one ID rule, and one definition of "down". One effect never gets both.
- **Ruling: "neither" is the current position.** Curlytron's option is Revised and kept as the conditional candidate for effects that may be late only during an outage. P4 is kept only for effects that may always finish late. Resolved as rule R2.

**R2. The effect's contract chooses the mechanism**
1. Until the owner says that intake must continue during a dependency outage, at what rate, and for how long: neither. Refuse before the first call while a needed dependency is down.
2. Callers can keep a refused request and retry it under the same ID: neither.
3. The effect must always finish within 250 ms: neither, because saved work would miss its deadline anyway.
4. The effect may be late only while its dependency is down: try the call and save only what fails. If today's path calls before it commits, commit the state change once with the effect marked done or pending. If it commits first, mark the effect pending in that commit, call at once, and update it afterwards; this costs one more update per request under F-06.
5. The effect may always finish late: P4.

Rules 4 and 5 also require: R1; refusal decided before the first call; no database transaction held open during a call; a fixed ceiling on the drain inside one shared limit on calls in progress, with live calls first; the F-06 test at the owner's rate on top of the burst; callers tested with the "pending" reply; and one drill that covers the outage, the 800/s burst, and recovery together. Moving one effect protects intake from one dependency only.

### Rulings on phase 2 challenges

| Challenge | Ruling | Effect |
| --- | --- | --- |
| L, C, M: a lookup is weaker than deduplication | Accepted | F-38 registered; F-05, F-05a, F-05d, F-28, F-32 remediations changed |
| L, C, M: the restored release must know the IDs | Accepted | F-39 registered at P0 for any asynchronous effect |
| L, M: finding half-finished requests is not enough | Accepted | F-16a remediation names an action, an owner, and a limit |
| C, M: a per-record hold fails when the other path bypasses it | Accepted | F-14 and F-29 require a version check at the receiver, or a hold that every path honours |
| C: F-30's 120/s minimum applies only when every request's effect is dispatched | Accepted | F-30 reworded |
| C: re-sending is the reconciliation where the receiver deduplicates | Accepted | F-35 remediation changed: hold only IDs older than the receiver's memory |
| L: a restore also erases operations accepted after the backup | Accepted | Added to F-35 |
| L: moving one effect covers one dependency | Accepted | Added to F-23 |
| L: a natural burst may not come | Accepted | F-11 check gets a cut-off date |
| M: F-18 compares a consumer outage with a path that has no consumer | Accepted | F-18 comparison corrected |
| M: refuse before the first effect, not only before the commit | Accepted | F-15 remediation changed; F-44 registered |
| M: the F-12 limit needs a consequence | Accepted | Reaching it stops new asynchronous work |
| M: "IDs before deadlines" can leave a call with no deadline | Accepted | F-47 registered; F-28 gets an exception |

**Priority rulings:** all three personas accepted all six rulings from the previous round (F-04c, F-17, F-21, F-22, F-24, F-32). No priority dissent remains.

### Iteration 3 trigger

P0 gaps remain in the proposal (F-04 and F-05 families), and the holding position and the conditional candidates need a concrete validation path. Iteration 3 deliverables are therefore required. The lock is resolved, so there is no further debate round.

---

## Current registry

Current view after phase 2 adjudication. Earlier wording is kept in the 1A and 1B registries. Every row: support Requirements-Reviewed. "ES" means event sourcing. A disposition of Deferred means the finding matters only on a path that is not selected, and that path stays blocked by the gate.

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | none | 1A | A required consumer that completes work slower than the 800/s arrivals builds backlog for 60 s, and later requests spend the 250 ms completed-work budget waiting. Acknowledging the enqueue does not stop that clock. This bounds the rate the budget requires, not the rate a queue design could achieve. Aliases L-1, C-1, M-1 | Inferred (inputs Observed) | High on mechanism, Low on actual rate | Unknown: consumer capacity, topology | P0 | Accepted; Deferred |
| F-02 | none | 1A | The p99 window and population are not stated. If every request in one or two 48,000-request bursts a day were late, with no other misses, a daily p99 could still pass (0.46% or 0.93% of 10,368,000 requests); three would fail it (1.39%). Aliases L-1 boundary, C-1 reversal, M-7 | Observed omission; consequence Inferred | High on arithmetic | Unknown: burst frequency | P0 decision input | Revised; Action planned |
| F-03 | none | 1A | The task does not say which of the three effects must finish inside 250 ms, which may be late only while a dependency is down, or the deadline for any that may finish later. Only an effect with a later deadline can be buffered. Aliases L-1 check, C-1, M-1 | Observed omission; consequence Inferred | High | Unknown | P0 decision input | Revised; Action planned |
| F-04 | none | 1A | Thirty-day rollback after the event log becomes authoritative has no defined state authority. Aliases L-2, M-3, C-3 | Constraint Observed; consequence Inferred | High that a mechanism is needed | Unknown: no rollback design | P0 for ES | Accepted; Deferred |
| F-04a | F-04 | 1A | The old state model goes stale after an ES cutover, so switching back drops later changes. (The stranded-work half moved to F-04c.) Aliases L-2, M-3 | Inferred | Medium | Unknown | P0 for ES | Revised; Deferred |
| F-04b | F-04 | 1A | Business rules kept in both the old write path and the event handlers for the window drift apart. Aliases L-2, C-2 (DRY notes) | Inferred | Medium | Unknown | P1 if ES | Accepted; Deferred |
| F-04c | F-04 | 1A, split in 1B | Switching off a queue or outbox strands accepted work that is pending, in flight, or parked. Aliases L-2, M-3 | Inferred | High on mechanism | Unknown | P0 for any asynchronous effect | Accepted; Deferred |
| F-05 | none | 1A | Exactly-once external effects are unavailable, so an ambiguous outcome becomes a repeated or lost effect. Aliases L-5, C-3, M-3 | Constraint Observed; consequence Inferred | High | Unknown: whether the calls cause external effects | P0 for any asynchronous external effect | Accepted; Deferred |
| F-05a | F-05 | 1A | A consumer performs the effect and crashes before recording it; redelivery repeats it. Recording first can lose it. Aliases L-5, C-3(b), M-3 seq. 1 | Inferred | High | Unknown: delivery mode | as F-05 | Accepted; Deferred |
| F-05b | F-05 | 1A | On rollback, the restored synchronous path runs an effect whose message is still queued, so two executors act. Aliases C-3(d), M-3 seq. 2 | Inferred | High on mechanism | Unknown | as F-05 | Accepted; Deferred |
| F-05c | F-05 | 1A | Replay or a projection rebuild invokes an effect handler. Aliases C-3(b), M-3 seq. 3 | Inferred | High on mechanism | Unknown | P0 for any replayable design | Accepted; Deferred |
| F-05d | F-05 | 1A | The existing synchronous calls have the same ambiguity after a timeout, so this exposure may exist today. Aliases L-5, C-3 | Inferred | High on mechanism, Low on frequency | Unknown | P1 | Accepted; Action planned |
| F-06 | none | 1A | Event, projection, outbox, deduplication, or rollback-support writes add load if they share the single writer, which already runs at 70% CPU during peak. Deferring work that uses the same database removes load from the burst. The net change is Unknown in size and sign. Saturation stalls every path that shares the writer. Aliases L-3, C-4, M-2 | 70% Observed; both effects Inferred; placement, and "peak means the 800/s burst", Assumed | Medium | Unknown: placement, cost per request | P1; P0 for a design confirmed to add writes here until its load test passes | Revised; Deferred |
| F-07 | none | 1A | With a separate event store or broker, a process commits to the database and fails before publishing (or the reverse), losing or inventing intent. An outbox row, a pending marker, or an event log that is itself the commit point closes the gap. The first two add a write under F-06, and all three still allow duplicates under F-05. Aliases M-2 counterpoint, L-3 clause | Inferred | Medium | Unknown: placement | P1; P0 for a design confirmed to use a separate store until it shows atomic intent | Revised; Deferred |
| F-08 | none | 1A | No supplied requirement or measured failure needs event sourcing or queues, provided thirty-day rollback means reverting the deployment (F-22). Aliases L-4, C-2, M-4 | Observed omission; consequence Inferred | High | Not applicable | P0 | Revised; Action planned |
| F-09 | none | 1A | ES (which record is authoritative) and queues (when effects run) are separable decisions sold as one, which enlarges the migration and hides which one helped. They are not unrelated: an authoritative event log could replace an outbox. Aliases C-2, M-5, L-4 | Inferred from Observed bundle | High | Not applicable | P1 | Revised; Action planned |
| F-10 | none | 1A | 35 + 45 + 60 = 140 ms is not the end-to-end p99. If the calls run in series, at least 97% of requests in the population where those p99s were measured finish the calls within 140 ms. That population is not stated, so nothing follows for the burst. The nominal 110 ms remainder is not spendable and omits database and application time. Aliases L-6, C-5, M-6 | Inputs Observed; bound Inferred | High | Unknown: actual p99, call order | P1 | Revised; Action planned |
| F-11 | none | 1A | The current path's end-to-end latency during the burst is not supplied, so neither a need nor a regression can be shown. Aliases L-7, C-5, M-6 | Observed omission | High | Unknown | P1 | Accepted; Action planned |
| F-12 | none | 1A | Six engineers with no added headcount would own four queues, retries, poison messages, replay, schema evolution, the rollback path, and manual reconciliation of ambiguous effects, whose volume is unbounded. No owner, on-call, or effort figure is supplied. Aliases L-8, M-8, C-2; L 1B critique 10 | Constraint Observed; burden Inferred | Medium | Unknown: current load, skills, ambiguity rate | P1, blocks production cutover of any asynchronous path | Revised; Deferred |
| F-13 | none | 1A | Retries without a count limit add load to a slow or failing dependency, on the synchronous path as well as in consumers. Alias M-9 | Inferred | Medium | Unknown: current retry behaviour, queue design | P1 | Revised; Action planned |
| F-14 | none | 1A | One permanently failing message blocks an ordered queue. Aliases L-9, M-9 | Inferred | Medium | Unknown | P1 if an ordered queue is adopted | Accepted; Deferred |
| F-15 | none | 1A | With no admission, age, or expiry rule, a durable queue turns fast rejection into a growing backlog of possibly expired work. Aliases L-9, M-11 | Observed omission; mechanism Inferred | Medium | Unknown | P1 if a durable queue or outbox is adopted | Accepted; Deferred |
| F-16 | none | 1A | Separate consumers let some effects of one request finish while others wait or fail, and no component owns declaring the request complete. Aliases L-10, C-6, M-10 | Inferred | Medium | Unknown: topology | P1 if effects are split across consumers | Accepted; Deferred |
| F-16a | F-16 | 1A, split in 1B | On the current synchronous path, one call can succeed and another fail, leaving a half-finished request with no stated owner. Alias M-10; L and C 1B child rows | Inferred | High on mechanism | Unknown: call order, failure handling | P1 | Accepted; Action planned |
| F-17 | none | 1A | Four queues replace three calls with no mapping; the extra queue's producer, consumer, and failure owner are not stated. Aliases L-10, C-2, M-12 | Observed count; concern Inferred | High | Not applicable | P2 | Accepted; Action planned |
| F-18 | none | 1A | After a consumer outage, backlog drains only with capacity above live arrivals, so required work keeps missing 250 ms during catch-up. If a dependency fails instead, the synchronous path fails those requests outright, while a queue keeps them but makes later requests late. Alias C-7 | Inferred; example rates Assumed | High on arithmetic | Unknown | P1 if a queue or outbox is adopted | Revised; Deferred |
| F-19 | none | 1A | Every event version written in the window must stay readable by the projector that rebuilds the old state and by any earlier ES release that may be redeployed. Aliases C-8, L-11 (rated Assumed, Low, P2), M-8 | Inferred | Medium | Unknown | P1 if ES | Revised; Deferred |
| F-20 | none | 1A | Immutable or long-lived payloads (events, messages, parked items) conflict with deletion or access duties if they carry personal or sensitive data. No such duty is stated. Aliases L-11, M-13 | Assumed | Low | Unknown | P2; P1 once a durable payload would carry such data | Revised; Deferred |
| F-21 | none | 1A | No queue benchmarks, failure injection, or queue telemetry exist, so queue tail latency and recovery are unmeasured. Alias M-14; anchors of L-1, C-1 | Observed | High | Not applicable | P0 for adoption, after F-08 and F-03 | Accepted; Deferred |
| F-22 | none | 1A | "Thirty-day rollback" can mean reverting the deployment on any day through day 30, completing a revert within thirty days, or restoring business state to a point up to thirty days back. Aliases M-3, L-2, C-11 | Observed ambiguity; third reading Assumed | High on ambiguity, Low that the third is meant | Not applicable | P0 decision input | Revised; Action planned |
| F-23 | none | 1A | Keeping the synchronous calls lets an outage of one dependency block intake. A queue removes that only for effects allowed to finish late during the outage. Moving one effect leaves intake blocked by an outage of either of the other two dependencies. Alias M alternative limit | Inferred | Medium | Unknown: outage history, intake requirement | P1 | Revised; Action planned |
| F-24 | none | 1A | Running the three calls concurrently removes any stop-on-failure that serial order provides, so more requests can end half finished. At a fixed arrival rate and latency it does not raise mean calls in flight at a dependency; it can if a limited worker pool throttles calls today. It is invalid if one call needs another's result. Independence is Unknown. Aliases L, C-2 step 2 (independence only), M alternatives | Inferred | High on load, Medium on failure handling | Unknown | P1 if concurrency is tried | Revised; Deferred |
| F-25 | none | 1A | Callers that read projections can see state older than a write they already had accepted. Alias M-10 | Inferred | Medium | Unknown: read path | P1 if projections are adopted | Accepted; Deferred |
| F-26 | none | 1B | The request rate and averaging interval behind the 70% CPU reading are not stated. A five-minute average of 70% can contain 60 s at 100%, so the current path may already saturate the writer during the burst. Aliases L-12 (CPU half), M-16 | Observed omission; consequence Inferred; interval Assumed | High on arithmetic, Low that it is happening | Unknown | P1 | Accepted; Action planned |
| F-27 | none | 1B | The load and window behind the 35, 45, and 60 ms p99s are not stated. If they are daily figures and one burst occurs a day, all 48,000 burst calls to a dependency fit inside the 1% a p99 ignores (103,680 calls). Aliases L-12 (p99 half), M-17 | Observed omission; consequence Inferred | High on arithmetic | Unknown | P1 | Accepted; Action planned |
| F-28 | F-05 | 1B | Adding or tightening a call deadline before an operation ID or status lookup exists creates more calls whose outcome is unknown. Aliases M-20, L 1B critique 4 | Inferred | High on mechanism | Unknown: current deadlines, effect types | P1 | Accepted; Action planned |
| F-29 | none | 1B | Retries, concurrent delivery, parked items sent later, or a return to the synchronous path can apply an older effect after a newer one for the same record. Different operation IDs hide this from deduplication. Aliases L-13, M-22 | Inferred | High on mechanism | Unknown: whether any effect is order-sensitive | P1 if any queue or outbox is adopted | Accepted; Deferred |
| F-30 | none | 1B | A dispatcher that sends one item at a time and averages 8.3 ms (1/120 s) or more per delivery never clears its backlog at the 120/s average, when every request's effect is dispatched. A loop that sends only saved failures can be slower. Aliases L-14, M 1B critique 14 | Inferred; serial sending and one effect per request Assumed | High on the bound | Unknown: mean delivery time | P1 if an outbox is tried | Revised; Deferred |
| F-31 | F-05 | 1B | A caller that times out and resubmits gets a new server-issued operation ID, so the effect repeats while reconciliation by ID still passes. Aliases M-18, L-15 (caller half) | Inferred | High on mechanism | Unknown: caller retries | P1 on the current path; P0 for any asynchronous external effect | Accepted; Action planned |
| F-32 | F-05 | 1B | A receiver that has discarded an operation ID treats a late resend (parked item, rollback, replay) as new work. Aliases M-19, C-9, L-15 (receiver half) | Inferred; finite retention Assumed | High on mechanism | Unknown: receiver retention | P1; blocks any asynchronous effect | Accepted; Deferred |
| F-33 | none | 1B | Replaying a burst through the live path repeats real downstream calls (48,000 x 3 = 144,000 if each request makes one of each) and loads the production writer. Stubs avoid that but cannot show downstream tail latency. Alias M-15 | Inferred | High on mechanism | Unknown: effect types, test environment | P1, settle before any replay | Accepted; Action planned |
| F-34 | F-04 | 1B | If broken consumers or a broken dispatcher prompt the rollback, a procedure that must drain first cannot finish. Aliases M-21, L 1B critique 6 | Inferred | High on mechanism | Unknown | P0 for any asynchronous effect | Accepted; Deferred |
| F-35 | F-05 | 1B | Restoring a database backup returns outbox or deduplication records to an earlier state, so effects already completed look unsent. It also erases operations accepted after the backup while their effects remain. Aliases M-23; L phase 2 note | Inferred | High on mechanism | Unknown: restore practice | P1 if an outbox or queue is adopted | Revised; Deferred |
| F-36 | F-04 | 1B | During a rolling deployment, old and new instances both accept writes, so two state authorities exist for the length of the switch, in either direction. Alias M-24 | Inferred | High on mechanism | Unknown: deployment method | P1 if ES | Accepted; Deferred |
| F-37 | F-06 | 1B | The synchronous path may itself need a new durable write before each call, if an operation ID must survive a crash and cannot be derived again. Alias C-10 | Inferred | Medium | Unknown: whether requests carry a stable ID | P1 | Accepted; Action planned |
| F-38 | F-05 | 2 | A receiver may not recognise an operation ID while the first call is still running or queued inside it. A repeat is then not rejected, and a status lookup says "not found"; acting on either repeats the effect. Aliases L-16, C-12, M-26 | Inferred; receiver behaviour Assumed | High on mechanism | Unknown: receiver behaviour | P1 on the current path; blocks any asynchronous effect | Accepted; Action planned |
| F-39 | F-04c | 2 | Rollback restores a release that sends no shared operation ID and has no sending loop, or a down-migration drops the pending records. Accepted work is stranded and caller retries repeat effects. Aliases L-18, C-13, M-25 | Inferred | High on mechanism | Unknown: how releases are reverted | P0 for any asynchronous effect | Accepted; Deferred |
| F-40 | F-04c | 2 | Without a claim committed before each send, nobody can tell an unsent record from a possibly sent one after a sender fails. This is harmless where the receiver deduplicates. Claims add a write per effect under F-06. Alias L-17 | Inferred | High | Unknown: receiver deduplication | P1 if a receiver that does not deduplicate is ever admitted | Accepted; Deferred |
| F-41 | F-05b | 2 | While instances are switching, one commits an intent just after another has checked for that ID and made the call, so one operation has two senders. Aliases L-19; M phase 2 Lock 1, second sequence | Inferred | High on mechanism | Unknown: deployment method | P1 for any asynchronous effect | Accepted; Deferred |
| F-42 | F-18 | 2 | When a dependency recovers, live calls and saved work reach it together. It can fail again, or slow live calls past their deadline so that they are saved too, and the drain feeds its own backlog. Aliases L-20, C-14 (C suggested parent F-13) | Inferred | High on mechanism | Unknown: dependency capacity | P1 if saving on failure is tried | Accepted; Deferred |
| F-43 | F-16 | 2 | Callers see a "pending" reply only during an outage. One that reads it as success or failure loses or repeats work. Alias L-21 | Inferred | High on mechanism | Unknown: caller behaviour | P1 if saving on failure is tried | Accepted; Deferred |
| F-44 | F-16a | 2 | A request whose first call already took effect is refused because its second call failed and the saving limit is used up. The first effect then has no owner. Alias M-27 | Inferred | High on mechanism | Unknown: call order | P1 if saving on failure is tried | Accepted; Deferred |
| F-45 | F-16 | 2 | A receiver can refuse an effect on business grounds after the request was accepted and its state change committed. Retrying does not fix it. Alias M-28 | Inferred | High on mechanism | Unknown: whether any receiver can refuse | P1 for any asynchronous effect | Accepted; Deferred |
| F-46 | F-05 | 2 | Deduplication also protects a wrong first send: a corrected re-send under the same ID is ignored, and reconciliation by ID reports success. Alias M-29 | Inferred | High on mechanism | Unknown | P1 for any asynchronous effect | Accepted; Deferred |
| F-47 | F-28 | 2 | If a receiver offers neither deduplication nor a lookup, "IDs before deadlines" blocks every new deadline, so a hung dependency can hold all workers and stop intake. Alias M-30 | Inferred | High on mechanism | Unknown: current deadlines, receiver support | P1 on the current path | Accepted; Action planned |

---

## Proposed remediations and checks

All remediations and checks below are Proposed. **Changed** marks a line altered after phase 2.

- **F-02, F-03, F-22, F-23, F-45 (owner decisions), Changed:** the SLO owner states the p99 window and population and, for each effect, its normal deadline, its deadline while its dependency is down, what counts as "down", and the action on expiry. Each receiver's owner states whether it applies an ID once, whether that holds while an earlier call is still running, how long it remembers an ID, and whether it can refuse an accepted effect. An effect that can be refused stays synchronous or gets an undo step with an owner. If the chosen window lets a whole burst miss, the SLO owner also accepts a stated maximum lateness. The sponsor states which reading of "thirty-day rollback" applies (use the strictest migration reading until answered), and whether, at what rate, and for how long intake must continue during a dependency outage. If business-state restore is meant, compare database point-in-time recovery and a history table before event sourcing.
- **F-08, F-09, F-17:** the sponsor names the requirement or failure, with a current measurement, that each component addresses. A component, including the fourth queue, without one is dropped.
- **F-10, F-11, F-26, F-27, F-33 (baseline), Changed:** obtain the rate, window, and sampling interval behind the supplied figures. Trace the next natural burst, recording joint per-request latency for the three calls, database time, and writer CPU, lock waits, and commit latency every few seconds. Set a date to stop waiting for a natural burst; after it, use a replay in an isolated environment, which does not measure real downstream latency, and ask each dependency's owner for latency under similar load. A replay that reaches a live dependency needs its owner's authorization and a stop condition.
- **F-05d, F-13, F-28, F-31, F-37, F-38, F-47 (current path), Changed:** send a caller-supplied or business-derived operation ID that the receiver applies once. Before adding or tightening a deadline, confirm that the receiver recognises the ID while the first call is still running; if it offers only a lookup, treat "not found" as final only after the settling time the receiver states. If a receiver offers neither, a deadline is still allowed: report the outcome as unknown, do not retry automatically, and count the case against the F-12 limit. Cap retries by count and by remaining time. Derive the ID where possible; an unavoidable pre-call write passes the F-06 test first.
- **F-16a, Changed:** compare each timed-out or failed request with each receiver's record. A caller's retry under the same ID completes a half-finished request; where callers do not retry, a named owner finishes or reverses it, within the F-12 limit.
- **F-24:** try concurrency only after a measured miss, and only where each effect is acceptable if another call fails.
- **F-01, F-15, F-18, F-30 (any queue or outbox), Changed:** send 800/s for 60 s without slowing arrivals when responses slow, include one consumer pause of a stated length, and measure arrival to completed effect until backlog returns to its starting level. Refuse excess work before the first effect; park and report accepted work past its deadline, never delete it. Where every request's effect is dispatched, show sustained throughput above 120/s with enough margin to meet the effect's deadline.
- **F-06, F-07:** name where every record is stored. Commit intent with the state change. Measure net writer load on an isolated copy, including the drain, against a threshold the database owner sets first. If it fails, the effect stays synchronous.
- **F-04c, F-05, F-05a, F-05b, F-32, F-34, F-39, F-40, F-41, F-46, Changed:** rule R1. Acceptance: database state is exact, and every accepted external operation ID is completed, pending with a named responsible owner, or ambiguous with an owner, with none unaccounted for. Reconciliation compares content as well as ID; a wrong effect is corrected under a new ID, with an owner.
- **F-05c:** replay never invokes effects.
- **F-35, Changed:** after a database restore, the dispatcher starts paused. IDs still inside the receiver's memory are then re-sent, which reconciles them; older IDs are held for an owner. List effects that receivers hold with no matching operation.
- **F-14, F-29, Changed:** state for each effect whether order matters. If so, the receiver rejects an older version. A hold behind a parked item is acceptable only if every path, including synchronous requests, honours it; give it a size limit and an alert.
- **F-23, F-42, F-43, F-44, Changed:** rule R2.
- **F-04, F-04a, F-04b, F-19, F-36 (event sourcing only):** keep the current store authoritative. If event sourcing is later justified, name one authority per phase, make the store reject writes from the wrong phase, rebuild the old state from every event version, and rehearse the return at day-thirty data volume with old and new versions running together.
- **F-16, F-25:** one owner declares completion, with pending, completed, and failed states visible to the caller; oldest incomplete age is alerted.
- **F-12, Changed:** named owners, a runbook drill completed by someone other than its author, a list of work that stops, and a daily limit on manual reconciliation. Reaching the limit stops new asynchronous work.
- **F-20:** classify payload fields and set retention before the first durable payload.
- **F-21:** queue tests start only after F-08 and F-03 are answered; a throughput test alone is not enough.

---

## Complete phase 2 contribution: larrynator

<contribution persona="larrynator" phase="2">
# Larrynator: Iteration 2 (second-order analysis of the lock)

Evidence is still `task.md` as supplied. Support stays Requirements-Reviewed, I executed no check, and every rule below is Proposed.

Terms: a *row* is a saved intent in the current database. A *sender* is any process that delivers rows, normally the dispatcher. A *claim* is a mark that a sender commits on a row before sending it.

**Bounded or fatal?** Both of Moebot's fears are bounded. The uncertain work left by a rollback is bounded only if senders commit claims (Lock 1). The outage exposure is real, but one outbox removes only one of the three dependencies from intake (Lock 2).

## 1. Lock

- **Lock 1 (F-04c, F-34, F-05b, F-31, F-32): Moebot hands the work to a path that cannot pick it up.**
  - *Challenge:* The synchronous path acts only when a request arrives. A pending row has no caller waiting, so after Moebot's handover it is either stranded or needs a second dispatcher, written during an incident. My 1B rule had the same fault, and I withdraw it. Moebot is right that rollback must work with consumers stopped, but what has failed then is a sender. The record of what is owed is still in the database.
  - *Interactions:* With a healthy dispatcher, a handover gives every row a new executor for no gain, while Curlytron's rule moves none. Curlytron's rule fails elsewhere: if the rows are wrong, or the outbox is what overloads the writer, a healthy dispatcher keeps doing the damage during the rollback.
  - *Bound:* With claims, only claimed rows without a recorded outcome are uncertain. Ten senders claiming ten rows each leave at most 100, plus unresolved timeouts up to a cap the team sets. Without claims, any pending row may have been sent, and a five-minute stoppage at 120/s leaves 36,000 of them. (Sender count, batch size, and stoppage are Assumed.) Rows with wrong content are outside this bound.
  - *Rule I recommend:* Curlytron's ownership rule, with Moebot's stop-first step and a replacement sender for the failed case.
    1. Commit the switch in the current database. New work goes to the synchronous path, and no further intent can commit. If the dependency is down, switching also stops intake, so wait unless that is acceptable.
    2. Pause the sender unless the cause is known to lie elsewhere. It finishes sends in progress and claims nothing new. The effect is deferrable, so a pause costs only lateness, while a wrong send cannot be undone.
    3. Finish every accepted row from the same table, within the effect's deadline and the receiver's memory. If the dispatcher and the rows are sound, the dispatcher resumes at a rate the writer can carry. If the dispatcher is at fault, end its process and its access to the receiver, wait out sends already made, then run a replacement sender (its last good version, or a one-off job). If the rows are wrong, hold them.
    4. A request whose ID has a row gets that row's status and never sends. If order matters, new work for a record with an unfinished row waits behind it or is refused (F-29).
    5. People handle only rows that a lookup cannot settle, rows older than the receiver's memory, and rows with wrong content.
  - *What decides it:*
    - First Principles: the invariant is one executor and one recorded end per accepted ID. A handover adds an executor, so it is justified only when the sender is at fault.
    - SRP: the row owns the obligation, a sender owns attempts, and the synchronous path owns only what it accepts.
    - DRY: every sender shares one call, one ID rule, and one claim rule. Handing rows to the request path would add a second sending loop with its own limits.
  - *Basis and confidence:* Inferred. High on the missing recipient and the bound. Medium that six engineers can keep a replacement sender ready, so rehearse it before any trial.

- **Lock 2 (F-23, F-06, F-07, F-12, F-29): an always-on outbox is not the general answer to an outage.**
  - *Challenge:* Moebot calls an outage the strongest case for a queue and falls back to one always-on outbox. Moving one effect protects intake from one dependency; an outage of either of the other two still blocks it. The gain is at most the outage time that this one dependency causes on its own. The outbox also fits only an effect that may always finish late. An effect that may be late only during an outage would fall back under F-01, needing at least 788.7 completions/s if p99 is judged over the burst.
  - *Curlytron's save-on-failure, under the three tests:*
    - Outage during the burst: each request first waits for its call to fail. With a 250 ms deadline (Assumed), 800 x 0.25 = 200 requests wait at once, so a smaller worker pool blocks intake anyway. It then saves up to 800 intents/s. An always-on outbox carries that insert rate in every burst; here the writer first meets it during the outage.
    - Recovery: live calls and the saved backlog reach the dependency together (L-20), and live calls overtake older saved ones for the same record (F-29). With an always-on outbox, one dispatcher limits the total and can keep order.
    - Rare mode: saving, the "pending" reply, claims, and the drain all run for the first time in an incident. With an always-on outbox, only the deep backlog is rare.
  - *Rule I recommend:* let the callers and the effect's contract (P7) decide, in this order. Until each dependency's outage history is known, do neither.
    1. Callers can keep a refused request and retry it under the same ID: do neither. Fail fast, refuse excess, and require backoff. With P3's IDs and a receiver that deduplicates, that retry is safe and also completes half-finished requests (F-16a).
    2. They cannot, and the effect may always finish late: always record intent (P4).
    3. They cannot, and the effect may be late only during an outage: save on failure, using P4's table, claim rule, and sender. The receiver must deduplicate, because a row saved after a timeout starts with an unknown outcome (L-16). Stop calling a dependency known to be down. Begin only after one drill covers the outage, the 800/s burst, and recovery together. If the team cannot repeat that drill on a schedule, do neither.
    4. The effect must always finish within 250 ms: neither option helps.
  - *What decides it:*
    - First Principles: the need is that a request is not lost while a dependency is down. A caller that keeps it meets that need with no new state here.
    - SRP: the caller owns a request until it is accepted; the row owns it afterwards.
    - DRY: both modes are one table and one sender with a different moment of writing, so one effect never gets both.
  - *Basis and confidence:* Inferred. High that one outbox covers one dependency and that the peak insert rate is the same. Medium on the order of preference, because caller behaviour, outage history, and writer cost are Unknown.

## 2. New material findings

Each is created by a proposed fix. Parents are suggestions.

| Alias (parent) | Mechanism | Basis; confidence | Reachability | Priority | Remediation or check (Proposed) |
| --- | --- | --- | --- | --- | --- |
| L-16 (F-05) | A status lookup can answer "not found" while the first send is still waiting inside the receiver. Resending then repeats the effect. The risk is highest just after an outage, when the receiver works through its own backlog. P3 and the F-05 remediation treat a lookup as equal to deduplication, and so did I. | Inferred; High on mechanism | Unknown: what each receiver offers | P1; blocks an asynchronous effect whose receiver offers only a lookup | Resend after "not found" only once the receiver guarantees that the first send can no longer take effect. Without that guarantee, treat the effect as having neither protection. Test with a send held inside the receiver until after the lookup. |
| L-17 (F-04c) | Without a claim committed before each send, nobody can tell an unsent row from a possibly sent one after a sender fails. This is harmless only if the receiver deduplicates, because then every row can be resent. | Inferred; High | Unknown: receiver deduplication | P1 if P4 is tried | Commit claims, in batches if the writer needs it. Stop claiming when unresolved rows reach a set limit. Before batching, P4 then costs three writes per effect, not two; count them under F-06. |
| L-18 (F-04c) | The build that rollback returns to must recognise accepted IDs and send the same operation ID. The pre-trial build does neither, so redeploying it ignores pending rows and repeats retried operations. The check is still needed after the last row finishes, for as long as callers may retry. | Inferred; High | Reachable if rollback means redeploying the pre-trial build | P0 for any asynchronous effect | Put P3 and the accepted-ID check into production first, and name that build as the rollback target. The check reads the primary database on every request, so count it under F-06. |
| L-19 (F-05b) | While instances are switching, one can commit an intent just after another has checked for that ID and made the call. One operation then has two executors. | Inferred; High on mechanism | Unknown: deployment method | P1 if any effect becomes asynchronous | Keep the current mode in the database. Lock and check it in the transaction that commits an intent, and let the synchronous path take over only after the change commits. Test a caller retry sent across the switch. |
| L-20 (F-18) | When a dependency recovers, save-on-failure sends it live calls and the saved backlog together. Nothing limits the sum, so it can fail again and refill the backlog. | Inferred; High on mechanism | Unknown: dependency capacity | P1 if save-on-failure is tried | Set one shared limit on calls in progress. Live calls go first and the drain uses what is left. Test recovery during the 800/s burst. |
| L-21 (F-16) | Callers see a "pending" reply only during an outage, so their handling of it is untested. A caller that reads it as success or failure loses or repeats work. | Inferred; High on mechanism | Unknown: caller behaviour | P1 if save-on-failure is tried | Agree the reply with callers, and include a real caller in each drill. |

## 3. Final registry check

**Priority rulings.** I accept all six and maintain no dissent.
- F-04c, F-17, F-21, F-24: accepted as ruled.
- F-22: accepted at P0. It sets the pass condition for F-04 just as F-02 does for F-01, so my P1 was inconsistent.
- F-32: accepted at P1 with its block. Finite retention is Assumed, so it is not an established blocker.

**Not supported as written.** For these rows I support the mechanism, evidence state, and priority, but not the remediation.

| F-ID | Position |
| --- | --- |
| F-05, F-05a, F-05d, F-28 | The remediation treats a status lookup as equal to deduplication; it needs the condition in L-16. |
| F-16a | The listed actions find half-finished requests but name no one to finish or reverse them; state whether a caller's retry under the same ID does that, and name an owner if it does not. |

**Supported as written, with notes that do not withhold agreement.**
- F-03: deduplication and retention facts should come from each receiver's owner, not the SLO owner.
- F-11: burst frequency is Unknown, so set a date to stop waiting for a natural burst. After it, use the isolated test and ask each dependency's owner for latency under similar load.
- F-12: I read "unbounded" as "no limit is stated", since L-17 gives a way to bound it.
- F-14, F-16, F-18: I read their conditions as covering P4, the only asynchronous candidate left.
- F-23: worth adding "Moving one effect leaves intake blocked by an outage of either of the other two dependencies."
- F-35: a restore also erases operations accepted after the backup while their effects remain, so a later retry looks new.

**All other rows.** I support every row not listed under "Not supported as written", including its mechanism, evidence state, priority, and remediation. For F-04c, F-05b, F-34, and F-23, the remediation I support is the current text completed by the rules in section 1.

</contribution>

---

## Complete phase 2 contribution: curlytron

<contribution persona="curlytron" phase="2">
# Curlytron: Iteration 2 (second-order analysis of the lock)

Evidence is task.md as supplied. Support stays Requirements-Reviewed. Everything proposed here is unexecuted.

## 1. Lock

- **Lock 1 (F-04c, F-34, F-05b, F-31, F-32): ownership belongs to the pending record, not to a path.**
  - **Challenge:** Larrynator's procedure protects "one executor at a time", which is only a stand-in for one effect per operation. If the receiver rejects a repeated ID, the revoke, wait, and lookup steps are unnecessary; if it does not, they are not enough. The handover also has nobody to run it. An accepted operation has no caller waiting, so "hand to the synchronous path" means a second dispatcher whose first real use is the incident.
  - **Failure sequence:** The dispatcher sends operation X and the receiver starts work on it. Rollback revokes the dispatcher and waits for the send to time out. The lookup for X says "not found", because the receiver has not finished. X is sent again and both calls take effect, although only one executor was ever active.
  - **Basis and confidence:** Inferred. High on the sequence; how each receiver behaves is Unknown.
  - **Rule:**
    1. *Entry condition:* an effect goes asynchronous only if its receiver rejects a repeated ID, even while the first call is still running, for longer than the effect's contract lets a record stay pending. If order matters, the receiver must also ignore an older version. A lookup alone qualifies only if the receiver states when "not found" is final, and a caller retry must then wait for that time too.
    2. *Rollback, dispatcher healthy or failed:* stop asynchronous acceptance, then run the sending loop from the release being returned to (C-13). The old dispatcher may be working, stuck, or dead, because overlapping sends of one ID produce one effect. Nobody has to diagnose it first.
    3. *Caller retry during the switch:* it runs synchronously under the same ID. The receiver lets one call through, and the loop closes the record when told it is a repeat. The state change is keyed by the same ID, so it is not applied twice.
    4. *Work left for people:* IDs older than the receiver's memory and IDs it permanently refuses, within F-12's daily limit.
    5. *What stays of Larrynator's procedure:* revoke first if the dispatcher is sending wrong content, because the receiver keeps whichever version arrives first.
  - **If no receiver qualifies,** which task.md line 14 may mean, no external effect goes asynchronous and this lock has nothing to settle.
  - **Check:** send one ID twice at once. Then revert with records pending and the dispatcher healthy, stuck, and killed in turn, with a caller retry arriving during each switch. Pass means one effect per ID and none unaccounted for.
  - **Principles that decide it:** *First Principles:* the invariant is one effect per ID, and the sequence above breaks it while "one executor" still holds. *SRP:* the receiver alone decides whether an ID has already happened, and the current database alone records what is owed; senders hold no authority, so any of them can be replaced. *DRY:* the fence, wait, and lookup are a second definition of "already done", used only in a rollback.
  - **Withdrawn:** my 1B rule needed someone to judge mid-incident whether the consumer was at fault, and it assumed the old release could check accepted IDs. Larrynator was right that one procedure should cover both cases.

- **Lock 2 (F-23, F-06, F-07, F-12, F-29): the effect's contract picks the mechanism.**
  - **Challenge:** Larrynator gives each effect one fixed deadline. An effect that may be late only while its dependency is down has two. P4 would have to meet the tighter one through the dispatcher on every normal day, which brings back Larrynator's own L-1 bound of at least 788.7 completions/s during the burst (if p99 is judged over the burst).
  - **Rule, only if F-23 is answered yes; until then, do neither:**
    1. *Always required within 250 ms:* do neither. Refuse quickly, because saved work would miss its deadline anyway.
    2. *Late only while the dependency is down:* call first, then commit the state change once, with the effect marked done or pending in that same row. One loop sends the pending ones.
    3. *May always finish late:* P4, which already survives the outage.
  - **How rule 2 behaves in the three cases the lock names:**
    - *Outage during the 800/s burst:* the writer commits the same rows at the same rate as in a normal burst, plus index entries for the pending marks. This assumes the request already writes a row here. If not, each failed call needs an insert, up to 800/s, which must pass F-06.
    - *Recovery:* new requests go straight to the dependency, so nothing new joins the backlog. It clears in backlog / loop rate, not backlog / (loop rate - 120/s). For example, a 10-minute outage at 120/s saves 72,000 effects. A loop at a hypothetical 20/s clears them in 72,000 / 20 = 3,600 s; a P4 dispatcher at 20/s never would.
    - *Rarely used mode:* the mark is written on every request, so intake has no separate mode. Ordinary timeouts also keep the loop in use, if the contract lets them be saved. An outage-sized drain still needs a rehearsal, and callers must be tested with the "pending" reply.
  - **Conditions:**
    - Hold no database transaction open during the call, and refuse excess work before the first call, not just before the commit.
    - A crash between call and commit leaves an effect without its state; a caller retry under the same ID repairs that. If callers do not retry, or the effect must not come before the commit, mark it pending in the commit and update it after the call. That costs one more update per request, under F-06.
    - The loop's rate is fixed (C-14).
    - Lock 1's entry condition applies, because the timed-out call and the loop are two senders for one ID.
  - **Basis and confidence:** Inferred. High that P4 does not suit the outage-only class. Medium on the single-commit form, because the current order of calls and commit is Unknown.
  - **Principles that decide it:** *First Principles:* the requirement is that accepted work survives an outage; dispatching calls that would have succeeded adds nothing to that. *SRP:* the request path owns the first attempt and the loop owns only what is marked pending. The cost is a delivery status on a business row, so keep attempt counts and errors out of it. *DRY:* one status per effect serves outage saving, half-finished requests (F-16a), and rollback accounting (F-04c). For six engineers that is one status, one loop, one rate limit, and one age alert, with no dispatcher on the normal path.
  - **Withdrawn:** my 1B version saved intent as a separate write that appeared only in an outage, at up to 800/s on the constrained writer.

## 2. New material findings

| Alias | Mechanism | Basis | Confidence | Reachability / feasibility | Priority | Remediation or check |
| --- | --- | --- | --- | --- | --- | --- |
| C-12 (suggested parent F-05) | A receiver may recognise an operation ID only once the first call finishes. A call that timed out may still be running, so a quick retry is not rejected and a lookup says "not found"; acting on either repeats the effect. P3 and Larrynator's lookup step both rely on this not happening. | Inferred; receiver behaviour Assumed | High on mechanism, Low on how receivers behave | Unknown | P1 on the current path; blocks any asynchronous effect | Ask each receiver whether it rejects a repeat while the first call is running, and when "not found" is final. Test by sending one ID twice at once. If it does not reject, wait for the stated time before any re-send. |
| C-13 (suggested parent F-04c) | All three 1B rollback rules assume the release being returned to can handle accepted work. A release from before the change sends no operation ID and has no sending loop, so pending records are stranded and caller retries repeat their effects. "Reverting the deployment" (F-22, first reading) can mean exactly that release. | Inferred | High on mechanism | Unknown: rollback method | P0 for any asynchronous effect, as F-04c | Ship operation IDs and the idle loop first, as their own release, and make that the rollback target. Its loop must read every pending-record format. Return to an earlier release only when nothing is pending. |
| C-14 (suggested parent F-13) | Created by Lock 2, rule 2. Sending saved work to a dependency that has just recovered can slow live calls past their deadline. Those calls are then marked pending too, so the drain creates its own backlog. | Inferred | High on mechanism | Unknown: dependency capacity at recovery | P1 if rule 2 is adopted | Fix the loop's rate whatever the backlog size, and pause it when live calls fail or slow. Test recovery at reduced dependency capacity with saved work outstanding. |

## 3. Final registry check

### Priority rulings
I accept all six and maintain no dissent.
- **F-04c, P0 for any asynchronous effect:** accepted. My own P0 rule covers an Observed hard constraint with no design to meet it.
- **F-17, P2:** accepted; this was my position.
- **F-21, P0 after F-08 and F-03:** accepted. The ordering removes my objection that the team would build queues to learn whether it needs them.
- **F-22, P0 as a decision input:** accepted. It sets a pass condition, as F-02 does.
- **F-24, P1 if concurrency is tried:** accepted. The condition does the work of my "P2 until the baseline misses".
- **F-32, P1 and blocks any asynchronous effect:** accepted; this was my position.

### Remediations I do not support as written
For every row in this table I support the mechanism wording, evidence state, and priority. Only the remediation is disputed.

| F-ID | My position |
| --- | --- |
| F-04c, F-05b, F-34 | Use the Lock 1 rule, and read "one named executor" as who is responsible, not as an exclusive right to send. |
| F-05, F-05a, F-32 | "Deduplicates or answers a lookup" is too weak: deduplication must cover a call that is still running, and a lookup counts only once "not found" is final (C-12). |
| F-35 | Where the receiver deduplicates, re-sending is itself the reconciliation, so pause only IDs older than the receiver's memory. |
| F-05d, F-28 | Before a deadline is added or tightened, also confirm that the receiver recognises an ID while the first call is still running (C-12). |
| F-14, F-29 | The per-record hold works only inside the dispatcher, and the synchronous path goes around it after a rollback or beside saved work; an effect that can also run synchronously needs the receiver-checked version, which also removes the need for a queue that can block. |
| F-30 | The 120/s minimum applies only when every request's effect is dispatched; a loop that sends only saved failures can be slower and still finish. |
| F-23 | Use the Lock 2 rule. |

### Support
- I support every row not named in the table above as currently written, including mechanism, evidence state, priority, and remediation: F-01, F-02, F-03, F-04, F-04a, F-04b, F-05c, F-06, F-07, F-08, F-09, F-10, F-11, F-12, F-13, F-15, F-16, F-16a, F-17, F-18, F-19, F-20, F-21, F-22, F-24, F-25, F-26, F-27, F-31, F-33, F-36, and F-37.

</contribution>

---

## Complete phase 2 contribution: moebot

<contribution persona="moebot" phase="2">
# Moebot: Iteration 2, second-order analysis of the lock

Evidence: task.md as supplied, the 1A and 1B contributions, and the adjudicated registry. My earlier context is retained. Support stays Requirements-Reviewed. Nothing was executed, and every rule, remediation, and check below is Proposed. "Dispatcher" also covers a queue consumer.

## 1. Lock

- **Lock 1 (F-04c, F-05b, F-31, F-32, F-34): the receiver, not the choice of executor, has to guarantee one effect per operation.**
  - **Conceded:** A healthy dispatcher should finish what it accepted. My "hand pending IDs to the synchronous path" does not work: that path runs only when a caller calls, and this caller has already been told "pending".
  - **Challenge:** Curlytron's invariant is one executor per accepted operation. We cannot enforce it, because a call that has been sent cannot be recalled. Its guard, checking retried requests against accepted IDs, also misses cases during the switch.
  - **Failure sequences:**
    - A faulty dispatcher's timed-out call is still inside a slow receiver. "Wait out its in-flight calls" ends at our deadline, not the receiver's. Reconciliation finds nothing, the ID is re-sent, and both calls take effect.
    - A retry reaches a switched instance and checks the accepted IDs just before the original request commits on an unswitched one. It finds nothing, and both paths send.
    - A new request for the same record has a new ID, so it passes the check and overtakes the older pending one (F-29).
  - **Basis:** Inferred. **Confidence:** High on the sequences, Medium on the rule. Deployment method, caller retries, and order sensitivity are Unknown. So is receiver deduplication, and `task.md:14` may mean that none exists. Ask that first: if no receiver deduplicates, no effect qualifies below and both locks fall away, unless the business accepts duplicates.
  - **Rule:**
    1. An effect may leave the synchronous path only if its receiver applies each operation ID once, for longer than the longest re-send delay, and, where order matters, rejects older versions. A lookup alone does not qualify, because its answer is safe only if no other send is outstanding. The business may still accept a stated rate of duplicates, as already ruled.
    2. The release with caller-supplied IDs (P3) goes live first and is the oldest one a rollback may restore. The current database accepts each ID once, through a unique key written with the state change and counted under F-06.
    3. Rollback stops new asynchronous work and lets the dispatcher finish. The on-call engineer may stop the dispatcher on suspicion, without a diagnosis. A finishing job in the synchronous release then re-sends every open ID still inside the receiver's retention period.
    4. A caller's retry during the switch may take either path, because it carries the same ID.
    5. People handle only parked or refused items, IDs past retention, and effects sent with wrong content.
  - **Why:** *First Principles:* the invariant is one business effect, and only the receiver sees every send. *SRP:* the receiver already owns deduplication (P3); the accepting path cannot own an operation to the end if rollback removes that path. *DRY:* one rule covers caller retries, crashes, and both kinds of exit, while Curlytron's needs two procedures and a diagnosis to choose between them.

- **Lock 2 (F-23, F-06, F-07, F-12, F-29): saving on failure suits an effect that may be late only during an outage, but a request must be refused before its first effect, not after.**
  - **Conceded:** For that class, Curlytron's option beats P4. P4 would put dispatcher pickup inside the 250 ms on every request (F-01) and add writes to every request on a writer whose headroom is unknown.
  - **Challenge:** Two of its conditions are weak when the outage meets the burst. The saving cap refuses work too late. Committing the saved intent "with the request's state change" also assumes that today's path finishes its calls before it commits, which is Unknown.
  - **Failure sequence:** Dependency B fails during the burst. A request's call to A takes effect, its call to B times out, and the saving cap is already used up. The request is refused, but A has happened and nobody owns it (F-16a). Meanwhile every request first waits out B's deadline. If that deadline used the full 250 ms, 800 x 0.25 = 200 requests would be waiting on B at any moment, and their remaining effects would be late too.
  - **Basis:** Inferred. **Confidence:** High on the sequence unless B is the first call; Medium on the rule. Call order, outage history, and writer headroom are Unknown.
  - **Rule:**
    1. Do neither until the owner says that intake must continue, at what rate, and through how long an outage. Until then, refuse a request before its first call while a dependency it needs is down. If callers can hold the request and resubmit under the same ID, stop here.
    2. Otherwise save on failure, only for effects that pass the Lock 1 receiver test. The effect's contract defines when a dependency counts as down and when it has recovered. While it is down, skip its call, and decide "save" or "refuse" before the first call.
    3. If the path must commit before it calls, a save after the failure is a second commit that a crash can lose. In that case record the intent with the first commit on every request, try the call at once, and let the dispatcher finish what is still open.
    4. Let single failed calls use the same path, so that it runs in ordinary weeks and not only in rehearsals. They count as late. On recovery, cap the drain so that live calls go first.
    5. Run the F-06 test at the owner's rate on top of the burst. One minute of outage during the burst means 48,000 saved effects. If the test fails, do neither. Keep P4 for an effect that may always finish later.
  - **Why:** *First Principles:* nothing needs storing until a call fails, so a write on every request is not justified for this class. The decision to refuse cannot wait that long, because an effect that has happened cannot be refused. *SRP:* admission alone refuses work; after the first call, the request or the dispatcher must finish it. *DRY:* one definition of "down" sets when lateness is allowed, when calls are skipped, and when the drain starts. Both classes share one intent record, one dispatcher, and one ID rule.

## 2. New material findings

Each is created by a fix proposed in 1B or in this lock.

| Alias | Mechanism | Basis / confidence / reachability | Priority | Proposed remediation or check |
| --- | --- | --- | --- | --- |
| M-25 (under F-05b) | **Rollback can restore a release without the shared ID.** A revert past the P3 release brings back code that sends no ID or a new one, so a retry repeats an effect that is still open elsewhere. A down-migration that drops the intent table also deletes the only list of accepted work. | Inferred / High on mechanism / Unknown: how releases are reverted | P0 for any asynchronous effect | Make the P3 release the oldest permitted rollback target. Keep the table until every ID is finished. Check by retrying an accepted request against the restored release. |
| M-26 (under F-05) | **A status lookup can answer "not found" too early.** A timed-out call may still be queued inside a slow receiver and take effect after the lookup, so the re-send duplicates it. Slow receivers cause the timeouts, so the error is likeliest when lookups are used. | Inferred / High on mechanism / Unknown: receiver behaviour | P1 on the current path | Treat "not found" as final only after a settling time the receiver states, or if the receiver can cancel the ID. Check by holding a call inside a test receiver past its deadline, running the lookup, then releasing the call. |
| M-27 (under F-16a) | **Refusing to save after another effect has happened leaves a half-finished request.** This is the Lock 2 sequence. | Inferred / High on mechanism / Unknown: call order | P1 if saving on failure is tried | Decide before the first call while the dependency is down. Hold back saving capacity for requests already in progress when it fails: arrival rate x (time to declare "down" + call deadline). Check by starting an outage mid-burst; pass only if no refused request caused an effect. |
| M-28 (under F-16) | **A receiver can refuse an effect after the request was accepted.** Retrying does not fix a refusal on business grounds, and the state change is already committed. | Inferred / High on mechanism / Unknown: whether any receiver can refuse | P1 for any asynchronous effect | Add "can the receiver refuse it?" to each effect's contract. If yes, keep the call synchronous, or define an undo step with an owner. |
| M-29 (under F-05) | **Deduplication also protects a wrong first send.** If a faulty dispatcher sent wrong content, the corrected re-send under the same ID is ignored, and reconciliation by ID reports success. | Inferred / High on mechanism / Unknown | P1 for any asynchronous effect | Compare content as well as ID when reconciling. Correct a wrong effect under a new ID, with an owner. |
| M-30 (under F-28) | **"IDs before deadlines" can leave a call with no deadline at all.** If a receiver offers neither deduplication nor a lookup, the F-28 remediation blocks every new deadline, so a hung dependency can hold all workers and stop intake. My own 1B rule caused this. | Inferred / High on mechanism / Unknown: current deadlines, receiver support | P1 on the current path | Allow the deadline in that case. Report the outcome as unknown, do not retry automatically, and count these cases against the F-12 limit. |

## 3. Final registry check

**Priority rulings.** I accept all six: F-04c, F-17, F-21, F-22, F-24, and F-32. I drop my P1 on F-17, because F-08 and F-03 cover my reason for it. I dispute no other priority.

**Rows I do not support as written**

| F-ID | Part | My position |
| --- | --- | --- |
| F-05, F-05a | Remediation | "Or answers a lookup" is too weak for an asynchronous effect; require deduplication or an accepted rate of duplicates (Lock 1, M-26). |
| F-05d, F-28 | Remediation | The ID must be one the receiver deduplicates on, because an ID it ignores resolves nothing, and the line needs the conditions in M-26 and M-30. |
| F-12 | Remediation | The daily limit needs a consequence: when it is passed, the asynchronous path stops accepting work. |
| F-15 | Remediation | Refuse before the first effect, not only before the state change commits (M-27). |
| F-16a | Remediation | Comparing outcomes finds half-finished requests but names nobody to finish or reverse them, so add an owner, an action, and the F-12 limit. |
| F-18 | Mechanism | The added comparison is wrong for a consumer outage, because the synchronous path has no consumer to fail; replace it with "If a dependency fails instead, the synchronous path fails those requests outright, while a queue keeps them but makes later requests late." |
| F-29 | Remediation | Holding later items behind a parked one fails on rollback unless synchronous requests for that record are held too; otherwise require the receiver's version check. |

**Locked rows.** For F-04c, F-05b, F-23, and F-34, I support the mechanism, evidence state, and priority. Their remediation should follow the rules in section 1.

**All other rows.** I support every row not named in the table or as locked, as written and including its remediation: F-01, F-02, F-03, F-04, F-04a, F-04b, F-05c, F-06, F-07, F-08, F-09, F-10, F-11, F-13, F-14, F-16, F-17, F-19, F-20, F-21, F-22, F-24, F-25, F-26, F-27, F-30, F-31, F-32, F-33, F-35, F-36, and F-37. Lock 2 and M-28 add two items to the F-03 contract (what counts as "down", and whether the receiver can refuse), but I do not dispute that row.

</contribution>
