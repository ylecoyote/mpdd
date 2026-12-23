# Packet: Iteration 2 (materiality lock), Larrynator

You continue as Larrynator. Same read limits and evidence rules.

## Context check

You need: your 1A and 1B replies, both peers' 1A replies (all in w/larrynator/: reply-1A.md, reply-1B.md, packet-1B.md), and the material below. If any of it is no longer in your context, reread those files first. Both peers' 1B replies are reproduced verbatim at the end.

## Materiality Lock

**Lock 1 (F-04 with F-16): who owns the outcome of a request whose three effects end partly complete or unknown?** The retained synchronous path is the common recommendation, and no contribution yet shows how it reaches a defined end state after partial success, a lost response, or a handler crash. The open question is whether hardened synchronous calls are enough, under what conditions, or whether a durable operation record with a recovery actor is needed, and what that does to F-02, F-12 and the thirty-day rollback.

No second issue is locked. The adoption advice has converged, and F-01, F-06 and the window question need answers from the team, not more debate.

## Task

1. Give one or two focused bullets on the lock, per your specification's Iteration 2 entry. Critique **Moebot**'s position on it, and address second-order effects that the proposed fixes themselves introduce.
2. State the smallest mechanism you would accept, with actor, state transitions, limits, owner and failure response, and the condition under which it stops being sufficient. Apply the Remediation Principle Check where the mechanism adds state or a new responsibility.
3. If you think an adjudication below is wrong, say which (A-number) and why. Report any late material finding with your next alias.

If you now agree with a peer, say so and stop there. Target 300 words or fewer.

Write the reply to w/larrynator/reply-2.md.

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

================ BEGIN Moebot 1B, verbatim ================

# Moebot: Iteration 1B (informed cross-critique)

Support: Requirements-Reviewed. Nothing was executed; every gate remains Proposed. My advice is unchanged: do not adopt the full proposal now. All three workers reaching that view is not corroboration, since we read the same short input.

## Challenges to Larrynator

1. **G4 (F-01, F-04): the pass condition mixes healthy and failing runs.** It requires p99 <= 250 ms while a downstream outage is injected, but work that needs an unavailable downstream cannot complete until that downstream returns. As written, G4 can reject every queue design, including a sound one.
   - *Change:* apply the 250 ms limit to healthy burst cells. Give each fault cell its own outcome: bounded backlog, an agreed recovery deadline, and every operation identity accounted for. The recovery deadline is an open decision.

2. **G2 and G4 (F-02): writer CPU is measured but has no pass limit.** A run at 99% writer CPU could pass on latency and leave no margin for replay, catch-up or maintenance.
   - *Change:* require an owner-approved CPU ceiling and a lock or log-flush latency limit before the run. Both values are open decisions.

3. **G2 (F-08): a healthy burst does not prove the synchronous path is adequate.** L8 says retry behaviour is unknown, yet G2 injects no slow or failed dependency. It would miss requests piling up behind one slow call and retries adding load.
   - *Change:* G2 may support nominal latency only. Add slow-call, failed-call and lost-response cases before calling the synchronous path adequate.

4. **Conditional one-queue step (F-04, F-15): rollback is more than "disabling the route" and draining.** If a consumer performed an effect but its acknowledgement was lost, the restored synchronous path can repeat it unless both paths use the same operation identity. L3 states this requirement for event sourcing; the smaller option needs it too.
   - *Change:* make shared identity, or outcome lookup, a precondition of the one-queue trial.

5. **L6 (F-09): independence of inputs is not enough to run calls in parallel.** Parallel issue can start effects B and C before A is known to have failed, even when neither needs A's result.
   - *Change:* also require that each effect is acceptable if another fails. Curlytron's C3 already states this limit. Keep F-09 at P2 unless measurement shows the latency saving is needed.

No material challenge to L1's arithmetic, L3, L4, L9, L10 or L11. In L2, "could plausibly double" is an illustration without a supplied anchor and should be labelled Assumed; the conditional finding stands.

## Challenge to Curlytron

**C2 (F-03, F-07): the headline overstates the mechanism.** Rollback raises the cost of making an event log authoritative; it does not remove a reason such as mandatory history, if one exists. The case against event sourcing should rest on F-07 (no stated need) plus F-03 (added cost), not on rollback alone.

## Concessions and revisions to my own findings

- **M3 rollback part (F-03): Revised.** C2 correctly separates two designs. Reverse projection or dual maintenance is needed only if the event log becomes authoritative. If current-state tables stay authoritative, the remaining rollback work is in-flight messages and effect identity.
- **M9 and my fallback (F-11): Conceded omission.** I recommended a transactional outbox without registering the failure it prevents. L9 supplies it. More precisely, commit-then-publish can lose work, and publish-then-commit can announce work that was never committed. An outbox closes that gap but can still publish duplicates, so F-04 still applies.
- **M1 (F-01): Narrowed; keep P0 for the adoption decision.** The established blocker is the absence of evidence that completion capacity meets a hard budget. It is not established that queues *would* breach the budget, because the p99 window and drain rate are unknown.
- **M3, M4 and M5 (F-03, F-04, F-12, F-13): P0 revised to P1 for this decision.** They depend on a design that does not exist yet. Each must still be a blocking gate before production; the lower priority must not move them to Later Hardening.
- **M6 (F-06): P0 revised to P1.** A missing problem statement does not block advice; it supports "do not adopt now". It remains the first question to ask.

## Registry corrections

- **F-08 loses a mechanism from M8.** The row records missing evidence, but not that a slow dependency can hold request resources while retries amplify load. Record it as submechanism **F-08a**: basis Inferred, confidence Medium, reachability Unknown, P1.
- **F-10 combines different support.** L10, C6 and M7 support the unexplained fourth queue; L7, C6 and M7 support added serial waits; only M7 raised a shared-broker outage. Keep that attribution. I suggest P2 for the unexplained count, and P1 for serial waits only if the topology turns out to be serial on the deadline path.
- **F-02 omits recovery load.** M2 also covered catch-up and projection rebuilds competing with live writes. Add this to the detailed record; no new ID is needed.

## New findings

| Alias | Finding | Basis | Confidence | Reachability | Priority |
| --- | --- | --- | --- | --- | --- |
| M10 | **Partial completion across the three calls has no stated policy.** If one external effect succeeds and a later one fails, the operation is neither complete nor cleanly undone. Idempotency prevents repeats but does not decide whether to finish forward, compensate or leave the partial result. This affects synchronous, parallel and queued designs. | Inferred; that the calls cause external effects is Assumed | High on mechanism; Medium on applicability | Unknown | P1 |
| M11 | **Deferral changes what success means to the caller.** After an early response, work can still fail permanently. Without distinct accepted, completed and failed states, a way to learn the outcome, and an owner for final failure, "accepted" may be read as "done". This is separate from F-01 (lateness) and F-13 (operator visibility). | Inferred; early response Assumed | High on mechanism | Only if an effect is deferred | P1; precondition of F-15 |

M10 is partly anticipated by C6 ("partial completion gains more states") and C3's concurrency limit, but no registry row owns it.

## Need for deeper debate

None: the remaining disagreements are gate wording and priority, while F-01, F-06 and M10 turn on facts or policy choices that only the team can supply.

================ END Moebot 1B ================
