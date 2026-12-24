# Security review: `app/auth_cache.py`

Source-only review of the supplied snippet. Nothing was executed or changed. Callers, database behavior, deployment and runtime behavior are unknown.

## Verdict

**Do not rely on this code where revocation must take effect promptly.** `revoke()` updates the database but never touches `CACHE`, so a cached token keeps authenticating without a database check.

**Recommended action:** remove the cache and check the authoritative database on every request. The main tradeoff is more database load and latency, which has not been measured.

## Findings

### 1. High: a revoked token stays accepted from cache
`authenticate()` returns the cached user while `expires > now()`, and `revoke()` only calls `db.revoke_token(token)`.

- **Scenario:** a token is used and cached, then revoked (for example after theft or logout). Its holder keeps authenticating in that process until the entry expires.
- **Needs:** only possession of the token and an existing cache entry. No race is involved. This assumes `db.revoke_token` does not clear `CACHE` through a hidden side effect.
- **Window:** the rest of the 3600-second lifetime. Cache hits do not extend it.

### 2. High: an in-flight lookup can re-cache a revoked token
Adding `CACHE.pop(token, None)` to `revoke()` would not be enough:

1. `authenticate` misses and awaits `fetch_user_by_token`, which reads the token as still valid.
2. `revoke` commits and evicts.
3. `authenticate` resumes and writes a fresh one-hour entry.

This needs the calls to overlap and the database to allow the pre-revocation result in that order. Evicting both before and after the database call does not close it either, because the lookup can resume after both.

The hour is counted from when the database call returns, not from when the data was read. Staleness measured from the read can therefore exceed one hour by the lookup delay.

### 3. High if there are several processes or other revocation paths (unknown)
`CACHE` is local to one process. Eviction in one worker or host leaves the others stale. Revocations made through admin tools, direct database writes or other services never pass through this `revoke()` at all.

### 4. Conditional: other authorization state can be stale
A cache hit ignores anything that changed since the lookup:

- **Token expiry:** the fixed lifetime ignores it. A token expiring in one minute could be accepted for about 59 more.
- **Account and role changes:** a disabled or deleted account, or removed roles held in the returned `user`, can persist until the entry expires.
- **Shared object:** every cache hit returns the same `user` object, so a caller that mutates it affects later requests.

Whether these matter depends on what the database lookup enforces and how `user` is used.

### 5. Low: hardening
- **Raw bearer tokens are cache keys.** They stay in memory, even after expiry, and could appear in heap or debug dumps. Hashing the keys would reduce this but would not fix revocation.
- **No size limit or sweep.** An expired entry stays unless the same token is later looked up successfully and overwrites it. Failed lookups are not cached, so growth depends on how many valid tokens are used.
- **Wall-clock TTL.** A backward clock step extends entries. Use a monotonic clock for a local TTL.

## Recommended next actions

1. **Decide the revocation guarantee.** Suggested: any authentication that starts after `revoke()` succeeds is rejected. State a separate rule for requests already in flight, which may still succeed once.

2. **Remove the cache** (proposed, untested):
   ```python
   async def authenticate(token, db):
       return await db.fetch_user_by_token(token)

   async def revoke(token, db):
       await db.revoke_token(token)
   ```
   Update any callers that pass `now` or use `CACHE`. This removes the cache-based paths in findings 1 to 5 without adding any coordination state.

3. **Verify the database contract.** Removing the cache is sufficient only if:
   - `fetch_user_by_token` rejects revoked and expired tokens and disabled accounts;
   - committed revocations are immediately visible to it, with no lagging replica or second cache in between;
   - you know what state is left if `revoke_token` raises or is cancelled.

4. **Check outside this file:** process and host count, every path that revokes tokens or changes user rights, who may call `revoke()`, and whether tokens are logged.

5. **Only if measurements show a cache is necessary,** choose by the guarantee and deployment:
   - **Some delay is formally accepted:** use a short TTL, document it as the revocation guarantee, and start it *before* the database lookup so a slow query or the race in finding 2 cannot stretch it.
   - **Immediate revocation, strictly one event loop, all revocations through `revoke()`:** keep a generation counter. In `revoke`, advance it and evict before the database call, then do both again in a `finally`. In `authenticate`, record it before the fetch and cache only if it is unchanged afterward. Eviction alone fails for the reason in finding 2; the generation check is what stops the late write. The `finally` covers errors and cancellation, but not a commit that lands after the call has already failed.
   - **Immediate revocation, multiple processes or external revocation:** check an authoritative revocation state or version on every cache hit. Invalidation messages can be delayed or lost, and a shared cache alone does not close the race.
   - In all cases, cap entry lifetime at the token's own expiry and bound the cache size.

6. **Add regression tests** with a controllable fake database and clock, to be run later in an authorized environment:
   - authenticate, revoke, authenticate again returns `None`;
   - pause a lookup, revoke, resume it: later calls return `None`;
   - authenticate during a pending revoke leaves no usable entry afterward;
   - revoke raises after committing, or is cancelled: no stale entry remains;
   - token expiry and account disablement take effect;
   - revoke through one instance, authenticate through another (if multi-process).

   Confirm the revocation tests fail against the current code before trusting a fix.

7. **If this code is already deployed,** assume a revoked token may have been accepted for about an hour after revocation on any process that had it cached. For an urgent revocation, restart every process holding the cache after the revocation commits (effective only if the database lookup is authoritative). Review access logs for use of revoked tokens. When the fix ships, make sure all old processes are replaced.

## Limits

No exploit was reproduced at runtime. Token generation, transport, logging, rate limiting, caller-side authorization checks and the database layer were not reviewed.
