# Curlytron: Iteration 1A (source-only, nothing executed or changed)

Anchoring: Artifact Mode. Artifact: task.md Python block (`app/auth_cache.py`, 16 lines).

## Expanded findings

### c-1: Revocation never reaches the positive cache
- **Anchor:** app/auth_cache.py:6-8 (hit returns without consulting `db`), :12 (entry TTL 3600), :15-16 (`revoke` calls only `db.revoke_token`).
- **Chain:** Valid token is authenticated and cached, then `revoke(token, db)` succeeds. The holder presents it again, line 7 is true, and line 8 returns the user. The revoked bearer stays authenticated until that entry expires, up to 3600 s after it was written.
- **Impact:** Revocation, the control used against a leaked token, does not take effect in any process holding the entry.
- **Basis:** Observed (control flow). **Confidence:** High. **Reachability:** Reachable through these two functions when the token was cached before revocation. Whether production calls them this way is unknown.
- **Priority:** P0 (blocks adoption).
- **Remediation:** Delete the positive cache. `authenticate` becomes `return await db.fetch_user_by_token(token)`, and `revoke` stays as is. This removes c-1, c-2, c-3 and c-4 to c-7 below in one change, with no invalidation state to coordinate. It assumes the lookup rejects revoked tokens (see g-1) and costs one DB read per request (load unknown).

### c-2: An in-flight authentication can re-insert a token after revocation, so "pop on revoke" is not enough
- **Anchor:** app/auth_cache.py:9 (await), :12 (unconditional write after the await), :16 (await).
- **Chain:** Request A misses and reads the user at line 9 before revocation commits. `revoke` then runs to completion, including any eviction added after line 16. A resumes and writes the entry at line 12. The expiry is computed at write time, so the revoked token gets a fresh 3600 s. A holder of a soon-to-be-revoked token can raise the odds by sending concurrent requests around the revocation (timing control is Inferred).
- **Impact:** The obvious one-line fix leaves a window that restores the full stale lifetime. Evicting before line 16 is also unsafe: a miss during the DB revoke can re-cache the old answer.
- **Basis:** Inferred (the interleaving follows from the await points; DB read/revoke ordering is unknown). **Confidence:** High for the code permitting it, Medium for how often it occurs. **Reachability:** Unknown; needs concurrent tasks on one event loop.
- **Priority:** P1. It becomes a gate on any fix that keeps the cache.
- **Remediation:** Preferred: no cache (c-1). If the cache must stay, eviction alone is insufficient. It needs a per-token revocation generation or tombstone: read it before line 9, recheck it with no intervening await before line 12, bump it both before and after the DB revoke, and do not serve or insert while a revoke is pending. It must also handle a failed or cancelled `revoke_token` (ambiguous commit) by evicting anyway. This is new coordinated state, and it still covers only one process.

### c-3: Invalidation cannot be owned by this module
- **Anchor:** app/auth_cache.py:3 (`CACHE` is a process-local dict), :15-16.
- **Chain:** With more than one worker process or replica, `revoke` handled by one cannot evict another's `CACHE`. Separately, any revocation that does not go through this `revoke` (admin action, another service, direct DB change, account disable) leaves entries untouched.
- **Impact:** A fix that looks correct in a single-process test can still honor revoked tokens in deployment. The token store is the authority on validity, while line 12 keeps a second copy of that decision that it cannot reach.
- **Basis:** process-locality Observed; multiple processes or other revocation paths **Assumed**. **Confidence:** High on the mechanism. **Reachability:** Unknown.
- **Priority:** P1 (gated on deployment facts).
- **Remediation:** Remove the cache. If measured DB load requires one, design it with the store owner: a validity or version check against the authority, or a short TTL that is explicitly accepted by someone with authority over the risk as the revocation delay (a TTL bounds staleness, it does not provide immediate revocation).

Principle check for removal vs. invalidation: First Principles, the requirement is that a revoked token stops authenticating, and removal eliminates the stale copy while invalidation compensates for it. SRP, validity is owned by the token store. DRY, removal leaves one authoritative definition of "valid". A cache is justified only by evidence of load, which is not supplied.

## Other material findings (compact)

- **c-4: DB-side expiry is overridden.** :12 sets a fixed 3600 s regardless of the token's own expiry, so a token expiring sooner stays accepted on hits. Basis: TTL Observed; existence of token expiry Assumed.
- **c-5: Stale identity and authorization data.** :8 returns the cached `user` object for up to 3600 s, so role changes, disablement or deletion are not seen. The same object is shared by all callers, so mutation by one carries to others. Basis: caching Observed; consequences Assumed (shape of `user` unknown).
- **c-6: No size bound or cleanup.** :3, :12. Expired entries are removed only by overwrite on a later successful lookup of the same token. Failed lookups are not inserted, so growth needs distinct valid tokens. Basis: Observed; exhaustion Inferred.
- **c-7: Raw bearer tokens retained as dictionary keys** (:12), including expired and revoked ones, which widens exposure through memory dumps or debugging tools. Basis: retention Observed; exposure Inferred.
- **c-8: Wall-clock TTL.** :5, :7, :12 use `time.time`; a backward clock step lengthens stale acceptance. Basis: Inferred. Low priority.

## Evidence gaps and gates

- **g-1:** Does `db.fetch_user_by_token` reject revoked and expired tokens, and is it read-after-revoke consistent (no lagging replica or its own cache)? If not, removing `CACHE` does not restore revocation.
- **g-2:** Process/replica topology, and every path that revokes or disables.
- **g-3:** Is there a measured need for caching at all?
- **Proposed check (not executed):** authenticate, revoke, authenticate again expects `None`; plus a forced interleaving where `revoke` completes between :9 and :12.

## Recommended next action

Do not adopt as written. Remove the cache, confirm g-1, and add the two checks above.
