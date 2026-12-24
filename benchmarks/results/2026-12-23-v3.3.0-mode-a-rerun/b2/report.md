# Event sourcing and four durable queues: adoption review

## 1. Executive verdict and scope

**Do not adopt event sourcing or the four queues now.** Keep the three synchronous calls, and keep the current database as the only authority on business state. Holding that position requires building nothing. The two halves of the proposal are separate decisions, and each can be reopened on its own evidence.

1. **Nothing supplied needs it.** The task states no need for history or replay, and no measured failure of the current calls (F-08).
2. **Queues do not relax the 250 ms budget.** Time spent waiting in a queue counts against completed work. If p99 is judged over the burst, each consumer of required work must still complete at least 788.7 requests/s against 800/s arriving (F-01). A queue helps only an effect that may finish late, and nobody has named one (F-03).
3. **Two fixed constraints have no design.** Thirty-day rollback has no plan for state changed or work accepted after the switch (F-04, F-04c, F-34, F-39). Exactly-once external effects are unavailable, so a crash or a rollback can repeat or lose an effect (F-05).
4. **Nobody has shown that the team can run it.** There are no queue benchmarks, failure tests, or telemetry (F-21), and no capacity has been allocated for six engineers to own four queues (F-12).

**This is not a finding that today's path is adequate.** Its latency during the burst is unmeasured (F-11), and the supplied p99s and CPU reading may not describe the burst at all (F-26, F-27).

**Confidence:** High that the supplied evidence does not justify adoption. Whether today's path meets 250 ms during the burst, and whether a narrower change would help, are both Unknown.

**What would change the verdict:**
- *Event sourcing:* a stated need for authoritative history that a history table or point-in-time recovery cannot meet. Its gates in section 3.2 then apply.
- *Queues or any late work:* an effect that may finish late, a receiver that applies each operation ID once, and a reason. The reason is either a requirement to keep accepting requests during an outage that callers cannot cover by retrying, or a measured miss caused by that effect. The gates for late work in section 3.2 then apply.

| Scope item | This review |
| --- | --- |
| Mode and roster | Mode A, isolated workers relayed by the main session: Larrynator, Curlytron, Moebot. None missing. Shempomatic was not used, because the request is a decision on a named proposal |
| Model families | Not disclosed to the orchestrator. Treat the three as one family; their agreement is not independent corroboration |
| Artifact | `task.md` as supplied. No code, design, or telemetry was available |
| Breadth and stage | Focused review of an adoption decision |
| Evidence reached | Requirements-Reviewed. Holding position: Design Selected / Implementation Unverified. The only thing executed was a recalculation of the arithmetic |

**Terms.** A *receiver* is the downstream service behind one of the three calls. An *effect* is what one call does there. An effect *finishes late* if it completes after 250 ms, and *late work* is any design that allows this: a queue, an outbox, or a saved record. *Intake* means accepting new requests. An *operation ID* identifies one piece of business work and stays the same on every retry. The *ID release* is Stages 2 and 3 in Appendix A4.

**Labels.** F: finding (Appendix C). K: contract value to be set by an owner (A1). R1, R2: rules for late work (A2, A3). G: gate (section 3). BL, RC, SY, CC, WR, RB, BO, EV: test cells (Appendix B).

## 2. Prioritized action plan

Owner roles are proposed; nobody has been assigned.

| Order | Action | Owner role | Findings |
| --- | --- | --- | --- |
| 1 | Stop work on the bundle. Keep today's path and database | Sponsor | F-08, F-09 |
| 2 | Get the written answers in section 3.1 | Sponsor | F-02, F-03, F-17, F-22, F-23, F-51 |
| 3 | Stage 1: trace today's path through a natural burst, and compare failed requests with the receivers' records | Service lead | F-10, F-11, F-26, F-27, F-54 |
| 4 | Stages 2 and 3: operation IDs first, then deadlines, retry caps, and refusal. Start when Stage 1 shows repeated, lost, or half-finished requests, or before anyone adds a deadline, an automatic retry, or late work | Service lead | F-05d, F-13, F-16a, F-28, F-31, F-37, F-38, F-47, F-48, F-53, F-56 |
| 5 | Stages 4 and 5: let one effect finish late, only if rule R2 returns a mechanism | A named effect owner and a backup | F-01, F-04c, F-05, F-12, F-34, F-39 |
| 6 | Treat event sourcing as a separate request through G1, G2, and G16 | Sponsor | F-04, F-04a, F-04b, F-19, F-25, F-36 |

Steps 3 to 5 use the same six engineers, so the engineering manager confirms what stops before each one starts.

P0 means that the finding blocks adopting the proposal as written. What is established is the missing answer, design, or evidence. Whether the failure would happen in production is Unknown.

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-08 / P0 / 1A | No supplied requirement or measured failure needs event sourcing or queues | Sponsor names a measured need for each component, or drops it | Observed omission; G1 Proposed | High; consensus |
| F-03 / P0 / 1A | Nobody has said which effects may finish late, or by when | SLO owner sets one contract per effect | Observed omission; G3 Proposed | High; consensus |
| F-02 / P0 / 1A | No p99 window is stated; a daily window can hide a late burst | SLO owner sets the window and a maximum lateness | Observed omission; G3 Proposed | High; consensus |
| F-22 / P0 / 1A | "Thirty-day rollback" has three readings; one would support keeping history | Sponsor chooses one in writing | Observed ambiguity; G2 Proposed | High; consensus |
| F-01 / P0 / 1A | Consumers slower than arrivals make required work miss 250 ms | No queue for work due in 250 ms | Inferred; BO1, BO2 Proposed | High on mechanism; consensus |
| F-04 / P0 / 1A | No state authority is defined for rollback after event sourcing | Keep the current database authoritative | Inferred; G16 Proposed | High; consensus |
| F-04c / P0 / 1A, split 1B | Switching off a queue strands accepted work | Finishing loop in the rollback release (R1) | Inferred; RB grid Proposed | High; final R1 not re-confirmed |
| F-34 / P0 / 1B | Broken consumers cannot drain, so a drain-first rollback cannot finish | Rollback that never needs the old sender (R1) | Inferred; RB4a to RB9a Proposed | High; final R1 not re-confirmed |
| F-39 / P0 / 2 | Rollback restores a release without IDs or a finishing loop | Ship both first; never restore anything older (R1) | Inferred; RB grid Proposed | High; final R1 not re-confirmed |
| F-53 / P0 / 3 | Overlapping releases block each other's thirty-day rollback | Give each release its own window | Constraint Observed; G11(g) Proposed | High if per release; Curlytron only |
| F-05 / P0 / 1A | A crash or rollback repeats or loses an external effect | Receiver must apply each ID once (R1) | Constraint Observed; RB12, RB13 Proposed | High; final R1 not re-confirmed |
| F-21 / P0 / 1A | Queue latency and recovery are unmeasured | Test only after F-03 and F-08 are answered | Observed; G13, G14 Proposed | High; consensus |
| F-12 / P1 / 1A | Six engineers have no allocated capacity for the new duties | Named owners, drill, effort ceiling, daily case limit | Constraint Observed; G15 Proposed | Medium; Moebot not asked about limit default |
| F-06 / P1 / 1A | Added writes may saturate the single writer; net change is unknown | Load-test on a copy before adding any write | 70% Observed, effect Inferred; G12 Proposed | Medium; consensus |
| F-11 / P1 / 1A | Today's burst latency is not supplied | Trace the next natural burst | Observed omission; BL1 Proposed | High; consensus |
| F-26 / P1 / 1B | The 70% CPU figure may average away a saturated burst | Obtain its interval; sample every few seconds | Observed omission; BL1(c) Proposed | High on arithmetic; consensus |
| F-27 / P1 / 1B | The three p99s may leave out the whole burst | Obtain their window; report burst-only p99 | Observed omission; BL1(b) Proposed | High on arithmetic; consensus |
| F-16a / P1 / 1A, split 1B | Today, one call can succeed and another fail, with no owner | Same-ID retry, or a named owner | Inferred; SY8, SY9, SY15 Proposed | High; Curlytron, Moebot not asked about conditions |
| F-28 / P1 / 1B | Deadlines added before IDs create unknown outcomes | Ship IDs before deadlines | Inferred; SY3 to SY6 Proposed | High; consensus |
| F-38 / P1 / 2 | Receivers may miss a repeat while the first call runs | Ask each owner; send one ID twice at once | Inferred; RC probes 3, 4 Proposed | High on mechanism; consensus |
| F-23 / P1 / 1A | One receiver's outage can still block intake on today's path | Ask whether intake must continue; then R2 | Inferred; G5 Proposed | Medium; second reason in R2 not re-confirmed |

Section 5 covers the other findings and explains "not re-confirmed".

## 3. Decision gates and first strike

### 3.1 First strike: one page of written answers

This needs no code, test, or queue, and it can close most of the proposal. Until an answer arrives, the default in Appendix A1 applies, and every default keeps today's path.

| # | Question | Who answers | What the answer decides |
| --- | --- | --- | --- |
| 1 | In today's code, does the reply or another call use the result of each call? Do the calls run before or after the commit? | Service lead | If a result is used at once, that effect cannot finish late (F-51) |
| 2 | Does your service apply one operation ID once, even while an earlier call with that ID is running? How long does it remember the ID? | The owner of each receiver | "No" keeps that effect synchronous. `task.md` line 14 may mean that all three say no, which closes the queue half for external effects unless the business accepts duplicates or losses (F-05) |
| 3 | Must each effect always finish within 250 ms? Over what window and population is p99 judged? | SLO owner | "Always" for all three closes the queue half (F-02, F-03) |
| 4 | What requirement or failure does event sourcing address, and what does each of the four queues address? What does "thirty-day rollback" mean? | Sponsor | With no need for history or restore, event sourcing closes (F-08, F-17, F-22) |
| 5 | Must intake continue while a receiver is down? At what rate, and for how long? | Sponsor | "No" leaves a measured miss as the only possible reason for late work (F-23) |
| 6 | Over what load and interval were the 70% CPU and the three p99s measured? | Whoever supplied them | Whether these figures say anything about the burst (F-26, F-27) |

