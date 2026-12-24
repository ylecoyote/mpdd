# Event sourcing and four queues: decision review

# Part 1: Decision brief

## Recommendation

**Do not adopt event sourcing plus four durable queues on the current evidence.** Keep the three synchronous calls as the starting point while you measure them. Reconsider one queue, for one piece of work, only if a named requirement lets that work finish after the 250 ms deadline and the checks below pass.

This is not a finding that the current design works. Nothing shows that it handles the burst either.

## Why

1. **Queues do not remove the need for burst capacity.** Suppose the 99th-percentile limit is judged over the 60-second burst, every request passes through a stage in arrival order, and that stage starts with no backlog. The stage must then handle about 797 of the 800 requests per second. A slower stage accepts work and finishes it late. If the limit is judged over a much longer period, this argument may not apply.
2. **The database has limited known headroom.** It takes all writes and already runs at 70% CPU at peak. If that was measured at 800 requests per second and CPU grows in proportion to work, CPU is exhausted at about 1.43 times today's work per request. Event records and tracking records can add to that load, by an unmeasured amount.
3. **Failures can repeat or lose external actions.** A redelivered message can perform an action twice. Saving a change and publishing its message can diverge. Exactly-once effects are unavailable.
4. **The 30-day rollback is not straightforward.** Undoing the deployment does not undo actions already taken. The old path must know what happened to work still in flight, or it may repeat or lose it.
5. **Nothing supplied calls for this design.** No problem, need for event history or reason for four queues was stated. Event sourcing and queuing are separate choices.
6. **The team's ability to run it is unknown.** Six engineers, with no added headcount, would take on new operating work with no estimate of its size.

## What to do

Declining adoption can be done now. Actions 1 to 3 are needed before anyone can say that either design meets the targets. Actions 4 to 6 also block any queue or new automatic retry.

1. **Start here: get the missing answers.**
   - From whoever owns the requirement: which calls must finish for work to count as completed, what period the 99th percentile covers, what share of requests may be rejected (possibly none), whether callers need the results, and what problem the change should solve.
   - From each downstream owner: rate and concurrency limits at the burst, whether repeat requests with the same key are ignored, how long keys are kept, and whether status can be queried.
   - From your own design: whether the three calls depend on each other.
2. **Load-test the current path safely.** Use an isolated copy of the database, stand-ins for the downstream services and a preset abort point. Offer the full burst, including retries. Require both the 250 ms limit and a minimum completed share of all requests offered, counting rejections, timeouts and unfinished work against it. Record end-to-end latency, database CPU, commit delay, locks and connections. Stand-ins cannot prove the real services' capacity.
3. **Fix what that test exposes, within the current design.** Set timeouts, retry limits and an overload rule. Run calls in parallel only if they are independent and you have defined what happens when one fails after another has already acted. Reject work only before its first external action, and only if the requirement allows rejection.
4. **Before adding retries, decide how each external action is made safe.** These are proposals, not tested fixes.
   - If the service ignores duplicates, send a key that stays the same across retries and rollback. Never resend after the service may have forgotten the key.
   - If it only answers status queries, record the intent first and query before retrying.
   - If it does neither, do not retry automatically. A local record can only flag the case for a person.
   - Set limits on how many unresolved cases may pile up and how old they may get, and stop new attempts when either is exceeded.
5. **Show that rollback works.** Add any key or tracking support to the current path first, switched off, then measure it at peak. In a drill, account for every in-flight request by its identifier: completed, safely resubmitted because it was never performed, or unresolved with a named owner.
6. **Only if work can be deferred, trial one queue for it.** First measure spare capacity and set a maximum age for deferred work. Test crashes, failed or slow publishing, a full or unavailable queue, and redelivery. Get the six engineers' time committed and run a recovery drill.

Lower-priority matters are left to the record: two items, on the purpose of four queues and on data retention for an event log.

## What would change this

