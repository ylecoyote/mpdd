# Packet: Iteration 2 (materiality lock), Moebot

You continue as Moebot. Same read limits and evidence rules.

## Context check

You need: your 1A and 1B replies, both peers' 1A replies (all in w/moebot/: reply-1A.md, reply-1B.md, packet-1B.md), and the material below. If any of it is no longer in your context, reread those files first. Both peers' 1B replies are reproduced verbatim at the end.

## Materiality Lock

**Lock 1 (F-04 with F-16): who owns the outcome of a request whose three effects end partly complete or unknown?** The retained synchronous path is the common recommendation, and no contribution yet shows how it reaches a defined end state after partial success, a lost response, or a handler crash. The open question is whether hardened synchronous calls are enough, under what conditions, or whether a durable operation record with a recovery actor is needed, and what that does to F-02, F-12 and the thirty-day rollback.

No second issue is locked. The adoption advice has converged, and F-01, F-06 and the window question need answers from the team, not more debate.

## Task

1. Give one or two focused bullets on the lock, per your specification's Iteration 2 entry. Critique **Curlytron**'s position on it, and address second-order effects that the proposed fixes themselves introduce.
2. State the smallest mechanism you would accept, with actor, state transitions, limits, owner and failure response, and the condition under which it stops being sufficient. Apply the Remediation Principle Check where the mechanism adds state or a new responsibility.
3. If you think an adjudication below is wrong, say which (A-number) and why. Report any late material finding with your next alias.

If you now agree with a peer, say so and stop there. Target 300 words or fewer.

Write the reply to w/moebot/reply-2.md.

### Adjudications of 1B challenges

| Ref | Challenge | Ruling | Reason and effect |
| --- | --- | --- | --- |
| A1 | L, C: record F-01 as P0 for the adoption decision. M: narrow it to missing capacity evidence | Accepted | A hard budget has no capacity evidence. F-01 is P0 as an unresolved adoption gate. It is not a finding that queues would breach the budget |
| A2 | L, C: F-01 must state its p99-window dependency | Accepted | All three 1A contributions show the window can reverse pass or fail. Window, burst frequency and deadline-bound effects are open decisions |
| A3 | C on M1: the near-800/s capacity need applies to the synchronous path too | Accepted | F-01 removes a claimed queue benefit; it says nothing in favour of synchronous capacity. F-08 stays open |
| A4 | L, M on C2: "removes most of the reason for event sourcing" is overstated | Accepted | Rejection of event sourcing rests on F-07 (no stated need) plus F-03 (cost). C2's distinction between authoritative log and derived history is kept |
| A5 | L on C2: transactional dual write trades projection lag for peak writer load | Accepted | F-03 linked to F-02 |
| A6 | L on C3: caps with concurrent dispatch can refuse at B after A has started | Accepted | Permits for all calls must be held before any effect is dispatched, or partial completion is explicitly allowed |
| A7 | L on C3: resolving "unknown" after a crash needs a pre-call durable intent and a recovery actor | Accepted in part; remainder locked | Correct for handler-crash recovery. C's reply that derived operation IDs need no write covers deduplicated retry, not crash discovery. The choice goes to the lock |
| A8 | L, M on F-09: concurrency widens partial-failure states, and needs effects acceptable if a sibling fails | Accepted | F-09 is P2 and conditional on measured need, independence and an F-16 rule |
| A9 | M on L's G4: healthy and fault cells need different outcomes | Accepted | 250 ms applies to healthy burst cells; fault cells use recovery outcomes with an open recovery deadline |
| A10 | M on L's G2 and G4: writer CPU has no pass limit | Accepted | Owner sets the ceiling before the run; open decision |
| A11 | M, C on L's G2: a healthy burst does not show synchronous adequacy | Accepted | Slow, failed and lost-response cells added |
| A12 | M on the one-queue rollback: disabling the route is insufficient without shared identity | Accepted | Shared operation identity or outcome lookup is a precondition of F-15 |
| A13 | C on M's step 2: behaviour at the cap is undefined | Accepted | Reject before any effect and count rejections; see F-17 |
| A14 | C on M3: rollback burden is narrower if state tables stay authoritative | Accepted; M conceded | F-03 applies to an authoritative log. In-flight work and identity remain for one queue |
| A15 | C on M5: oldest-message age cannot see unpublished or wrongly acknowledged work | Accepted | F-13 control revised to add identity reconciliation with an owner |
| A16 | C on M9: ordering matters only if required | Accepted | F-14 revised: poison handling for any queue; ordering and hot keys only if ordering is required |
| A17 | C on M4: the listed burden belongs to the bundle | Accepted | F-12 applies in full to the bundle; the one-queue burden is assessed separately |
| A18 | M: F-03, F-04, F-12, F-13 to P1. L, C: P0 for production | Revised | P1 for the present decision, since the current path of keeping the calls is not blocked by them. Each remains a blocking production gate for the design it applies to |
| A19 | M: F-06 to P1. C: P0 for a decision to adopt | Revised | P1, and an adoption gate. A missing problem statement supports not adopting; it does not block that advice |
| A20 | L, C, M: F-10 over-merged | Accepted | Split into F-10a, F-10b, F-10c. F-10 keeps its original meaning as parent |
| A21 | M: F-08 dropped a mechanism from M8 | Accepted | F-08a registered |
| A22 | M on L2: "could plausibly double" has no anchor | Accepted | Labelled Assumed; the conditional bound stands |
| A23 | L: F-04 must not imply the incumbent is safe | Accepted | F-04 explicitly covers any retrying synchronous path |

