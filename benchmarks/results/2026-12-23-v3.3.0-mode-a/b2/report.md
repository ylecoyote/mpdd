# Review: event sourcing and four queues to replace three synchronous calls

## 1. Executive verdict and scope

**Do not adopt event sourcing plus four durable queues now.** Keep the three calls synchronous, harden them, and measure them under the peak load.

Three reasons carry the decision:

1. **Nothing supplied says what problem the change solves**, or that event history must be the source of truth.
2. **Queues do not help much when the budget covers completed work.** Time spent waiting in a queue counts against the 250 ms. For the budget to hold during the 60-second burst, consumers would need nearly the full 800 requests/second anyway.
3. **The proposal adds cost where you have least room:** possibly the single database writer, the thirty-day rollback, and a six-person team with no added headcount.

This does not show that the proposed design would fail. It also does not show that the synchronous path is adequate; that path is unmeasured, and it needs a rule for requests that finish only partly.

If one effect may finish after the response, try one queue for that effect. That does not require event sourcing.

**Scope**

- **Artifact:** `task.md`, as supplied. There was no code, topology, business rule or measurement beyond it.
- **Breadth and stage:** focused review, adoption decision.
- **Evidence reached:** Requirements-Reviewed. Nothing was executed. The recommended path is Design Selected / Implementation Unverified.
- **Execution:** Mode A, with three isolated workers. The main session created them and relayed files; the orchestrator wrote every packet.
- **Personas:** Larrynator, Curlytron and Moebot, all received. Shempomatic was not activated, because the question is whether to adopt a named proposal.
- **Model mix:** the workers' models were not reported to the orchestrator. Treat them as sharing one model family. Their agreement comes from reading the same short input and is not verification.

## 2. Prioritized action plan

1. **Settle four questions with the product owner** (gates G1 to G3). What problem prompted this? Which effects must finish within 250 ms? Over what window is p99 measured? What should happen when only some effects succeed?
2. **Harden the synchronous path** as described in section 4.4, choosing Tier 1 or Tier 2 from the G3 answers.
3. **Measure it** under the burst and under faults (G4, G5).
4. **Reconsider only the piece the evidence supports:** one queue for a deferrable effect (G8), or event sourcing for a genuine history requirement (G9).

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 for adoption / 1A | Queue wait consumes the completed-work budget | Do not adopt; settle window and deadline scope | Inferred; Requirements-Reviewed; G2, G8 Proposed | High arithmetic, Medium applicability; consensus |
| F-06 / P1 / 1A | No problem is stated | Product owner names problem and evidence | Observed absence; G1 Proposed | High; Curlytron preferred P0 for adoption |
| F-07 / P1 / 1A | No requirement needs event history as authority | Keep current-state tables authoritative | Observed absence; G9 Proposed | High; consensus |
| F-16 / P1 / 1B | Partial success has no rule | Choose finish, compensate or accept; assign owner | Inferred; G3, G5 Proposed | High mechanism, Medium applicability; consensus |
| F-04 / P1 / 1A | Retrying an unclear outcome can repeat an effect | One stable operation ID per effect; receiver deduplicates | Inferred; G3, G5 Proposed | High; consensus |
| F-19 / P1 / 2 | "Not found" lookup may precede a late effect | Trust lookup only when "not found" is final | Inferred; G3, G5 Proposed | High; Curlytron and Moebot |
| F-08 / P1 / 1A | Synchronous path is plausible but unproven | Measure joint latency at peak | Inferred; G4 Proposed | High on gap; consensus |
| F-02 / P1 / 1A | Added writes may exhaust the single writer | Set ceiling; measure before adding writes | Inferred, placement Assumed; G6 Proposed | Medium; consensus |
| F-03 / P1 / 1A | Authoritative event log makes rollback costly | Define rollback; rehearse with work in flight | Inferred; G7 Proposed | High obligation, Medium extent; consensus |
| F-12 / P1 / 1A | Operating burden has no owner | Commit owners and time before production | Burden Inferred; G10 Proposed | Medium; consensus |

All 23 registry entries are listed in section 5.

## 3. Decision gates and first strike

### First strike

