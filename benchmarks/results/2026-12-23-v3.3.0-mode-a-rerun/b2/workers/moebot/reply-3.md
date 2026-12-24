# Moebot: Iteration 3, consolidated validation plan

## 1. The artifact

Support is Requirements-Reviewed. Every gate and cell is Proposed and unexecuted. The roles are proposed too; nobody has been named.

Run the gates in number order, but send G4's receiver questions out with G1, because either answer can close the asynchronous route before any code is written. When a gate fails, its path closes and that path's later gates do not run.

### 1.1 Paths and shared definitions

| Path | Meaning | Gates it must pass | Cells it needs |
| --- | --- | --- | --- |
| HOLD (recommended) | Today's synchronous path plus the P3 release | G3, G4, G7 to G9, G12 | 36: B, V, S, W0, W1 |
| CONC | HOLD with the three calls run together | HOLD's, and G10 | 4 more: C |
| SOF | Save on failure (R2 rule 4) | G1 to G9, G11 to G15 | 52 more: A, D7 to D15, W2 to W4 |
| P4 | Always record and dispatch (R2 rule 5) | As SOF | 52 more: A, D1 to D6, D12 to D15, W5, W6 |
| QUEUE | Any broker queue, including the four proposed | As SOF | As P4 |
| ES | Event sourcing | G1, G2, G6 to G8, G12, G15, G16, and P4's gates for any external effect driven from events | 12 more: E, W7 |

The plan has 112 distinct cells, because SOF, P4, and QUEUE share matrix A and D12 to D15.