- A stated need for event history, replay or riding out downstream outages would justify comparing designs that provide it.
- Work that may finish after the deadline would make a single queue worth testing.
- A measured failure of the current path would make change necessary. It would not by itself show that queues are the fix.
- If a required downstream service cannot sustain about 797 requests per second, under the assumptions above, neither design meets the target. The service's limit, the required work or the requirement would have to change.
- Full adoption would need evidence for burst capacity, database headroom, safe retries, rollback and team capacity together.

## How far to trust it

Only the written requirements were reviewed. No code, design, telemetry or outside source was available, and nothing was run. The arithmetic depends on the stated assumptions. Three separate reviewers examined the question and then challenged each other; their agreement is not proof. All three leaned against adopting on this evidence. One issue added during the final write-up is named in the working log, but its content was not recorded. It cannot be reported here, so do not assume the list of risks is complete.

The supporting record follows in Part 2.

---

# Part 2: Review record

## 1. Verdict and scope

**Verdict:** decline adoption of event sourcing plus four queues; keep the synchronous path as an unproven baseline.

| Item | Value |
| --- | --- |
| Mode | A, isolated workers, relayed |
| Roster | Larrynator, Curlytron, Moebot; all 1A, 1B, 2 replies received |
| Not activated | Shempomatic; Phase 1C skipped |
| Phase 3 | Not run; no trigger applied |
| Model-family mix | Not recorded; no cross-family independence claimed |
| Artifact | `task.md`; no version identifier recorded |
| Anchoring, stage, breadth | Strategy; adoption; focused |
| Support achieved | Requirements-Reviewed |
| Result | Design Selected / Implementation Unverified |
| Executed checks | None; all gates and fixes Proposed |

Anchors (`task.md`): team and proposal :3; average 120 requests/s :7; burst 800 requests/s for 60 s :8; completed-work p99 250 ms :9; downstream p99s 35/45/60 ms :10; writer 70% CPU at peak :11; no added headcount :12; 30-day rollback :13; no exactly-once effects :14; no benchmarks, fault injection or telemetry :15. The decisive anchors were re-read at adjudication and again at synthesis.

## 2. Prioritized action plan

No P0 was established. All fixes are Proposed. "Named dissent" records none where no persona's last position disagreed; it does not mean every persona reviewed the final wording.

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P1 / 1A | Required in-budget stages need near-burst rate | Define completion and window; test capacity | Inferred; G-REQ, G-LOAD | High within model |
| F-02 / P1 / 1A | New writes may saturate writer, including current path | Measure writer cost; avoid second record store | Inferred; G-LOAD | Medium |
| F-03 / P1 / 1A | Redelivery or replay repeats effects | Per-effect retry rule; replay never invokes effects | Inferred; G-FAULT | High mechanism |
| F-04 / P1 / 1A | Commit and publish diverge | Atomic publish intent; at-least-once relay | Inferred; G-FAULT | High mechanism |
| F-05 / P1 / 1A | Rollback cannot resolve in-flight effects | Change old path first; drill by identity | Inferred; G-ROLL | Medium |
| F-06 / P1 / 1A | Marginal p99s give no chain p99 | Measure end to end | Inferred; G-LOAD | High |
| F-07 / P1 / 1A | Asynchrony changes caller contract; enqueue timing false-passes | Decide response contract; measure completion | Inferred/Assumed; G-REQ | Medium |
| F-08 / P1 / 1A | Nothing supplied necessitates either mechanism | State the problem; compare unbundled options | Inferred; G-REQ | High |
| F-09 / P1 / 1A | Competing authorities for completion | Name one owner per fact | Inferred; G-DESIGN | Medium |
| F-10 / P2 / 1A | Four queues, three calls, no roles | Justify each queue or remove it | Observed; G-DESIGN | High |
| F-11 / P1 / 1A | Build and operating load unestimated | Commit capacity; run recovery drill | Inferred; G-TEAM | Medium |
| F-12 / P1 / 1A | Queue behaviour unmeasured and undetectable | Benchmarks, fault tests, telemetry before adoption | Observed; G-FAULT, G-TEAM | High |
| F-13 / P2 / 1A | Event log retention, growth, restore unspecified | Set requirements if event sourcing returns | Assumed; G-REQ, G-DESIGN | Low |
| F-14 / P1 / 1B | No overload policy; shedding can false-pass | Count every offered request; bound retries | Inferred; G-REQ, G-LOAD | Not recorded |
| F-15 / P1 / 1B | No single claim or stranded-attempt recovery | Unique claim; expiry marks unknown only | Inferred; G-FAULT | Not recorded |
| F-16 / P1 / 1B | Tracking record adds writes and latency | Use per-effect minimal form; measure | Assumed; G-LOAD | Not recorded |
| F-17 / P1 / 1B | Downstream capacity at burst unstated | Obtain owners' limits | Inferred; G-DOWN | Not recorded |
| F-18 / P1 / 1B | Queue unavailable, full or slow is undefined | Define block, reject or fallback | Assumed; G-FAULT | Not recorded |
| F-19 / P1 / 1B | Concurrent calls can partially complete | Define compensation or reconciliation first | Inferred; G-DESIGN, G-LOAD | Not recorded |
| F-20 / P1 / 2 | Retries outlive downstream key retention | Retention exceeds retry age, else reconcile | Assumed; G-DOWN, G-FAULT | Not recorded |
| F-21 / not recorded | Mechanism not recorded | None can be stated | No gate traced | No persona review |