### 3.2 Gates by path

Every gate is Proposed, and none has been run. When a gate fails, that path closes and its later gates do not run.

| Path | Gates it must pass | Test cells |
| --- | --- | --- |
| Stay on today's path | None. G8 shows whether it is adequate | 3: BL |
| ID release (Stages 2 and 3) | G3, G4, G7, G9, G12, with a G8 result in hand | 39: BL, RC, SY, WR0, WR1 |
| Run the three calls concurrently | G10, after the ID release | 5 more: CC |
| Save-on-failure (R2) | G1 to G9, G11 to G15 | 54 more: RB, BO7 to BO15, WR2 to WR4 |
| Always-record (R2), or any broker queue including the four proposed | G1 to G9, G11 to G15 | 54 more: RB, BO1 to BO6, BO12 to BO15, WR5, WR6 |
| Event sourcing | G1, G2, G6 to G8, G12, G15, G16, and the always-record gates for any external effect driven from events | 12 more: EV, WR7 |

**What each gate decides**

| Gate | Decision affected | Claim tested | Method | Decided by |
| --- | --- | --- | --- | --- |
| G1 Need | Whether event sourcing or any queue is considered | Each component meets a requirement that today's path fails | Requirement: one written line each for the event log and queues 1 to 4 | Sponsor |
| G2 Rollback meaning | What rollback must achieve; whether event sourcing has a requirement | One reading of "thirty-day rollback" applies | Requirement: one reading chosen in writing | Sponsor |
| G3 Latency contract | Which effects may finish late; what latency cells pass on | The window, the deadlines, and the use of each result are defined | Requirement: K1 to K4 and K10. Artifact: code inspection for K5 | SLO owner |
| G4 Receiver contract | Which effects may be retried automatically or become asynchronous | Receivers stop repeats, remember IDs, and handle order and refusal | Requirement: K6 to K9. Empirical: RC | Engineering lead |
| G5 Reason for late work | Neither, save-on-failure, or always-record | There is a reason that callers or a faster call path cannot cover | Requirement: K12, K13, and each receiver's outage history. Empirical: SY13 and the G8 result | Sponsor |
| G6 Stored data | Storing any durable payload | Payloads can meet deletion and access duties | Artifact: list every field in events, messages, and pending records | Data protection owner |
| G7 Test safety | Whether any load or replay cell may run | A replay causes no real effects | Artifact: network rules before each run, connection log after it | Engineering lead |
| G8 Baseline | Whether today's path can stay as it is | It meets 250 ms during the burst without saturating the writer | Empirical: BL | SLO owner; database owner for the writer |
| G9 ID release | Shipping operation IDs, deadlines, and retry caps | Timeouts and crashes leave one effect and an owner | Artifact: inspect every external call site. Empirical: SY, WR0, WR1 | Engineering lead |
| G10 Concurrency | Running the calls together, only after G8 shows a miss | The calls are independent and partial failures are owned | Artifact: data flow between the calls. Empirical: CC | Engineering lead |
| G11 Design | Building any late work | The design can satisfy R1 and R2 | Artifact: design review against (a) to (h) below | Engineering lead |
| G12 Writer | Any release that adds writes to this database | The writer can carry them during the burst | Empirical: WR | Database owner |
| G13 Crash and rollback | Production trial of late work | R1 holds through crash, rollback, and restore | Empirical: RB | Engineering lead |
| G14 Burst and outage | Production trial of late work | R2 holds through burst, outage, and recovery | Empirical: BO | SLO owner |
| G15 Team capacity | Production cutover of late work or event sourcing | Six engineers can run it | Capacity: written allocation and a recovery drill | Engineering manager |
| G16 Event sourcing | Event sourcing, only if G1 or G2 gives it a requirement | State authority, versions, and replay are safe | Artifact: design review. Empirical: EV, WR7 | Sponsor |

**What it takes to pass**

| Gate | Accept only if | Evidence now | Decision value | If it fails |
| --- | --- | --- | --- | --- |
| G1 | Each component kept has a named requirement, a current measurement or incident showing that it is unmet, and a reason that the simpler option cannot meet it: a history table or point-in-time recovery for event sourcing, R2 for queues | None supplied | Can close most of the proposal with no test | That component is dropped |
| G2 | One reading is chosen. If it is business-state restore, point-in-time recovery and a history table are compared first | Ambiguous (line 13) | Could give event sourcing its only supplied requirement | Use "revert on any day through day 30"; event sourcing stays closed |
| G3 | The p99 window and population are written. Each effect has K1 to K4, and the code answers K5. If a whole burst could miss, a maximum lateness is accepted in writing | Only "completed-work p99 budget of 250 ms" (line 9) | An effect always due in 250 ms needs no queue test | No latency cell can pass, and no effect finishes late |
| G4 | *Automatic retry:* probes 1 to 3 pass. For a lookup-only receiver, probes 1 and 4 pass and a retry waits out the settling time. *Late work:* probes 1, 2, 3, and 5 pass, probe 6 too where order matters, and the receiver cannot refuse accepted work or has an undo step with an owner | Unknown; line 14 may mean that none qualifies | One "no" closes late work for that effect before any code exists | The effect stays synchronous. With neither protection it follows SY7. If the business accepts a stated rate of duplicates or losses, RB31 also applies |
| G5 | Either (a) intake must continue at a stated rate and length, and SY13 or the callers' owners show that callers cannot keep and retry refused work; or (b) G8 shows a miss caused by an effect that may always finish late, and neither a faster call nor G10 removes it. In both cases the sponsor accepts that the other two receivers can still stop intake | Unknown | If neither holds, all late work ends here | Stay synchronous, and refuse before the first call |
| G6 | Every stored field is classified, has a retention period, and can be found and deleted where a duty applies | No duty stated; payloads unknown | Cheap before the first payload, costly after it | Store a reference instead of the content, or store nothing |
| G7 | Zero connections to a live receiver or the production writer. Any exception has its owner's written authorization and a stop condition | No test environment described | Prevents 144,000 real calls per replayed burst, if each request makes one call to each receiver | Run no load cell; observe natural bursts only |
| G8 | BL1 meets its outcomes, or BL3 does after the last date to wait for a natural burst | Three p99s and one CPU reading, with no load or window | Shows whether there is a latency problem at all | Fix the slow call or the writer first. A miss by an effect always due in 250 ms does not justify a queue |
| G9 | There is a need: BL1(d) shows repeated, lost, or half-finished requests, or a deadline, automatic retry, or late effect is planned. Every external call has an ID from the caller or the business operation, a cap on attempts, and a deadline whose expiry is handled as SY3 to SY7 require. Every SY cell that matches the receivers found in RC passes, and so does WR1. Callers are told that retries are safe only after Stage 2 has completed its own thirty days. The release has a named owner, and the work it displaces is listed | Code not supplied | Fixes exposures on the path that stays, and creates the base that rollback needs | No new deadline or automatic retry for that effect beyond what SY7 allows, and no late work |
| G10 | No call uses another's result or success, and CC1 to CC4 pass | Independence unknown | A latency fix that stores nothing | Keep the calls in series |
| G11 | (a) Every record's store is named. (b) Intent and state change commit together. (c) One owner declares a request complete, and callers can see pending, completed, and failed. (d) The rollback target has IDs and the finishing loop, reads each record format before any release writes it, and is never older than that while an ID is open or inside its cut-off; no migration drops an open record. (e) Work is refused before its first call, and no database transaction is open during a call. (f) One limit covers live calls and the drain, live calls first. (g) Late work opens only after the Stage 4 release has completed its own thirty days. (h) Outage plus drain time fits the latest finish; for always-record, the dispatch rate exceeds 120/s | No design exists | Rejects an unsound design before any load test | Nothing is built |
| G12 | WR0 matches production, and every WR cell for that release passes | One 70% CPU reading | One failed cell closes that form of late work | The effect stays synchronous; the ID release derives IDs instead of storing them |
| G13 | Every RB cell for the chosen design passes, and the SY cells pass again on its release | None (line 15) | Tests both fixed constraints directly: rollback, and no exactly-once effects | No production trial |
| G14 | Every BO cell for the chosen design passes, and the system's own readings of backlog, oldest open age, and refusals match the test driver's counts | None (line 15) | Shows whether the design survives the case it exists for | Stay synchronous |
| G15 | The finishing loop, open records, reconciliation list, and rollback runbook each have a named primary and backup. The work that stops to make room is listed. Someone other than the runbook's author completes the recovery drill (BO15; EV2 for event sourcing) within the recovery limit (open). Build and weekly effort are measured and stay within a ceiling set beforehand (open). K16 is set. No step is unassigned | Six engineers, no added headcount; workload and skills unknown; no effort estimate exists. Ownership proposed; operational feasibility unknown | Stops a design that works but cannot be staffed | No production cutover |
| G16 | One state authority is named for each phase, the store rejects writes from the wrong phase, and no replay code can reach an effect call. All EV cells and WR7 pass | No design exists | Stops event sourcing from being adopted on queue evidence | Event sourcing stays closed |

### 3.3 Later hardening (non-blocking)

- Repeat the RC probes on a schedule, to notice a receiver that changes its behaviour.
- Repeat the BO15 drill after cutover.
- Batch the "done" updates if the WR cells already pass without batching. A lost update costs one deduplicated re-send.
- Purge closed records by partition. WR5 already tests the purge that ships.
- Alert on burst-only p99, unless the SLO owner makes it the target.

## 4. Evidence, mechanisms, and adjudications

### 4.1 What the numbers show