| Term | Definition |
| --- | --- |
| ASYNC | SOF, P4, or QUEUE. A cell that names several paths runs on the design chosen, and is repeated for each design tried. |
| † | Assumed / Provisional. Numbers without † come from `task.md` or are derived from it. |
| Open | Not yet set. The role in section 1.3 sets it in writing before the run. Until then the cell cannot pass. |
| Burst profile | 120 requests/s for 300 s†, 800/s for 60 s, then 120/s until the backlog is back to its starting level, for at most 3,600 s†. Requests go out on schedule even when earlier ones have not returned. The burst population is the 48,000 requests that arrive in the 60 s; 1% of it is 480. Failed and unfinished requests count as late. |
| Trials | Cells marked (L) are load runs: 3 runs† each unless the cell says otherwise. All others: 30 trials† each, with the fault forced at a fixed point, not left to chance. A cell passes only if every run or trial meets its outcome. Report "zero observed failures in these cells", never proof of absence. |
| Environment | B1 and B2: production, observation only. V: each receiver's own test system, with its owner's permission. All others: an isolated copy with test receivers. Unless a cell says otherwise, a test receiver applies each ID once, even while the first call is running, and rejects older versions. Latency measured there holds only for the receiver latencies configured. |
| O1, identity oracle | Before each send, the test driver writes the operation to its own ledger, outside the system under test: operation ID, record key, version, content hash, expected effects, and injected fault. Each test receiver logs every effect it applies. After the trial, every ledger ID must be in exactly one O1 state. |
| O1 states | *Completed:* one state change, each expected effect applied once with the ledger's content (or rejected by the receiver as superseded), and no open record. *Retained:* every unfinished part is in a pending record or on a list with a named owner. *Explained injected loss:* only where the cell names it. Anything else fails. An ID leaves the expected set only if it caused no state change and no effect, and the driver was not told "success" or "pending". |
| O1 limits | Effects with no ledger ID are unexpected; report them as a known minimum plus an unknown remainder. In production, the expectation is a request-log entry written before the first call (M-31). Requests lost before that entry stay invisible. |
| Outcome W | Every offered request is accepted (the control; in W3, at the sponsor's rate). Every writer sample, one per 5 s†, is within its limits (open). A probe transaction from another path that shares the writer, sent once a second†, stays within its limit (open). The difference from W0 is the net change. |
| Rollback grid | 3 sender states x 3 record states x 2 retry states = 18 cells. Suffix *a*: no caller retry. Suffix *b*: a retry under the same ID arrives during the switch. Every cell uses the real rollback build and migration scripts. The old sender is deliberately not stopped, because R1 must hold without that. |
| "The dependency" in matrix D | The one behind the effect that was moved. |

### 1.2 Decision Gates

**What each gate decides**

| Gate | Decision affected | Claim or mechanism tested | Method | Decided by |
| --- | --- | --- | --- | --- |
| G1 Need | Whether ES or any queue is considered | Each component meets a requirement that today's path fails (F-08, F-09, F-17) | Requirement: one written line each for the event log and queues 1 to 4 | Sponsor |
| G2 Rollback meaning | What rollback must achieve; whether ES has a requirement | Which reading of "thirty-day rollback" applies (F-22) | Requirement: one reading chosen in writing | Sponsor |
| G3 Latency contract | Which effects may finish late; what latency cells pass on | Window and deadlines are defined (F-02, F-03) | Requirement: one contract for each of the 3 effects | SLO owner |
| G4 Receiver contract | Which effects may be retried automatically or become asynchronous | Receivers stop repeats, remember IDs, and handle order and refusal (F-05, F-29, F-32, F-38, F-45) | Requirement: written answers from the 3 receiver owners. Empirical: matrix V | Engineering lead |
| G5 Outage need | Neither, SOF, or P4 | Intake must survive a dependency outage, and callers cannot cover it by retrying (F-23) | Requirement: written answers and outage history for the 3 dependencies. Empirical: S13 for the caller claim | Sponsor; caller owners on retries |
| G6 Stored data | Storing any durable payload | Stored payloads can meet deletion and access duties (F-20) | Artifact: list every field in events, messages, pending records, and parked items | Data protection owner |
| G7 Test safety | Whether any load or replay cell may run | A replay causes no real effects (F-33) | Artifact: network rules before each run, outbound connection log after it | Engineering lead; dependency owner for exceptions |
| G8 Baseline | Whether today's path can stay as it is | It meets 250 ms during the burst without saturating the writer (F-10, F-11, F-26, F-27) | Empirical: matrix B | SLO owner; database owner for the writer |
| G9 P3 release | Shipping operation IDs, deadlines, and retry caps | Timeouts and crashes leave one effect and an owner (F-05d, F-13, F-16a, F-28, F-31, F-37, F-38, F-47) | Artifact: inspect every external call site. Empirical: matrix S, W0, W1 | Engineering lead |
| G10 Concurrency | CONC, only after G8 shows a miss | The calls are independent and partial failures are owned (F-24) | Artifact: data flow between the 3 calls. Empirical: matrix C | Engineering lead |
| G11 Design | Building any ASYNC trial | The design can satisfy R1 and R2 (F-06, F-07, F-16, F-39) | Artifact: design review against (a) to (f) in the next table | Engineering lead |
| G12 Writer | Any release that adds writes to this database | The writer can carry them during the burst (F-06, F-37) | Empirical: matrix W | Database owner |
| G13 Crash and rollback | Production trial of any ASYNC effect | R1 holds through crash, rollback, and restore | Empirical: matrix A | Engineering lead |
| G14 Burst and outage | Production trial of any ASYNC effect | R2 holds through burst, outage, and recovery | Empirical: matrix D | SLO owner |
| G15 Team capacity | Production cutover of ASYNC or ES | Six engineers can run it (F-12) | Capacity: written allocation, with D15 as the recovery drill | Engineering manager |
| G16 Event sourcing | ES, only if G1 or G2 gives it a requirement | State authority, versions, and replay are safe (F-04, F-04a, F-04b, F-05c, F-19, F-25, F-36) | Artifact: design review. Empirical: matrix E, W7 | Sponsor |

**What it takes to pass**

| Gate | Accept only if | Evidence now | Decision value | If it fails |
| --- | --- | --- | --- | --- |
| G1 | Each component kept has a named requirement, a current measurement or incident showing it is unmet, and a reason that R2, an audit table, or a database restore cannot meet it | None supplied | One meeting can close most of the proposal with no test | That component is dropped |
| G2 | One reading is chosen; if it is business-state restore, point-in-time recovery and a history table have been compared | Ambiguous (`task.md:13`) | Can reverse G1 for ES | Use "revert on any day through day 30"; ES stays blocked |
| G3 | The p99 window and population are written. Each effect has a normal deadline, a deadline while its dependency is down, definitions of "down" and "recovered", and an action on expiry. If a whole burst could miss, a maximum lateness is accepted in writing | Only "250 ms p99, completed work" (`task.md:9`) | An effect always required in 250 ms needs no queue test | No latency cell can pass, and no effect becomes asynchronous |
| G4 | *Automatic retry:* probes 1 to 3 pass; a lookup-only receiver needs probes 1 and 4, and a retry waits out the settling time. *ASYNC:* probes 1, 2, 3, and 5 pass, 6 too where order matters, and the receiver either cannot refuse accepted work or has an undo step with an owner | Unknown; `task.md:14` may mean none qualifies | One "no" closes ASYNC for that effect before any code exists | The effect stays synchronous; with neither protection, it follows S7. If the business instead accepts a stated rate of duplicates or losses, A30 also applies |
| G5 | *SOF or P4:* the sponsor requires intake to continue and states the rate and outage length; S13 or the caller owners show that callers cannot keep and retry refused work; and the sponsor accepts that the other two dependencies can still stop intake | Unknown | A "no" ends all asynchronous work | Neither: refuse before the first call |
| G6 | Every field is classified, has a retention period, and can be found and deleted where a duty applies | No duty stated; payloads unknown | Cheap before the first payload, costly after | Store a reference instead of the content, or store nothing |
| G7 | 0 connections to a live dependency or the production writer. Any exception has its owner's written authorization and a stop condition | No test environment described | Prevents 144,000 real calls per replayed burst, if each request makes one of each | Run no load cell; observe natural bursts only |
| G8 | B1 meets its outcomes, or B3 does after the cut-off date | Three undated p99s and one undated 70% reading | Shows whether there is a latency problem at all | Fix the call path or the writer first. A miss by an effect required in 250 ms does not justify a queue |
| G9 | Every external call has an ID from the caller or the business operation, a cap on attempts, and a deadline whose expiry is handled as S3 to S7 require. Every S cell that matches the receivers found in V passes, and so does W1 | Code not supplied | Improves the path that stays, and creates R1's rollback target | No new deadline or automatic retry for that effect beyond what S7 allows, and no ASYNC trial |
| G10 | No call uses another's result or success, and C1 to C4 pass | Independence unknown | The cheapest latency fix; it stores nothing | Keep the calls in series |
| G11 | (a) Every record's store is named. (b) Intent and state change commit together. (c) One owner declares a request complete, and callers can see pending, completed, and failed. (d) The rollback target is the P3 release or later, contains the sending loop, and reads each pending-record format before that format ships; no migration drops an open record. (e) Work is refused before its first call, and no database transaction is open during a call. (f) One limit covers live calls and the drain, live calls first | No design exists | Rejects unsound designs before any load test | Nothing is built |
| G12 | W0 matches production, and every W cell for that release passes | One 70% reading | One failed cell closes SOF or P4 | The effect stays synchronous; P3 derives IDs instead of storing them |
| G13 | Every A cell for the chosen design passes, and the S cells pass again on its release | None (`task.md:15`) | Tests both Observed constraints directly: thirty-day rollback and no exactly-once effects | No production trial |
| G14 | Every D cell for the chosen design passes, and the system's own readings of backlog, oldest open age, and refusals match the driver's counts | None (`task.md:15`) | Shows whether the design survives the case it exists for | Neither: refuse before the first call |
| G15 | The sending loop, pending records, reconciliation list, and rollback runbook each have a named primary and backup. The work that stops to make room is listed. Someone other than the runbook's author completes D15 within the recovery limit (open). Build and weekly effort are measured and within a ceiling set beforehand (open). A daily reconciliation limit (open) stops new asynchronous work. No step is unassigned | Six engineers, no added headcount; load and skills unknown. Ownership proposed; operational feasibility unknown | Stops a design that works but cannot be staffed | No production cutover |
| G16 | The design names one state authority for each phase, the store rejects writes from the wrong phase, and no replay code can reach an effect call. All E cells and W7 pass | No design exists | Keeps ES from being adopted on queue evidence | ES stays rejected |

### 1.3 Open decisions

| Open value | Set by | Used in |
| --- | --- | --- |
| p99 window and population; maximum accepted lateness | SLO owner | B1, B3, C1, D1, D7 |
| Deadlines, "down", "recovered", and action on expiry, per effect | SLO owner | S12, A10, A18, D1 to D13 |
| Limits for writer CPU, lock wait, commit latency, and probe latency; tolerance for the copy | Database owner | B1, B3, W0 to W7 |
| Attempt cap, calls allowed to a failed dependency, admission limit, longest re-send delay, age alert | Engineering lead, from the contracts | V probe 5, S10, A19, A26, D5, D6, D8 |
| ID memory, settling time, and calls each receiver can take at once | Receiver owners | V probe 4, S6, S13, C4, A17 |
| Intake rate and outage length to survive; what today's path does when the daily limit is reached | Sponsor | W3, D8, S9 |
| Daily reconciliation limit, time for a case to reach its owner, effort ceiling, recovery limit | Engineering manager | B1, S9, A29, D15, G15 |
| Last date to wait for a natural burst | Engineering lead | B1, B3 |
| Events per operation; allowed age of a projection read | ES design owner; SLO owner | E2, E11 |

### 1.4 Test cells

**Matrix B, baseline: 3 cells**

| Cell | Setup | Expected outcome |
| --- | --- | --- |
| B1 (L) | Production: each natural burst before the cut-off date (open), 1 to 3† of them | (a) Completed-work p99 is at most 250 ms over the G3 window, and the burst's late count is reported out of its own total. (b) Each dependency's burst-only p99 is reported beside 35, 45, and 60 ms. (c) Every writer sample, one per 5 s†, is within its limits (open). (d) Each request-log entry is matched with each receiver's record; repeated, lost, and half-finished requests fit the daily limit (open) |
| B2 (L) | Production at ordinary load: 3 windows† of 3,600 s†, about 432,000 requests each at 120/s | Same measures. The p99s reproduce 35, 45, and 60 ms; if not, those figures describe another load or window |
| B3 (L) | Isolated copy, burst profile, only after the cut-off date, with latencies that dependency owners report for similar load | (a) and (c) as B1. Not evidence of real downstream latency |

**Matrix V, real receivers: 3 receivers x 6 probes = 18 cells** (V-A1 to V-C6; A, B, and C are the receivers behind the 35, 45, and 60 ms calls)

| Probe | Action | Outcome that qualifies |
| --- | --- | --- |
| 1 (control) | Two operations with different IDs | Two effects |
| 2 | Same ID again after the first call finished | One effect |
| 3 | Same ID sent twice at once; a trial counts only if the receiver's timestamps show overlap | One effect |
| 4 | Status lookup while the first call is running, repeated after the settling time (open) | No effect is applied after a "not found" given later than the settling time |
| 5 | Same ID again after a real wait of the longest re-send delay (open) | One effect |
| 6 | Version 2, then version 1, of one record, under two IDs | The record holds version 2; needed only where order matters |

**Matrix S, P3 release on the synchronous path: 13 cells.** The faulted call is the second of the three, so one effect has already happened.

| Cell | Fault | Expected outcome |
| --- | --- | --- |
| S1 (control) | None | Completed, one attempt per call |
| S2 (control) | None; two operations with the same content and different IDs | Both completed: six effects |
| S3 | Effect applied, reply lost; caller retries | Completed; both attempts carried the same ID |
| S4 | Call lost before the receiver; caller retries | Completed |
| S5 | First call still running when the retry arrives, then released | Completed |
| S6 | Lookup-only receiver: first call held, lookup says "not found", call then released | No re-send before the settling time (open); one effect; completed or retained |
| S7 | Receiver with neither protection: call hangs | At the deadline the worker is freed and the caller is told "outcome unknown". No automatic retry; retained |
| S8 | Process killed after the first effect, before the commit; caller retries | Completed; the same ID is derived again |
| S9 | As S8, but the caller never retries | Retained: the case reaches its owner in time (open), who finishes or reverses it |
| S10 | Dependency fails every call in 5 ms† | Attempts within the cap (open), none after the request's deadline; retained |
| S11 | One ID sent again with different content | Refused with a distinct error and no effect; the first operation is unchanged |
| S12 (L) | Burst profile; the dependency hangs from 30 s† into the burst until its end | Until "down" is declared, every request ends by its deadline. After that, requests are refused before the first call, and no refused ID shows an effect. Within 10 s† of recovery, all new requests complete |
| S13 (L) | Dependency down for 300 s† at 120/s; each real caller's test client holds its refused requests and retries them later (caller count not supplied; counted as one cell) | Every refused ID returns unchanged and is completed; calls in progress stay within the receiver's limit (open) |

**Matrix C, concurrency: 4 cells**

| Cell | Setup | Expected outcome |
| --- | --- | --- |
| C1 (L, control) | Burst profile, no fault | All 48,000 burst requests completed; fewer late than the same run in series |
| C2 | First call fails after the other two have started; caller retries | Completed |
| C3 | As C2, but the caller never retries | Retained, as S9 |
| C4 (L) | Burst profile with production worker limits | Calls in progress at each dependency stay within its limit (open) |

**Matrix W, writer: 8 cells, on a copy with production's data size and hardware class**

| Cell | Release and load | Expected outcome |
| --- | --- | --- |
| W0 (L, reference) | Today's release, burst profile | Readings match B1 and B2 at the same load within tolerance (open); if not, every W result is void |
| W1 (L) | P3 release with its unique key and any pre-call write, burst profile | Outcome W |
| W2 (L) | SOF, burst profile, dependency up | Outcome W |
| W3 (L) | SOF, burst profile, dependency down, saving at the sponsor's rate (open) | Outcome W |
| W4 (L) | SOF, burst profile while a saved backlog drains at its ceiling | Outcome W |
| W5 (L) | P4 or QUEUE, burst profile, with closed records being purged | Outcome W |
| W6 (L) | P4 or QUEUE, senders stopped for 300 s† at 120/s (36,000 records), restarted as the burst starts | Outcome W |
| W7 (L) | ES, burst profile, with projections and rollback-support writes | Outcome W |

**Matrix A, crash, rollback, and restore: 18 grid cells + 22 further cells = 40 cells**

| Old sender in the rollback grid | Record pending, unsent | Record in flight, held in the receiver | Record parked at its attempt cap |
| --- | --- | --- | --- |
| Healthy | A1a, A1b | A2a, A2b | A3a, A3b |
| Stuck; wakes after the loop finishes | A4a, A4b | A5a, A5b | A6a, A6b |
| Killed | A7a, A7b | A8a, A8b | A9a, A9b |
| *Expected outcome, all 18* | Completed | Completed | Completed |

| Cell | Setup or fault | Expected outcome |
| --- | --- | --- |
| A10 (control) | None, no switch | Accepted asynchronously and completed within the effect's deadline (open) |
| A11 (control) | New request after the switch | Completed on the synchronous path |
| A12 | Sender killed after the effect, before recording it | Completed |
| A13 | Sender killed after taking the record, before the call | Completed |
| A14 | Process killed after writing the state change, before the intent | Completed or retained, or no state change at all |
| A15 | Process killed after writing the intent (QUEUE: publishing it), before the state change commits | No effect without a state change |
| A16 | A switched instance runs a caller retry just before an unswitched one commits the original intent | Completed; one state change |
| A17 | Open record whose effect was applied, now older than the receiver's memory | No automatic send; retained |
| A18 | Open record past its contract deadline at the switch, inside the receiver's memory | The contract's action on expiry (open); never deleted |
| A19 | Receiver permanently refuses accepted work | Attempts within the cap (open); undone or retained; the caller sees "failed" |
| A20 | Sender sends wrong content under the right ID | Reconciliation reports wrong content, not completion; the correction uses a new ID |
| A21 | Version 1 fails, version 2 succeeds, version 1 is retried | Receiver holds version 2 |
| A22 | Two workers deliver versions 1 and 2 together; version 1 lands last | Receiver holds version 2 |
| A23 | Version 1 parked, version 2 delivered, version 1 released | Receiver holds version 2 |
| A24 | Version 1 pending at the switch, version 2 completes synchronously, version 1 is then sent | Receiver holds version 2 |
| A25 | One record that always fails, followed by 29† good ones | 29 completed; one retained, with an alert |
| A26 | One request with two asynchronous effects, one of them blocked | The request shows pending, not completed; its age raises the alert (open) |
| A27 | Database restored to a backup taken after acceptance, before completion was recorded | Completed; one effect |
| A28 | Database restored to a backup taken before acceptance; the effect had completed | Explained injected loss: listed from the receiver's log as an effect with no operation, with an owner |
| A29 | The owner's list is at its daily limit (open) and one more case arrives | New asynchronous work is refused; synchronous requests still complete |
| A30 | Receiver that does not deduplicate, admitted by the business: sender killed after its claim commits | That record is held as "possibly sent"; unclaimed records are completed |
| A31 | Record in the newest pending-record format, sent by the rollback target's loop | Completed |

**Matrix D, burst, outage, and recovery: 15 cells**

| Cell | Path | Setup or fault | Expected outcome |
| --- | --- | --- | --- |
| D1 (L, control) | P4, QUEUE | Burst profile, no fault | Every offered request accepted; every dispatched effect within its deadline (open). For an effect required in 250 ms, at most 480 of the 48,000 are late, timed from arrival to applied effect |
| D2 (L) | P4, QUEUE | As D1; all senders pause for 1 s† at 30 s† into the burst | As D1 |
| D3 (L) | P4, QUEUE | 120/s for 3,600 s† | Backlog ends at most 120 records† above its start |
| D4 (L) | P4, QUEUE | Senders stopped for 300 s† at 120/s (36,000 records), then restarted | Backlog returns to its start, and every record meets its deadline (open), while live requests continue |
| D5 (L) | P4, QUEUE | Dependency down for 300 s† at 120/s, then restored | As D4; calls to it stay within the limit for a failed dependency (open); other effects stay on time |
| D6 (L) | P4, QUEUE | Senders stopped; 800/s continues for 60 s† after the admission limit (open) is reached | Requests up to the limit are accepted. The excess is refused, and no refused ID shows an effect. Records past their deadline get the contract's action on expiry; none is deleted |
| D7 (L, control) | SOF | Burst profile, dependency up | Every offered request accepted; at most 480 of 48,000 late; no record pending 60 s† after the burst |
| D8 (L) | SOF | Dependency down for the whole burst | Requests accepted at the sponsor's rate (open) with that effect pending; the other two effects on time; the excess refused before the first call; calls to the failed dependency within its limit (open) |
| D9 (L) | SOF | Dependency fails 30 s† into the burst; its call is second | Every request in progress ends completed or retained; no refused ID shows an effect |
| D10 (L, reference) | SOF | Backlog from D8; dependency returns at 50%† of its capacity as a second burst starts; drain off | Records how many live calls fail, and how many are saved |
| D11 (L) | SOF | As D10, drain on | Each count exceeds D10's by at most 1%† of live calls; the backlog clears within the outage deadline (open) |
| D12 (L) | ASYNC | First of the other two dependencies down during the burst | Refused before the first call; no refused ID shows an effect; all new requests complete within 10 s† of recovery. The refused count goes to the sponsor |
| D13 (L) | ASYNC | Second of the other two dependencies down during the burst | As D12 |
| D14 | ASYNC | Each real caller's test client gets "pending", then a final status; 30 trials† per caller (caller count not supplied; counted as one cell) | No client records success or failure before the final status, and none resubmits under a new ID |
| D15 (L) | ASYNC | Drill from the runbook: the dependency fails 30 s† into a burst, stays down 300 s†, and returns during a second burst; then rollback with records open | O1 holds for every ID; open records are finished within the recovery limit (open) |

**Matrix E, event sourcing: 11 cells.** Assumes two event versions†; add one rebuild cell for each further version.

| Cell | Setup or fault | Expected outcome |
| --- | --- | --- |
| E1 (L, control) | Burst profile, no fault | Every offered request accepted; O1 holds |
| E2 (L) | Return to the old release at day-thirty volume: 311,040,000 operations at the average rate, events per operation open | Every record in the old store equals the ledger's latest accepted version |
| E3 | A business rule changes in the window, then return; one input per trial through both paths | Same result from both paths |
| E4 (L) | Rebuild the old state from version 1 events | Equals the ledger |
| E5 (L) | Rebuild the old state from version 2 events | Equals the ledger |
| E6 (L) | Redeploy the earlier ES release with version 2 events present | It reads them, or stops with an alert; it skips none |
| E7 | Rolling switch forward, both releases taking writes | Wrong-phase writes are rejected; O1 holds |
| E8 | Rolling switch back, both releases taking writes | As E7 |
| E9 (L) | Replay all events with test receivers attached | 0 calls reach a receiver |
| E10 (L) | Rebuild every projection with test receivers attached | 0 calls reach a receiver |
| E11 | Caller reads straight after its write is accepted | The reply shows that write, or is marked out of date and within the allowed age (open) |

### 1.5 Trace

Each entry names the mechanism and the criterion or cell that fails if it occurs.

| F-ID | Mechanism: where it fails |
| --- | --- |
| F-01 | Required work slower than arrivals: D1. No slack after a pause: D2 |
| F-02 | Window not stated: G3. Whole burst late while the window passes: G3 maximum lateness, B1 (a) |
| F-03 | Required class, outage class, or deadline not stated: G3 |
| F-04 | No state authority: G16 design review |
| F-04a | Old state stale after return: E2 |
| F-04b | Rules drift: E3 |
| F-04c | Pending work stranded: A4a, A7a. In flight: A5a, A8a. Parked: A3a, A6a, A9a |
| F-05 | Repeated effect: A12. Lost effect: A13. Receiver offers no protection: G4 |
| F-05a | Crash after the effect: A12. Recorded first, then crash: A13 |
| F-05b | Synchronous path runs work that is still queued: A1b to A9b |
| F-05c | Event replay: E9. Projection rebuild: E10. Queue replay: V probe 2 inside the receiver's memory, A17 beyond it |
| F-05d | Repeat after a timeout: S3. Loss after a timeout: S4 |
| F-06 | Added writes: W1 (P3), W2 to W4 (SOF), W5 and W6 (P4, QUEUE), W7 (ES). Net change: each cell against W0. Other paths stall: the probe transaction |
| F-07 | State without intent: A14. Intent without state: A15 |
| F-08 | No requirement or measured failure: G1 |
| F-09 | Two decisions sold as one: G1, separate lines for the event log and each queue |
| F-17 | Unexplained fourth queue: G1, the line for queue 4 |
| F-10 | Sum taken as the p99, and time omitted: B1 (a). Population not stated: B1 (b), B2 |
| F-11 | No burst latency: B1 (a), or B3 |
| F-12 | No owner or capacity: G15. Manual volume without limit: A29 |
| F-13 | Synchronous retries: S10. Sender retries: A19, D5, D8 |
| F-14 | One failing message blocks the queue: A25 |
| F-15 | No admission limit: D6. Expired work: D6, A18 |
| F-16 | Some effects finish while others wait: A26. No completion owner: G11 (c) |
| F-16a | Half-finished, caller retries: S8. Caller does not: S9. How often today: B1 (d) |
| F-18 | Consumer outage: D4. Dependency failure: D5 |
| F-19 | Projector cannot read a version: E4, E5. Earlier ES release cannot: E6 |
| F-20 | Deletion or access duty: G6 |
| F-21 | No benchmarks or failure injection: open until G13 and G14 have results. No telemetry: G14 match with the driver's counts |
| F-22 | Three readings: G2 |
| F-23 | One outage blocks intake: G5 and S13 on HOLD; if intake must continue, D8 (SOF) and D5 (P4, QUEUE). Either other dependency still blocks it: accepted in G5, measured in D12 and D13 |
| F-24 | Lost stop-on-failure: C2, C3. Worker limit removed: C4. One call needs another's result: G10 review |
| F-25 | Stale read: E11 |
| F-26 | Writer already saturated: B1 (c) |
| F-27 | p99s leave out the burst: B1 (b), B2 |
| F-28 | Deadline without an ID or lookup: G9 call-site inspection, S3 to S6 |
| F-29 | Retry: A21. Concurrent delivery: A22. Parked item: A23. Return to the synchronous path: A24. Receiver version check: V probe 6 |
| F-30 | Sender slower than arrivals: D3 |
| F-31 | New ID on a caller retry: S3; for ASYNC, A1b to A9b |
| F-32 | Receiver forgets the ID: V probe 5. Late re-send: A17 |
| F-33 | Replay reaches live systems: G7 |
| F-34 | Stuck sender: A4a to A6a. Dead sender: A7a to A9a |
| F-35 | Completed work looks unsent: A27. Operations erased: A28 |
| F-36 | Two authorities, forward: E7. Back: E8 |
| F-37 | ID lost in a crash: S8. Cost of a pre-call write: W1 |
| F-38 | Repeat while running: V probe 3, S5. "Not found" too early: V probe 4, S6. Call queued inside a real receiver: untested, because no cell can hold one there. It rests on the owner's written answer in G4, and ASYNC stays blocked for an effect without it |
| F-39 | No shared ID: A1b to A9b. No sending loop: A4a to A9a. Records dropped by a migration: A4a to A9a, G11 (d) |
| F-40 | Unsent and possibly sent look alike: A30 |
| F-41 | Two senders during the switch: A16 |
| F-42 | Dependency fails again: D11 failures against D10. Live calls slowed and saved: D11 saves against D10 |
| F-43 | "Pending" read as success, or as failure: D14 |
| F-44 | Refused after an effect, as the outage starts: D9. Once the limit is used up: D8 |
| F-45 | Accepted work refused: G4, A19 |
| F-46 | Wrong first send protected: A20 |
| F-47 | Hung call without protection: S7. All workers held: S12 |
| New (section 2) | M-31: S9, B1 (d). M-32: A31, G11 (d). M-33: S11 |

### 1.6 Later Hardening

| Item | Benefit | Why it does not block |
| --- | --- | --- |
| Repeat matrix V on a schedule | Notices a receiver that changes its behaviour | V already gates the release |
| Repeat D15 after cutover | Keeps the runbook familiar | The first drill is in G15 |
| Batch completion marks | Fewer writes; a lost mark costs one deduplicated re-send | W cells pass without it |
| Purge closed records by partition | Cheaper deletes | W5 tests the purge that ships |
| Alert on burst-only p99 | Shows a late burst that a long window hides | Diagnostic unless the SLO owner adopts it |

## 2. New material findings

- **M-31 (under F-16a): a crash can hide a half-finished request.** If the process dies after the first effect and before the commit, nothing on this side records the request, so the F-16a comparison has nothing to compare. Write the operation ID to a request log outside the database before the first call. *Basis:* Inferred. *Confidence:* High on the mechanism. *Reachability:* Unknown (current request logging). *Priority:* P1 on the current path; B1 (d) and S9 cannot pass without the log.
- **M-32 (under F-39): the rollback release cannot read a record format newer than itself.** R1 ships the loop first, so records written in a later format are stranded on return. Freeze the format during the trial, or first ship a release that reads the new format and make it the rollback target. *Basis:* Inferred. *Confidence:* High on the mechanism. *Reachability:* Unknown (whether the format changes in the window). *Priority:* P1 for any asynchronous effect.
- **M-33 (under F-31): a caller can reuse an ID for different work.** The unique key and the receiver both treat the new work as a repeat, so it is dropped while the caller may see success. Store a content hash with the ID and refuse a mismatch. *Basis:* Inferred. *Confidence:* High on the mechanism. *Reachability:* Unknown (caller behaviour). *Priority:* P1 on the current path, because P3 introduces it.

## 3. Final position check

**R2:** I support it as written.

**R1:** I support it, including both rulings: a lookup-only receiver does not qualify for a first trial, and the old sender is stopped by default. I ask for one correction to rule 3. It sends every open ID inside the receiver's memory, while F-15 parks accepted work that is past its deadline. For those records the contract's action on expiry should decide, as A18 tests.

**Registry:** I name no row that I do not support. I support every row from F-01 to F-47, including the lettered child rows: mechanism wording, evidence state, priority, and remediation.

These notes do not withhold agreement:
- **F-12:** Cases from F-16a and F-47 also arise on today's path, where there is no asynchronous work to stop. The sponsor should say what happens there when the daily limit is reached; section 1.3 lists it as open.
- **F-16a, F-31, and F-39:** their remediations are complete only with M-31, M-33, and M-32 respectively.
- **F-35:** the list of effects with no matching operation needs an owner.
