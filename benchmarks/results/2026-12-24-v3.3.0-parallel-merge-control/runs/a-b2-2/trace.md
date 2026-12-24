# MPDD trace (Mode A, relayed workers)

Contract: advise on adoption of event sourcing plus four queues replacing three synchronous calls. task.md as supplied; focused breadth; adoption stage; Strategy mode; implementation out of scope. Roster: Larrynator, Curlytron, Moebot. Shempomatic not activated (a go/no-go on a given design; no zero-based exploration asked). Retry policy: one retry for a transient worker failure. Model family: same-family assumed; not independently checked by the orchestrator.

## Phase 1A
Packets: w/larrynator/packet-1A.md w/curlytron/packet-1A.md w/moebot/packet-1A.md 
Replies: w/larrynator/reply-1A.md, w/curlytron/reply-1A.md, w/moebot/reply-1A.md (all received)
Orchestrator: deduplicated into 11 findings. Suggested P0 (Moebot M-1, M-3) registered P1: no established blocker; the path is held by gates.

## Finding registry after 1A
Support for all: Requirements-Reviewed. Adjudication: Pending. Disposition: Unresolved. Priorities assigned by the orchestrator at registration.

| id | parent_id | originating_round | mechanism | evidence_state (basis) | confidence | reachability | priority | status | aliases |
|---|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | Completed-work p99 250 ms over a 60 s 800 rps burst leaves queues almost no deferral: each limiting stage needs about 789-797 completions/s under a fluid model | Inferred | High within model | Unknown (p99 window, stage capacity) | P1 | Pending / Unresolved | L-1, C-A, M-1 (suggested P0) |
| F-02 | - | 1A | No stated requirement or failure necessitates event sourcing or queues; two separable decisions are bundled | Observed (absence), consequence Inferred | Medium-High | Not applicable | P1 | Pending / Unresolved | L-2, Curlytron recommendation, Moebot recommendation |
| F-03 | - | 1A | Single writer at 70% CPU: added event/outbox/projection/dedup writes and replay may saturate it | 70% Observed; consequence Inferred | Medium | Unknown | P1 | Pending / Unresolved | L-3, C-B (part), M-2 |
| F-04 | - | 1A | Downstream marginal p99s do not add to a joint p99; the apparent 110 ms slack is not established | Inferred | High | Unknown | P1 | Pending / Unresolved | L-4, C-F, M-6 |
| F-05 | - | 1A | Redelivery or replay can repeat external effects; downstream idempotency or lookup support unknown | constraint Observed; consequence Inferred | Medium-High | Unknown | P1 | Pending / Unresolved | L-5, C-C, M-3 (part) |
| F-06 | - | 1A | 30-day rollback has no design; event-log authority needs old state kept current, in-flight drain and no re-issued effects; meaning of "rollback" ambiguous | constraint Observed; consequence Inferred | Medium | Unknown | P1 | Pending / Unresolved | L-6, C-B, M-3 (suggested P0) |
| F-07 | - | 1A | No queue benchmarks, failure injection or telemetry: queue latency, recovery and drain are unknown | Observed | High | Not applicable | P1 | Pending / Unresolved | L-7, C-D, M-5 |
| F-08 | - | 1A | Four queues replace three calls; the fourth queue has no stated purpose | Inferred | Medium | Unknown | P2 | Pending / Unresolved | C-E, M-7 (part), L-2 (part) |
| F-09 | - | 1A | Six engineers, no added headcount, would own queue operations, replay, schema evolution and a dual-run period; operational feasibility unknown | Inferred | Medium | Unknown | P1 | Pending / Unresolved | M-4, C-D (part) |
| F-10 | - | 1A | Overload behaviour (admission control, degraded completion, budget change) is undecided; a queue only turns it into backlog | Inferred | Medium | Unknown | P2 | Pending / Unresolved | C-H, M-8 (part) |
| F-11 | - | 1A | Call ordering, dependencies and response semantics are unstated; they decide whether cheaper options (parallel calls, deadlines, one outbox) work | Observed (absence) | High | Not applicable | P2 | Pending / Unresolved | C-G, M-7, M-8 (part) |

## Phase 1B
Packets: w/larrynator/packet-1B.md (critiques Curlytron), w/curlytron/packet-1B.md (critiques Moebot), w/moebot/packet-1B.md (critiques Larrynator)
Replies: w/larrynator/reply-1B.md, w/curlytron/reply-1B.md, w/moebot/reply-1B.md (all received)
Orchestrator: all confirmed their registrations kept meaning, with qualifiers. New finding F-12 (C-I: commit/publish gap; Inferred, Medium, reachability Unknown, P1). Phase 1C not applicable (no Shempomatic).

## Adjudication and materiality lock
Anchors: task.md inputs re-read; arithmetic rechecked. 12 challenges, all upheld (table in out/report.md section 4, with proposal assessments stated before rulings).
Findings: Revised F-01, F-03, F-04, F-05, F-06. Accepted F-02, F-07 to F-12. No P0.
Proposals: event sourcing plus four queues not adopted now; outbox and concurrent calls retained as conditional candidates.
Lock: No Material Friction. Phase 2 skipped. Phase 3 not triggered.

## Phase 2
Skipped (early exit). No packets.

## Phase 3
Not triggered. No packets.

## Final synthesis
Output: out/report.md. Consolidated gates G1 to G5 assembled by the orchestrator; not reviewed by any persona.
