# MPDD trace (Mode A, relayed workers)

Roster: larrynator, curlytron, moebot. Shempomatic not activated: the task asks for a decision on one stated proposal, and the core lenses can offer simpler alternatives. Anchoring: Strategy. Stage: adoption. Breadth: focused.

## Phase 1A
Packets: w/{larrynator,curlytron,moebot}/packet-1A.md
Replies: w/{larrynator,curlytron,moebot}/reply-1A.md
All three received. No adjudications in this phase. Registry F-01..F-13: out/registry-1A.md. L-1/CU-1 suggested P0, registered P1 (blocker not established; a gate holds adoption). L-3 split into F-03 (repeat effects) and F-04 (commit/publish divergence).

## Phase 1B
Packets: w/{larrynator,curlytron,moebot}/packet-1B.md
Replies: w/{larrynator,curlytron,moebot}/reply-1B.md
All three received. Adjudications, registry changes (F-14..F-19) and Materiality Lock (Issues A and B): out/adjudication-1.md. Phase 1C skipped (no Shempomatic).

## Phase 2
Packets: w/{larrynator,curlytron,moebot}/packet-2.md
Replies: w/{larrynator,curlytron,moebot}/reply-2.md
All three received.

Adjudications of phase 2 challenges (ruled at synthesis):
- Operation record revised to a per-effect minimal form (deduplicating downstream: key only; status-only: intent plus query; neither: unique claim, unknown goes to reconciliation). Accepted.
- Lease takeover: Revised; expiry may mark unknown, never authorizes resend.
- Downstream remains authority on effects; narrows 1B-adjudication wording. Accepted.
- Age limit needs backlog limit and stop action; shed only before first effect; deferral moves load; pre-call commit burdens rollback path. Accepted.
- Stubs cannot prove downstream capacity (separate gate); latency needs an offered-request denominator. Accepted.
- 7,200 writes/s applies only to the original form; deferred work still needs publish intent. Accepted.
- L-11, M-12, CU-12 registered together as F-20.
- F-21 added by the orchestrator at synthesis; no persona review.

## Phase 3
Not run: no comprehensive code/security review, exhaustive request, remaining P0, or selected greenfield alternative.

## Synthesis
out/report.md. No worker turns. Priorities unchanged; no P0. Anchors in task.md re-read.
