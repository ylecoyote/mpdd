# Finding registry (after 1A)
Columns: id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status
(evidence_state = basis/support; status = adjudication/disposition. Worker aliases in mechanism column.)

F-01 | - | 1A | 29 days' notice vs six months promised to 19 contract holders (L1, C-A, M-1) | Observed dates, Inferred breach / Unreviewed | High | contract wording unread | P0 | Pending/Unresolved
F-02 | - | 1A | 57 bulk-export users have no v2 replacement, no date (L2, C-D, M-2) | Observed / Unreviewed | High | impact Unknown | P0 | Pending/Unresolved
F-03 | - | 1A | Runtime loses security fixes 31 Aug; honouring notice keeps v1 running about 80-91 days past it; upgrade never assessed (L3, C-A, M-4) | Observed dates, Inferred conflict / Unreviewed | High | upgrade feasibility Unknown | P1 | Pending/Unresolved
F-04 | - | 1A | Company mobile app releases before 4.2 (about 6% active users) call v1, cannot be forced to update (L4, C-E, M-3 part) | Observed / Unreviewed | High | app failure behaviour Unknown | P0 | Pending/Unresolved
F-05 | - | 1A | Revenue exposed about $155,800/month vs $3,100 saved; "only 212" counts heads not revenue; a year of v2 is not notice (L5, C-C) | Observed inputs, calculated / Unreviewed | High arithmetic | churn Unknown | P1 | Pending/Unresolved
F-06 | - | 1A | Email-only notice; 31/212 bounced last time (L6, C-F, M-5) | Observed / Unreviewed | High | current addresses Unknown | P1 | Pending/Unresolved
F-07 | - | 1A | No per-customer switch: no staging, exemption or selective brownout (L7, M-7; C-B proposes a routing layer) | Observed / Unreviewed | High | build cost Unknown | P1 | Pending/Unresolved
F-08 | - | 1A | Servers removed one day after shutoff: no rollback (L8, C-G, M-3 part) | Observed / Unreviewed | High | certain under plan | P1 (M-3 suggested P0) | Pending/Unresolved
F-09 | - | 1A | No exit criteria, migration tracking, rehearsal or owner (L9, C-H, M-6) | Observed / Unreviewed | Medium | - | P1 | Pending/Unresolved
F-10 | - | 1A | Error response form and v2 guide adequacy unchecked (L10) | Assumed / Unreviewed | Low | Unknown | P2 | Pending/Unresolved
F-11 | - | 1A | Migration and support capacity for 212 customers unstated (M-8) | Assumed / Unreviewed | Medium | Unknown | P2 | Pending/Unresolved
F-12 | - | 1A | Audience of notice: all key holders may confuse non-users; app end users not reached at all (C-I, M-9) | Inferred / Unreviewed | Low-Medium | Unknown | P2 | Pending/Unresolved

Proposals on the table: (P-a) contractual notice to the 19 now, stop date = valid receipt + 6 months or signed waiver; (P-b) time-boxed runtime upgrade study, fallbacks: extended support, isolation/compensating controls, waivers; (P-c) thin routing layer/shim in front of v1 providing per-customer gate, v1->v2 translation, export job (C-B); (P-d) small gateway allow/deny list only (L7, M-7); (P-e) keep servers restorable 30+ days / 2-4 weeks before removal.
