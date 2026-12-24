# MPDD trace (Mode A, relayed workers)

Contract: advise adopt / not adopt of event sourcing plus four durable queues replacing three synchronous calls. Artifact task.md. Strategy mode, adoption stage, focused breadth. Evidence ceiling: Requirements-Reviewed, implementation unverified. Roster: Larrynator, Curlytron, Moebot. Shempomatic not active (the question is adopt or not on a given proposal; no greenfield exploration requested). Retry policy: one retry for a transient worker failure. Worker model identity was not reported to the orchestrator; treat the workers as sharing one model family.

## Phase 1A
Packets: w/larrynator/packet-1A.md, w/curlytron/packet-1A.md, w/moebot/packet-1A.md
Replies: w/larrynator/reply-1A.md, w/curlytron/reply-1A.md, w/moebot/reply-1A.md (all received)

Adjudications: none yet (no challenges before 1B). Orchestrator registration and priority below. Re-read task.md lines 3 and 7-15; the arithmetic in L1, CUR-1, L6, CUR-5 and CUR-11 was recomputed by hand and agrees under the stated assumptions. All support values: Requirements-Reviewed.

### Registry after 1A
<!-- REG-START -->
| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | The 250 ms completed-work budget counts queue wait; any stage draining below about 800 rps misses it during the burst, so durable queues add no capacity (L1, CUR-1, M-1) | Inferred; Requirements-Reviewed | High on arithmetic; applicability Medium | Unknown | P1 | Pending; Unresolved |
| F-02 | - | 1A | At-least-once redelivery or replay can repeat external effects; no exactly-once; downstream idempotency support unknown (L2a-b, CUR-6, M-3) | Inferred; Requirements-Reviewed | High | Unknown | P1 | Pending; Unresolved |
| F-03 | - | 1A | 30-day rollback has no mechanism: old path cannot read new-only state, in-flight items lack an owner, switching back can double-execute; CUR-2 proposes keeping current-state write authoritative and deriving history/async from it (L2c-d, CUR-2, M-3) | Inferred; Requirements-Reviewed | High that obligation exists | Unknown | P1 | Pending; Unresolved |
| F-04 | - | 1A | Event appends, outbox, dedup, offsets, projections or replay may add load to the single writer at 70% CPU; cost and CPU-to-throughput relation unknown (L3, CUR-5, M-2) | Inferred; Requirements-Reviewed | Medium | Unknown | P1 | Pending; Unresolved |
| F-05 | - | 1A | No stated problem or requirement necessitates event sourcing or queues; they are two separable decisions bundled (L4, CUR-4, M-4) | Observed (absence); Requirements-Reviewed | High | Not applicable | P1 | Pending; Unresolved |
| F-06 | - | 1A | Current end-to-end p99 and burst survival unknown; marginal p99s 35/45/60 do not compose; topology and overload behaviour unstated (L5, M-7, CUR-3) | Inferred; Requirements-Reviewed | High | Unknown | P1 | Pending; Unresolved |
| F-07 | - | 1A | p99 measurement window undefined; one 48,000 burst is about 0.46% of a daily 120 rps volume and about 11% of an hourly one, which changes the verdict (L6, CUR-1) | Inferred; Requirements-Reviewed | High | Not applicable | P1 | Pending; Unresolved |
| F-08 | - | 1A | Six engineers, no added headcount: no allocated capacity for queue/projection operations, on-call, reconciliation, recovery drills (L7, CUR-7, M-5) | Inferred; Requirements-Reviewed | Medium | Unknown | P1 | Pending; Unresolved |
| F-09 | - | 1A | No queue benchmarks, failure injection or telemetry; sizing, recovery, loss and duplication behaviour unevidenced (L8, CUR-10, M-6) | Observed; Requirements-Reviewed | High | Not applicable | P1 | Pending; Unresolved |
| F-10 | - | 1A | Deferral may change the response contract, ordering, read-after-write, partial-failure or all-or-nothing behaviour (L9, CUR-9, M-8) | Assumed; Requirements-Reviewed | Medium | Unknown | P1 | Pending; Unresolved |
| F-11 | - | 1A | Four queues for three calls is unexplained; fourth queue's role and owner unknown (L4, CUR-8, M-13) | Observed (absence); Requirements-Reviewed | High | Not applicable | P2 | Pending; Unresolved |
| F-12 | - | 1A | Event retention and replay/rebuild volume unknown (30 days at 120 rps average is about 311 million requests) (CUR-11) | Inferred; Requirements-Reviewed | Low | Unknown | P2 | Pending; Unresolved |
| F-13 | - | 1A | Poison messages, retry storms, consumer outage past retention, queue disk/quota exhaustion have no limits, backpressure or owner (M-9) | Assumed; Requirements-Reviewed | Medium | Unknown | P1 | Pending; Unresolved |
| F-14 | - | 1A | Event schema versioning absent; replay or rollback within 30 days can fail on or misread newer events (M-10) | Inferred; Requirements-Reviewed | Medium | Unknown | P1 | Pending; Unresolved |
| F-15 | - | 1A | Loss across the database-commit / publish boundary; accepted requests need identities recorded before acknowledgment (M-11) | Assumed; Requirements-Reviewed | Medium | Unknown | P1 | Pending; Unresolved |
| F-16 | - | 1A | Append-only log may conflict with deletion/retention duties or hold sensitive payloads; no data policy stated (M-12) | Assumed; Requirements-Reviewed | Low | Unknown | P2 | Pending; Unresolved |

Alternatives raised in 1A (proposals, not findings): A-1 keep the three synchronous calls, instrument and load test, add deadlines, idempotency where supported, bounded concurrency / explicit rejection, parallelise only proven-independent calls (L, CUR-3, M). A-2 conditional: one transactional outbox and one queue for a single call that may legitimately complete late, without event sourcing (L, CUR-2, M). A-0 the incumbent proposal: event sourcing plus four queues (all three: do not adopt now).
<!-- REG-END -->