**Ask the product owner which of the three effects must finish within 250 ms, over what p99 window, and what problem prompted the proposal.** It needs no build, and it can settle most of the question. If all three effects are deadline-bound during bursts, queues have little to offer. If one is not, the one-queue option becomes worth testing.

### Gates

Every gate is **Proposed**; none has been run. Values marked *provisional* are test settings chosen for this report, not production targets.

**G1. Problem statement.** *Requirement.*
- Decision and claim: whether any change is warranted (F-06).
- Method: the product or service owner names the failure, latency breach or coupling problem, with evidence.
- Pass: a named problem that the proposal would plausibly fix.
- If it fails: stop. Do not adopt.

**G2. Meaning of the budget.** *Requirement.*
- Decision and claim: whether any queue can be justified (F-01, F-18).
- Method: the owner states which effects are inside the 250 ms, the p99 window, and how often bursts occur. For any effect allowed to finish later, the owner also states a maximum delay and how callers learn of success or failure.
- Pass: every effect is classified and the window is written down.
- If it fails: treat all three effects as deadline-bound for each burst, and do not add queues.

**G3. Outcome rule and downstream contracts.** *Requirement and artifact check.*
- Decision and claim: Tier 1 or Tier 2 for the synchronous path (F-04, F-16, F-19).
- Method: the owner chooses finish, compensate or accept for partial success. Engineers check each downstream's contract for deduplication by operation ID, how long it remembers IDs, and whether a "not found" lookup is final. They also check whether callers durably retry.
- Pass: every condition of the chosen tier in section 4.4 is documented for all three downstreams.
- If it fails: a downstream with neither deduplication nor final lookup cannot be retried automatically. Unclear outcomes there go to manual review, and a queue would not fix that.

**G4. Healthy burst.** *Empirical, cell B1.*
- Decision and claim: whether the synchronous path meets the budget (F-08, F-17).
- Pass: as defined for B1 below.
- If it fails: find the cause first. Slow independent calls point to concurrency (F-09). A slow deferrable downstream points to one queue. A saturated writer points to neither.

**G5. Faults.** *Empirical, cells B2 to B4 and F1 to F19.*
- Decision and claim: releasing the hardened path (F-04, F-08a, F-16, F-19).
- Pass: every cell meets its expected outcome.
- If it fails: do not release the retry or recovery behavior.

**G6. Writer headroom.** *Empirical, measured during B1.*
- Decision and claim: adding any new write, whether an operation record, outbox or event (F-02).
- Method: before the run, the database owner sets a CPU ceiling and a lock or log-flush latency limit. Run B1 with the new writes enabled, then again with recovery catch-up running.
- Pass: both limits hold in both runs. The limits are open decisions.
- If it fails: do not add the writes to this database.

**G7. Rollback.** *Requirement, then recovery rehearsal.*
- Decision and claim: production use of any new state or path (F-03).
- Method: the owner defines "thirty-day rollback". Then rehearse switching back with work in flight, using the identity check below.
- Pass: the old path runs on current data, uses the same operation IDs, and leaves no expected operation unaccounted for.
- If it fails: no production cutover.

**G8. One-queue candidate.** *Empirical, cells Q0 to Q5.* Only if G1 and G2 pass for a named effect.
- Decision and claim: adopting one outbox and one queue (F-11, F-13, F-14, F-15).
- Pass: every cell meets its expected outcome, B1 still passes for the remaining deadline-bound calls, and G6 passes with the outbox writes.
- If it fails: keep that effect synchronous.

**G9. History requirement.** *Requirement.* Needed only to reopen event sourcing.
- Decision and claim: whether an event log should be authoritative (F-05, F-07).
- Pass: a named requirement that an ordinary audit table cannot meet, plus a design that separates replay from sending effects.
- If it fails: event sourcing stays rejected.

**G10. Team capacity.** *Operational.*
- Decision and claim: production use of Tier 2, a queue, or event sourcing (F-12, F-13).
- Method: name a primary and a backup owner, allocate their time, set an effort ceiling in advance, and run a recovery drill.
- Pass: the drill is completed within the ceiling and no recovery or reconciliation step lacks an owner. The ceiling is an open decision.
- If it fails: status stays "Ownership proposed; operational feasibility unknown", and production use stays blocked.

### Shared identity check