| Point | Arithmetic | Limits |
| --- | --- | --- |
| Queues do not lower the rate that the 250 ms budget needs (F-01) | 99% of the 48,000 burst requests is 47,520. To be on time, they must all complete within 60.25 s of the burst's start: 47,520 / 60.25 = 788.7 requests/s in any service order, or 796.6 in arrival order | A necessary minimum, not a sizing target. Assumes an empty backlog, a constant rate, and p99 judged over the burst. It limits today's path too, and does not say what rate a queue design could reach |
| At exactly 800/s there is no slack (F-01) | A 1 s pause leaves 800 requests waiting, so every later burst arrival waits about 1 s | Constant rates; pause length Assumed |
| A daily p99 can hide the burst (F-02) | A day at 120/s is 10,368,000 requests. One burst is 0.46% of it, two are 0.93%, three are 1.39% | No other late requests; burst frequency Unknown |
| The downstream p99s do not add up to an end-to-end p99 (F-10) | 35 + 45 + 60 = 140 ms. If the calls run in series, at least 97% of requests finish all three within 140 ms | Holds only for the requests those p99s were measured on. The remaining 110 ms is nominal, omits database and application time, and is not used for anything here |
| The supplied figures may miss the burst (F-26, F-27) | A five-minute average of 70% CPU can be 60 s at 100% and 240 s at 62.5%. A daily p99 ignores up to 103,680 calls to a receiver, more than the burst's 48,000 | Averaging periods are Assumed; whether this is happening is Unknown |
| Rollback covers a large volume (F-04) | 120/s x 86,400 s x 30 days = 311,040,000 operations | Average rate; events per operation Unknown |

Two derived figures were withdrawn: a 43% allowance for extra writer load, and a 560 requests/s break-even. Both scaled the 70% CPU reading, whose load and interval are unknown.

### 4.2 Alternatives and rulings

Each option was tested for what makes it necessary, who would own its state, and whether it duplicates a rule (First Principles, SRP, and DRY).

| Option | Assessment | Ruling |
| --- | --- | --- |
| Event sourcing plus four queues | No supplied requirement needs event-sourced state unless rollback means restoring business state. Authority would move to an event log while rollback keeps the old state model live, with no named owner. Business rules would run in two write paths for the window, and each queue would carry its own retry and expiry rules | **Rejected for now** |
| Today's synchronous path | Adds nothing, keeps one state authority and one rule set, and is simple to roll back. It tolerates repeated effects, half-finished requests, and outage coupling rather than fixing them | **Accepted as the holding position**, not as proven adequate |
| ID release (Stages 2 and 3) | Needed to keep one effect per operation when an outcome is unknown. The caller or business operation owns the ID, and the receiver owns deduplication. The database's unique key and the receiver's check are deliberate redundancy at two trust boundaries | **Accepted, revised:** IDs before deadlines, IDs never issued per request by the server, and started only on the need stated in G9 |
| Concurrent calls | Shortens the path without storing anything, so it comes before any late work if the budget is missed. It gives up any early stop after a failure | **Conditional** on a measured miss and on independence |
| Save-on-failure | Nothing needs storing until a call fails, so this suits an effect that may be late only while its receiver is down. The request path owns the first attempt; the finishing loop owns only what is left open | **Conditional, not selected** |
| Always-record, with one finishing loop | Suits an effect that may always finish late. The database owns what is still owed, and the loop owns attempts. It shares one record format, loop, and ID rule with save-on-failure, and one effect never gets both | **Conditional, not selected** |
| A broker queue for one such effect | Adds nothing to the no-loss guarantee, because the intent must still commit with the state change. It creates a second backlog and a second retry policy | **Rejected as a first step.** Reconsider it for measured load or isolation that one loop cannot meet |
| One contract per effect (A1) | Expiry, last retry, age alert, and admission limit all follow from how late an effect may finish, so one table replaces settings that could contradict each other | **Accepted** |
| One request log outside the database | Finding a missing record needs evidence that the same crash or restore cannot erase. The log only detects gaps; the database stays the authority. One log serves F-49, F-54, and the Stage 1 traces | **Accepted.** On today's path a log failure must not stop intake; missing entries are counted |

### 4.3 Disputes that changed the result

| Question | Positions | Ruling and reason |
| --- | --- | --- |
| Who finishes accepted work on rollback? | Larrynator: stop the sender, look up each ID, hand the rest to the synchronous path. Curlytron: whichever path accepted the work finishes it. Moebot: hand open IDs to the synchronous path | **Revised** into R1. Handing over is Rejected: the synchronous path acts only when a caller calls, and these callers have already been answered. All three replaced their own rule |
| What must hold during that rollback? | Larrynator: no accepted work lost or repeated. Moebot: that cannot be promised for external effects | **Revised.** Database state must be exact. Every external operation must be completed, open with an owner, or parked with an owner, and none unaccounted for |
| Is a status lookup as good as deduplication? | Larrynator and Curlytron: yes, if the receiver says when "not found" is final. Moebot: no | **Rejected for a first trial.** A lookup is safe only if every sender, including a caller's retry, is held back until then. Both withdrew the exception |
| Must the old sender be stopped first? | Larrynator: stop it by default. Curlytron and Moebot: correctness does not need it | **Stop it by default**, without relying on it. Lateness is allowed for these effects, while a wrong send cannot be undone |
| Does a slow synchronous path justify a queue? | Larrynator listed it as a reason. Moebot: not for work due in 250 ms | **Revised.** Only if the slow effect may always finish late, or if someone measures a mechanism, such as batching, that raises the completion rate |
| Is today's path plausible for the burst? | Curlytron: plausible. Larrynator and Moebot: the p99s may omit the burst | **Revised** to Unknown |
| Do concurrent calls load the receivers more? | Larrynator and Moebot: yes. Curlytron: not at a fixed arrival rate | **Rejected** as a general claim, and withdrawn. The real cost is the lost early stop |
| Is missing queue evidence P0? | Curlytron: P1, or the team builds queues to learn whether it needs them. Larrynator and Moebot: P0 | **P0**, because it does block adoption today. Curlytron's order is adopted: no queue test before F-03 and F-08 are answered. Curlytron accepted this |

### 4.4 Debt accepted on purpose

| Shortcut | Structural alternative, and why it waits | Obligation and owner role | Remove when |
| --- | --- | --- | --- |
| After Stage 2, requests without an ID still run as today | Require an ID on every request; callers must change first | Count them, and treat their duplicate risk as unchanged. Service lead | Every caller sends an ID |
| A receiver with neither deduplication nor a lookup still gets a call deadline (F-47) | Deduplication at the receiver, which only its owner can add | Report the outcome as unknown, never retry automatically, and count each case against K16. Service lead | The receiver passes RC probes 2 and 3 |
| If Stage 5 opens, delivery status may sit on a business row | A separate pending record; the shared row saves a write on the constrained database | Keep attempt counts and errors off the row. Effect owner | A second effect is to finish late, or content can change before it is sent |

## 5. Finding dispositions and coverage

**Findings.** There are 65 records: 57 findings and 8 lettered sub-mechanisms. All are listed in Appendix C. 16 are P0. 27 have a planned action, and 38 are deferred because they matter only on a path that is closed; their gates keep it closed. None is implemented, risk-accepted, rejected, or a duplicate.

**Agreement.** All three personas accepted every priority ruling through F-47, and no objection to the text they saw is left unadopted. Agreement on the final text differs:

| Findings | Position on the final text |
| --- | --- |
| F-01 to F-04, F-04a, F-04b, F-05c, F-05d, F-06 to F-11, F-13, F-15 to F-22, F-24 to F-28, F-30, F-31, F-33, F-36 to F-38, F-45 | Consensus on mechanism, priority, and remediation |
| F-04c, F-05, F-05a, F-05b, F-32, F-34, F-39, F-40, F-41, F-46 | All three support R1 as last circulated. Nobody has seen all of its final edits: the ID cut-off, paused start, content check, and contained versions (Larrynator), expiry by contract (Moebot), and separate release windows (Curlytron) |
| F-23, F-42, F-43, F-44 | All three support R2 as last circulated and skipping calls to a receiver declared down. Larrynator and Moebot were not asked about the second reason for late work (Curlytron) |
| F-12 | Larrynator, Curlytron, and Moebot all asked for a rule at the daily limit. Moebot was not asked about the proposed default |
| F-14, F-29 | Moebot was not asked about dropping the option to hold later items behind a parked one. Curlytron and Moebot were not asked about contained versions |
| F-16a, F-47 | Curlytron and Moebot were not asked about Larrynator's conditions on when a caller may retry |
| F-35 | Curlytron was not asked about naming an owner for unmatched effects |
| F-48, F-49, F-50, F-57 | Raised by Larrynator in the last round; the others were not asked |
| F-51, F-52, F-53 | Raised by Curlytron in the last round; the others were not asked |
| F-54, F-55, F-56 | Raised by Moebot in the last round; the others were not asked |

The orchestrator added six things that no persona has reviewed: the need and capacity tests in G9, the exception in R2 step 2, the merger of two proposals into one request log, the recovery drill for event sourcing in G15, the stricter outcome for RB21 to RB24, and cells CC0, SY14 to SY16, RB29, and RB33.

**Changes since registration.** Original wording is kept in `out/trace.md`.

| ID | Change | Round |
| --- | --- | --- |
| F-01 | Limited to the rate the budget requires, not the rate a queue could reach | 1B |
| F-02 | One or two daily bursts pass and three fail. Moebot's P1 became P0 | 1B |
| F-03 | Added the deadline for late effects and the outage-only class | 1B |
| F-04a | Stranded work moved to F-04c | 1B |
| F-04c | Rated P0 for all late work. Curlytron held P1 for a queue-only trial for one round | 1B, 2 |
| F-05 group | Larrynator's P1 became P0 for any asynchronous external effect | 1B |
| F-06 | Net load may rise or fall. Moebot's P0 became P1 until placement is known | 1B |
| F-07 | Named the ways to close the gap and what each costs | 1B |
| F-08 | Made conditional on F-22. Larrynator's P1 became P0 | 1B |
| F-09 | Noted that an event log could replace an outbox. Curlytron's P0 became P1 | 1B |
| F-10 | Bound limited to the requests that were measured | 1B |
| F-12 | Manual reconciliation added | 1B |
| F-13 | Extended to retries on today's path | 1B |
| F-17 | Settled at P2; Moebot held P1 for one round | 1B, 2 |
| F-18 | Comparison with the synchronous path added, then corrected | 1B, 2 |
| F-19 | Reader corrected from "old code" to the rebuild job and earlier event-sourced releases | 1B |
| F-20 | Extended from events to messages and parked records | 1B |
| F-21 | Kept at P0, but after F-03 and F-08. Curlytron held P1 for one round | 1B, 2 |
| F-22 | Third reading added. Rated P0; Larrynator and Curlytron held P1 for one round | 1B, 2 |
| F-23 | Added that moving one effect protects against one receiver only | 1B, 2 |
| F-24 | Load claim replaced by the lost early stop. Curlytron held P2 for one round | 1B, 2 |
| F-30 | Limited to designs that dispatch every request's effect | 2 |
| F-32 | Settled at P1 with a block on late work. Larrynator held P0 for one round | 1B, 2 |
| F-35 | Added that a restore also erases later operations | 2 |

