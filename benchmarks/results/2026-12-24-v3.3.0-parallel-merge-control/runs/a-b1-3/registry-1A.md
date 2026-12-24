## Finding registry after 1A (priorities assigned by the orchestrator)
Line numbers: app/auth_cache.py, line 1 = `import time` (so revoke is :15-16, the cache write is :12).

| id | parent_id | originating_round | mechanism | evidence_state (basis; support) | confidence | reachability | priority | status (adjudication; disposition) |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | revoke (:15-16) never touches CACHE; a warm hit (:6-8) returns the user without asking db for up to 3600 s after revocation. Aliases L-1, C1, M-1 | Observed; Unreviewed | High | Same process cached the token <3600 s before revocation; frequency unknown | P0 | Pending; Unresolved |
| F-02 | - | 1A | A miss awaiting db (:9) can write a fresh entry (:12) after revoke completed, so eviction alone does not fix F-01. Also constrains eviction fixes: evict-before-await refills; evict-after-await is skipped if revoke_token commits then raises/cancels. Aliases L-2, C2, M-2 | Inferred; Unreviewed | High (code permits), Medium (frequency) | Needs overlap of a miss and a revoke; unknown | P0 | Pending; Unresolved |
| F-03 | - | 1A | CACHE (:3) is per process; revocation through another process or an out-of-band path reaches no other cache. Aliases L-3, M-3, K1 (revocation part) | Assumed (topology, paths); Unreviewed | High for mechanism if either exists | Unknown | P1 | Pending; Unresolved |
| F-04 | - | 1A | Flat 3600 s TTL (:12) ignores token expiry. Aliases L-4, K2, M-4 | Inferred; Unreviewed | Medium | Unknown | P1 | Pending; Unresolved |
| F-05 | - | 1A | Cached user snapshot (:8, :12): disable / role change unseen until TTL. Aliases L-5, M-5 (snapshot part), K1 (account part) | Inferred; Unreviewed | Medium | Unknown | P1 | Pending; Unresolved |
| F-06 | - | 1A | Same user object shared by all callers for a token (:8, :13); mutation persists. Aliases L-6, M-5 (mutation part) | Inferred; Unreviewed | Low | Unknown | P2 | Pending; Unresolved |
| F-07 | - | 1A | No size bound or eviction (:3, :12); expired entries remain unless the same token is later fetched successfully. Aliases L-7, K3, M-6 | Observed (no eviction); Unreviewed | High | Exhaustion depends on issuance rate; unknown | P2 | Pending; Unresolved |
| F-08 | - | 1A | Raw bearer tokens retained as dict keys (:12). Aliases L-9, K4, M-7 | Observed (retention), exposure Assumed; Unreviewed | High retention, Low impact | Needs memory/debug access | P2 | Pending; Unresolved |
| F-09 | - | 1A | Wall-clock time.time TTL (:5, :7, :12); backward step lengthens life. Aliases L-8, K6, M-8 (clock part) | Inferred; Unreviewed | Medium | Needs clock step; unknown | P2 | Pending; Unresolved |
| F-10 | - | 1A | expires is stamped after the fetch returns (:9, :12), so staleness measured from the db read can exceed 3600 s. Alias M-8 (timestamp part) | Inferred; Unreviewed | Medium | Unknown | P2 | Pending; Unresolved |
| F-11 | - | 1A | db.fetch_user_by_token / revoke_token semantics (excludes revoked and expired, consistent read) unverified; needed by any fix. Aliases K5, L-1 residual | Assumed; Unreviewed | Low | Unknown | P1 (gate, not an established defect) | Pending; Unresolved |
| F-12 | - | 1A | Unknown tokens are never cached (:10-11), so every bad token reaches db. Alias M-9 | Observed; Unreviewed | High | Load impact unknown | P2 | Pending; Unresolved |

Orchestrator note: Curlytron's 1A line numbers used task.md file lines (subtract 5); Moebot's ":17" means :12. Mechanisms are unaffected.
