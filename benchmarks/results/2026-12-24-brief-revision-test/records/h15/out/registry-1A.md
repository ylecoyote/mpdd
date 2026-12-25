# Finding registry after 1A

Priorities are the orchestrator's. Support is Unreviewed until adjudication. Status is adjudication / disposition.

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | The split leaves average night pages per engineer at 15 per 24 weeks, so the aim of at least half is not met | Inferred / Unreviewed | High | Follows if page volume and alert rules stay as now | P0 | Pending / Unresolved |
| F-02 | - | 1A | The split doubles on-call weeks per engineer (3 to 6) and on-call pay ($9,600 to $19,200 per 24 weeks) | Inferred / Unreviewed | High | Follows if pay rule stays | P1 | Pending / Unresolved |
| F-03 | - | 1A | One disk alert makes 78 of 120 night pages although its fix waits for the next working day; limiting it to 08:00-20:00 would leave 42 (5.25 each, 65% cut) | Observed counts, Inferred effect / Unreviewed | High arithmetic, Medium future | Uses a stated tool setting | P1 | Pending / Unresolved |
| F-04 | - | 1A | With the limit, a disk that fills much faster than any past case is not paged until the window opens | Assumed / Unreviewed | Low | Unknown | P1 | Pending / Unresolved |
| F-05 | - | 1A | Held disk alerts move into the day: day pages rise from 48 to as many as 126; total pages do not fall | Inferred / Unreviewed | Medium | Likely if each held alert is still sent | P2 | Pending / Unresolved |
| F-06 | - | 1A | Mean night acknowledgement rose from 4 to 7 minutes; slowest 12 of 15 allowed; cause not given | Observed / Unreviewed | High for the figures | Not applicable | P2 | Pending / Unresolved |
| F-07 | - | 1A | 5.25 is an average over one 24-week sample; per-engineer counts and future mix may differ | Assumed / Unreviewed | Medium | Unknown | P2 | Pending / Unresolved |
| F-08 | - | 1A | The calendar is published 12 weeks ahead, so a rota change may not start for up to 12 weeks | Inferred / Unreviewed | Low | Unknown (freeze not stated) | P2 | Pending / Unresolved |
| F-09 | - | 1A | Limiting the wrong alert, or other disk alerts, would hold something urgent | Assumed / Unreviewed | Low | Unknown | P2 | Pending / Unresolved |
| F-10 | - | 1A | A limit to working hours (not 08:00-20:00 daily) would hold pages over non-working days toward the 9-day margin | Assumed / Unreviewed | Low | Depends on window chosen and on whether the tool can exclude days | P2 | Pending / Unresolved |

Aliases: F-01 = L-1, CU-1, MB-1. F-02 = L-2, CU-2, MB-2. F-03 = L-3, CU-3, MB-3. F-04 = L-4, CU-3 limits, MB-3(a). F-05 = L-8, CU-4, MB-4. F-06 = L-5, CU-5, MB-6. F-07 = L-6, CU-7, MB-5. F-08 = L-7, CU-6, MB-7. F-09 = MB-3(c). F-10 = MB-3(b).

Note from registration: several task.md line numbers in Moebot's 1A do not match the file (the facts are on lines 11-23; the memo paragraph is line 7).
