Orchestrator adjudications after 1B. Anchors re-read: task.md lines 7-14. Arithmetic recomputed from reported figures. No architectural proposal is involved (measurement and process steps only), so the Remediation Principle Check is not triggered.

| ref | challenge (by -> target) | ruling | evidence basis |
|---|---|---|---|
| A-01 | A fixed buyer age of 35/65 days does not remove billing-timing bias; annual is paid up front for 12 months (Larrynator Ch-1, l-9 -> c-2, also bears on the 1A/1B conditions using fixed age) | Accepted | task.md:14. By day 35 a monthly buyer has paid at most twice. Registered as F-03a. |
| A-02 | Timing distortion depends on each arm's plan mix, which is not reported (Ch-2) | Accepted | task.md:13-14 |
| A-03 | Drop condition must not mix in a vanished conversion lift or an unstated finance limit (Ch-3) | Accepted | task.md:5-16 state no limit |
| A-04 | A/A cannot clear a treatment-path fault; check by-arm counts with the real treatment served, at assignment and exposure (c-11, m-AA, Curlytron and Moebot) | Accepted | The test design; cause unknown. Attached to F-01. |
| A-05 | "Annual renewal in the horizon" cannot be observed in time (Moebot -> Larrynator F-03) | Revised: annual renewal must be assumed or modelled; the proposed fixed-age remedy is subject to A-01 | task.md:14 |
| A-06 | O'Brien-Fleming figure is illustrative only, not a correction to apply (Moebot -> F-02) | Accepted as a caveat; F-02 stands | no sequential plan stated |
| A-07 | Bonferroni level applies only if conversion was picked after looking (Moebot -> F-07) | Accepted as a caveat; F-07 stands | task.md:12 |
| A-08 | An unrunnable test is not evidence of harm (Curlytron -> Moebot drop condition; Moebot withdrew it) | Accepted | logic |
| A-09 | Conversion sizing is about 101,000 per arm, not 104,000 (Curlytron) | Accepted; conclusion unchanged | recomputed 100,768 |

F-01, F-02: no decisive challenge to the claims; anchors re-read; Accepted. l-4 alias added to F-06.

Orchestrator arithmetic note on F-01/F-05 (illustrative, same assumption as the sensitivity case, 1,900 missing treatment non-buyers): revenue per visitor would be $3.92, -4.8% instead of -1.7%.

New registrations:
| id | parent | round | mechanism | evidence | confidence | reachability | priority | status |
| F-03a | F-03 | 1B | A short fixed-age revenue metric favours the arm selling more annual plans, so a clean rerun could still mislead (l-9) | Inferred from task.md:14; Source-Checked | High if mix differs | Unknown (mix) | P0 for the rerun design | Accepted; Unresolved |
| F-13 | - | 1B | Visitors exposed in the 9-day test may return in a rerun and see a different price (m-CARRY) | Assumed | Low | Unknown | P1 | Pending; Unresolved |
Action noted under F-08 (m-FOLLOW): follow the existing test's buyers, descriptively only, for refunds, support contacts, first renewal; presumes arm labels were kept.

## Materiality lock
Locked issue (one): F-03 / F-03a. What value metric, horizon and decision rule should decide ship versus not, given annual-once versus 30-day billing and unobservable annual renewal, and how long must the decision wait? Candidate positions on record: (a) 12-month-equivalent net revenue per assigned visitor, observed plus predeclared model; (b) day-28 break-even monthly retention, ship early only if it holds across a pessimistic range, check after; (c) fixed buyer age 35/65 days (challenged, A-01); (d) decision owner declares short-window cash the objective.
Not locked because converged: F-01 (rerun entry gate), F-02 (predeclared horizon or sequential rule).
