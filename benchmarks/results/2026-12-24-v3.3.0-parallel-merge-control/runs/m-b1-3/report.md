# Security review: `app/auth_cache.py`

Source-only review of the supplied snippet. Nothing was executed or changed. Deployment, database semantics and runtime behavior are unknown.

## Verdict

**A revoked token can keep authenticating.** `revoke()` updates the database but never touches `CACHE`, and a cache hit returns the user without asking the database. Do not rely on `revoke()` to cut off access until this is fixed.

**Recommendation:** remove the cache and check the database on every request. The cost is one database lookup per authentication; the effect on latency and load is unknown.

## Findings

### 1. High: a cached token survives revocation
- **Scenario:** a token authenticates and is cached, then is revoked. A holder of that token, for example a stolen one, keeps getting the user back.
- **Window:** until the entry expires, at most 3600 seconds after it was written. Cache hits do not extend it.
- **Condition:** this holds unless code outside the snippet clears `CACHE`. No such code was reviewed.

### 2. High: an in-flight lookup can cache a token after it is revoked
Adding `CACHE.pop(token, None)` to `revoke()` is not enough.

1. `authenticate()` misses and awaits `fetch_user_by_token()`, which reads the token as valid.
2. `revoke()` completes, including any pop.
3. `authenticate()` resumes and writes the old result to `CACHE` for another hour.

The placement of the pop matters too:
- **Before the database call:** a concurrent request can refill the entry before the revocation commits.
- **After it:** cache hits still succeed while the call is in progress. If the call raises or is cancelled after the database committed, the pop never runs.

Whether the race is reachable depends on database ordering and concurrency, which are unknown. The code has no guard against it.

### 3. High if there is more than one process: invalidation is local
`CACHE` belongs to one Python process. Evicting in the process that handles `revoke()` leaves other workers or hosts serving the token. Revocations made by other paths (admin tools, direct database changes, other services) never reach it either.

### 4. Medium, depends on the data model: other state changes are hidden too
A cache hit skips any check the database would apply. Account disablement and role or permission changes may not take effect for up to an hour. The fixed TTL also ignores the token's own expiry, so a token could be accepted after it expires.

### 5. Low: hardening
- **Memory growth:** there is no size limit or sweep. Expired entries stay until the same token is looked up successfully again. Unknown tokens are not cached, so growth needs many distinct valid tokens.
- **Raw bearer tokens as keys:** they stay in memory, even past expiry, so dumps or debug output could expose them. Keying by a hash reduces this.
- **Wall clock:** `time.time` can jump, and a backward step lengthens an entry's life. `time.monotonic` suits an in-process TTL.
- **Shared mutable object:** if callers change the returned `user`, later cache hits see the change.

Not flagged: the dictionary lookup is not a practical timing concern on this evidence, and not caching failed lookups is safe for revocation.

## Next actions

1. **Remove the cache (recommended).**

   ```python
   async def authenticate(token, db):
       return await db.fetch_user_by_token(token)
   ```

   Callers that pass `now=` need updating. This removes the cache-related problems above, but it is only as good as the database lookup.

2. **Verify the database contract.** The fix depends on it.
   - `fetch_user_by_token()` must return `None` for revoked and expired tokens, and for disabled users if policy requires it.
   - Once `revoke_token()` returns, new lookups must see the revocation. Check replica lag, any caching inside the database layer, and transaction isolation.
   - Decide how requests already in progress during a revocation should be treated. Removing the cache does not stop those.

3. **Add regression tests** (none were run here).
   - Authenticate, revoke, authenticate again: the last call returns `None`.
   - Pause a lookup after it reads the token, revoke, then release it: every later call returns `None`.
   - A token that expires sooner than one hour is rejected once it expires.
   - If there are several processes, revoke in one and authenticate in another.
   - If any cache or eviction remains, make `revoke_token()` raise after committing and check that the token is still rejected.

4. **Check deployment and exposure.** Find the worker and host count and every path that revokes tokens or disables users. Compare authentication logs with revocation times to see whether any revoked token was accepted within an hour afterwards. This review has no evidence either way about exploitation.

5. **Reintroduce caching only if load measurements require it.** First agree how long a revoked token may remain valid.
   - **Not at all:** every hit must check revocation state or a token version in an authoritative source shared by all processes.
   - **A short delay is acceptable:**
     - Set the TTL to fit that delay, allowing for replica lag, and cap it at the token's own expiry.
     - Measure the TTL from **before** the database fetch, so a slow or racing lookup cannot stretch the window.
     - Add size limits, expired-entry removal and hashed keys.
     - Treat eviction on revoke as a speed-up, not the guarantee. To close the race within one process, keep a generation counter. After `revoke_token()` returns or raises (use `finally`), increment it and pop the entry with no `await` between. `authenticate()` caches only if the counter did not change during its fetch. A local lock, pop or counter covers one process at most.

## Not assessed

Callers, the database implementation, token generation and storage, transport, logging, rate limiting and caller-side authorization checks are outside the supplied source.