Convergence on "do not adopt now" is three workers reading one short input. It is not verification.

### Registry after 1B

All rows: support Requirements-Reviewed. Original 1A mechanisms are unchanged in the 1A registry; the text below adds 1B updates.

| id | parent_id | originating_round | mechanism (with 1B update) | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | none | 1A (L1, C1, M1) | Queue wait counts against the completed-work deadline, so delaying burst work conflicts with 250 ms. Update: depends on p99 window, burst frequency and which effects are deadline-bound | Inferred from Observed inputs | High arithmetic; Medium applicability | Unknown | P0, adoption gate | Revised; Action planned |
| F-02 | none | 1A (L2, C4, M2) | Added event, projection, outbox or deduplication writes may exhaust the single writer. Update: includes catch-up and rebuild load | Inferred; placement and linearity Assumed | Medium | Unknown | P1 | Accepted; Action planned |
| F-03 | none | 1A (L3, C2, M3 part) | An authoritative event log makes 30-day return to the old design need usable old-format state plus in-flight disposition. Update: does not apply in full if state tables stay authoritative | Inferred; rollback reading Assumed | High obligation; Medium extent | Unknown | P1, production gate | Revised; Action planned |
| F-04 | none | 1A (L8, C3 part, M3 part) | Retry or redelivery after an ambiguous outcome repeats an effect unless identity is honoured or outcome can be looked up; synchronous and queued | Inferred | High | Unknown | P1, production gate | Accepted; Unresolved (locked) |
| F-05 | none | 1A (C5, M3 part) | Event replay re-sends effects unless separated from dispatch | Inferred | High mechanism | Unknown | P1 if event sourcing proceeds | Accepted; Deferred |
| F-06 | none | 1A (C8, M6, L4 part) | No problem is stated, so benefit cannot be weighed | Observed absence | High | Not applicable | P1, adoption gate | Accepted; Action planned |
| F-07 | none | 1A (L4 part, C2 part, M text) | No stated requirement needs event history as source of truth | Observed absence | High | Not applicable | P1 | Accepted; Action planned |
| F-08 | none | 1A (L5, C1 part, C9, M8 part) | Synchronous path plausible but unproven | Inferred plus Observed absence | High on gap | Unknown | P1 | Accepted; Action planned |
| F-08a | F-08 | 1B (M8 part) | A slow dependency holds request resources while retries amplify load; waiting at a concurrency cap forms an in-process queue | Inferred | Medium | Unknown | P1 | Accepted; Action planned |
| F-09 | none | 1A (L6, C3 part, M step 3) | Concurrency lowers the nominal allowance from 140 to 60 ms but raises simultaneous demand. Update: also widens partial-failure states | Inferred; independence Assumed | Medium | Unknown | P2 | Revised; Deferred |
| F-10 | none | 1A (L7, L10, C6, M7) | Fourth queue unexplained; serial waits; shared broker outage | Mixed, see children | Mixed | Mixed | see children | Revised (split); Action planned |
| F-10a | F-10 | 1B (L10, C6 part, M7 part) | Fourth queue has no stated purpose | Observed absence | High | Not applicable | P2 | Accepted; Action planned |
| F-10b | F-10 | 1B (L7, C6 part, M7 part) | Serial queue waits share the latency remainder | Inferred; topology Assumed | Medium | Unknown | P1 if serial on the deadline path | Accepted; Deferred |
| F-10c | F-10 | 1B (M7 part) | Queues on one broker share its outage | Inferred; topology Assumed | Medium | Unknown | P1 if queues proceed | Accepted; Deferred |
| F-11 | none | 1A (L9) | State change and publish are separate commits unless joined | Inferred | High | Any non-atomic handoff | P1 | Accepted; Action planned |
| F-12 | none | 1A (L11, C7, M4) | Operating burden with no added headcount or owner. Update: full list applies to the bundle | constraint Observed; burden Inferred | Medium | Unknown | P1, production gate | Revised; Action planned |
| F-13 | none | 1A (M5, L11 part) | Stuck or late work invisible without telemetry. Update: queue age misses unpublished or wrongly acknowledged work | gap Observed; consequence Inferred | High | Once queues exist | P1, production gate | Revised; Action planned |
| F-14 | none | 1A (M9) | Ordering, poison messages, hot keys. Update: poison handling for any queue; ordering and hot keys only if order is required | Inferred | Medium | Unknown | P1 if order is required, otherwise P2; poison handling P1 | Revised; Deferred |
| F-15 | none | 1A (C3, L and M text) | One deferrable effect could move through one outbox and one queue. Update: needs shared identity across both paths | Inferred; deferrability Assumed | Medium | Unknown | P1 | Revised; Action planned |
| F-16 | none | 1B (L12, C10, M10) | Some of the three effects succeed and others do not, and no rule says finish, compensate or accept | Inferred; external effects Assumed | High mechanism; Medium applicability | Unknown | P1 | Accepted; Unresolved (locked) |
| F-17 | none | 1B (L13; C challenge to M8) | Shed or timed-out requests left out of p99 let a system pass by refusing traffic | Inferred | High | Once admission control exists | P1, gate definition | Accepted; Action planned |
| F-18 | none | 1B (M11) | An early response can be read as completion though deferred work may later fail | Inferred; early response Assumed | High mechanism | Only if an effect is deferred | P1, precondition of F-15 | Accepted; Action planned |