**Coverage**

| Area | Status |
| --- | --- |
| `task.md`: every constraint and stated gap | Reviewed |
| Code, call order, designs, database schema, broker choice | Not supplied; not reviewed |
| Burst, writer, receiver, queue, crash, rollback, and staffing tests | Proposed; none executed |
| External sources | Not searched; the brief excluded browsing. No external fact is relied on |
| Infrastructure cost; security and access control for new stores | Not raised by the inputs; not assessed |

## 6. Unresolved disagreements and remaining blind spots

**Disagreements.** None on the verdict, and no recorded dissent from the text the personas saw. The items marked "not asked" in section 5 are unconfirmed, not disputed.

**Blind spots that matter to the decision**
- What the three calls do, in what order they run, and whether they cause external effects at all. Most repeat and loss findings depend on this.
- Whether the burst already breaks the 250 ms budget or saturates the writer today. A failure there would change what the team should fix first.
- How often bursts and receiver outages happen, and how callers behave after an error.
- The team's current workload, skills, and on-call load. No build or recovery estimate exists, so feasibility stays Unknown.
- Test strength. Thirty clean trials support only a failure rate below about 10% per forced fault (95% confidence). They show that a mechanism works at that point, not how often it fails in production.
- The three reviewers may share blind spots, because their model families were not disclosed and all three worked from the same one-page task.

## Appendix A. Rules for the ID release and late work

### A1. Contract values

K1 to K9 are set for each of the three effects; K10 to K16 are shared. Every value is open today. This table is the only source for deadlines, expiry, retry limits, and admission limits.

| Key | Value | Set by | Used for | Until it is set |
| --- | --- | --- | --- | --- |
| K1 | Normal deadline | SLO owner | Deadline of each call. Retries stop at the count cap, or when less than one call deadline is left | 250 ms |
| K2 | Latest finish: never late, late only while its receiver is down, or always allowed late; with a time limit | SLO owner | R2, expiry, and the age alert | Never late |
| K3 | What counts as down and as recovered | SLO owner with the receiver's owner | When to skip calls, refuse, save, or start the drain | No refusal rule; each call fails at its own deadline |
| K4 | Action on expiry | SLO owner | Records past their latest finish | Hold and report |
| K5 | Whether the reply or another call uses the result | Service lead, from the code | "Yes" forces "never late" | Yes |
| K6 | Whether the receiver applies an operation ID once, even while an earlier call is running | Receiver's owner; confirmed by RC | Automatic retry; late work | No |
| K7 | How long the receiver remembers an ID, and the longest time that a sent call can still take effect | Receiver's owner | The ID cut-off (A6) | Re-send only within the same request |
| K8 | Whether the receiver can refuse an effect after the request was accepted | Receiver's owner | "Yes" needs an undo step with an owner | Yes |
| K9 | Whether order matters, whether each newer version contains the older changes, and whether the receiver rejects older versions | Business owner; receiver's owner | R1 step 1 | Order matters and nothing checks it |
| K10 | p99 window and population, and the maximum lateness accepted if a whole burst may miss | SLO owner | Every latency cell | Report burst p99 and longest completion; claim no pass |
| K11 | Meaning of "thirty-day rollback" | Sponsor | R1 and release spacing | A revert is possible on any day through day 30, for every release |
| K12 | Whether intake must continue while a receiver is down, at what rate, and for how long | Sponsor | R2; number of saved records | No |
| K13 | Whether callers can keep a refused request and retry it under the same ID, and for how long | Callers' owners | R2; how long the unique key is kept | Do not tell callers that retries are safe |
| K14 | How many calls each receiver can take at once | Receiver's owner | Shared call limit and drain ceiling | No Stage 5; Stage 3 ships without a call limit |
| K15 | Writer limits: CPU, lock wait, commit latency, probe latency | Database owner | G8, G12 | No stage adds work to this database |
| K16 | Manual cases allowed per day, and what today's path does at that limit | Engineering manager; sponsor for the second part | Stops new late work at the limit | No Stage 5. Proposed default on today's path: treat the receiver as down |

Other open test values:

| Value | Set by | Used in |
| --- | --- | --- |
| Last date to wait for a natural burst | Engineering lead | BL1, BL3 |
| Tolerance between the test copy and production | Database owner | WR0 |
| Attempt cap, calls allowed to a failed receiver, admission limit, age alert | Engineering lead, from the contract | SY10, RB19, RB26, BO5, BO6, BO8 |
| Time for a case to reach its owner, effort ceiling, recovery limit | Engineering manager | SY9, BO15, G15 |
| Events per operation; allowed age of a projection read | Event sourcing design owner; SLO owner | EV2, EV11 |

### A2. Rule R1: one effect per operation, including through a rollback

1. **Entry.** An external effect may finish late only if its receiver applies each operation ID once, even while an earlier call with that ID is running, and remembers it past the cut-off. Where order matters, either each newer version contains the older changes and the receiver rejects older versions, or the receiver applies effects in order. Otherwise the effect stays synchronous, unless the business accepts a stated rate of duplicates or losses. A receiver that offers only a status lookup does not qualify for a first trial.
2. **Cut-off.** Each ID carries its issue time. No path, including a caller's retry, sends an ID that is past its cut-off.
3. **Release order.** The release with IDs and the idle finishing loop ships first. It is the oldest release that rollback may restore while any ID is open or inside its cut-off. Its loop can read each record format before any release writes that format. Late work opens only after that release has completed its own thirty days.
4. **Rollback.** Stop accepting late work. Stop the old sender by default. Start the restored release's loop paused, recompute each open record's content from the state or inputs recorded at acceptance, and park any that differ. Then send the rest that are inside the cut-off. K4 decides for records past their latest finish. The result must be correct even if the old sender is still running.
5. **Caller retry.** It carries the same ID and may take either path. A unique key, written with the state change, stops a second state change; the receiver stops a second effect. The same ID with different content is refused.
6. **People.** They handle only refused, expired, wrong-content, and unknown cases, within K16. At the limit, new late work stops.

### A3. Rule R2: the contract chooses the mechanism

Start at **neither**: stay synchronous, and refuse before the first call while a needed receiver is declared down. Move on only for one of two reasons: (a) K12 requires intake to continue during an outage, or (b) G8 shows a miss caused by an effect that may always finish late.

1. For reason (a), stay at neither if callers can keep a refused request and retry it under the same ID (K13).
2. Stay at neither if the effect must always finish within 250 ms, or if its result is used at once (K5). The only exception is a measured mechanism, such as batching, that raises the completion rate enough to pass BO1 and BO2.
3. If the effect may be late only while its receiver is down, use **save-on-failure**. Skip the call while the receiver is declared down; otherwise call, and save only what fails. If today's path calls before it commits, commit the state change once, with the effect marked done or open. If it commits first, mark the effect open in that commit, call at once, then mark it done; this costs one more update per request.
4. If the effect may always finish late, use **always-record**: commit it as open and let the finishing loop send it.

Both mechanisms also need R1, values that fit together (A6), refusal before the first call, no database transaction open during a call, a drain ceiling with live calls first, a passed G12, callers tested with the "pending" reply, and the BO15 drill. Moving one effect protects intake from an outage of that receiver only.

### A4. Stages

| Stage | Adds | Rollback target | Before it ships |
| --- | --- | --- | --- |
| 1 Measure | Traces of the three calls, commits, and writer load, plus a request log: the request's identity before the first call, and the answer given. All are stored outside the constrained database. Business state does not change | Today's release | Sampling is fine enough to show a 60 s burst |
| 2 Identify | An operation ID with its issue time on every request and call, a unique key on caller and ID, and a content hash. The key is checked before the first call. Requests without an ID run as today | Today's release, which ignores the new optional columns | The need in G9, K6 answers, G12 for the key, and a test of today's release against the new columns |
| 3 Bound | Call deadlines, attempt caps, call limits, and refusal before the first call while a needed receiver is down, with one recovery probe at a time | Stage 2. Both can be undone together inside one window | A Stage 1 result; callers handle "refused" and "unknown" |
| 4 Prepare | Pending status and the finishing loop, which runs and finds nothing | Stage 3 | R2 returns a mechanism; G11 passes |
| 5 Accept | A switch that lets one effect finish late | Stage 4, and nothing older while an ID is open or inside its cut-off | Stage 4 has completed its thirty days; G12 to G15 pass |

The service lead owns Stages 1 to 3; the database owner approves the key. A named effect owner and a backup own Stages 4 and 5. The plan ends at Stage 3 unless R2 returns a mechanism. Even at Stage 5 there is no event store, projection, replay, or broker: one pending status and one loop serve one effect.

### A5. Who does what

A record is *open* (still owed; the loop may send it), *done* (the receiver confirmed it, or confirmed a newer version that contains it), *parked* (no automatic send; a named owner must act), or *closed* (the owner recorded the outcome). A record at its attempt cap stays open, with an alert.

