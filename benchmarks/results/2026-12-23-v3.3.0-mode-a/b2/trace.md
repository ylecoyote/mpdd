# MPDD trace: event sourcing and queue adoption

Paths are relative to /tmp/claude-0/s/099539944218/scratchpad/runs/b2/. Packets and replies are referenced by path; the referenced files are the exact, verbatim text.

## Setup

- Mode A. The orchestrator context had no Agent tool, so the main session creates one isolated agent per persona and relays files. The orchestrator writes every packet.
- Roster: Larrynator, Curlytron, Moebot. Shempomatic not activated: the request is a yes/no adoption question on a named proposal, answerable by the core lenses.
- Breadth: focused. Decision stage: adoption. Evidence ceiling: Requirements-Reviewed.
- Retry policy: one retry for an apparently transient worker failure; otherwise a disclosed partial run.
- Finding registry initialized empty: id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status

## Phase 1A

- Packets: w/larrynator/packet-1A.md, w/curlytron/packet-1A.md, w/moebot/packet-1A.md
- Replies: w/larrynator/reply-1A.md, w/curlytron/reply-1A.md, w/moebot/reply-1A.md

Result: three contributions received, no failures or retries.

Orchestrator check of decisive arithmetic (recomputed by hand, no worker told): 48,000/60.110 = 798.5/s; 48,000/60.250 = 796.7/s; 800 x 59.4/59.65 = 796.6/s; backlog at 400/s = 24,000, wait 60 s, drain 24,000/280 = 86 s; 100/70 = 1.43; 48,000/10,368,000 = 0.46%; 1% crossover 4.8 million requests = 40,000 s = 11.1 h; 120 x 2,592,000 = 311,040,000. All correct. The difference between 796.6, 796.7 and 798.5 comes from the wait allowance and percentile convention, not from disagreement.

Registration: worker entries deduplicated into F-01 to F-15 with aliases kept. No adjudication yet.

### Registry after 1A

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | none | 1A (L1, C1, M1) | Queue wait counts against a completed-work deadline, so queues that absorb the 800/s burst by delaying work conflict with the 250 ms budget | basis Inferred from Observed inputs; Requirements-Reviewed | High arithmetic; Medium applicability | Unknown | L: P0 adoption; C: P1; M: P0 adoption | Pending; Unresolved |
| F-02 | none | 1A (L2, C4, M2) | Event, projection, outbox or deduplication writes placed on the existing database may exhaust the single writer | Inferred, placement and linearity Assumed; Requirements-Reviewed | Medium | Unknown | P1 (blocker if writer is shared) | Pending; Unresolved |
| F-03 | none | 1A (L3, C2, M3 rollback part) | With an authoritative event log, returning to the old design for 30 days needs continuously usable old-format state plus a disposition for in-flight messages | Inferred, rollback reading Assumed; Requirements-Reviewed | High that the obligation exists; Medium on extent | Unknown until a cutover design exists | L, C: P1; M: P0 production | Pending; Unresolved |
| F-04 | none | 1A (L8, C3 part, M3 duplicate part) | Retry or redelivery after an ambiguous outcome repeats an external effect unless a stable operation identity is honoured downstream or the outcome can be looked up; applies to synchronous and queued paths | Inferred from Observed constraint; Requirements-Reviewed | High | Unknown | L, C: P1; M: P0 production | Pending; Unresolved |
| F-05 | none | 1A (C5, M3 replay part) | Event replay re-sends external effects unless replay is separated from effect dispatch | Inferred; Requirements-Reviewed | High on mechanism | Unknown, no design | P1 if event sourcing proceeds | Pending; Unresolved |
| F-06 | none | 1A (C8, M6, L4 part) | No failure, latency breach or coupling problem is stated, so the benefit of the change cannot be weighed | Observed absence; Requirements-Reviewed | High | Not applicable | L, C: P1; M: P0 decision | Pending; Unresolved |
| F-07 | none | 1A (L4 part, C2 part, M decision text) | No stated requirement needs event history as the source of truth | Observed absence; Requirements-Reviewed | High | Not applicable | P1 | Pending; Unresolved |
| F-08 | none | 1A (L5, C1 part, C9, M8) | The synchronous path is plausible but unproven: 140 ms is a nominal sum, not an end-to-end p99, and load conditions, timeouts, retries and downstream capacity are not supplied | Inferred plus Observed absence; Requirements-Reviewed | High on the gap | End-to-end p99 Unknown | P1 | Pending; Unresolved |
| F-09 | none | 1A (L6, C3 part, M decision step 3) | Independent calls could run concurrently, lowering the nominal downstream allowance from 140 ms to 60 ms while raising simultaneous downstream demand | Inferred, independence Assumed; Requirements-Reviewed | Medium | Unknown | L: P2; C: P1 | Pending; Unresolved |
| F-10 | none | 1A (L7, L10, C6, M7) | The fourth queue has no stated purpose; serial queues add waits, and queues on one broker share an outage | count Observed, effects Inferred; Requirements-Reviewed | High on absence; Medium on effects | Unknown | L10, C: P2; L7, M: P1 | Pending; Unresolved |
| F-11 | none | 1A (L9) | State change and message publish are separate commits unless joined by an outbox or equivalent, so a crash between them loses or invents work | Inferred, no publish design given; Requirements-Reviewed | High | Any non-atomic handoff | P1 | Pending; Unresolved |
| F-12 | none | 1A (L11, C7, M4) | Six engineers take on queue, replay, schema, reconciliation and on-call duties with no added headcount and no stated owner | constraint Observed, burden Inferred; Requirements-Reviewed | Medium | Unknown | L, C: P1; M: P0 production | Pending; Unresolved |
| F-13 | none | 1A (M5, L11 part) | Without queue telemetry, stuck or late work is invisible while request success looks healthy | gap Observed, consequence Inferred; Requirements-Reviewed | High | Once queues exist | P0 production | Pending; Unresolved |
| F-14 | none | 1A (M9) | Ordering needs, poison messages and hot keys are unaddressed; a blocked ordered partition stalls unrelated work | Inferred, ordering need unknown; Requirements-Reviewed | Medium | Unknown | P1 | Pending; Unresolved |
| F-15 | none | 1A (C3, L and M decision text) | The proposal bundles separable parts; one deferrable effect could be moved through one outbox and one queue without event sourcing | Inferred, deferrability Assumed; Requirements-Reviewed | Medium | Feasibility Unknown | P1 | Pending; Unresolved |