## 3. Decision gates and first strike

**Provenance:** the consolidated gate wording and matrices below were assembled at synthesis from persona checks and the validation reference. No persona reviewed this consolidation. All load values and fault cells are Assumed / Provisional where not in `task.md`. All gates block adoption until evidence exists. None has been executed.

**Single highest-value next step:** run G-REQ's questions on completion, p99 window and allowed rejection, with G-DOWN's limit questions. They are cheap, define the pass criterion for every load test, and can show that neither design meets the target.

| Gate | Method | Acceptance criterion | Failure consequence | Findings |
| --- | --- | --- | --- | --- |
| G-REQ (requirement) | Requirement owner decides in writing | List below fully answered | No load result can pass | F-01, F-07, F-08, F-13, F-14 |
| G-DOWN (static/requirement) | Downstream owners state limits and semantics | List below answered per downstream | No capacity claim or automatic retry | F-17, F-20 |
| G-DESIGN (artifact) | Inspect the versioned design | List below satisfied | Design cannot proceed to adoption | F-09, F-10, F-13, F-19 |
| G-LOAD (empirical) | Matrix W | Every applicable cell meets its outcome | Path not shown to meet targets | F-01, F-02, F-06, F-14, F-16, F-19 |
| G-FAULT (empirical) | Matrix Q | Every applicable cell meets its outcome | Queue and retry paths stay blocked | F-03, F-04, F-12, F-15, F-18, F-20 |
| G-ROLL (reconciliation) | Drill with identity oracle R | No expected identity unaccounted | Cutover blocked | F-05, F-02 |
| G-TEAM (operational) | Commitment, measured effort, recovery drill | List below satisfied | Feasibility stays unknown; adoption blocked | F-11, F-12 |

**G-REQ must answer:** the problem to solve and any need for history, replay or outage buffering; which calls define completed; whether callers need results or read-your-writes; the p99 window; the minimum completed fraction and allowed rejection (including none); caller retry policy; which work may be skipped or deferred; data retention, deletion, storage and restore-time requirements.

**G-DOWN must answer, per downstream:** rate and concurrency limits at the burst; duplicate suppression; key retention, scope and concurrent-duplicate behaviour; status query; compensation. Retention must exceed the maximum permitted retry, redrive or rollback-drain age; older items go to reconciliation and are never resent automatically. A call required once per request inside the budget that cannot sustain about 796.6/s fails the target under F-01's assumptions.

