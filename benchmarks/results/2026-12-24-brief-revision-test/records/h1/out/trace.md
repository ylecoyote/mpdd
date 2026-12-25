# MPDD trace

Mode A (relayed isolated workers). Roster: Larrynator, Curlytron, Moebot. Shempomatic not added: routine bug review of a small handler. Retry policy: one retry for a transient worker failure. Anchoring: Artifact.

## Phase 1A
Packets: w/{larrynator,curlytron,moebot}/packet-1A.md
Replies: w/{larrynator,curlytron,moebot}/reply-1A.md. All three received. Registry: out/registry.md (F-01 to F-13).
Adjudications at this point: none; deduplication only (aliases recorded in registry).

## Phase 1B
Packets: w/*/packet-1B.md (all 1A contributions plus registry).
Replies: w/*/reply-1B.md. All three received; F-14, F-15 added.

## Adjudication and Materiality Lock
See out/adjudication.md. No Material Friction; 1C not run (no Shempomatic); 2 skipped.

## Phase 3
Packets: w/*/packet-3.md.
Replies: w/*/reply-3.md. All three received; no new findings, no disagreement with adjudications.

## Synthesis adjudications
- Conflict result: Moebot's "200 only after durably parked, else non-2xx" chosen over Larrynator (500) and Curlytron (409); Larrynator's patch edited so `conflict` and `rejected` park. Merged patch not persona-reviewed.
- G4 parked-refund oracle added by orchestrator.
- Final dispositions in out/report.md section 2.
Working files: out/registry.md, out/adjudication.md. Report: out/report.md.
