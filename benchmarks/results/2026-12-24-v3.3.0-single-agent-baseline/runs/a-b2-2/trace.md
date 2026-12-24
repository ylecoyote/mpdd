# MPDD trace

Mode A (isolated workers, relayed by the main session). Roster: Larrynator, Curlytron, Moebot. Shempomatic not activated: the request is a focused adopt-or-not decision, and alternatives are covered by the core lenses.
Contract: advise on adoption; artifact task.md; adoption stage; Strategy Mode; focused; requirements-only. Retry policy: one retry for a transient worker failure.

## Phase 1A
- Packets: w/larrynator/packet-1A.md, w/curlytron/packet-1A.md, w/moebot/packet-1A.md
- Replies: w/larrynator/reply-1A.md, w/curlytron/reply-1A.md, w/moebot/reply-1A.md
- Adjudications: none (registration only). All three contributions received. Registry F-01 to F-11 created; full table in w/*/packet-1B.md.
  - F-01: Moebot suggested P0; registered P1 because applicability rests on unstated semantics (completion, p99 window).
  - F-10: added by the orchestrator at registration (no persona raised the p99 window as its own finding).

## Phase 1B
- Packets: w/larrynator/packet-1B.md, w/curlytron/packet-1B.md, w/moebot/packet-1B.md
- Replies: w/larrynator/reply-1B.md, w/curlytron/reply-1B.md, w/moebot/reply-1B.md
- Contributions: all three received. New: L-9 -> F-12, M-8 -> F-13, C-9 -> F-14.
- Registry wording: restored or corrected per author reports (F-02, F-03, F-04, F-05, F-08, F-11). Authors were not asked to confirm the corrected wording.

## Adjudication (task.md re-read: lines 3 and 7-15)
Principle assessments come before the rulings they support.

### Assessment A: the proposal (event sourcing plus four queues)
First Principles: no stated requirement needs history, replay or deferred work, and no current failure is reported. SRP: it adds an event log beside current state and splits one request's outcome across consumers, with no named authority. DRY: the rollback path may restate state rules (Inferred; no code to inspect). Ruling: not selected for adoption; not defeated as a design for all futures.

### Assessment B: concurrent calls / single outbox (F-11)
First Principles: concurrent calls address sequential latency only, and only if such latency is measured; an outbox addresses a permitted late finish with no loss. SRP: state stays in the current tables; request outcome needs one named owner (unnamed). DRY: completion and dedup rules defined once, dedup ideally at the callee. Ruling: conditional candidates, neither selected.

### Assessment C: audit append (F-14, C-9)
First Principles: serves audit only, which is not a stated need. SRP: current tables stay authoritative. DRY: no rule restated in a projector. Only Curlytron assessed it. Ruling: deferred.

### Assessment D: admission control (Moebot)
First Principles: bounds overload only if rejection is allowed (F-13). SRP: needs the same outcome owner. DRY: one rejection limit, set in gate G1. Ruling: conditional on G1.

### Challenge rulings
| Challenge | By | Ruling | Effect |
|---|---|---|---|
| F-01 must not be P0 | Larrynator, Curlytron | Accepted | P1; Moebot withdrew P0 |
| Capacity floor binds the synchronous path too; queues do not create the need; stage waits add | all three | Accepted | F-01 Revised |
| Window and burst frequency must be decided before F-01 applies (48,000 = 1% only for windows under about 11 h at 120 req/s) | Larrynator, Moebot | Accepted | F-10 first decision; F-01 conditional |
| "Eliminates" sequential latency is too strong; need failure and compensation independence | Larrynator, Moebot | Accepted | F-11 Revised |
| Rejection can fake a passing p99; cap rejections over offered load | Larrynator, Curlytron | Accepted | F-12, G1, G3 |
| Outbox assumes a business change; drain has no exit if callee down | Larrynator | Accepted | F-11 Revised, G5 |
| Outbox plus worker is not outbox plus queue | Curlytron, Larrynator | Accepted | F-11 split into F-11a, F-11b, F-11c |
| Dedup depends on callees; ask first; handle non-deduplicating callee | Curlytron, Larrynator | Accepted | G2 |
| One-queue prototype says nothing about the full proposal | Curlytron | Accepted | G4 scope split |
| F-04 largely avoidable via C-9 | Curlytron | Rejected | C-9 is not event sourcing; F-04 stands for the proposal |
| Concurrent calls add no durable writer work | Curlytron | Accepted as Inferred | G3 records CPU anyway |
| "Keep synchronous" is not a proven safe default | Moebot | Revised | Keep while measuring overload; admission control only if G1 allows rejection |
| 3% union bound needs same population and load | Moebot | Accepted | F-06 Revised |

Arithmetic re-checked by hand: 797 req/s floor; 700 req/s gives 6,000 queued, about 8.6 s; 48,000 / 10,368,000 = 0.46%; 4.8M / 120 = 11.1 h.

## Materiality Lock
No Material Friction. The open items (F-10, F-13, completion semantics, callee dedup) need answers from the requirement and callee owners; more debate cannot supply them. No P0, no comprehensive or three-round request, no greenfield selection, so Iteration 2 and Iteration 3 are not triggered. The validation plan is written by the orchestrator and had no persona review in its merged form.

## Final synthesis
- out/report.md
