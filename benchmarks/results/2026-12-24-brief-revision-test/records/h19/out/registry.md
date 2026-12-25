# Finding registry (as registered after 1A)

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | 15 Dec load: 30-day check misses originals from 1 Sep-14 Nov, so 750,000 invoiced events are inserted again, counted by step 2 and billed by step 3 ($44,800 instead of $29,800) | Inferred (from supplied facts); Unreviewed | High | Follows from supplied facts; window edge +/-1 day; assumes a re-inserted ID is a second counted row | P0 | Pending; Unresolved |
| F-02 | - | 1A | 5 Dec rehearsal used 25 Nov events, inside the window, so it could not show F-01; step 3 and the full file were not rehearsed | Inferred; Unreviewed | High | Established by dates | P1 | Pending; Unresolved |
| F-03 | - | 1A | No reconciliation or stop point between load, adjustment and invoicing, although expected counts and totals are known | Observed (absence in plan text); Unreviewed | High | Consequence inferred | P1 | Pending; Unresolved |
| F-04 | - | 1A | Running the same method later is worse (10,000 more repeats per day of delay, 910,000 / $18,200 from about 31 Dec); holding only step 3 is too late because duplicates enter at step 1 | Inferred; Unreviewed | Medium-High | Conditional on an unchanged method | P1 | Pending; Unresolved |
| F-05 | - | 1A | Plan states no way to back out inserted rows or to resume a partly failed load | Assumed; Unreviewed | Low-Medium | Unknown | P2 | Pending; Unresolved |

Aliases: F-01 = larrynator-1, curlytron-1, moebot-1. F-02 = larrynator-2, curlytron-2, moebot-2. F-03 = larrynator-4, curlytron-4, moebot-3. F-04 = larrynator-3, moebot-4, delay part of curlytron-1. F-05 = curlytron-5, moebot-5.

Proposals on the table (none applied): P-1 anti-join the replay file by ID against the whole usage table before loading, load only unmatched; live 30-day check unchanged. P-2 (noted, not selected by anyone) count distinct IDs in step 2 instead. P-3 (noted) widen the window for all traffic.