The load generator records every operation ID before sending it. After the run, each expected ID must be classified as **completed**, **retained** (still pending or awaiting review, with an owner), or an **explained injected permanent loss**. Rejected requests are recorded as rejected, with no effect applied. No expected ID may be unaccounted for, and matching totals are not enough. Any unexpected ID is reported as a known minimum plus an unknown remainder.

### Burst cells (4 cells, 3 runs each, provisional)

Each run offers 800 requests/second for 60 seconds, which is 48,000 requests. Latency runs from the first attempt to confirmed completion of all deadline-bound effects.

| Cell | Condition | Expected outcome in every run |
| --- | --- | --- |
| B1 | All downstreams healthy | At least 47,520 of 48,000 offered requests complete within 250 ms. Rejected, timed-out and late requests count as misses |
| B2 | First downstream slow | Shared fault outcome |
| B3 | Second downstream slow | Shared fault outcome |
| B4 | Third downstream slow | Shared fault outcome |

- **B1** applies the p99 to each burst. That is provisional until G2 sets the window. Counting refusals as misses stops the system from passing by turning traffic away (F-17).
- **"Slow"** means every response from that downstream takes twice its per-call timeout (provisional).
- **Shared fault outcome for B2 to B4:** concurrency stays at or below its configured cap; excess requests are rejected before any effect starts; retries stay within their limit; and the identity check passes. The 250 ms limit does not apply to these cells.

### Fault cells (19 cells, 20 operations each, provisional)

F1 is the control. F2 to F19 are the cross-product of three downstreams and six faults. A cell passes only if all 20 operations meet the outcome.

| Fault | Downstream 1 | Downstream 2 | Downstream 3 | Expected outcome |
| --- | --- | --- | --- | --- |
| None (control) | F1 | F1 | F1 | All three effects applied once; result `complete` |
| Temporary rejection, no effect applied | F2 | F3 | F4 | Retried with the same ID; ends `complete`; each effect applied once |
| Effect applied, response lost | F5 | F6 | F7 | Reported as unresolved, not failed; ends `complete`; effect applied once |
| Handler crashes after the effect is applied | F8 | F9 | F10 | Caller retry (Tier 1) or worker (Tier 2) ends it `complete`; each effect applied once |
| Permanent rejection | F11 | F12 | F13 | Follows the G3 rule; never reported as `complete` unless G3 accepts partial results |
| Original call applies late, after a retry starts | F14 | F15 | F16 | Effect applied once |
| Caller sends the same request twice at once | F17 | F18 | F19 | The duplicate overlaps at this downstream; effect applied once |

Every cell must also pass the identity check. If a downstream cannot deduplicate, its F5 to F10 and F14 to F19 cells instead expect no automatic resend and an entry for manual review.

### Queue cells (6 cells, 20 operations each, provisional)

A cell passes only if all 20 operations meet the outcome and the identity check passes.

| Cell | Condition | Expected outcome |
| --- | --- | --- |
| Q0 | No fault (control) | Effect applied once within the G2 delay |
| Q1 | Message delivered twice | Effect applied once |
| Q2 | Consumer crashes after the effect, before acknowledging | Redelivered; effect applied once |
| Q3 | Relay crashes after the state commit, before publishing | Published after restart; effect applied once |
| Q4 | Downstream unavailable, then restored | Backlog stays within a set limit; work completes within the agreed recovery deadline |
| Q5 | Message can never be processed | Moved aside at the attempt limit, owner alerted, later messages continue |

The Q4 backlog limit and recovery deadline are open decisions.

### Later hardening

None is proposed. Every open item above blocks some decision, so none belongs here.

## 4. Evidence, mechanisms and adjudications

### 4.1 Why queues do not absorb this burst (F-01)

**Observed inputs:** 800 requests/second for 60 seconds, a completed-work p99 of 250 ms, and no queue benchmarks.

**Inferred mechanism.** Assume one first-in, first-out queue that is empty when the burst starts, with constant arrivals of 800/s and a constant completion rate *C* below 800/s. The last request then waits 60 × (800 − *C*) / *C* seconds.