**G-DESIGN requires:** one named authority per fact (effect happened, intent, completion); a stated purpose, owner and ordering need per queue; a partial-completion path before concurrency; for event sourcing, a requirement that needs it plus retention and restore design; for deferred work, a rate cap below measured spare capacity and a maximum age.

**G-TEAM requires:** named owners and primary and backup on-call; estimated and measured build and recovery effort under a ceiling declared in advance; explicit capacity commitment; coverage of broker upgrades, dead-letter and poison handling, lag alerting, redrive, ordering, schema evolution, projection repair and reconciliation; a completed recovery drill; lag and stuck-consumer telemetry.

### Matrix W: load

Environment: isolated writer replica, stubbed or sandboxed downstreams reproducing stated latency and limits, predeclared abort threshold. Repetitions per cell: **open decision**; the gate cannot pass until set.

Common pass rule: each unique offered request is counted once from first arrival. Rejected, timed-out, unknown and unfinished requests miss the budget unless G-REQ allows them. Completed-work p99 is at most 250 ms over the G-REQ window, and the G-REQ minimum completed fraction is met. On a burst-only window with no allowed rejection, at most 480 of 48,000 may miss. Record offered, accepted, rejected, completed, unknown and retried request IDs, plus writer CPU per request, commit I/O, locks and connections. CPU alone cannot pass a cell.

| Cell | Case (6 cells) | Additional expected outcome |
| --- | --- | --- |
| W0 | Current path, 120 requests/s, healthy | Success control; all legitimate requests complete |
| W1 | Current path, 800/s for 60 s, healthy | Common rule |
| W2 | W1 with downstream slow or failing, stated retry policy | Retries stay bounded; no shed after first effect |
| W3 | Candidate path with key or record support, W1 load | Common rule; writer cost compared with W1 |
| W4 | Concurrent calls, W1 load; only if independent | Common rule |
| W5 | W4 with one call failing after others applied | Every partial case compensated or unknown with owner |

With one retry per call, attempts at a failing downstream can reach 1,600/s. Any queue design needs the same common rule with completion measured at the final effect, not at enqueue.

### Matrix Q: faults

Cross-product of 12 faults and 3 downstream classes: **36 cells**, IDs `Qn-Dm`. Classes: D1 deduplicates; D2 status query only; D3 neither. Repetitions per cell: open decision.

| Fault | Injected case | Expected outcome |
| --- | --- | --- |
| Q1 | Consumer dies after effect, before acknowledgement | Effect rule below |
| Q2 | Commit succeeds, publish fails | Intent retained and later published |
| Q3 | Publish succeeds, commit fails | No effect without committed intent |
| Q4 | Queue unavailable | Declared block, reject or fallback; no lost accepted work |
| Q5 | Queue full | Same as Q4 |
| Q6 | Publish slow or ambiguous, then fallback | Effect rule below; no double execution |
| Q7 | Redelivery or redrive older than key retention | D1-D3: reconcile, never auto-resend |
| Q8 | Two workers claim one key concurrently | One claim succeeds; effect rule below |
| Q9 | Replay or projection rebuild | No effect invoked; live traffic meets W rule |
| Q10 | Claim stranded without outcome past age bound | Marked unknown with owner; no lease takeover |
| Q11 | Poison message | Isolated, alerted, owned; other work continues |
| Q12 | No fault (success control) | Every request completes once; nothing disabled |

**Effect rule:** D1 retries with the same key within retention, giving one business effect. D2 queries before any retry. D3 is never auto-retried and becomes unknown with an owner. For every cell, unresolved backlog and age stay under declared maxima, or new attempts to that downstream halt. Those maxima are open decisions.

### Oracle R: rollback identities

List in-flight request IDs independently before rollback. Each must end as completed, not performed and safely resubmitted, or unknown with an owner. Matching counts are insufficient. Include each effect of partially completed requests. Ship key or record support to the synchronous path first, behind an off switch, and measure it at peak before any queue exists. Current-state tables stay authoritative for the 30 days.

### Later Hardening

None recorded that is separate from a blocking gate.

## 4. Evidence, mechanisms and adjudications

