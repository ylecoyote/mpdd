# Curlytron: Iteration 1A (independent, source-only)

Anchors refer to the Python block in task.md as auth_cache.py:N. Nothing was executed or changed.

## Expanded findings

### C1. Revocation never reaches the cache (suggest P0)
- **Anchor:** auth_cache.py:3, :6-8, :12, :15-16.
- **Chain:** A token authenticates and is cached for 3600s (:12). `revoke` only calls `db.revoke_token` (:16). The next `authenticate` returns the cached user at :7-8 without asking the database. A holder of a leaked token can keep it "warm" before revocation and keep using it until the entry expires.
- **Impact:** A revoked bearer token stays accepted for up to about an hour in any process that already cached it.
- **Basis / confidence:** Observed that there is no invalidation and no revalidation on a hit. High confidence in the code path. Deployed reachability is Unknown (whether callers use this module and this `revoke`). P0 is justified only if revocation is expected to take effect immediately, which the existence of `revoke` suggests (Assumed).

### C2. An in-flight authentication can re-cache a revoked token, so adding `CACHE.pop` is not enough (suggest P1)
- **Anchor:** auth_cache.py:9 (await), :12 (unconditional write), :16 (await).
- **Chain:** Request A misses and reads the user at :9, then is suspended. `revoke` commits and, under the obvious patch, pops the cache. A resumes with its pre-revocation result and writes a fresh 3600s entry at :12. The same applies if the pop happens before the database revoke: a concurrent miss can repopulate between the two.
- **Impact:** The naive fix passes a sequential test but can leave a revoked token accepted for a full TTL. An actor who knows revocation is coming could raise the odds by sending concurrent requests with cold-cache timing.
- **Basis / confidence:** Inferred from async interleaving. Medium confidence. It depends on concurrent callers and on a database read being able to return before the revoke while resuming after it. Reachability Unknown.

### C3. A local cache is a second authority on token validity; delete it (suggest P1, structural fix for C1 and C2)
- **Anchor:** auth_cache.py:3, :6-8, :12.
- **Chain:** `CACHE` is per interpreter. Even a perfect eviction in `revoke` cannot reach other workers or replicas, and any revocation that bypasses this function (admin action, direct database change, another service) never touches it. Each of these leaves the same up-to-3600s window.
- **Proposed unification:** Remove `CACHE` (:3, :6-8, :12) so `authenticate` asks `db.fetch_user_by_token` on every call. `revoke` stays as it is. This removes C1, C2 and the multi-instance case together, with no new locks, generations or pub/sub.
  - First principles: the requirement is that a revoked token stops working. No performance requirement for the cache is stated.
  - SRP: the token store owns validity.
  - DRY: validity is currently held in two places (database and `CACHE`).
- **Precondition to check:** `fetch_user_by_token` must itself return None for revoked tokens, including from any replica it reads. This is Unknown, and the fix does not work without it.
- **Tradeoff:** One database lookup per authentication. If measurements show that is unaffordable, the fallback is to cache the user profile only and still check revocation and expiry in the authoritative store on each request. A shorter TTL only narrows the window, so it is containment with an explicit accepted window and a removal condition, not a fix. Multi-instance presence is Unknown.
- **Basis / confidence:** Per-process scope is Observed. The multi-instance consequence is Inferred and depends on deployment. High confidence that deletion closes the cache-caused window, given the precondition.

## Other material findings (compact)

- **C4. Token or account expiry can be outlived** (P1, Inferred, Low-Medium): :12 sets a fixed 3600s with no reference to the token's own expiry, and :7-8 never rechecks. Depends on unknown database semantics. Removed by C3.
- **C5. Stale identity or privilege snapshot** (P1, Inferred, Medium): :8 returns the `user` object captured at :12, so disablement or role demotion may not apply for up to 1h. Depends on what `user` carries and how callers use it. Removed by C3.
- **C6. No eviction or size bound** (P2, Observed, High for retention; impact Unknown): expired and revoked entries are never deleted. Growth is limited to tokens that authenticated successfully (:10-12). Removed by C3.
- **C7. Raw bearer tokens retained as dictionary keys** (P2, Observed, High; exploitability Unknown): :3, :12. They matter if process memory or a debug dump is exposed. Removed by C3.
- **C8. Wall-clock TTL** (P2, Inferred, Low): :5 defaults to `time.time`, so a backward clock step lengthens cached validity. Removed by C3.

## Recommended next actions
1. Confirm the database contract: revoked and expired tokens return None, with no stale replica reads.
2. Apply C3 (remove the cache), unless a measured load requirement rules it out.
3. Add checks, none of which have been run: authenticate, revoke, authenticate expects None; an interleaved revoke during a suspended fetch expects the next call to return None; a revoke performed directly in the database expects None.

## Not established
Deployment topology, database semantics, concurrency model, callers, and load. Whether other code outside this block evicts `CACHE` is also unknown; the supplied artifact shows none.
