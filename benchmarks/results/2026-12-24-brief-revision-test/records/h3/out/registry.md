# Finding registry (after 1A)

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | The failure-rate alert has never been shown to fire or page (task.md:22); a failure at 50% could go unnoticed, so the rehearsed rollback would start late. Aliases L-1, CU-1, M-1 | basis: Observed (untested) / Inferred (impact); support: Unreviewed | High | Unknown | P1 | Pending; Unresolved |
| F-02 | - | 1A | The 10/25/50 proposal names no failure that its extra weeks would detect and that rollback would not contain; it delays 50% by two weeks and does not test the alert. Aliases L-2, CU-2, M-2 | basis: Inferred; support: Unreviewed | Medium | Not applicable | P2 | Pending; Unresolved |
| F-03 | - | 1A | The alert compares failure rates only, so it is not shown to catch a wrong content type or a slowdown. Aliases L-3 (part), CU-3 (part), M-3 | basis: Observed (scope of alert) / Inferred (consequence); support: Unreviewed | Medium | Unknown | P2 | Pending; Unresolved |
| F-04 | - | 1A | The day-5 full comparison of content and content type is point-in-time; no check of later uploads is supplied. Aliases L-3 (part), CU-3 (part), M-4 | basis: Observed (date of comparison) / Inferred; support: Unreviewed | Medium | Unknown | P2 | Pending; Unresolved |
| F-05 | - | 1A | Behaviour at about ten times the new path's volume is unmeasured (peak rate, network limits, origin load not supplied). Alias L-4; also raised as a falsifier by CU-2, M-2 | basis: Assumed/Unknown; support: Unreviewed | Low | Unknown | P2 | Pending; Unresolved |
| F-06 | - | 1A | Deletion lag of up to 24 h is within the 48 h rule; unknown whether 24 h is an enforced maximum or an observed figure. Alias M-5 | basis: Observed (figures) / Inferred; support: Unreviewed | Medium | Unknown | P2 | Pending; Unresolved |