================ BEGIN Larrynator 1B, verbatim ================

# Larrynator: Iteration 1B (informed cross-critique)

Support remains Requirements-Reviewed. Nothing was executed. My advice is unchanged: do not adopt now. The challenges below mostly concern the synchronous alternative, which all three of us recommend and which has been examined less than the proposal.

## Challenges to Curlytron

1. **C3, bounded failure (F-08, F-09): the admission rule does not hold as written.** With separate per-dependency caps and concurrent calls, a request can start effect A and then be refused at B, which violates "reject before any effect begins". **Change:** acquire all required permits before dispatching any effect, or state that partial completion is allowed and who resolves it.

2. **C3, "unknown" outcomes (F-04): this is a recovery subsystem, not a local guard.** Resolving by lookup after a handler crash needs an intent recorded durably before the call, plus something other than that handler to find and settle it. **Change:** qualify "without new infrastructure". Name the recovery owner and count the writes under F-02. If the team accepts manual reconciliation instead, say so.

3. **C3, concurrency (F-09): the latency gain has an unstated cost in failure states.** Treat each effect as not started, done or unknown. Serial calls that stop at the first unknown can end in 7 states (0 to 3 done, or unknown at call 1, 2 or 3); concurrent calls can end in up to 3^3 = 27. **Change:** make concurrency conditional on measured need as well as independence, and keep F-09 at P2 until the serial path is shown to miss 250 ms.

4. **C2 (F-03, F-07): the headline overstates the inference.** Rollback raises the cost of an authoritative log; it does not remove a reason to have one. The absence of any history requirement (F-07) is what defeats event sourcing here. **Change:** reword to "rollback removes much of the simplification event sourcing might offer", and rest the rejection on F-07 plus cost.

5. **C2, option 2 (F-02, F-03): projection lag is a design choice.** If the log and old tables share a database, writing both in one transaction removes lag but puts the full extra write cost on the writer at peak. **Change:** link F-03 to F-02, because on a shared writer reducing rollback lag consumes the scarce headroom.

I have no material challenge to C1, C4, C5, C6, C7, C8 or C9. C1's requirement of about 798.5/s and my 796.6/s differ because C1 allows 110 ms of wait and I allowed the full 250 ms. They support the same conclusion.

## Concessions and revisions to my own findings

