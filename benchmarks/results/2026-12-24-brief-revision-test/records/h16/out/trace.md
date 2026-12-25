# Trace

## Review contract
Mode A, relayed workers. Roster: larrynator, curlytron, moebot (no Shempomatic). Strategy mode, release stage, focused. Retry policy: one retry per transient failure (none needed).

## Phase 1A
Packets: w/larrynator/packet-1A.md, w/curlytron/packet-1A.md, w/moebot/packet-1A.md
Replies: w/larrynator/reply-1A.md, w/curlytron/reply-1A.md, w/moebot/reply-1A.md
Orchestrator: all received; all recommend release. Registered F-01..F-07 (out/registry.md). Arithmetic recomputed and matches. Larrynator and Curlytron line anchors partly wrong.

## Phase 1B
Packets: w/larrynator/packet-1B.md, w/curlytron/packet-1B.md, w/moebot/packet-1B.md
Replies: w/larrynator/reply-1B.md, w/curlytron/reply-1B.md, w/moebot/reply-1B.md
Adjudications:
- F-01 dependency on completed sign-ups (Larrynator): Accepted; F-01 Revised.
- "Dependency is not a release condition" (Moebot): Revised. Not a P0 blocker, but a one-step confirmation gate G1 is kept. Dissent recorded.
- F-04 form not identified (Curlytron, Moebot): Accepted; F-04 Revised.
- Restored F-03 clauses; added F-08 (Moebot M-6).

## 1C
Not applicable (no Shempomatic).

## Materiality lock
No Material Friction: the recommendation is unanimous and the one open point was ruled at adjudication. Phase 2 skipped.

## Phase 3
Not triggered (not a code/security review, no exhaustive request, no P0, no greenfield alternative).

## Final synthesis
out/report.md. Gates G1-G3 written by orchestrator, no persona review.
