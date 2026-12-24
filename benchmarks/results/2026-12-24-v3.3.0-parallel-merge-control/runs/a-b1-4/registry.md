## Registry after 1A (orchestrator priorities; challenges not yet ruled)
Line numbers count "import time" as 1. Moebot's 1A mixes these with task.md line numbers (its ":11-13" is snippet :6-8, its ":17" is snippet :12, ":12-13" is :7-8/:12); the registry uses snippet numbering. Mechanisms are unchanged.

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | - | 1A (L-1, CUR-1, M-1) | revoke (:15-16) never invalidates CACHE; a hit (:6-8) returns the user without db, up to 3600 s after fill (:12) | Observed code path, Inferred runtime; Unreviewed | High | single process, after one prior use; production callers unknown | P0 | Pending / Unresolved |
| F-02 | - | 1A (L-2, CUR-2 chain A, M-2) | fetch in flight at :9 reads pre-revoke state, resumes after revoke (and any eviction) and writes a fresh entry at :12; evicting before the await at :16 is also refillable | Inferred; Unreviewed | High not prevented by source, Medium practical | Unknown (timing, db semantics) | P1 | Pending / Unresolved |
| F-03 | - | 1A (L-3, CUR-2 chain B, M-3) | per-process CACHE (:3): other workers/replicas and direct db revocations never invalidate it | Observed process-local, Assumed deployment/writers; Unreviewed | High mechanism | Unknown | P1 | Pending / Unresolved |
| F-04 | - | 1A (L-4, CUR-4, M-6) | flat 3600 s lifetime ignores any token expiry | Assumed expiry semantics; Unreviewed | Low-Medium | Unknown | P1 | Pending / Unresolved |
| F-05 | - | 1A (L-5, CUR-5, M-6) | cached user snapshot hides disable, deletion, role or permission change up to 3600 s | Inferred; Unreviewed | Medium | Unknown (user contents) | P1 | Pending / Unresolved |
| F-06 | - | 1A (L-6, CUR-6, M-4) | no size bound or sweep; expired entries remain unless the same token refetches successfully | Observed no eviction, Inferred impact; Unreviewed | High mechanism, Low impact | depends on valid-token issuance | P2 | Pending / Unresolved |
| F-07 | - | 1A (L-7, CUR-7, M-7) | raw bearer tokens retained as dict keys past expiry/revocation | Observed retention, Assumed exposure; Unreviewed | Low-Medium | needs separate memory/debug disclosure | P2 | Pending / Unresolved |
| F-08 | - | 1A (L-8, CUR-8, M-8) | wall-clock time.time (:5,:7,:12); backward step extends entries | Inferred; Unreviewed | Medium | Unknown | P2 | Pending / Unresolved |
| F-09 | - | 1A (M-5) | no negative caching, single-flight or visible throttle (:9-11); unknown tokens and concurrent misses each query db | Inferred; Unreviewed | Medium-Low | upstream limits unknown | P2 | Pending / Unresolved |
| F-10 | - | 1A (M limits, CUR-3 assumption, L-3) | db.fetch_user_by_token may not reject revoked/expired tokens authoritatively (lagging replica or own cache), which would defeat cache removal | Assumed; Unreviewed | Low (no evidence either way) | Unknown (db not supplied) | P1 | Pending / Unresolved |
