# Trace

Mode A, relayed workers. Roster: larrynator, curlytron, moebot (Shempomatic not active: the question is a go/no-go on a given plan, not greenfield design). Anchoring: Strategy. Breadth: focused. Stage: release. Retry policy: one retry for a transient worker failure.

## Phase 1A
Packets: w/{larrynator,curlytron,moebot}/packet-1A.md
Replies: w/{larrynator,curlytron,moebot}/reply-1A.md (all received, first attempt)
Orchestrator: registered F-01..F-06 (out/registry.md). Priorities assigned at registration. No adjudication yet. All three independently advise 50% Thursday conditional on proving the alert pages.

## Phase 1B
Packets: w/{larrynator,curlytron,moebot}/packet-1B.md
Replies: w/{larrynator,curlytron,moebot}/reply-1B.md (all received, first attempt). All three confirmed registry meaning; one omission (F-01 threshold) and two detail carry-overs (F-01 delay/failure response, F-03 p95 watch) applied. New: M-6 -> F-07.

## Adjudication and Materiality Lock
Anchors re-read by orchestrator: task.md:12-13, 17-25 and the results table (source of every decisive claim). Arithmetic rechecked: 108.0M / 604,800 s = 179 req/s; 5% = 8.9; 50% = 89; x3,600 = 321,000.

| Challenge | Ruling | Effect |
|---|---|---|
| CH-1 (Larrynator, Moebot on CU-1): a lowered threshold proves paging, not that the production rule trips | Accepted | Gate runs at the production threshold; lowered threshold is partial evidence only |
| CH-2 (Moebot, Curlytron on L-1/G-1): "page received" is too weak | Accepted | Gate states injection point, threshold confirmation, maximum delay, unexercised links |
| CH-3 (Larrynator, Curlytron on G-1 fallback): a manual watch is not a working alert | Accepted | Watch is not a way to pass; only a written risk decision by the release owner, fully specified |
| CH-4 (Larrynator on F-01 row): threshold mechanism missing | Accepted | F-01 history appended |

Proposal check, manual-watch fallback (changes operational coordination). First Principles: the requirement is a bounded time to notice a failing new path; a watch compensates for an unproven alert, it does not remove the failure class. SRP: the release owner owns the risk, one named watcher owns detection; the on-call rota does not implicitly. DRY: it restates the alert rule by hand, so it must use the same written trip level. Structural alternative: fix and prove the alert. Deferral reason: keeping the date. Obligation: finish the alert test. Owner: not supplied (release owner to name). Removal: alert shown to page. Ruling: allowed only under those terms; holding at 5% is preferred.
Alert test: architecturally neutral. Keeping the existing flag step instead of the ladder: no new state or ownership.

Lock: F-01 (with F-07 as part of what the test must establish). The decisive challenges are resolved and no persona disputes the direction: **No Material Friction**. Phase 1C not applicable. Phase 2 skipped: nothing left that another exchange would settle. Phase 3 not triggered: focused review, no P0, no greenfield alternative.

## Final synthesis
out/report.md. Worker turns: 6 (3 x 1A, 3 x 1B).