- If the whole 250 ms is spent waiting, *C* must be at least 48,000 / 60.25 ≈ 796.7/s.
- If 140 ms is reserved for the three calls, 110 ms remains, and *C* must be at least 48,000 / 60.11 ≈ 798.5/s.
- If *C* were only 400/s (an illustration), 24,000 requests would queue and the last would wait 60 seconds. The backlog would take about 86 more seconds to clear at 120/s arrivals.

**Limits**

- The p99 window can reverse the practical result. If there is one burst a day, it is 48,000 of 10,368,000 requests, or 0.46%. The whole burst could then be late without breaching a daily p99. Below about 11.1 hours of traffic at 120/s, one burst is more than 1%.
- The same capacity need applies to the synchronous path (Curlytron). F-01 removes a claimed benefit of queues; it is not evidence for the current design.

**Adjudication:** Revised. The P0 is the missing capacity evidence against a hard budget, not a proven breach.

### 4.2 Why event sourcing is rejected for now (F-02, F-03, F-05, F-07)

- **No stated need.** No requirement mentions audit history, past-state queries or rebuilding state. Rollback needs recoverable state, which is not the same thing.
- **Rollback becomes harder.** If the event log is the authority, returning to the old design needs current data in the old form throughout the thirty days, plus a decision for each message in flight. At 120/s, thirty days is 311,040,000 requests. This assumes the phrase means "able to switch back for thirty days", which G7 must confirm.
- **Two versions of the same facts.** The log and the old-format tables would both describe current business state, with the mapping rules kept in more than one place. Keeping state tables authoritative leaves one owner.
- **Replay can resend effects** unless rebuilding state is separated from calling downstreams.
- **Writer load.** If the 70% CPU is measured at the 800/s peak, all of it is request work, and it scales linearly, then 100% is reached at 100 / 70 ≈ 1.43 times the current work per request. Fixed background load would raise that multiple; lock or I/O limits could bind earlier. A separate event store avoids this load but adds a second durable system for the same team.

**Adjudication:** Curlytron first argued that rollback removes most of the reason for event sourcing. Larrynator and Moebot challenged that, and the challenge was Accepted. Rollback raises the cost; the absent requirement is what decides it.

### 4.3 What is known about the synchronous path (F-08, F-08a, F-09)

The three downstream p99s add up to 140 ms, leaving 110 ms. **This is planning arithmetic, not an end-to-end p99.** Without assuming independence, it guarantees only that all three calls stay within their own p99s for at least 97% of requests. The input also does not say whether those figures were measured at 800/s.

One slow downstream can tie up request capacity while retries add load. Letting requests wait at a concurrency cap would recreate the queue problem inside the process.

Running independent calls at the same time would lower the nominal figure from 140 ms to 60 ms. It also raises simultaneous load downstream and creates more ways to finish partly. It is deferred until G4 shows a need. It then also requires that the calls be independent and that each effect be acceptable if another fails.

### 4.4 The recommended path: who owns an unfinished request (F-04, F-16, F-19)

The workers debated one issue in depth. All three had recommended staying synchronous, but none had said who finishes a request if the handler crashes after the first effect. A crashed handler cannot own the outcome. Each worker accepted this, and they converged on two tiers.

**Rules for both tiers**

- Derive each operation ID from a stable request ID plus the call name, and reuse it on every retry.
- Make the calls in a fixed order, with per-call timeouts inside a 250 ms limit for each attempt.
- Cap concurrency for each downstream. Reject excess requests before any effect starts.
- Once an effect may have started, report `unresolved`, never `failed`.
- Time spent on retries still counts against the budget when measuring B1.

**Tier 1: no new stored state.** The caller owns the request until all three effects are confirmed. It keeps the request ID and retries within a limit that ends before the downstreams forget their IDs. At the limit, it escalates to a named owner. This is enough only if all of these hold:

- callers durably keep and retry requests;
- every downstream deduplicates by operation ID, including attempts that overlap;
- finishing forward is acceptable, so no permanent rejection can follow an applied effect.

**Tier 2: one operation record and one recovery worker.** Use this when Tier 1's conditions do not hold but downstreams can deduplicate or give a final lookup.