## Phase 1B

- Routing: Larrynator critiques Curlytron; Curlytron critiques Moebot; Moebot critiques Larrynator. Shempomatic inactive, so 1C does not apply.
- Packets: w/larrynator/packet-1B.md, w/curlytron/packet-1B.md, w/moebot/packet-1B.md (each embeds the registry and both peer 1A replies verbatim)
- Replies: w/larrynator/reply-1B.md, w/curlytron/reply-1B.md, w/moebot/reply-1B.md

Result: three critiques received, no failures or retries.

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

### Materiality Lock

**Lock 1 (F-04 with F-16): who owns the outcome of a request whose three effects end partly complete or unknown?** The retained synchronous path is the common recommendation, and no contribution yet shows how it reaches a defined end state after partial success, a lost response, or a handler crash. The open question is whether hardened synchronous calls are enough, under what conditions, or whether a durable operation record with a recovery actor is needed, and what that does to F-02, F-12 and the thirty-day rollback.

No second issue is locked. The adoption advice has converged, and F-01, F-06 and the window question need answers from the team, not more debate.

Debate need: Larrynator and Curlytron independently named this issue in 1B; Moebot saw no need for more debate. Locked because the answer changes the content of the recommended path, though not the adoption verdict.

## Phase 2

- Routing: Larrynator critiques Moebot; Moebot critiques Curlytron; Curlytron critiques Larrynator.
- Packets: w/larrynator/packet-2.md, w/curlytron/packet-2.md, w/moebot/packet-2.md
- Replies: w/larrynator/reply-2.md, w/curlytron/reply-2.md, w/moebot/reply-2.md

Result: three contributions received, no failures or retries.

### Adjudications after Iteration 2

| Ref | Challenge | Ruling | Reason and effect |
| --- | --- | --- | --- |
| A24 | L on M, M on C, C on L: a handler cannot own an outcome after it crashes | Accepted | All three now agree. Earlier wording that the request path or handler "owns completion" is withdrawn for the crash case |
| A25 | Lock 1: smallest sufficient mechanism | Resolved conditionally | Tier 1 (no new record) if the caller durably retries, every downstream deduplicates, and finishing forward is acceptable. Otherwise Tier 2 (one operation record, one recovery worker). The choice depends on facts the team must supply |
| A26 | L: A6 should be limited to concurrent dispatch | Accepted | A6 revised. Holding all permits through serial calls wastes capacity, and permits prevent only cap refusals |
| A27 | C (C11), M (M12): lookup alone is unsafe while the original call may still apply | Accepted | Registered as F-19. A12 revised: lookup counts only if "not found" is final. Otherwise receiver deduplication is required |
| A28 | C: Tier 1 also fails when a permanent rejection can follow an applied effect | Accepted | Matches M's "finishing forward is acceptable" condition. Added to the Tier 1 conditions |
| A29 | Record cost: L "at least two writes", M "up to two extra commits unless combined", C "up to 1,600 writes/s" | Revised | 2 x 800 = 1,600/s is the uncombined figure for one insert and one update. Merging the insert into an existing state transaction lowers extra commits, not row writes |

### Remediation Principle Check on Lock 1

The requirement is that every accepted request reaches a known end state. Tier 1 gives that duty to the caller and adds no server state. Tier 2 adds one record and one worker only where the caller cannot hold the duty; the record is the sole authority on operation outcome, and each downstream keeps authority over its own effect. The operation-ID rule is defined once and used by the handler, recovery and rollback paths. Neither tier needs a queue or an event log.

### Registry changes after Iteration 2

- F-19 (new; originating round 2; aliases C11, M12): outcome lookup can say "absent" while the original call is still in flight, so a retry duplicates the effect. Inferred; Requirements-Reviewed; confidence High; reachability Unknown; P1; Accepted; Action planned.
- F-04 and F-16: disposition changed from Unresolved (locked) to Action planned.
- F-15: precondition tightened by A27.
- All other rows unchanged from the registry after 1B.

## Iteration 3 decision: skipped

No trigger applies. This is a focused requirements review, not a comprehensive code or security review. Three rounds were not requested. No greenfield alternative was selected. No P0 remains against the recommended action; F-01 is P0 only against adoption, which the verdict declines. Lock 1 converged with actors, transitions, limits, owner and failure response already supplied by all three workers. Proposal checks and decision gates still apply and are consolidated by the orchestrator in out/report.md.

## Completion

Phases run: 1A, 1B, adjudication and lock, 2, synthesis. Phases not run: 1C (Shempomatic inactive), 3 (no trigger). Worker turns: 9 (three workers, three turns each). Failures and retries: none.