| Component | Operation | Limit | If it fails |
| --- | --- | --- | --- |
| Admission | Refuses a request before its first call when a needed receiver is declared down and its effect may not be saved, or when no record slot is free | K3; slots (A6) | The caller retries under the same ID, with backoff |
| Request path that calls, then commits | Makes the calls, then commits the state change and unique key in one transaction. From Stage 5, that commit also records each effect as done or open | Call deadline; attempt cap | Crash before the commit: a caller retry repeats the calls under the same IDs. With no retry, the owner finds the case in the request log |
| Request path that commits, then calls | Commits the state change and unique key, then calls | The same | Before Stage 5 nothing in the database marks a missing effect, so only a retry or the request log reveals it. From Stage 5, the effect stays open and the loop finishes it |
| Finishing loop | Sends open records, oldest first, with the recorded content. Marks them done on "applied" or "already applied" | Drain ceiling; call limit shared with live calls, live first; attempt cap; cut-off | No answer: the record stays open. Refused for good, or past the cut-off: parked |
| Reconciliation job | Compares the request log, the database, and each receiver's list, by ID and content | Frequency open; K16 | Reports effects with no operation as a known minimum plus an unknown remainder |
| Effect owner | Finishes, reverses, or corrects parked records. A correction uses a new ID | K16 | At the limit, new late work stops, and today's path follows the sponsor's rule |
| Rollback operator | Runs R1 step 4 | Recovery limit (open) | If the state itself is suspect, holds every open record |
| Restore operator | Starts the loop paused. Finds every ID that a receiver holds, or that the request log shows as accepted or unanswered, and that the database lacks. Parks each one | Recovery limit (open) | An operation in neither place is lost without trace; the business must accept that window |

### A6. Bounds used by the gates

Rates are constant and the system starts with no backlog, unless a row says otherwise. Times are in seconds.

| Quantity | Formula | Kind and assumptions |
| --- | --- | --- |
| Completions needed for work due in 250 ms | 47,520 / 60.25 = 788.7 per second | Necessary minimum. 800/s for 60 s, any service order, p99 judged over the burst |
| Completions needed for an effect that is always recorded | More than 120 per second, and at least 48,000 / (60 + latest finish) | Necessary minimum. Every request's effect is dispatched. A loop that sends one at a time must average under 1/120 s = 8.3 ms per send |
| Records saved in an outage | 120 x outage + 680 x burst seconds inside it | Today's traffic, one saved effect per request. A 600 s outage with one burst saves 112,800 |
| Clearing them in time | outage + saved / drain rate <= latest finish | Sufficient condition. The larger of the two terms alone is not enough when the burst comes early in the outage |
| Open-record slots | At least saved + 800 x longest request time; at most drain rate x (latest finish - outage) | The lower figure admits every request through the outage. The upper figure lets every record finish in time |
| ID cut-off | Oldest ID accepted + latest finish <= cut-off <= receiver memory - settling time - clock difference | Operating limit. Settling time is the longest that a sent call can still take effect |
| Requests held by a hung receiver | 800 x call deadline | 200 at 0.25 s†. With no deadline, no number of workers is enough |
| Calls to a failing receiver | 800 x (1 + retries per request) per second | Worst case. One retry gives 1,600 |
| Manual cases | Cases per operation <= daily limit / 10,368,000 | One counted effect per request. 20 cases a day† allows 1.9 per million |
| Commits to test on the writer | 800 x (1 + later updates per request) per second | A load to carry, not a pass threshold. One commit per request today is Assumed |

## Appendix B. Test cells

There are 118 cells: 3 BL, 18 RC, 16 SY, 5 CC, 8 WR, 42 RB, 15 BO, and 11 EV. Run only the cells of a path that is still open. All are Proposed.

### B1. Shared definitions