1. The handler commits a `pending` record before the first effect. If that commit fails, it rejects the request.
2. After all three effects are confirmed, it marks the record `complete`.
3. A rate-limited worker claims overdue `pending` records and repeats effects with the same IDs. It marks each one `complete` or `compensated`, or `needs-review` at an attempt or age limit. A compensating action needs its own operation ID.
4. A named engineer owns `needs-review`.

Attempt, age and rate limits are open decisions. The request service owns the record, which is the only authority on the operation's outcome. Each downstream remains the authority on its own effect.

**Costs of Tier 2.** One insert and one update per request is 1,600 writes/second at peak, so G6 applies. The insert can share an existing transaction, which saves a commit but not a row write. Tier 2 also adds a worker and a review duty, so G10 applies. For rollback, the old path must use the same IDs first, and the worker must keep running until no record is `pending`.

**When neither tier is enough.** If a downstream offers neither deduplication nor a final lookup, no local record or queue can settle an unclear outcome automatically.

**Lookup alone can mislead (F-19).** It may say "not found" while the original call is still running. A retry then applies the effect twice. Curlytron and Moebot raised this separately in the same round.

### 4.5 The conditional alternative: one queue (F-11, F-15, F-18)

If G2 confirms that a named effect may finish later, move only that effect:

- Commit the state change and one outbox row together. Otherwise a crash between the two loses work or announces work that never happened.
- One relay publishes to one queue. One consumer applies the effect by operation ID, with an attempt limit and an owned place for failed messages.
- Tell callers `accepted`, `completed` and `failed` as separate results.
- Alert on the age of the oldest message, and also match every committed operation to an outcome. Age alone cannot see work that was never published.
- For rollback, both paths must share operation IDs, and in-flight messages must be drained or reconciled.

Current-state tables stay authoritative. This still adds writes and an operating duty, so G6 and G10 apply. It should not be started merely as a step toward event sourcing.

### 4.6 Other decisive challenges

| Challenge | Outcome | Effect |
| --- | --- | --- |
| Moebot: Larrynator's queue test applied 250 ms during an outage | Accepted | Healthy and fault cells now have separate outcomes |
| Moebot, Curlytron: a healthy burst does not prove the synchronous path | Accepted | Fault cells added to G5 |
| Moebot: writer CPU was measured with no limit | Accepted | G6 requires a limit set beforehand |
| Larrynator: refusing traffic could make p99 look good | Accepted | Refusals count as misses in B1 |
| Larrynator: hold every permit before the first effect | Revised | Applies only if calls run concurrently |
| Curlytron: most of the operating burden belongs to the full bundle | Accepted | Smaller options are assessed on their own burden |
| Moebot: lower F-03, F-04, F-12 and F-13 from P0 to P1 | Revised | P1 for this decision, but still blocking production gates |

## 5. Finding dispositions and coverage

Every finding is Requirements-Reviewed. "Action planned" means recommended, not done. Aliases show who raised each one: L is Larrynator, C is Curlytron, M is Moebot.

