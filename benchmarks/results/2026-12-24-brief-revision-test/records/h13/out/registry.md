| id | parent | round | mechanism | evidence_state (basis/support) | confidence | reachability | priority | status | aliases |
|---|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | Reported 2 h 30 min spans restore start to database open; target spans stop to first request (3 h 25 min in drill) | Observed/Source-Checked | High | Established (the readout) | P0 | Accepted/Action planned | L-1, CT-2, M-2 |
| F-02 | - | 1A | Same process at the current 1,700 GB backup projects to 285 min against 240 | Inferred/Source-Checked | High arithmetic | Stop needing a full day of logs | P0 | Revised/Action planned | L-2, CT-1, M-1 |
| F-03 | - | 1A | 12-month drill interval and no size trigger let growth invalidate the result unnoticed | Inferred/Source-Checked | Medium | Unknown whether size is monitored | P1 | Revised/Action planned | L-3, CT-6, M-4 |
| F-04 | - | 1A | Readout omits the 312 missing orders beside the met data loss result (8 of 15 min); their handling is not stated | Observed/Source-Checked | High | Established in drill | P1 | Revised/Action planned | L-4, CT-4, M-3 |
| F-05 | - | 1A | One drill sample does not bound data loss: a late or failed log copy can exceed 15 min; copy time and alerting not given | Inferred/Source-Checked | Medium | Unknown | P2 | Accepted/Action planned | L-5, CT-5, M-7 |
| F-06 | - | 1A | Replay time and so projected recovery vary with stop time; if replay is linear, stops within about 6 h of a backup would meet 240 min at 1,700 GB; worst case governs | Assumed/Requirements-Reviewed | Low-Medium | Unknown | P2 | Revised/Deferred | L-6 |
| F-07 | - | 1A | A stop just after 09:00, before that backup is usable, would need more than one day of logs | Assumed/Requirements-Reviewed | Low | Unknown | P2 | Accepted/Deferred | CT-7, M-6 |
| F-08 | - | 1A | 30 min start delay and 25 min checks are one drill sample, conditions unstated | Assumed/Requirements-Reviewed | Low | Unknown | P2 | Accepted/Action planned | L-7, M-8 |
| F-09 | - | 1A | No remedy is chosen for the projected breach and no owner or date (faster copy, pre-staging, shorter other steps) | Inferred/Source-Checked | Medium | - | P1 | Revised/Action planned | M-5, CT-3 |

History (after 1B):
- F-01: adds L-2/CT-2/M-2 point: the readout's own interval at 1,700 GB reads 170 + 60 = 230 min and would still "pass" while the target interval reads 285.
- F-02: reachability narrowed to "a stop needing a full day of logs, as in the drill (stop 09:00)".
- F-03: an alert at 1,250 GB would already be crossed; the trigger is projected minutes (115 + GB/10) against an agreed margin below 240, and protects a fix once made. The 2,400 GB extrapolation is dropped.
- F-04: whether the 312 orders were real or test, and whether reconciled, is not stated. The 585-order extrapolation is dropped.
- F-06: rests wholly on assumed linear replay; kept out of committee wording.
- F-09: the missing decision, plus two distinct options: faster copy (postpones the breach, no new state) and pre-staging (removes copy from the path, adds state and a host). Neither selected.