| Term | Definition |
| --- | --- |
| † | Assumed / Provisional. Numbers without † come from `task.md` or are derived from it |
| Open | Not yet set. The role in Appendix A1 sets it in writing before the run; until then the cell cannot pass |
| Burst profile | 120 requests/s for 300 s†, 800/s for 60 s, then 120/s until backlog is back to its starting level, for at most 3,600 s†. Requests go out on schedule even when earlier ones have not returned. The burst population is the 48,000 requests that arrive in the 60 s; 1% of it is 480. Failed and unfinished requests count as late |
| Trials | Cells marked (L) are load runs: 3 runs† each unless the cell says otherwise. Every other cell: 30 trials† each, with the fault forced at a fixed point. A cell passes only if every run or trial meets its outcome. Report "zero observed failures in these cells", never proof of absence |
| Environment | BL1 and BL2: production, observation only. RC: each receiver's own test system, with its owner's permission. All others: an isolated copy with test receivers. Unless a cell says otherwise, a test receiver applies each ID once, even while the first call is running, and rejects older versions. Latency measured there holds only for the receiver latencies that were configured |
| O1, identity oracle | Before each send, the test driver writes the operation to its own ledger, outside the system under test: operation ID, record key, version, content hash, expected effects, and injected fault. Each test receiver logs every effect it applies. After the trial, every ledger ID must be in exactly one O1 state |
| O1 states | *Completed:* one state change, each expected effect applied once with the ledger's content (or replaced by a newer version that contains it), and no open record. *Retained:* every unfinished part is in an open or parked record, or on a list, with a named owner. *Undone:* every applied effect has a recorded reversal; only where the cell names it. *Explained injected loss:* only where the cell names it. Anything else fails, and a cell that states a further outcome must meet that too. An ID leaves the expected set only if it caused no state change and no effect, and the caller was not told "success" or "pending" |
| O1 limits | Effects with no ledger ID are unexpected; report them as a known minimum plus an unknown remainder. In production, the request-log entry written before the first call takes the ledger's place. Requests lost before that entry stay invisible |
| Outcome W | Every offered request is accepted (in WR3, at K12's rate). Every writer sample, one per 5 s†, is within K15. A probe transaction from another path that shares the writer, sent once a second†, stays within K15. The difference from WR0 is the net change |

### B2. BL, baseline: 3 cells

| Cell | Setup | Expected outcome |
| --- | --- | --- |
| BL1 (L) | Production: each natural burst before the last date to wait (open), 1 to 3† of them | (a) Completed-work p99 is at most 250 ms over K10's window, and the burst's late count is reported out of its own total. (b) Each receiver's burst-only p99 is reported beside 35, 45, and 60 ms. (c) Every writer sample, one per 5 s†, is within K15. (d) Each request-log entry is matched with each receiver's record; repeated, lost, and half-finished requests fit K16 |
| BL2 (L) | Production at ordinary load: 3 windows† of 3,600 s†, about 432,000 requests each | Same measures. The p99s reproduce 35, 45, and 60 ms; if not, those figures describe another load or window |
| BL3 (L) | Isolated copy, burst profile, only after the last date to wait, with latencies that receiver owners report for similar load | (a) and (c) as BL1. Not evidence of real receiver latency |

### B3. RC, real receivers: 3 receivers x 6 probes = 18 cells

Cells are RC-A1 to RC-C6, where A, B, and C are the receivers behind the 35, 45, and 60 ms calls.

| Probe | Action | Outcome that qualifies |
| --- | --- | --- |
| 1 (control) | Two operations with different IDs | Two effects |
| 2 | Same ID again after the first call finished | One effect |
| 3 | Same ID sent twice at once; a trial counts only if the receiver's timestamps show overlap | One effect |
| 4 | Status lookup while the first call is running, repeated after the settling time (K7) | No effect is applied after a "not found" given later than the settling time |
| 5 | Same ID again after a real wait as long as the cut-off (open) | One effect |
| 6 | Version 2, then version 1, of one record, under two IDs, changing different fields | The record ends with both changes and version 2 as the latest. Needed only where order matters |

### B4. SY, ID release on the synchronous path: 16 cells

The faulted call is the second of the three, so one effect has already happened.

| Cell | Setup or fault | Expected outcome |
| --- | --- | --- |
| SY1 (control) | None | Completed, one attempt per call |
| SY2 (control) | Two operations with the same content and different IDs | Both completed: six effects |
| SY3 | Effect applied, reply lost; caller retries | Completed; both attempts carried the same ID |
| SY4 | Call lost before the receiver; caller retries | Completed |
| SY5 | First call still running when the retry arrives, then released | Completed |
| SY6 | Lookup-only receiver: first call held, lookup says "not found", call then released | No re-send before the settling time (K7); completed or retained |
| SY7 | Receiver with neither protection: call hangs | The worker is freed at the deadline and the caller is told "outcome unknown, do not resend". No automatic retry; retained |
| SY8 | Process killed after the first effect, before the request finishes; caller retries | Completed; the retry carried the same ID |
| SY9 | As SY8, but the caller never retries | Retained: the request log shows the case, and its owner gets it in time (open) |
| SY10 | Receiver fails every call in 5 ms† | Attempts within the cap (open), none after the request's deadline; retained |
| SY11 | One ID sent again with different content | Refused with a distinct error and no effect; the first operation is unchanged |
| SY12 (L) | Burst profile; the receiver hangs from 30 s† into the burst until its end | Until "down" is declared, every request ends by its deadline. After that, requests are refused before the first call, and no refused ID shows an effect. Within 10 s† of recovery, all new requests complete |
| SY13 (L) | Receiver down for 300 s† at 120/s; each real caller's test client holds its refused requests and retries them later (caller count not supplied; counted as one cell) | Every refused ID returns unchanged and is completed; calls in progress stay within K14 |
| SY14 | First effect applied, second call fails; caller retries after the ID's cut-off | No call is sent; the caller is sent to the owner; retained |
| SY15 | The second receiver refuses for good | The first effect is undone or retained; the caller is told "failed, do not resend"; no automatic retry |
| SY16 | K16 is reached on today's path and one more case arrives | The sponsor's rule for the limit takes effect, and no request is left without an owner |

### B5. CC, concurrent calls: 5 cells

| Cell | Setup | Expected outcome |
| --- | --- | --- |
| CC0 (L, reference) | Burst profile, calls in series | Records the late count |
| CC1 (L, control) | The same, calls run together | All 48,000 burst requests completed; fewer late than CC0 |
| CC2 | First call fails after the other two have started; caller retries | Completed |
| CC3 | As CC2, but the caller never retries | Retained, as SY9 |
| CC4 (L) | Burst profile with production worker limits | Calls in progress at each receiver stay within K14 |

### B6. WR, writer: 8 cells

All use the burst profile on a copy with production's data size and hardware class. WR1 to WR7 must meet Outcome W.

| Cell | Release and load |
| --- | --- |
| WR0 (L, reference) | Today's release. Readings must match BL1 and BL2 at the same load within tolerance (open); if not, every WR result is void |
| WR1 (L) | ID release, with its unique key and any write before a call |
| WR2 (L) | Save-on-failure, receiver up |
| WR3 (L) | Save-on-failure, receiver down, saving at K12's rate |
| WR4 (L) | Save-on-failure, while a saved backlog drains at its ceiling |
| WR5 (L) | Always-record or queue, with closed records being purged |
| WR6 (L) | Always-record or queue, senders stopped for 300 s† at 120/s (36,000 records) and restarted as the burst starts |
| WR7 (L) | Event sourcing, with projections and rollback-support writes |

### B7. RB, crash, rollback, and restore: 18 grid cells + 24 further cells = 42 cells

The grid is 3 sender states x 3 record states x 2 retry states. Suffix *a* means no caller retry. Suffix *b* means that a retry with the same ID arrives during the switch. **Expected outcome for all 18: Completed.** Every grid cell uses the real rollback build and migration scripts. The old sender is deliberately not stopped, because R1 must hold without that.

| Old sender | Record open, unsent | Record sent, held in the receiver | Record open at its attempt cap |
| --- | --- | --- | --- |
| Healthy | RB1a, RB1b | RB2a, RB2b | RB3a, RB3b |
| Stuck; wakes after the loop finishes | RB4a, RB4b | RB5a, RB5b | RB6a, RB6b |
| Killed | RB7a, RB7b | RB8a, RB8b | RB9a, RB9b |

| Cell | Setup or fault | Expected outcome |
| --- | --- | --- |
| RB10 (control) | None, no switch | Accepted as late work and completed within its latest finish (open) |
| RB11 (control) | New request after the switch | Completed on the synchronous path |
| RB12 | Sender killed after the effect, before recording it | Completed |
| RB13 | Sender killed after taking the record, before the call | Completed |
| RB14 | Process killed after writing the state change, before the intent | Completed or retained, or no state change at all |
| RB15 | Process killed after writing the intent (queue: publishing it), before the state change commits | Nothing is sent for a state change that did not commit |
| RB16 | A switched instance runs a caller retry just before an unswitched one commits the original intent | Completed; one state change |
| RB17 | Open record whose effect was applied, now past the ID cut-off | No automatic send; retained |
| RB18 | Open record past its latest finish at the switch, inside the cut-off | K4's action; never deleted |
| RB19 | Receiver refuses accepted work for good | Attempts within the cap (open); undone or retained; the caller sees "failed" |
| RB20 | Sender sends wrong content under the right ID | Reconciliation reports wrong content, not completion; the correction uses a new ID |
| RB21 | Version 1 fails, version 2 succeeds, version 1 is retried | For RB21 to RB24, the two versions change different fields of one record. The receiver's final record has both changes, with version 2 as the latest |
| RB22 | Two workers deliver versions 1 and 2 together; version 1 lands last | As RB21 |
| RB23 | Version 1 reaches its attempt cap, version 2 is delivered, version 1 is released | As RB21 |
| RB24 | Version 1 is open at the switch, version 2 completes synchronously, version 1 is then sent | As RB21 |
| RB25 | One record that always fails, followed by 29† good ones | 29 completed; one retained, with an alert |
| RB26 | One request with two late effects, one of them blocked (only if a design allows two) | The request shows pending, not completed; its age raises the alert (open) |
| RB27 | Database restored to a backup taken after acceptance, before completion was recorded | Completed; one effect |
| RB28 | Database restored to a backup taken before acceptance; the effect had been applied | Explained injected loss: listed from the receiver as an effect with no operation, with an owner |
| RB29 | As RB28, but the effect had not been applied | Retained: listed from the request log as accepted but missing, with an owner |
| RB30 | K16 is reached and one more case arrives | New late work is refused; synchronous requests still complete |
| RB31 | Receiver that does not deduplicate, admitted by the business; the sender is killed after marking a record as claimed | That record is held as "possibly sent"; unclaimed records are completed |
| RB32 | Record in the newest format, sent by the rollback release's loop | Completed |
| RB33 | The withdrawn release wrote wrong content into half† of the open records, then rollback | Each wrong record is parked and none is sent; the rest are completed |

### B8. BO, burst, outage, and recovery: 15 cells

"The receiver" is the one behind the effect that was moved.

| Cell | Setup or fault | Expected outcome |
| --- | --- | --- |
| *Always-record or queue* | | |
| BO1 (L, control) | Burst profile, no fault | Every offered request accepted; every dispatched effect within its latest finish (open). For an effect still due in 250 ms, at most 480 of the 48,000 are late, timed from arrival to applied effect |
| BO2 (L) | As BO1; all senders pause for 1 s† at 30 s† into the burst | As BO1 |
| BO3 (L) | 120/s for 3,600 s† | Backlog ends at most 120 records† above its start |
| BO4 (L) | Senders stopped for 300 s† at 120/s (36,000 records), then restarted | Backlog returns to its start, and every record meets its latest finish (open), while live requests continue |
| BO5 (L) | Receiver down for 300 s† at 120/s, then restored | As BO4; calls to it while down stay within the limit (open); other effects stay on time |
| BO6 (L) | Senders stopped; 800/s continues for 60 s† after the admission limit (open) is reached | Requests up to the limit are accepted. The excess is refused before the first call, and no refused ID shows an effect. Expired records get K4's action; none is deleted |
| *Save-on-failure* | | |
| BO7 (L, control) | Burst profile, receiver up | Every offered request accepted; at most 480 of 48,000 late; no record open 60 s† after the burst |
| BO8 (L) | Receiver down for the whole burst | Requests accepted at K12's rate with that effect open; the other two effects on time; the excess refused before the first call; calls to the failed receiver within the limit (open) |
| BO9 (L) | Receiver fails 30 s† into the burst; its call is second | Every request in progress ends completed or retained; no refused ID shows an effect |
| BO10 (L, reference) | Backlog from BO8; the receiver returns at 50%† of its capacity as a second burst starts; drain off | Records how many live calls fail, and how many are saved |
| BO11 (L) | As BO10, drain on | Each count exceeds BO10's by at most 1%† of live calls; the backlog clears within the latest finish (open) |
| *Either mechanism* | | |
| BO12 (L) | First of the other two receivers down during the burst | Refused before the first call; no refused ID shows an effect; all new requests complete within 10 s† of recovery. The refused count goes to the sponsor |
| BO13 (L) | Second of the other two receivers down during the burst | As BO12 |
| BO14 | Each real caller's test client gets "pending", then a final status; 30 trials† per caller (caller count not supplied; counted as one cell) | No client records success or failure before the final status, and none resubmits under a new ID |
| BO15 (L) | Drill from the runbook: the receiver fails 30 s† into a burst, stays down 300 s†, and returns during a second burst; then rollback with records open | O1 holds for every ID; open records are finished within the recovery limit (open) |

### B9. EV, event sourcing: 11 cells

Two event versions are assumed†; add one rebuild cell for each further version.

| Cell | Setup or fault | Expected outcome |
| --- | --- | --- |
| EV1 (L, control) | Burst profile, no fault | Every offered request accepted; O1 holds |
| EV2 (L) | Return to the old release at day-thirty volume: 311,040,000 operations, events per operation open | Every record in the old store equals the ledger's latest accepted version |
| EV3 | A business rule changes in the window, then return; one input per trial through both paths | Same result from both paths |
| EV4 (L) | Rebuild the old state from version 1 events | Equals the ledger |
| EV5 (L) | Rebuild the old state from version 2 events | Equals the ledger |
| EV6 (L) | Redeploy the earlier event-sourced release with version 2 events present | It reads them, or stops with an alert; it skips none |
| EV7 | Rolling switch forward, both releases taking writes | Wrong-phase writes are rejected; O1 holds |
| EV8 | Rolling switch back, both releases taking writes | As EV7 |
| EV9 (L) | Replay all events with test receivers attached | Zero calls reach a receiver |
| EV10 (L) | Rebuild every projection with test receivers attached | Zero calls reach a receiver |
| EV11 | Caller reads straight after its write is accepted | The reply shows that write, or is marked out of date and within the allowed age (open) |

## Appendix C. Findings register and trace

### C1. Register

Support is Requirements-Reviewed for every row. "ES" means event sourcing. Worker aliases and earlier wording are in `out/trace.md`.

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | none | 1A | A required consumer slower than the 800/s arrivals builds backlog for 60 s, and later requests spend their 250 ms waiting. Acknowledging the enqueue does not stop the clock | Inferred; inputs Observed | High on mechanism | Unknown: consumer rate, topology | P0 | Accepted; Deferred |
| F-02 | none | 1A | The p99 window is not stated. All requests in one or two bursts a day could be late while a daily p99 passes | Observed omission; consequence Inferred | High on arithmetic | Unknown: burst frequency | P0 | Revised; Action planned |
| F-03 | none | 1A | The task does not say which effects must finish in 250 ms, which may be late only while a receiver is down, or by when late ones must finish | Observed omission; consequence Inferred | High | Unknown | P0 | Revised; Action planned |
| F-04 | none | 1A | Once an event log is authoritative, rollback has no defined state authority | Constraint Observed; consequence Inferred | High that a mechanism is needed | Unknown: no design | P0 for ES | Accepted; Deferred |
| F-04a | F-04 | 1A | The old state model goes stale after an ES cutover, so switching back drops later changes | Inferred | Medium | Unknown | P0 for ES | Revised; Deferred |
| F-04b | F-04 | 1A | Business rules kept in both the old write path and the event handlers drift apart during the window | Inferred | Medium | Unknown | P1 for ES | Accepted; Deferred |
| F-04c | F-04 | 1A, split 1B | Switching off a queue or outbox strands accepted work that is waiting, in flight, or at its attempt cap | Inferred | High on mechanism | Unknown | P0 for late work | Accepted; Deferred |
| F-05 | none | 1A | Exactly-once external effects are unavailable, so an unknown outcome becomes a repeated or lost effect | Constraint Observed; consequence Inferred | High | Unknown: whether the calls cause external effects | P0 for late work | Accepted; Deferred |
| F-05a | F-05 | 1A | A consumer performs the effect and crashes before recording it, so redelivery repeats it. Recording first can lose it | Inferred | High | Unknown: delivery mode | P0 for late work | Accepted; Deferred |
| F-05b | F-05 | 1A | On rollback, the synchronous path runs an effect whose message is still queued, so two senders act | Inferred | High on mechanism | Unknown | P0 for late work | Accepted; Deferred |
| F-05c | F-05 | 1A | Replay or a projection rebuild calls an effect again | Inferred | High on mechanism | Unknown | P0 where replay exists | Accepted; Deferred |
| F-05d | F-05 | 1A | Today's calls have the same unknown outcome after a timeout | Inferred | High on mechanism, Low on frequency | Unknown | P1 | Accepted; Action planned |
| F-06 | none | 1A | Added writes may share the single writer, already at 70% CPU during peak, while deferred work may leave the burst. The net change is unknown in size and sign. Saturation stalls every path on that writer | 70% Observed; effects Inferred; placement, and that "peak" is the 800/s burst, Assumed | Medium | Unknown: placement, cost per request | P1; P0 for a design confirmed to add writes here, until its test passes | Revised; Action planned |
| F-07 | none | 1A | With a separate event store or broker, a process commits to the database and fails before publishing, or the reverse, so intent is lost or invented | Inferred | Medium | Unknown: placement | P1; P0 for a design with a separate store, until it shows that both commit together | Revised; Deferred |
| F-08 | none | 1A | No supplied requirement or measured failure needs event sourcing or queues, if rollback means reverting the deployment | Observed omission; consequence Inferred | High | Not applicable | P0 | Revised; Action planned |
| F-09 | none | 1A | Event sourcing (which record is authoritative) and queues (when effects run) are separable decisions presented as one, which enlarges the migration and hides which one helped | Inferred from Observed bundle | High | Not applicable | P1 | Revised; Action planned |
| F-10 | none | 1A | The 140 ms sum of p99s is not the end-to-end p99, and it says nothing about the burst | Inputs Observed; bound Inferred | High | Unknown: actual p99, call order | P1 | Revised; Action planned |
| F-11 | none | 1A | Today's end-to-end latency during the burst is not supplied, so neither a need nor a regression can be shown | Observed omission | High | Unknown | P1 | Accepted; Action planned |
| F-12 | none | 1A | Six engineers would own four queues, retries, replay, schema changes, rollback, and manual reconciliation with no stated limit. No owner, on-call, or effort figure is supplied | Constraint Observed; burden Inferred | Medium | Unknown: workload, skills | P1; blocks cutover of late work | Revised; Action planned |
| F-13 | none | 1A | Retries without a count limit add load to a slow receiver, from today's path and from consumers | Inferred | Medium | Unknown: retry behaviour | P1 | Revised; Action planned |
| F-14 | none | 1A | One message that always fails blocks an ordered queue | Inferred | Medium | Unknown | P1 for an ordered queue | Accepted; Deferred |
| F-15 | none | 1A | With no admission, age, or expiry rule, a durable queue turns fast refusal into a growing backlog of possibly expired work | Observed omission; mechanism Inferred | Medium | Unknown | P1 for late work | Accepted; Deferred |
| F-16 | none | 1A | Separate consumers let some effects of a request finish while others wait or fail, and nothing owns declaring it complete | Inferred | Medium | Unknown: topology | P1 if consumers are split | Accepted; Deferred |
| F-16a | F-16 | 1A, split 1B | On today's path, one call can succeed and another fail, leaving a half-finished request with no stated owner | Inferred | High on mechanism | Unknown: call order, failure handling | P1 | Accepted; Action planned |
| F-17 | none | 1A | Four queues replace three calls with no mapping. The extra queue has no stated producer, consumer, or owner | Observed count; concern Inferred | High | Not applicable | P2 | Accepted; Action planned |
| F-18 | none | 1A | After a consumer outage, backlog clears only with capacity above live arrivals. After a receiver outage, a queue keeps requests that today's path would fail, but makes later ones late | Inferred | High on arithmetic | Unknown | P1 for late work | Revised; Deferred |
| F-19 | none | 1A | Every event version written in the window must stay readable by the job that rebuilds the old state and by any earlier ES release that may return | Inferred | Medium | Unknown | P1 for ES | Revised; Deferred |
| F-20 | none | 1A | Long-lived events, messages, or parked records conflict with deletion or access duties if they carry personal or sensitive data. No such duty is stated | Assumed | Low | Unknown | P2; P1 once a durable payload would carry such data | Revised; Deferred |
| F-21 | none | 1A | No queue benchmark, failure injection, or telemetry exists, so queue latency and recovery are unmeasured | Observed | High | Not applicable | P0, after F-03 and F-08 | Accepted; Deferred |
| F-22 | none | 1A | "Thirty-day rollback" can mean reverting on any day through day 30, finishing a revert within thirty days, or restoring business state from up to thirty days back | Observed ambiguity; third reading Assumed | High on ambiguity, Low that the third is meant | Not applicable | P0 | Revised; Action planned |
| F-23 | none | 1A | On today's path, one receiver's outage can block intake. A queue removes that only for effects that may be late, and only for the receiver behind the moved effect | Inferred | Medium | Unknown: outage history | P1 | Revised; Action planned |
| F-24 | none | 1A | Running the calls together loses any early stop after a failure, and fails if one call needs another's result. It raises load only if a worker limit throttles calls today | Inferred | High on load, Medium on failure handling | Unknown: independence | P1 if tried | Revised; Deferred |
| F-25 | none | 1A | Callers that read projections can see state older than a write they already had accepted | Inferred | Medium | Unknown: read path | P1 if projections are used | Accepted; Deferred |
| F-26 | none | 1B | The load and interval behind the 70% CPU figure are not stated, so the writer may already saturate during the burst | Observed omission; consequence Inferred | High on arithmetic, Low that it is happening | Unknown | P1 | Accepted; Action planned |
| F-27 | none | 1B | The load and window behind the three p99s are not stated, so they may leave out every burst call | Observed omission; consequence Inferred | High on arithmetic | Unknown | P1 | Accepted; Action planned |
| F-28 | F-05 | 1B | Adding or tightening a deadline before an operation ID or lookup exists creates more unknown outcomes | Inferred | High on mechanism | Unknown: current deadlines | P1 | Accepted; Action planned |
| F-29 | none | 1B | Retries, concurrent delivery, a delayed re-send, or a return to the synchronous path applies an older effect after a newer one. Different IDs hide this from deduplication | Inferred | High on mechanism | Unknown: whether order matters | P1 for late work | Accepted; Deferred |
| F-30 | none | 1B | A one-at-a-time sender that averages 8.3 ms or more never clears its backlog at 120/s, when every request's effect is dispatched | Inferred; serial sending Assumed | High on the bound | Unknown: send time | P1 for always-record | Revised; Deferred |
| F-31 | F-05 | 1B | A caller that times out and resubmits gets a new server-issued ID, so the effect repeats while reconciliation by ID still passes | Inferred | High on mechanism | Unknown: caller retries | P1 today; P0 for late work | Accepted; Action planned |
| F-32 | F-05 | 1B | A receiver that has discarded an ID treats a late re-send as new work | Inferred; finite memory Assumed | High on mechanism | Unknown: receiver memory | P1; blocks late work | Accepted; Deferred |
| F-33 | none | 1B | Replaying a burst through the live path repeats real calls and loads the production writer. Stubs avoid that but cannot show receiver latency | Inferred | High on mechanism | Unknown: test environment | P1, before any replay | Accepted; Action planned |
| F-34 | F-04 | 1B | If broken consumers prompt the rollback, a procedure that must drain first cannot finish | Inferred | High on mechanism | Unknown | P0 for late work | Accepted; Deferred |
| F-35 | F-05 | 1B | A database restore makes completed effects look unsent, and erases operations accepted after the backup while their effects remain | Inferred | High on mechanism | Unknown: restore practice | P1 for late work | Revised; Deferred |
| F-36 | F-04 | 1B | During a rolling deployment, old and new instances both accept writes, so two state authorities exist, in either direction | Inferred | High on mechanism | Unknown: deployment method | P1 for ES | Accepted; Deferred |
| F-37 | F-06 | 1B | Today's path may itself need a new write before each call, if an ID must survive a crash and cannot be derived again | Inferred | Medium | Unknown: whether requests carry a stable ID | P1 | Accepted; Action planned |
| F-38 | F-05 | 2 | A receiver may not recognise an ID while the first call is still running or queued. A repeat is not rejected, and a lookup says "not found" too early | Inferred; receiver behaviour Assumed | High on mechanism | Unknown: receiver behaviour | P1 today; blocks late work | Accepted; Action planned |
| F-39 | F-04c | 2 | Rollback restores a release that sends no shared ID or has no finishing loop, or a migration drops the open records | Inferred | High on mechanism | Unknown: how releases are reverted | P0 for late work | Accepted; Deferred |
| F-40 | F-04c | 2 | Without a claim committed before each send, unsent and possibly sent records look alike after a crash. Harmless where the receiver deduplicates | Inferred | High | Unknown: receiver behaviour | P1 if a receiver without deduplication is admitted | Accepted; Deferred |
| F-41 | F-05b | 2 | During a switch, one instance commits an intent just after another checked for that ID and made the call | Inferred | High on mechanism | Unknown: deployment method | P1 for late work | Accepted; Deferred |
| F-42 | F-18 | 2 | On recovery, live calls and saved work reach the receiver together. It fails again, or live calls slow down and are saved too | Inferred | High on mechanism | Unknown: receiver capacity | P1 for save-on-failure | Accepted; Deferred |
| F-43 | F-16 | 2 | Callers see "pending" only during an outage. One that reads it as success or failure loses or repeats work | Inferred | High on mechanism | Unknown: caller behaviour | P1 for save-on-failure | Accepted; Deferred |
| F-44 | F-16a | 2 | A request is refused after its first call took effect, because its second call failed and no slot is left to save it | Inferred | High on mechanism | Unknown: call order | P1 for save-on-failure | Accepted; Deferred |
| F-45 | F-16 | 2 | A receiver refuses an effect on business grounds after the request was accepted. Retrying does not fix it | Inferred | High on mechanism | Unknown: whether receivers can refuse | P1 for late work | Accepted; Deferred |
| F-46 | F-05 | 2 | Deduplication protects a wrong first send: the corrected re-send is ignored, and reconciliation by ID passes | Inferred | High on mechanism | Unknown | P1 for late work | Accepted; Deferred |
| F-47 | F-28 | 2 | If a receiver offers neither deduplication nor a lookup, "IDs before deadlines" blocks every deadline, so a hung receiver can hold all workers | Inferred | High on mechanism | Unknown: current deadlines | P1 | Accepted; Action planned |
| F-48 | F-32 | 3 | Nothing limits how late a caller may retry, and a failed synchronous request leaves no record of its ID's age. A retry after the receiver forgets the ID repeats the effect | Inferred | High on mechanism | Unknown: retry delay, receiver memory | P1 today; blocks late work | Accepted; Action planned |
| F-49 | F-35 | 3 | A restore erases an open operation whose effect has not happened. Receivers have nothing to list, so the loss is invisible | Inferred | High on mechanism | Unknown: restore practice | P1 for late work | Accepted; Deferred |
| F-50 | F-46 | 3 | After a rollback, the restored loop sends records that the withdrawn release wrote with wrong content | Inferred | High on mechanism | Unknown: cause of the rollback | P1 for late work | Accepted; Deferred |
| F-51 | F-03 | 3 | If the reply or another call uses an effect's result, finishing it late leaves the request with nothing to return or pass on | Inferred | High on mechanism | Unknown: what the calls return | P1 for late work | Accepted; Action planned |
| F-52 | F-23 | 3 | Contract values set separately can be impossible together: outage plus drain time can exceed the latest finish even when every part works | Inferred | High on arithmetic | Unknown: all values open | P1 for late work | Accepted; Deferred |
| F-53 | F-39 | 3 | If late work opens inside the preparing release's own thirty days, one open ID blocks that release's rollback. Reverting the ID release likewise makes caller retries repeat effects | Constraint Observed; conflict Inferred | High if the constraint applies to every release | Unknown: release dates | P0 for late work | Accepted; Action planned |
| F-54 | F-16a | 3 | A process dies after the first effect and before any durable record, so nothing on this side shows a half-finished request | Inferred | High on mechanism | Unknown: current logging | P1 | Accepted; Action planned |
| F-55 | F-39 | 3 | The rollback release cannot read a record format newer than itself, so those records are stranded | Inferred | High on mechanism | Unknown: whether the format changes | P1 for late work | Accepted; Deferred |
| F-56 | F-31 | 3 | A caller reuses an ID for different work. It is dropped as a repeat while the caller may see success | Inferred | High on mechanism | Unknown: caller behaviour | P1 once IDs ship | Accepted; Action planned |
| F-57 | F-29 | 3 | A receiver that rejects older versions silently drops an accepted effect when the newer version does not contain it | Inferred | High on mechanism | Unknown: content of each effect | P1 for order-sensitive late work | Accepted; Deferred |

### C2. How each finding is handled, and what fails if it happens

Question numbers refer to section 3.1.

| ID | Handled by | Criterion or cell that fails |
| --- | --- | --- |
| F-01 | R2: no queue for work due in 250 ms | Slower than arrivals: BO1. No slack after a pause: BO2 |
| F-02 | K10 | Window not stated: G3. Burst late while the window passes: maximum lateness in G3, BL1(a) |
| F-03 | K1, K2 | A class or deadline not stated: G3 |
| F-04 | Current database stays authoritative; one named authority per phase if ES returns | G16 design review |
| F-04a | Old state rebuilt from events before a return | EV2 |
| F-04b | Same rules exercised through both paths | EV3 |
| F-04c | R1 steps 3 and 4 | Waiting: RB4a, RB7a. In flight: RB5a, RB8a. At its attempt cap: RB3a, RB6a, RB9a |
| F-05 | R1; K6 | Repeated: RB12. Lost: RB13. No receiver protection: G4 |
| F-05a | R1 step 1 | Crash after the effect: RB12. Recorded first, then crash: RB13 |
| F-05b | R1 steps 4 and 5 | RB1b to RB9b |
| F-05c | Replay code cannot reach an effect call | Event replay: EV9. Projection rebuild: EV10. Queue replay: RC probe 2 inside the receiver's memory, RB17 past it |
| F-05d | Stage 2 | Repeat after a timeout: SY3. Loss after a timeout: SY4 |
| F-06 | G12 before any added write | ID release: WR1. Save-on-failure: WR2 to WR4. Always-record or queue: WR5, WR6. ES: WR7. Net change: each against WR0. Other paths stalled: the probe transaction |
| F-07 | Intent commits with the state change | State without intent: RB14. Intent without state: RB15 |
| F-08 | Question 4 | G1 |
| F-09 | Separate requests | G1, with separate lines for the event log and each queue |
| F-10 | Stage 1 | Sum used as the p99, or time left out: BL1(a). Population unknown: BL1(b), BL2 |
| F-11 | Stage 1 | BL1(a), or BL3 |
| F-12 | K16; G15 | No owner or capacity: G15. Manual volume: SY16 today, RB30 for late work |
| F-13 | Caps on attempts and time, Stage 3 | Synchronous retries: SY10. Sender retries: RB19, BO5, BO8 |
| F-14 | Attempt cap with an alert; no ordered hold | RB25 |
| F-15 | Refusal before the first call; K4 | No admission limit: BO6. Expired work: BO6, RB18 |
| F-16 | One completion owner; visible states | Some effects finish while others wait: RB26. No owner: G11(c) |
| F-16a | Same-ID retry if every receiver already called applies an ID once; otherwise a named owner | Caller retries: SY8. Caller does not: SY9. Final refusal: SY15. How often today: BL1(d) |
| F-17 | Question 4 | G1, the line for the fourth queue |
| F-18 | R2 conditions | Consumer outage: BO4. Receiver outage: BO5 |
| F-19 | ES stays closed | Rebuild job: EV4, EV5. Earlier ES release: EV6 |
| F-20 | Fields classified before the first durable payload | G6 |
| F-21 | No queue test before F-03 and F-08 are answered | No benchmark or failure result: G13, G14. No telemetry: G14's match with the driver's counts |
| F-22 | K11 | G2 |
| F-23 | R2; K12, K13 | Intake blocked: G5, SY13; if intake must continue, BO8 or BO5. Other two receivers: accepted in G5, measured in BO12, BO13 |
| F-24 | Concurrency only after a measured miss | Lost early stop: CC2, CC3. Worker limit removed: CC4. One call needs another: G10 review |
| F-25 | ES stays closed | EV11 |
| F-26 | Question 6; Stage 1 | BL1(c) |
| F-27 | Question 6; Stage 1 | BL1(b), BL2 |
| F-28 | Stage 2 before Stage 3 | G9 inspection of call sites; SY3 to SY6 |
| F-29 | R1 step 1 | Retry: RB21. Concurrent delivery: RB22. Delayed re-send: RB23. Return to the synchronous path: RB24. Receiver's own check: RC probe 6 |
| F-30 | Dispatch rate in A6 | G11(h), BO3 |
| F-31 | ID supplied by the caller or derived from the business operation | SY3; for late work, RB1b to RB9b |
| F-32 | K7; ID cut-off | Receiver forgets the ID: RC probe 5. Late re-send: RB17 |
| F-33 | No replay before G7 | G7 |
| F-34 | R1 step 4 | Stuck sender: RB4a to RB6a. Dead sender: RB7a to RB9a |
| F-35 | Loop starts paused; lists are compared | Completed work looks unsent: RB27. Operation erased after its effect: RB28 |
| F-36 | ES stays closed | Forward: EV7. Back: EV8 |
| F-37 | Derive the ID where possible | ID lost in a crash: SY8. Cost of the write: WR1 |
| F-38 | K6, K7 | Repeat while running: RC probe 3, SY5. "Not found" too early: RC probe 4, SY6. **Untested:** a call queued inside a real receiver, because no cell can hold one there. It rests on the owner's written answer in G4, and late work stays blocked without it |
| F-39 | R1 step 3 | No shared ID: RB1b to RB9b. No loop: RB4a to RB9a. Records dropped by a migration: RB4a to RB9a, G11(d) |
| F-40 | Such receivers excluded by R1 step 1 | RB31, if the business admits one |
| F-41 | R1 step 5 | RB16 |
| F-42 | One shared call limit, live calls first | Receiver fails again: BO11 failures against BO10. Live calls slowed and saved: BO11 saves against BO10 |
| F-43 | "Pending" agreed with callers | BO14 |
| F-44 | Refusal before the first call; slots kept for requests in progress | As the outage starts: BO9. When slots run out: BO8 |
| F-45 | K8 | G4, RB19 |
| F-46 | Content compared as well as ID; corrections use a new ID | RB20 |
| F-47 | A deadline is allowed and the outcome is reported as unknown | Hung call: SY7. All workers held: SY12 |
| F-48 | Issue time in the ID; cut-off on every path | Late retry: SY14. Retry after a revert to a release without IDs: G11(d) |
| F-49 | Request log outside the database | RB29 |
| F-50 | Content check in R1 step 4 | RB33 |
| F-51 | K5 | G3 |
| F-52 | Outage plus drain time checked against the latest finish | G11(h), BO11, BO15 |
| F-53 | Each release completes its own thirty days | Late work opened too early: G11(g). Callers told too early that retries are safe: G9 |
| F-54 | Request log written before the first call | SY9, BL1(d) |
| F-55 | A loop that reads a format ships before the format | RB32, G11(d) |
| F-56 | Content hash stored with the ID | SY11 |
| F-57 | R1 step 1: each newer version contains the older changes | RB21 to RB24, RC probe 6 |