| ID | Aliases | Round | Finding | Basis | Confidence | Reachability | Priority | Adjudication; disposition |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | L1, C1, M1 | 1A | Queue wait counts against the completed-work budget | Inferred | High arithmetic; Medium applicability | Unknown | P0 for adoption | Revised; Action planned |
| F-02 | L2, C4, M2 | 1A | Added writes may exhaust the single writer | Inferred; placement Assumed | Medium | Unknown | P1 | Accepted; Action planned |
| F-03 | L3, C2, M3 | 1A | Authoritative event log makes thirty-day rollback costly | Inferred; meaning Assumed | High obligation; Medium extent | Unknown | P1, production gate | Revised; Action planned |
| F-04 | L8, C3, M3 | 1A | Retry after an unclear outcome can repeat an effect, on either path | Inferred | High | Unknown | P1, production gate | Accepted; Action planned |
| F-05 | C5, M3 | 1A | Event replay can resend effects | Inferred | High mechanism | Unknown | P1 if event sourcing proceeds | Accepted; Deferred, G9 |
| F-06 | C8, M6, L4 | 1A | No problem is stated | Observed absence | High | Not applicable | P1, adoption gate | Accepted; Action planned |
| F-07 | L4, C2, Moebot text | 1A | No requirement needs event history as authority | Observed absence | High | Not applicable | P1 | Accepted; Action planned |
| F-08 | L5, C1, C9, M8 | 1A | Synchronous path is plausible but unproven | Inferred; gaps Observed | High on gap | Unknown | P1 | Accepted; Action planned |
| F-08a | M8 | 1B | Slow dependency holds capacity while retries add load | Inferred | Medium | Unknown | P1 | Accepted; Action planned |
| F-09 | L6, C3, Moebot text | 1A | Concurrent calls cut nominal latency but add load and failure states | Inferred; independence Assumed | Medium | Unknown | P2 | Revised; Deferred until G4 shows need |
| F-10 | L7, L10, C6, M7 | 1A | Parent: unexplained fourth queue, serial waits, shared broker | Mixed | Mixed | Mixed | See children | Revised, split; Action planned |
| F-10a | L10, C6, M7 | 1B | Fourth queue has no stated purpose | Observed absence | High | Not applicable | P2 | Accepted; Action planned, ask with G1 |
| F-10b | L7, C6, M7 | 1B | Serial queue waits share the remaining budget | Inferred; topology Assumed | Medium | Unknown | P1 if serial | Accepted; Deferred, no topology |
| F-10c | M7 | 1B | Queues on one broker share its outage | Inferred; topology Assumed | Medium | Unknown | P1 if queues proceed | Accepted; Deferred, no topology |
| F-11 | L9 | 1A | State change and publish can separate in a crash | Inferred | High | Any non-atomic handoff | P1 | Accepted; Action planned, Q3 |
| F-12 | L11, C7, M4 | 1A | Operating burden has no owner or added headcount | Constraint Observed; burden Inferred | Medium | Unknown | P1, production gate | Revised; Action planned |
| F-13 | M5, L11 | 1A | Stuck or late work is invisible without telemetry | Gap Observed; effect Inferred | High | Once queues exist | P1, production gate | Revised; Action planned |
| F-14 | M9 | 1A | Ordering, unprocessable messages and hot keys are unaddressed | Inferred | Medium | Unknown | P1 if order is required, otherwise P2; unprocessable messages P1 | Revised; Deferred, G8 |
| F-15 | C3, Larrynator and Moebot text | 1A | One deferrable effect could use one outbox and one queue | Inferred; deferrability Assumed | Medium | Unknown | P1 | Revised; Action planned, conditional |
| F-16 | L12, C10, M10 | 1B | Partial success has no rule | Inferred; external effects Assumed | High mechanism; Medium applicability | Unknown | P1 | Accepted; Action planned |
| F-17 | L13 | 1B | Refused traffic can hide a latency failure | Inferred | High | Once requests can be refused | P1 | Accepted; Action planned |
| F-18 | M11 | 1B | "Accepted" can be mistaken for "done" | Inferred; early response Assumed | High mechanism | Only if an effect is deferred | P1 before F-15 | Accepted; Action planned |
| F-19 | C11, M12 | 2 | Lookup can miss an effect that applies late | Inferred | High | Unknown | P1 | Accepted; Action planned |

**Coverage:** the review covered every line of `task.md`. It excluded code, topology, vendor choice, cost and external sources, none of which were supplied or permitted. The orchestrator recomputed the decisive arithmetic; no other check was run.

**Phases:** 1A, 1B, 2 and synthesis ran, with nine worker turns and no failures. Phase 1C did not apply without Shempomatic. Iteration 3 had no trigger: the locked issue converged with a concrete mechanism, and the consolidated gates are in section 3. The full trail is in `trace.md`.

## 6. Unresolved disagreements and remaining blind spots

**Disagreements:** none remains on the verdict. On priority, Curlytron accepted P0 for F-06 as a condition of adopting, and Moebot lowered it to P1. This report uses P1, because a missing problem statement supports the advice not to adopt.

**Unknowns that could change the advice**

- the problem behind the proposal, the p99 window, and which effects may finish late (G1, G2);
- whether callers retry and downstreams deduplicate, which decides between Tier 1 and Tier 2 (G3);
- what "thirty-day rollback" covers (G7);
- what the 70% writer CPU is made of, and where any event store would live (G6);
- the team's queue experience and current on-call load (G10).

**Shared limits:** all three workers read the same short document and probably share a model family, so a blind spot common to them would not show up as disagreement.