- **L5 (F-08), revised:** C9 is right that the downstream p99s may not have been measured at 800/s. My "nominal feasibility" therefore holds only if those figures apply under burst load.
- **L6 (F-09), revised:** C3 and Moebot both note that concurrency raises simultaneous downstream demand. I omitted that cost and accept it.
- **L3 (F-03), revised:** C2's option 1 is a useful distinction I did not draw. Keeping state tables authoritative avoids most of this burden, but the result is an audit log, not event sourcing.
- **L3 and L8 (F-03, F-04), priority revised:** I accept Moebot's P0 **for production acceptance of the proposal**. Thirty-day rollback is a stated hard constraint, and no design shows how it is met. For the present decision, P1 stands: these raise cost and risk but are not what decides it.

## Moebot

No material error found. M1's 0.46% and 40,000 s figures are correct under its stated assumptions.

One qualification on M3 (F-04): the duplicate-effect obligation also applies to the retained synchronous path if it retries. The registry should not let P0 "for production adoption" imply that the incumbent is already safe.

## Registry corrections

- **F-01, priority:** record P0 for the adoption decision. C1's own text says it blocks adoption if the budget applies during bursts to all three effects, so the P1 label is a difference in scope, not in substance. The condition remains unconfirmed and should stay visible.
- **F-01, missing dependency:** all three workers found that the p99 window can reverse the practical result, but the mechanism text omits it. Add: "applicability depends on the p99 window, burst frequency and which effects are deadline-bound."
- **F-10, over-merged:** it combines three separate mechanisms. Suggested split: F-10a, fourth queue has no stated purpose (P2); F-10b, serial waits consume the shared latency remainder (P1); F-10c, a shared broker is a common failure domain (P1). Each needs a different check.

## New findings

| Alias | Finding | Basis and anchor | Confidence | Reachability | Priority |
| --- | --- | --- | --- | --- | --- |
| L12 | **Partial completion has no stated rule.** If one or two of three external effects succeed, nothing says whether to finish forward, compensate or accept the result. Per-effect idempotency (F-04) prevents repeats; it does not decide the outcome of the set. This affects synchronous, concurrent and queued designs. | Observed absence; consequence Inferred, task.md:3, 14 | High on the gap | Current handling unknown | P1 |
| L13 | **Load shedding could make the latency gate pass vacuously.** Bounded paths reject work at the cap. If rejected or timed-out requests are left out of the p99, a system can meet 250 ms by refusing traffic. No acceptable rejection rate is stated. | Inferred, task.md:8-9 | High on mechanism | Applies once admission control exists | P1; fix in the gate definition |

For L13, the burst measurement should report accepted, rejected, timed-out and completed counts that reconcile to 48,000 offered requests. The rejection limit is an open product decision. This also corrects my own G2 and G4, which did not state it.

## Need for deeper debate

One issue merits it: F-04 together with L12, meaning who owns ambiguous and partial outcomes on the recommended synchronous path. The adoption advice itself has converged and does not depend on the answer.

================ END Larrynator 1B ================

================ BEGIN Curlytron 1B, verbatim ================

# Curlytron: Iteration 1B (informed cross-critique)

Evidence state is unchanged: Requirements-Reviewed, implementation unverified, nothing executed. All three workers read the same `task.md`, so our agreement on "do not adopt" is not corroboration.

## Challenges to Moebot

- **M1 / F-01, revise the scope.** The need for about 800/s of capacity applies equally to the synchronous path: a synchronous service below that rate must also wait or reject. F-01 therefore removes a claimed queue benefit; it does not show that the synchronous path copes. *Change:* add this to F-01 and keep incumbent adequacy open in F-08.
- **M8 and selection step 2 / F-08, recommendation incomplete.** "Cap concurrency" does not say what happens at the cap. If excess requests wait in process, the design recreates the M1 queue without durability. *Change:* reject excess before any effect starts, count rejections separately in the burst test, and leave the acceptable rejection rate as an open decision, so that shedding cannot make the p99 look healthy.
- **M3 rollback part / F-03, narrow the P0.** Reverse projection or dual maintenance is needed only if events become authoritative, and Moebot's own fallback avoids that. *Change:* keep P0 for production adoption of authoritative event sourcing. For one outbox and one queue, the obligation shrinks to disposing of identified in-flight work, plus operation IDs that both old and new code honour.
- **M5 and the fallback's "age alerting" / F-13, control insufficient.** Oldest-message age sees work that is in the queue; it cannot see work that was never published or was wrongly acknowledged. *Change:* also reconcile each committed operation ID to completed, pending or failed, with a named owner. My C3 relied on the same age alert, so this corrects me too.
- **M9 / F-14, make it conditional.** The stall requires ordered delivery, which no requirement states. If the deferred effect is order-independent, ordering drops out; if it is not, a per-entity version check at the receiver can reject stale updates only where the latest state supersedes earlier ones. *Change:* keep P1 if ordering is confirmed, otherwise P2 for ordering and hot keys. Poison-message handling remains required for any queue.
- **M4 / F-12, attach the gate to the chosen design.** The listed burden belongs mostly to the full bundle; one queue has no projection rebuild or event-schema duty. *Change:* keep P0 for production adoption of the bundle, and assess the one-queue burden separately rather than inheriting that list.