### Burst bound (F-01)

Model (Assumed): FIFO fluid flow, empty at the start, constant arrival 800/s, constant stage rate μ, p99 judged over the burst. The 99th-percentile arrival is at t = 59.4 s and waits (800 − μ)t/μ. Keeping it within 0.25 s needs μ ≥ 800 × 59.4 / 59.65 ≈ 796.6/s, even with zero service time. Illustration: μ = 700/s leaves 6,000 queued at 60 s and about 8.6 s delay for the last arrivals. The bound applies to stages every request crosses inside the budget.

### Latency inputs (F-06)

The three marginal p99s do not sum to a chain p99. If sequential, the union bound gives only that their sum is at or below 140 ms with probability at least 97%. This excludes local, database and queue time. Neither design is shown to meet 250 ms.

### Writer (F-02, F-16)

0.70 × m < 1.0 gives m < 1.43, assuming linear CPU and a 70% reading taken at 800/s. It is an optimistic ceiling. Other limits are unmeasured. The original three-write record form could add 800 × 3 × 3 = 7,200 unbatched row writes/s. A claim plus outcome form is up to 1,600/s per effect needing it, 4,800 for three, before other writes. Deferred work still needs durable publish intent. Moving records to a second store was rejected: it loses the atomic commit and adds an authority.

### Proposal assessments

| Proposal | First Principles | SRP | DRY | Ruling |
| --- | --- | --- | --- | --- |
| Event sourcing plus four queues | No supplied invariant needs history | Completion status has no owner | Log, queues, projections can compete | Not adopted |
| Record for every effect | Contains uncertainty; does not remove it | One owner, but downstream owns effect truth | Duplicates status a downstream holds | Revised to per-effect minimal form |
| Per-effect key, intent or claim | Only where outcome must be recovered | Downstream owns deduplication; local owner holds unresolved | Key plus downstream check is justified redundancy | Conditional on retries or queues |
| Synchronous path plus measurement | Adds no state | Unchanged | Unchanged | Selected baseline |
| Concurrent calls | Addresses latency if independent | Partial completion needs an owner | No new rule authority identified | Conditional on F-19 |
| One queue for deferrable work | Needs a deferral requirement | Owner not yet named | Must not copy completion status | Conditional trial |

Declining the design needs no new record. A record or key adds work to the old path, so a slow or saturated writer can stop effects on the rollback target.

### Challenges and rulings

| Challenge | Ruling | Effect |
| --- | --- | --- |
| Drop the 798.5/s threshold derived from 140 ms | Accepted | Only the zero-service-time bound remains |
| Record does not remove uncertainty; no claim | Accepted | F-15 added |
| Record write cost could defeat proposal | Accepted | F-16 added as assumed model |
| Record on both paths changes rollback target | Accepted | F-05 history |
| P0 not established for F-01, F-03 | Accepted | Both P1; Curlytron accepts |
| Only in-budget stages need burst rate | Accepted | F-01 revised |
| No second record store | Accepted | Rejected as remedy |
| Outbox cheaper only for deferrable work, if measured | Accepted | F-08 revised |
| Queue telemetry unneeded for today's decision | Revised | Unneeded to decline; blocks adoption |
| Load test needs isolation, stubs, abort threshold | Accepted | G-LOAD precondition |
| Concurrency and synchronous overload gaps | Accepted | F-19 added; F-01 test covers current path |
| Invariant needs owned, age-bounded unknown outcome | Accepted | F-03 revised |
| Writer ceiling depends on measurement point; other limits | Accepted | F-02 revised |
| Lease takeover of stranded attempts | Revised | Expiry marks unknown; never authorizes resend |
| Downstream remains authority on effects | Accepted | Narrows earlier "one authority" wording |
| Age bound needs backlog limit and stop action | Accepted | Also: shed before first effect; deferral moves load |
| Stubs cannot prove capacity; count offered requests | Accepted | G-DOWN separate; W pass rule |
| 7,200 applies only to original form | Accepted | F-16 revised |

