# Security review: `app/auth_cache.py`

**Scope:** source-only reading of the supplied snippet. Nothing was executed or changed. Deployment, database semantics, callers and runtime behaviour are unknown.

**Bottom line:** `revoke()` does not invalidate the cache. A token that is already cached keeps authenticating after revocation, for up to 3600 seconds, on any process that holds the entry. Fix this first.

## Findings

### 1. Revoked tokens stay valid from cache (High)

`revoke()` calls only `db.revoke_token(token)`. It never touches `CACHE`. `authenticate()` returns an unexpired entry without consulting the database.

- **Sequence:** authenticate `T` (cached), then revoke `T`, then authenticate `T`. The last call returns the user.
- **Impact:** the holder of a leaked or withdrawn token keeps access for the rest of the entry's TTL, which is exactly when revocation matters.
- **Condition:** `T` was cached before revocation in the serving process.
- **Confidence:** certain from the source, provided `revoke()` or `db.revoke_token` is the revocation path and nothing outside this file clears `CACHE`.

### 2. An in-flight lookup can re-cache a revoked token (High, race)

`authenticate()` awaits the database and then writes the cache unconditionally. A lookup can read `T` as valid, revocation (including a cache pop) can complete while it is suspended, and it then stores a fresh 3600-second entry.

**Adding `CACHE.pop(token)` to `revoke()` therefore does not fully fix finding 1.** It depends on the database and the event loop allowing this interleaving, which is plausible but unverified.

### 3. Revocation elsewhere is never seen (High if applicable, deployment unknown)

`CACHE` is process-local. With several workers or hosts, or with revocation done by an admin tool or direct database write, a local pop cannot reach the other caches. Those entries persist until TTL.

### 4. Cache growth is unbounded (Low to Medium)

Expired entries are never deleted unless the same token is looked up again and resolves to a user, which overwrites it. A token that expires or is revoked and then returns `None` leaves its entry behind. Unknown tokens are not cached, so random guessing does not grow the cache; only tokens the database accepts do. Growth therefore depends on how many valid tokens can be obtained.

### Questions the source cannot answer

- Does `fetch_user_by_token` exclude revoked **and expired** tokens? If it does not, revocation fails even without the cache.
- Do tokens have their own expiry? The cache grants a flat 3600 seconds and could outlive it.
- Do role changes or account disablement need to take effect promptly? The cached `user` object is stale for up to an hour.
- Is there rate limiting on authentication? Every unknown token reaches the database.

**Hardening note:** the cache is keyed on raw bearer tokens. This is not an exploit by itself, but memory dumps or debug output would expose live credentials. If a cache remains, key it on a digest.

## Recommended next actions

1. **Remove the positive cache** (recommended). Call `db.fetch_user_by_token` on every request. This closes findings 1, 2, 3 and 4 as far as this file is concerned, given that the database lookup reliably honours revocation (check replica lag and any caching in the DB layer). The tradeoff is one database read per authentication.
2. **Confirm the database contract:** revoked and expired tokens return `None`, and a completed `revoke_token` is visible to the next read on every instance.
3. **Only if measured load requires caching,** design revocation in from the start:
   - Use a revocation version or epoch in a shared authoritative store and check it on each hit, or explicitly accept a short documented revocation delay with a TTL of seconds.
   - Guard against the in-flight refill in finding 2, for example by checking the version before and after the lookup.
   - Bound the cache size, evict expired entries, key on a token digest and use a monotonic clock for TTL.
   - Do not treat a local `CACHE.pop` as the complete fix.
4. **Add regression tests** (to be written, not run here):
   - authenticate, revoke, authenticate returns `None`;
   - revoke while a lookup is paused, then release it, and the next call returns `None`;
   - two cache instances, revoke through one, and the other rejects;
   - revocation directly in the database is honoured.
5. **Check exposure:** find every caller of `revoke` and `revoke_token`. If this runs in production, treat revocations made for compromise as possibly ineffective for up to an hour per process, and review access logs for use of those tokens after revocation. After an urgent revocation, restarting all instances clears the caches.