I have no material challenge to M2, M6 or M7. M2's arithmetic is correct under its stated assumptions (100/70 = 1.43; 85/70 = 1.21).

## Concessions and revisions to my own findings

- **C1 / F-01:** I accept P0 **for adoption**, as an unresolved gate, not as a proven defect. Larrynator's use of t = 59.4 s is the more exact per-burst p99 treatment; mine bounded the last arrival. With my 110 ms allowance it gives 800 x 59.4 / 59.51 = 798.5/s, so the conclusion does not move.
- **C8 / F-06:** I accept Moebot's P0, scoped to a decision **to adopt**. Advice not to adopt on present evidence does not have to wait for the answer.
- **C3 / F-04, F-02:** I said durable effect records cost writes. A narrower option is available: derive each operation ID from a stable request ID plus the call name, which needs no new database write. It works only if callers reuse the request ID on retry and the downstream deduplicates or offers lookup for long enough. Otherwise a durable record is needed and F-02 applies to the synchronous path as well.
- **C3 / F-09:** I accept Larrynator's P2 until the synchronous path is shown to miss its budget. C10 below adds a reason not to parallelize by default.

## Material point on Larrynator

- **L gate G2 / F-08:** Passing 250 ms at 800/s supports staying synchronous for healthy-path latency only. *Change:* add cells in which each downstream, one at a time, is slow, rejects, or times out after applying its effect. Check the final outcome by operation ID. Moebot's measurement step has the same gap.

## New finding

**C10: The three calls can partly complete, and no rule says what happens next.**

- **Anchor:** three synchronous calls (`task.md:3`); exactly-once external effects unavailable (`task.md:14`).
- **Mechanism:** Call 1 applies its effect, then call 2 fails or the deadline expires. The request is neither complete nor cleanly failed. Issuing calls concurrently widens this, because sibling effects may already have been applied when one fails. Queues spread the same gap over time and do not close it.
- **Consequence:** Deduplication makes a retry safe but does not ensure that anyone retries. All three 1A defaults, mine included, lack a rule for finishing or compensating.
- **Proposed remedy:** For each effect, the product owner names one outcome on partial failure: retry to completion, compensate, or accept and report. The request handler owns that outcome within the deadline. If completion must survive a process crash, a durable operation record and a recovery owner are required, which is a legitimate reason to use the single outbox.
- **Principles applied:** The need is a defined end state for a multi-effect request, not a messaging product. One owner of the operation's outcome avoids separate completion rules in the caller and each consumer.
- **Basis:** Inferred; assumes at least two calls have external effects. **Confidence:** High on mechanism if that holds, Medium on applicability. **Reachability:** Unknown. **Priority:** P1.
- **Registry:** needs a new ID. It is distinct from F-04 (the same effect repeated) and F-11 (state change and publish separated).

## Registry corrections

- **F-10 merges three mechanisms with different confidence.** Split as submechanisms: F-10a, unexplained fourth queue (L10, C6 part, M7 part); F-10b, serial waits (L7, C6 part, M7 part); F-10c, shared broker outage (M7 part). F-10a is an observed absence; the others depend on unstated topology.
- **F-01 omits a shared boundary condition.** All three workers found that the p99 window can reverse the pass or fail result. Record it as an open decision in F-01.
- **F-11 attribution:** add C3 part, for committing state and the outbox row together. This is remediation support, not an independent discovery of the failure.
- **F-03:** record that the rollback reading is an open decision; all three workers flagged or assumed it.

I found no missing 1A finding and no misattribution that changes a decision.

## Deeper debate

One issue merits it: C10 together with F-04, meaning who owns a request's outcome after partial or ambiguous completion. That choice determines whether hardened synchronous calls suffice or one durable operation record is needed.

================ END Curlytron 1B ================