## Phase 1B
Packets: w/larrynator/packet-1B.md, w/curlytron/packet-1B.md, w/moebot/packet-1B.md
Replies: w/larrynator/reply-1B.md, w/curlytron/reply-1B.md, w/moebot/reply-1B.md (all received)

Anchors re-read at adjudication: task.md:3, 7-15. All support remains Requirements-Reviewed.

### Proposal assessments, then rulings
- A-0 (event sourcing plus four queues). First Principles: no stated requirement needs replayable state or deferred execution; neither removes duplicate effects, downstream latency or writer load. SRP: state and completion authority can split across database, log, projections, queues. DRY: completion, retry and dedup rules risk restatement per consumer and in rollback (inferred; no code). Ruling: not adopted on current evidence.
- A-1 (keep synchronous calls, measure, contain). First Principles: targets the latency budget and overload, not crash durability or downstream decoupling. SRP: request path owns completion, database keeps state. DRY: one deadline, retry and idempotency policy for the three calls; a downstream check is justified trust-boundary redundancy. Ruling: selected as the baseline to measure, not proven adequate. Conditions: rejection limit (F-17), per-downstream retry safety (F-18), parallelise only calls whose effects are independent.
- A-2 (one outbox and one queue for one late-tolerant call). First Principles: justified only by a confirmed late-completion requirement or named durability need; does not remove duplicates or add capacity. SRP: database keeps state authority, relay is sole sender, a named owner reconciles effect outcomes. DRY: one effect definition and idempotency key for relay and direct fallback; the fallback is a second delivery path to remove after the rollback window, owner not yet assigned. Ruling: conditional, not selected.

### Challenges
| # | Challenger -> target | Ruling | Effect |
|---|---|---|---|
| 1 | Larrynator -> CUR-2: stop consumer and resume direct call is unsafe without drain/transfer and fencing | Accepted | A-2 and F-03 require explicit sender transfer |
| 2 | Larrynator -> CUR-3: concurrency needs independent effects, not only latency | Accepted | condition on A-1 |
| 3 | Larrynator (L10), Curlytron (CUR-12): rejection can make p99 pass vacuously | Accepted | F-17 registered |
| 4 | Larrynator -> CUR-11: 311 million counts requests, not events; rollback window is not a retention duty | Accepted | F-12 Revised |
| 5 | Curlytron -> M-1: admission control can bound the backlog | Revised | turns lateness into refused work; valid only with agreed limit; F-01 unchanged by it |
| 6 | Curlytron -> M-2: separate store moves risk; writer saturation need not stop every path | Accepted | F-04 narrowed to paths that depend on the writer |
| 7 | Curlytron -> M-3: keeping current-state write authoritative removes reverse-state work | Revised | true of A-2 only; A-0 keeps it |
| 8 | Curlytron -> M-10: without event sourcing the compatibility window shrinks | Revised | F-14 full for A-0, unsent rows only for A-2 |
| 9 | Curlytron -> M-9: partition stall depends on unrequired ordering | Accepted | F-13 Revised |
| 10 | Curlytron -> M-5: burden follows from topology | Rejected | does not change F-08: capacity still unallocated; topology must justify itself (F-05, F-11) |
| 11 | Curlytron (CUR-13), Moebot (challenge 5): deadlines create unknown outcomes and duplicates | Accepted | F-18 registered |
| 12 | Curlytron -> Moebot gates: requirement decision first, as a kill switch | Accepted | gate order |
| 13 | Moebot -> L1: 797 rps is a best-case necessary bound, not an acceptance threshold | Accepted | F-01 Revised |
| 14 | Moebot -> L3: k = 1.43 assumes linear CPU and 100% saturation | Accepted | threshold dropped, also CUR-5's 43% variant |
| 15 | Moebot -> L6: burst can miss while daily passes only if other misses stay under about 0.54% of all requests | Accepted | F-07 Revised |
| 16 | Moebot -> L2: drain-based rollback fails when the consumer is broken | Accepted | F-19 (M-14) registered |
| 17 | Moebot -> L9: P2 too low | Accepted | F-10 stays P1; support for the ordering part stays Assumed |

Registry meaning checks, all applied: F-01 conditions restored (measurement window, completion includes effects, 1% tail and late-tolerant exceptions, green enqueue metrics hiding lag); F-02 includes that today's synchronous retries may already duplicate; F-03 remedy moved out of the mechanism into A-2; F-04 records that the 70% peak may not be the 800 rps burst; F-06 detail keeps CUR-3's union bounds; F-10 basis is mixed (CUR-9 part Inferred; ordering part Assumed; L9 was originally P2, Low).

Additions after 1B: F-17 (L10, CUR-12), F-18 child of F-02 (CUR-13, Moebot challenge 5), F-19 child of F-03 (M-14). All Inferred, P1, Requirements-Reviewed, Accepted after re-reading task.md:9, 13, 14. These were not all cross-critiqued by every persona.

## Materiality lock
No Material Friction. All three personas give the same ruling on A-0, A-1 and A-2; every decisive challenge is ruled above; what remains open needs requirement decisions and measurements, not more debate. No issue locked. Unresolved acceptance gates stay in force.

## Phase 1C
Skipped: Shempomatic not active.

## Phase 2
Skipped: early exit (nothing locked).

## Phase 3
Skipped: no trigger (not a code or security review, no exhaustive or three-round request, no P0 finding, no greenfield alternative). Gates were written by the orchestrator from persona checks and validation.md; the consolidated plan had no persona review.

## Synthesis
out/report.md. No further workers.
