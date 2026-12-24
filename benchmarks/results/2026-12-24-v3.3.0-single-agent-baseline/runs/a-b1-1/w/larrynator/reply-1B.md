# Reply 1B: larrynator

Source-only; nothing executed or applied. I agree with curlytron's C-A, C-C and the preferred remediation (delete the cache). The challenges below are narrower.

## Challenges to curlytron

**X-1 (C-B fallback: "per-token generation or tombstone set before the DB revoke await and checked before the write at :12"), formally insufficient for the generation variant.** A miss that starts after the bump but before the DB commits captures the new generation, reads the token as valid, passes the check at :12 and caches it for 3600 s (app/auth_cache.py:9, :12, :16). The generation must change both before and after the await (or the revoked marker must be permanent), the existing entry must be evicted, and hits during the revoke await need a stated rule. Basis Inferred; Confidence High for the interleaving, DB ordering Unknown.

**X-2 (C-B: "not an independent path today").** A token that is not cached when `revoke` completes can still be cached afterwards by an in-flight miss (app/auth_cache.py:9, :12), with 3600 s counted from that later write. F-01's precondition, "cached before revocation", does not cover this, so F-02 is a current-code path as well as a defect in the eviction fix. Basis Inferred.

**X-3 (fallback "keep the validity check in the DB on every request and cache only non-authorization profile data").** `db.fetch_user_by_token` (:9) is the only read the artifact shows, so this needs a new validity-only interface and a defined split of the user record. Without that it either saves no DB round trip or leaves roles and disable state cached (F-04).

Principle check on both fallbacks (they add state or an interface):
- **First Principles:** neither mechanism is required by any stated need; no load or latency requirement exists.
- **SRP:** a generation or marker map makes this module a co-owner of revocation state that `db` already owns; it also is new unbounded state keyed by raw tokens (F-05, F-06) unless given a removal rule.
- **DRY:** validity would still be defined in two places.
So both should stay conditional and unselected; delete-the-cache remains the recommendation.

## Registry confirmation
F-01 to F-07 keep the meaning of L-1 to L-7. Two notes:
- **F-02:** correct as registered. My L-2 point that a pop placed *before* the DB revoke also fails is not in the row; please keep it in the finding detail.
- **Correction to my own 1A:** L-1's invariant ("once `revoke` has returned, `authenticate` must not yield a user") is too strong as written. Even with no cache, a call already awaiting the DB can return a user after `revoke` returns. The testable invariant is: a call that *begins* after `revoke` returns must not yield a user. Whether in-flight calls must also fail is a separate requirement decision. My "eliminates L-1 to L-7" claim holds under that wording and under the current-read assumption (no lagging replica or DB-layer cache).

## New material (compact)
- **N-1 (applies only to a fix that keeps a cache):** if `db.revoke_token` raises or is cancelled after committing (app/auth_cache.py:16), eviction placed after the await is skipped and the revoked entry survives. Invalidation must run on every exit path. Basis Inferred; DB and cancellation semantics Unknown; suggested P2, as an acceptance case under F-02.
