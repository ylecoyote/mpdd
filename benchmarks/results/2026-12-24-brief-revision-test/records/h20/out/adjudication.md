# Adjudication and Materiality Lock (after 1B)
Anchors re-read in task.md by the orchestrator: 365-day payment contract; "not stored anywhere else"; "cannot be recovered"; per-type periods; 5,200/5,148/49/3 searches; 23-day longest of 14 incidents; 1 February; volumes and price. Arithmetic recomputed: 146 TB=$3,650; 12 TB=$300; 13.34 TB=$333.50.

| Challenge | Ruling |
|---|---|
| Larrynator and Curlytron on MB-2: hold/export cannot recover entries already deleted before late discovery | Accepted: partial mitigation only |
| Moebot on L-2: cheaper control than longer retention omitted | Revised: hold/export added to F-02 as partial control; support in log system unknown |
| Moebot on L-4: add routing check; Payment >= 365, not exact | Accepted |
| Larrynator on CU-5: criterion is no payment entry younger than 365 days deleted | Accepted |
| Curlytron on moebot reject trigger: delay only application/web | Accepted |
| Moebot on L-3 priority | Accepted: P2 |
| Larrynator: F-05 duplicates F-03 | Accepted: F-05 Duplicate of F-03; F-03 carries "take visit counts from reporting system" |
| Curlytron: nobody names who decides the incident-tail risk | Accepted |

Open difference (condition vs recommendation for late discovery). Principle check first: hold/export is a new procedural step owned by the security team; it contains one path only and relies on an unestablished capability. A longer period is an existing setting with no new mechanism, at $555/month for 90 days (illustrative). Ruling: before 1 February a person with authority over incident risk (not named in the text; security team input) either accepts the 30-day window for application/web or sets a longer period. Hold/export at incident open is recommended, not a condition. Because F-02 is not established it stays P1; a decision gate holds the application/web cut.

Lock: zero issues for Phase 2 (No Material Friction: remaining difference is a risk decision, no further analysis can supply the missing frequency). Phase 3 runs because the proposal as written carries a P0 (F-01).
