# Moebot: Iteration 1A (independent analysis)

Basis: source-only reading of app/auth_cache.py as given in packet-1A.md. Nothing executed. Priorities are suggestions.

## Expanded findings

**M-1: Revocation does not invalidate the cache** (suggested P0; basis Observed; confidence High)
- Anchor: `revoke`, app/auth_cache.py:15-16, only calls `db.revoke_token`; `authenticate`, app/auth_cache.py:6-8, returns the cached user without asking the db.
- Failure mode: authenticate(T) caches T, revoke(T) succeeds, authenticate(T) still returns the user until `expires` (app/auth_cache.py:12, 3600 s).
- Blast radius: a revoked (for example leaked) token stays usable for up to 1 hour in any process that cached it. Incident responders will believe the revoke took effect.
- Assumption to confirm: the product expects revocation to take effect sooner than 1 hour. No requirement was supplied.

**M-2: A local pop on revoke would not be enough (race and multi-process)** (suggested P1; basis Inferred; confidence High for the interleaving in source, deployment reachability Unknown)
- Anchor: `await db.fetch_user_by_token` (line 9) then an unconditional `CACHE[token] =` (line 12); `CACHE` is a process-local global (line 3).
- Failure mode (a): authenticate reads the token as valid and suspends at line 9; revoke commits and even pops the key; authenticate resumes and re-inserts the entry for a fresh 3600 s. This depends on the db being able to answer the fetch with pre-revocation state while the revoke completes (database semantics unknown).
- Failure mode (b): with several workers or hosts, or a revocation made by any path other than this `revoke` (admin SQL, another service), no local invalidation reaches the other caches.
- Blast radius: the obvious one-line patch passes a sequential test and still leaves revoked access.
- Recommendation: remove the cache and check the db on every call. This eliminates both failure modes instead of coordinating around them; the database is the single authority on validity. Cost: one db read per authentication (load and latency unmeasured). If a cache is required, state a maximum revocation staleness, use a TTL no longer than that bound, and do not rely on local pops for correctness. A TTL bound must also count from before the fetch (line 9), because line 12 stamps `now()` after the await, so fetch latency extends staleness.

**M-3: Unbounded cache growth** (suggested P2; basis Observed for no eviction or size limit, Inferred for memory impact; confidence High / Medium)
- Anchor: lines 3, 6-7, 12; no delete, sweep or cap exists anywhere in the file. Expired entries are only overwritten if the same token is presented again.
- Failure mode: memory grows with every distinct valid token seen over the process lifetime, including rotated, expired and revoked ones. Invalid tokens are not cached (lines 10-11), so the driver is valid-token issuance rate, and an actor who can mint many tokens can accelerate it.
- Blast radius: slow memory growth, possible OOM of the auth process. Disappears if the cache is removed.

## Compact entries

- **M-4** (suggested P1; basis Inferred; confidence Medium): Cached entries ignore any token expiry or user state change (disable, role or permission change) the db would enforce or reflect. Line 12 sets a fixed 3600 s lifetime independent of the token's own expiry, and line 8 returns the stored user object as is. Whether `fetch_user_by_token` enforces expiry or whether such fields exist is Unknown.
- **M-5** (suggested P2; basis Observed for raw-token keys, impact Inferred; confidence Low): Raw bearer tokens are held as dict keys for the process lifetime (line 12), so heap dumps, core dumps or debug inspection of `CACHE` expose replayable credentials, including long-expired entries whose tokens may still be valid. Hash the key if a cache is kept.
- **M-6** (suggested P2; basis Inferred; confidence Low): Concurrent misses for the same token each call the db (lines 6-9, no coalescing), and every invalid token reaches the db (lines 10-11, no negative caching or rate limit visible in this file). A flood of bad tokens translates directly to db load. Controls may exist upstream (Unknown). Do not add this machinery without evidence of need.
- **M-7** (suggested P2; basis Inferred; confidence Low): Expiry uses wall clock `time.time` (lines 5, 7, 12). A backward clock step extends entry lifetime, which extends stale authorization. Use a monotonic clock if the cache stays.

## Suggested next actions (all Proposed, unexecuted)
1. Hold adoption of this code until M-1 and M-2 are resolved.
2. Obtain the revocation staleness requirement and the deployment topology (process and host count, other revocation paths).
3. Preferred: delete `CACHE` and lines 6-8 and 12.
4. Regression checks: (a) authenticate, revoke, authenticate returns None; (b) pause the fetch at line 9 after it has read the token as valid, complete revoke, release it, then a subsequent authenticate returns None; (c) if a cache is kept, the same across two process instances, against the stated staleness bound.
