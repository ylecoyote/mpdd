# Trace (Mode A, relayed workers)

Roster: larrynator, curlytron, moebot. Shempomatic not added: a focused run/hold/drop review of a concrete plan, where zero-based exploration would not materially help. Anchoring: Hybrid. Stage: release. Retry policy: one retry for a transient failure.

## Phase 1A
Packets: w/{larrynator,curlytron,moebot}/packet-1A.md
Replies: w/{larrynator,curlytron,moebot}/reply-1A.md
Adjudication: all three received; all recommend hold. Findings registered as F-01..F-05 (out/registry.md). Priorities assigned: F-01 P0, F-02..F-04 P1, F-05 P2.

## Phase 1B
Packets: w/{larrynator,curlytron,moebot}/packet-1B.md
Replies: w/{larrynator,curlytron,moebot}/reply-1B.md
Adjudication: full record in out/adjudication.md. Nine challenges ruled; one remedy detail rejected (vacuous resume gate). F-06 added. No Material Friction; Phase 2 skipped; Phase 3 triggered by the remaining P0.

## Phase 3
Packets: w/{larrynator,curlytron,moebot}/packet-3.md
Replies: w/{larrynator,curlytron,moebot}/reply-3.md
Adjudication: accepted write-once ID list, zero-drop stop condition, queue gate, invoice-retry gate (F-07, F-08 registered, Pending). No persona disputed rulings 1-9. The orchestrator's "filter after queueing starts" addition was withdrawn (the live 30-day check already covers the gap); not re-put to personas.

## Final synthesis
out/report.md. Recommendation: HOLD. Worker turns: 9 (3 workers x phases 1A, 1B, 3).
