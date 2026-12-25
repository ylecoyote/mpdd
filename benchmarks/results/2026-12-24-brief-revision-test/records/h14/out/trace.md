# Trace

Mode A with relayed workers: Larrynator, Curlytron, Moebot. Shempomatic not activated (bounded go/change/wait decision; no zero-based design need). Anchoring mode: Strategy. Decision stage: adoption/release. Retry policy: one retry for a transient failure.

## 1A
Packets: w/{larrynator,curlytron,moebot}/packet-1A.md. Replies: w/{larrynator,curlytron,moebot}/reply-1A.md.
All three received. Registered F-01 to F-06 (out/registry.md). Priority set at registration: F-01 P0 (Curlytron suggested P1; the plan as written is a release blocker on supplied facts). No adjudications yet.

## 1B
Packets: w/{larrynator,curlytron,moebot}/packet-1B.md. Replies: w/{larrynator,curlytron,moebot}/reply-1B.md. All received. Each confirmed registry meaning (F-02 widening accepted; F-03 Medium accepted). No new findings.

## Adjudications after 1B (anchors task.md:8, 9, 13, 15-22 re-read by orchestrator)

Principle assessment before rulings on F-01: First principles: no unexpired old-format session may exist at cut-over. SRP: the 4.8 session writer owns the format. DRY: use the existing setting; no second converter or dual reader. It is an existing switch; no debt added.

- A-1 (Larrynator vs CU-1 priority P1): Accepted. F-01 stays P0; Curlytron concedes. Plan as written has no step enabling the setting (lines 7-9) and lines 17-19 make sessions created before the switch and still unexpired unreadable.
- A-2 (Moebot, Curlytron vs "demanded at once"): Accepted. 100 help-desk hours is total work if 1,200 old-format sessions need a code; peak rate, arrival pattern, staffing and outage length are Unknown. F-01 wording revised.
- A-3 (Curlytron, Moebot vs release condition "on since 25 May"): Accepted. Condition: setting on, on every running 4.8 instance, without interruption for at least 14 full days before the release hour. Instance count not supplied. F-01 revised. Latest switch for 8 June: 25 May at the release hour; latest for a 30 June release: 16 June (no margin).
- A-4 (Curlytron vs G-2 success-only cases; Moebot vs missing rollback case): Accepted. Check needs a rejected control (old-format session on 5.0) and the 5.0-session-on-4.8 case. F-02 revised to cover both directions.
- A-5 (Larrynator vs CU-5 mechanism): Accepted in part, finding Revised. The text does not say the session format is one of the 41 listed changes, so it does not show the trial missed a listed change. F-06 stays P2, Unknown: a read of the 41 changes for persisted state; not a release gate.
- F-03 confidence Medium (Moebot accepts). F-04, F-05: unchallenged, anchors re-read: Accepted.

## Materiality Lock
No Material Friction: no unresolved disagreement on recommendation, priority or remedy. Phase 2 skipped.
Phase 3 is triggered: F-01 is a remaining P0 operational flaw in the plan as written.
## 3
Packets: w/{larrynator,curlytron,moebot}/packet-3.md. Replies: w/{larrynator,curlytron,moebot}/reply-3.md. All received. No new findings.
Synthesis: gates G-1 to G-3 adopted from Moebot (G-2 also traced to F-01); Curlytron put-back-target simplification and Larrynator bound adopted; Moebot slip-past-16-June escalation adopted as a suggestion, not cross-critiqued.
Final dispositions: see out/report.md section 5 (out/registry.md holds the 1A registration state).
