# Finding registry (after 1A)

id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status
---|---|---|---|---|---|---|---|---
F-01 | - | 1A (C-1, L-1, M-1) | Busiest client: 4 calls at t=0 open a window per process; batch straddles the reset; 196 supplier calls in about 10 s; account suspended 24 h | Inferred (arithmetic on supplied facts) / Unreviewed | High | Stated pattern | P0 | Pending / Unresolved
F-02 | - | 1A (C-2, L-2, M-2) | Any client: a 60 s span can overlap two fixed windows per process, so up to 4 x 2 x 25 = 200 calls; LIMIT x 4 = 100 is not the enforced bound | Inferred / Unreviewed | High | Any caller timing bursts around a reset | P0 | Pending / Unresolved
F-03 | - | 1A (M-3, and margins in C-2, L-1) | Limiter counts at send, supplier counts at receipt; a bound of exactly 120 in 60 s has no allowance for delivery delay variation (size not supplied) | Inferred / Unreviewed | Medium | Unknown | P2 | Pending / Unresolved
F-04 | - | 1A (C-4, L-3, M-4) | Process restart loses counts, granting a fresh allowance inside the supplier's 60 s | Inferred / Unreviewed | Medium | Unknown (restart frequency not supplied) | P2 | Pending / Unresolved
F-05 | - | 1A (C-5, L-4, M-5) | lookup rejection/timeout has no visible handling; http and supplier modules not shown | Assumed / Unreviewed | Low | Unknown | P2 | Pending / Unresolved
F-06 | - | 1A (C-6, L-5) | Date.now() forward step ends windows early | Inferred / Unreviewed | Low | Unknown | P2 | Pending / Unresolved