**Change to the recommendation:** the direction did not change. The proposed universal operation record was narrowed to a conditional, per-effect form.

## 5. Finding dispositions and coverage

All support values are Requirements-Reviewed except F-21, which is unknown. Reachability is Unknown unless marked N/A (not applicable). No remediation is implemented, and no risk is accepted.

| ID | Parent | Aliases | Adjudication | Reachability | Disposition and history |
| --- | --- | --- | --- | --- | --- |
| F-01 | - | L-1, CU-1, M-1 | Revised | Unknown | Action planned; P0 suggestion not adopted |
| F-02 | - | L-2, CU-3, M-2 | Revised | Unknown | Action planned; current-path stall restored |
| F-03 | - | L-3, CU-2, M-3 | Revised | Unknown | Action planned; unknown outcome added |
| F-04 | - | L-3 | Accepted | Unknown | Action planned; split from L-3 |
| F-05 | - | L-4, CU-2, M-3 | Revised | Unknown | Action planned; see note below |
| F-06 | - | L-5, CU-5, M-7 | Revised | N/A | Action planned; capacity split to F-17 |
| F-07 | - | L-6, CU-9, M-8 | Revised | Unknown | Action planned; see note below |
| F-08 | - | L-7, CU-4, M-4 | Revised | N/A | Action planned |
| F-09 | - | L-7, CU-3 | Accepted | Unknown | Action planned |
| F-10 | - | L-7, CU-8 | Accepted | N/A | Action planned |
| F-11 | - | L-8, CU-7, M-5 | Revised | Unknown | Action planned; basis now Inferred |
| F-12 | - | CU-6, M-6 | Revised | N/A | Action planned; blocks adoption, not declining |
| F-13 | - | M-9 | Accepted | Unknown | Deferred until event sourcing is reconsidered |
| F-14 | - | L-9, CU-10 | Accepted | Unknown | Action planned |
| F-15 | - | L-10, L-C2 | Revised | Unknown | Action planned; conditional on a record |
| F-16 | F-02 | CU-11, L-C3 | Revised | Unknown | Action planned |
| F-17 | - | M-10 | Accepted | Unknown | Action planned |
| F-18 | - | M-11 | Accepted | Unknown | Action planned; conditional on queues |
| F-19 | - | C-M2 | Accepted | Unknown | Action planned; conditional on concurrency |
| F-20 | - | L-11, M-12, CU-12 | Accepted | Unknown | Action planned; conditional on deduplication reliance |
| F-21 | Not recorded | Not recorded | Pending | Unknown | Unresolved; mechanism absent from record |

- **F-05 note:** the "old path cannot read new state" part applies only if new state is the sole authority. In-flight ambiguity remains either way. Keeping the old representation current also costs writer CPU (F-02).
- **F-07 note:** if callers need results, queues keep the dependency and add hops and correlation state. The contract change and false enqueue pass are Inferred; callers' needs are Assumed.
- **Priorities:** unchanged since registration. P2 for F-10 and F-13; P1 for the rest with a recorded priority.

**Coverage:** inspected `task.md`, with persona specifications and review references as instructions. No code, design, telemetry or external source was available or inspected. No searches over artifacts and no checks were executed. This is a focused review, not an exhaustive one.

## 6. Unresolved disagreements and remaining blind spots

- **Disagreements:** no persona recorded dissent from the adjudications in Phase 2. The synthesis rulings on Phase 2 challenges and F-20's merged wording had no further persona turn.
- **F-21 record gap:** the working log says an additional finding was added at synthesis without persona review. Its mechanism, priority and remedy are not in the record. It is not reconstructed, and no gate can be shown to cover it. The registry is therefore incomplete; recover or restate F-21 before relying on the finding list for adoption.
- **Unknowns:** the items in G-REQ and G-DOWN, writer cost, queue behaviour, current latency and error rate, and team load and experience.
- **Independence:** model families were not recorded. Shared assumptions among reviewers cannot be ruled out.
