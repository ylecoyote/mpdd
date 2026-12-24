# Larrynator: Iteration 1B (informed critique of curlytron)

## Challenges

**C1 (CUR-3 fallback and R-2: the generation scheme is underspecified).** A per-token generation captured before the fetch and rechecked before the write and on each hit is sound only if `revoke` bumps it *after* the db commit: with bump-then-commit, a fill can capture the new generation, read the still-valid row, and be accepted on every later hit (auth_cache.py:9, :12, :16). Commit-then-bump still needs a stated failure rule, because a commit followed by a failed bump leaves the revoked entry live until the TTL ends. *Basis: Inferred from the proposed design; nothing implemented.*

**C2 (CUR-3 and R-2: coverage of other invalidations).** CUR-3 says deletion removes M-3, but the stated condition is only that `fetch_user_by_token` rejects *revoked* tokens; removing M-3 also requires it to reject expired tokens and disabled accounts and to return current user data. A revocation generation in the fallback would not cover expiry, disablement or role change at all unless those writers bump it too, so it does not close F-04. *Basis: Inferred; db semantics Unknown.*

**C3 (CUR-2, scope of the widening claim; minor).** "A token holder can widen the window by sending concurrent requests" applies only when a lookup misses (cold, expired or just evicted): a live hit at :6-8 starts no fetch and therefore no write-back. The mechanism itself stands, and I see nothing material to challenge in CUR-1.

## Registry check
- L-1 → F-01: meaning kept.
- L-2 → F-02: core meaning kept. One point is not in the row: popping *before* `db.revoke_token` is also insufficient, since a miss during that await can re-fill before commit. It should stay with F-02's remediation record. On confidence: mine was High that the source permits the interleaving, with reachability Unknown; the row's Medium-High is compatible if it covers the end-to-end failure.
- L-3 → split into F-03 and F-04: meaning kept across the two.
- L-4, L-5, L-6 → F-06, F-07, F-08: meaning kept.

## New material finding (compact)
- **L-7** (suggest P2): the cached `user` object is returned by reference (:8, stored at :12, same object returned at :13), so a caller that mutates it, for example by attaching request-scoped permissions, changes what later requests with that token receive. This is distinct from F-04, which concerns staleness against the db. *Basis: Observed shared reference; Inferred impact. Reachability Unknown (user type and callers not supplied).* Removed by R-1, provided `fetch_user_by_token` returns a fresh object.
