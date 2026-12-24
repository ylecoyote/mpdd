# Larrynator: Iteration 1B (cross-critique of Curlytron)

Lines use app/auth_cache.py numbering (line 1 = `import time`). Source-only; nothing executed.

## Challenges

1. **C1 / F-01 and C2 / F-02: these hold.** The hit path (:6-8) and the await-then-write gap (:9, :12) support both, including that a bare `pop` does not close the race; no challenge to mechanism or P0.

2. **C3 (affects F-04, F-05, F-11): "removes K2" is conditional, and the preconditions listed under C3 are too narrow.** They require only that `fetch_user_by_token` reject *revoked* tokens, but removing :12 fixes token expiry only if the query also rejects expired ones, and fixes account disable or role change (F-05, K1) only if it returns current user state; K5 names expiry, so the F-11 gate should carry all three: revoked, expired, current principal, each on a consistent read.

3. **C3 invariant: Curlytron's wording is better than mine and should be the acceptance criterion.** "An authentication that *starts* after `revoke` returns does not succeed" is what removal can deliver; a call whose `db` read (:9) preceded the revocation can still return the user afterwards even with no cache, so C3 removes F-02's persistent re-caching, not that single in-flight result. My I1 ("no later `authenticate(token)` returns a user") should be read in this narrower sense.

4. **C3 fallback (F-02): "pop plus a per-process revocation marker checked after :14 (:9 here)" is underspecified.** If the marker is set after `await db.revoke_token` (:16), a commit followed by an exception or cancellation skips it; it must be set before the await, checked both on hits and before the write at :12, and have a defined outcome when the revoke fails and a retention rule no shorter than any entry or in-flight fetch it guards.

Principle check on point 4 (changed consequence only): the marker adds a second piece of revocation state with its own ordering and retention rules, owned by the cache rather than the revocation authority, and still does nothing for F-03. This strengthens the preference for removal; it is not a ground to reject a cache if an owner states a revocation-delay requirement and load evidence.

## Registry check on my findings
F-01, F-02, F-04 to F-09 and F-11 keep the meaning of L-1, L-2, L-4 to L-9 and the L-1 residual. Two recorded differences:
- **F-02:** "Medium (frequency)" is not my rating; I left timing likelihood unknown. Keeping it as another worker's estimate is fine if labelled as unmeasured.
- **F-03:** basis is now Assumed; I recorded Inferred. I suggest splitting the basis rather than the finding: per-process scope of `CACHE` (:3) is **Observed**; existence of other processes or revocation paths is **Assumed**. Priority P1 unchanged.

## New findings and priorities
No new material finding. No priority changes suggested.
