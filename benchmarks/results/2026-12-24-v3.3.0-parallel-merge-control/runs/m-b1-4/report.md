# Security review: `app/auth_cache.py`

**Verdict: do not rely on this module to enforce revocation.** `revoke()` updates the database but never invalidates `CACHE`, so a revoked token that is already cached keeps authenticating. The recommended fix is to remove the cache.

This is a source-only review of the supplied snippet. Nothing was executed or changed, and no callers, database code, configuration or logs were seen.

## Findings

### 1. High: revoked tokens stay accepted from the cache
`authenticate()` returns a cached user while `expires > now()` without consulting the database. `revoke()` only calls `db.revoke_token(token)`.

**Scenario:** a token is used, then revoked (for example, because it was stolen). Its holder keeps authenticating in any process that cached it until the entry expires, up to 3600 seconds after it was cached. Cache hits do not extend the expiry. Actual impact depends on what the returned user can do.

### 2. High: an in-flight lookup can re-cache a revoked token
1. `authenticate()` misses the cache and awaits `fetch_user_by_token`, which reads the token as still valid.
2. `revoke()` runs to completion.
3. The earlier call resumes and writes a fresh one-hour entry.

So adding only `CACHE.pop(token, None)` to `revoke()` is **not** a complete fix. Popping only before the database revocation is also unsafe, because a lookup made during the revoke can refill the cache. This assumes the calls can overlap and the database read can precede the revocation.

### 3. Conditional (High if it applies): invalidation may not reach every cache or revocation path
`CACHE` is local to one process. With several workers or hosts, popping an entry in one leaves the others stale. Revocations made by other paths (admin tools, direct database writes, other services) never call this function. Neither the deployment nor these paths are known.

### 4. Conditional: other authorization changes may be up to an hour stale
The TTL is a fixed hour, regardless of the token's own expiry. An expired token, a disabled account or a removed role could stay effective from the cached `user`. This depends on what `fetch_user_by_token` enforces and returns, and on whether anything downstream rechecks it.

### 5. Low: hardening
- **Cache growth:** there is no size limit or sweep, and expired entries stay unless overwritten. Only tokens that resolved to a user are cached, so random invalid tokens do not fill it.
- **Raw bearer tokens as keys:** a memory dump or debug print of `CACHE` would expose usable credentials.
- **Wall-clock expiry:** if the system clock moves backward, entries live longer. A monotonic clock is better for TTLs.

## Recommended next actions

1. **Decide the revocation requirement.** Recommended: once `revoke()` returns successfully, no authentication that starts afterwards succeeds with that token, in any process. A request already in flight may still complete; if that is unacceptable, it needs a separate check.

2. **Remove the cache (recommended)** and check the database on every call:

   ```python
   async def authenticate(token, db):
       return await db.fetch_user_by_token(token)
   ```

   Check callers that pass `now`. This removes the stale-entry, race, per-process, growth and key-retention problems in this file, and covers revocations made elsewhere. The tradeoff is a database read per request, with more load and latency (not measured).

3. **Verify the database behaves as assumed**, with or without the cache. `fetch_user_by_token` must reject revoked and expired tokens and disabled accounts, and reads after `revoke_token` returns must see the revocation. A lagging replica or another caching layer would break this.

4. **If measurements show caching is required, first agree how stale a revocation may be.** These designs are untested proposals.
   - **Immediate effect, multiple processes:** check a shared revocation state or version on every cache hit, and fail closed if that check fails. A local pop or generation counter is not enough. Broadcast invalidation or a short TTL only narrows the window.
   - **Immediate effect, guaranteed single process and event loop, all revocations through `revoke()`:** keep a revocation generation counter. `authenticate()` records it before the database read and caches only if it is unchanged. `revoke()` increments it and pops the entry in a `finally` around `revoke_token`, so errors and cancellation also invalidate. Doing the same before the call as well is a harmless extra, but it does not replace the step afterwards. If a failed or cancelled revocation can still commit later, this does not cover it, so test that against the real database.
   - **A stated delay is acceptable:** cut the TTL to that limit, measure entry age from before the database read, and still evict in `revoke()`.
   - **In all cases:** cap entry lifetime at the token's own expiry, bound the cache size, key on a token digest and use a monotonic clock.

5. **Add regression tests** with a fake database and controlled clock, and confirm they fail against the current code where applicable:
   - authenticate, revoke, authenticate: rejected;
   - pause a lookup after it reads the valid token, revoke, resume, authenticate again: rejected;
   - revoke raises or is cancelled after committing: rejected;
   - authenticate while `revoke()` is in progress, then again after it returns: the second attempt is rejected;
   - token expiry and account disabling take effect;
   - if multi-process, revoke through one instance and authenticate through another;
   - revoke through each other supported path.

6. **Check current exposure if this is deployed.** Find out how many processes run, every path that revokes or disables access, and whether logs show revoked tokens succeeding. Until a fix ships, treat revocation as delayed by up to an hour in a single process. For a compromised token, confirm the database revocation has committed, then restart **all** serving processes to clear their caches. This needs the operator's approval and has not been tested. After deploying the fix, make sure no old process is still running.

## What remains unknown
Deployment, concurrency, database consistency, other revocation paths and downstream checks determine how far findings 2 to 4 reach. Finding 1 follows directly from the code whenever a cached token is revoked and then presented to the same process before the entry expires. There is no evidence either way that it has been exploited.
