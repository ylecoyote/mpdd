# MPDD trace

Mode A, relayed isolated workers. Roster: Larrynator, Curlytron, Moebot. Shempomatic not activated: the request is an adopt-or-not decision on a named proposal, not zero-based design; structural alternatives fall within Curlytron's lens.
Contract: artifact task.md (requirements only); Strategy anchoring; adoption stage; focused breadth; one retry per transient worker failure.

## Phase 1A
Packets: w/larrynator/packet-1A.md, w/curlytron/packet-1A.md, w/moebot/packet-1A.md
Replies: w/larrynator/reply-1A.md, w/curlytron/reply-1A.md, w/moebot/reply-1A.md (all received, no retries)
Orchestrator: deduplicated into F-01..F-10 (out/registry.md). Priorities assigned at registration; CU-1's suggested P0 registered as P1 because the p99 window is unstated and no design making the burst claim was supplied. All three independently advised against adoption on this evidence; recorded as agreement, not verification. Proposals labelled P-A..P-D.

## Phase 1B
Packets: w/larrynator/packet-1B.md (critiques Curlytron), w/curlytron/packet-1B.md (critiques Moebot), w/moebot/packet-1B.md (critiques Larrynator)
Replies: w/larrynator/reply-1B.md, w/curlytron/reply-1B.md, w/moebot/reply-1B.md (all received, no retries)

Adjudications (assessment before ruling):
- P-A: First Principles no listed invariant needs event history or four queues; SRP truth/status split during rollback; DRY two representations. Ruling: rejected for adoption now.
- P-B: needs call independence and late tolerance (unestablished); state tables own truth, outbox delivery; one shared key rule. Ruling: conditional candidate.
- P-C: separate queue after outbox records delivery intent twice. Ruling: revised, broker conditional on measurement, merged into P-B.
- P-D: adds no state or authority. Ruling: next step.
- Challenges: P0 suggestion for CU-1 not adopted (P1). Narrowed F-01, F-04, F-05, F-06, F-10. Moebot Ch-1 (post-burst late arrivals) accepted, checked by hand. F-03 unchanged, headroom figure illustrative. Full ruling table in out/report.md section 4.
- New: F-11 (L-8, CU-N1), F-12 (L-9), F-13 (M-10), F-14 (M-11, parent F-05).
- Priorities: F-11..F-13 P1, F-14 P2. No P0.

## Phase 1C
Not run: Shempomatic inactive. No packets.

## Materiality lock
No Material Friction; zero issues locked. Remaining items need requirement answers or measurement.

## Iteration 2
Not run (nothing locked).

## Iteration 3
Not run: no trigger (focused review, no three-round request, no P0, no greenfield selection).

## Final synthesis
Output: out/report.md. Gates G1-G5, G7 written by the orchestrator from persona failure cases; all Proposed, no persona review, no check executed.
