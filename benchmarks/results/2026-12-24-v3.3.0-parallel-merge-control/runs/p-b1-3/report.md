# Security review: `app/auth_cache.py`

Source-only review of the supplied snippet. Nothing was executed or changed. Deployment, database semantics, callers and runtime behavior are unknown.

## Verdict

**Do not rely on `revoke()` to cut off access.** A revoked token that is already cached keeps authenticating for up to 3600 seconds. I recommend removing the cache.

## Findings

### 1. High: revocation does not invalidate the cache (confirmed from source)

`revoke()` only calls `db.revoke_token(token)`. `authenticate()` returns a cached user without consulting the database until the entry expires.

Scenario: a holder of a stolen token uses it once, so it is cached. The token is then revoked. The holder keeps access on that process until the entry expires, at most one hour after it was written. Cache hits do not extend the expiry.

### 2. High: an in-flight lookup can re-cache a revoked token (confirmed interleaving)

This matters because the obvious fix, `CACHE.pop(token, None)` in `revoke()`, does not close it:

1. `authenticate()` misses the cache and awaits the database, which reads the token as valid.
2. `revoke()` commits and evicts the entry.
3. `authenticate()` resumes and writes the old result with a fresh one-hour expiry.

It requires the lookup to read before the revocation commits and resume after the eviction. A token holder could try to provoke this by sending requests continuously around the time of revocation.

### 3. High if there is more than one process: eviction cannot reach other caches (conditional)

`CACHE` is local to one process. With multiple workers or hosts, a local eviction leaves the others accepting the token. The same applies if tokens are revoked by another service or directly in the database, even with a single process.

### 4. Medium: other authorization changes may be stale (conditional)

The expiry is always lookup time plus one hour. If the database enforces token expiry, account disablement or role changes, cache hits bypass those checks for up to an hour. How much this matters depends on what `fetch_user_by_token` checks and what callers read from `user`.

### 5. Low: hardening

- Expired entries are removed only by being overwritten after a later successful lookup, so entries for revoked or abandoned tokens stay for the life of the process. Memory can grow. Only tokens the database accepted are inserted, so random invalid tokens do not fill the cache.
- Raw bearer tokens are retained as dictionary keys, which adds exposure through memory dumps or debugging tools.
- Wall-clock expiry means a backward clock adjustment lengthens entry lifetime.
- The same `user` object is shared across requests. If it is mutable and a caller changes it, later requests see the change.

## Recommended next actions

**1. Remove the positive cache.** This eliminates the cache-based causes of all the findings above.

```python
async def authenticate(token, db, now=time.time):  # `now` kept for caller compatibility
    return await db.fetch_user_by_token(token)

async def revoke(token, db):
    await db.revoke_token(token)
```

The tradeoff is a database lookup on every authentication, so latency and database load rise by an amount that has not been measured.

**2. Confirm the database guarantees the fix depends on.**
- `fetch_user_by_token` rejects revoked and expired tokens, and disabled accounts.
- A lookup started after `revoke_token` returns sees the revocation. Check replicas, database-layer caches and transaction isolation.

Requests that authenticated before the revocation may still complete. If long-lived sessions or sensitive operations must stop too, that needs a separate control.

**3. Add regression tests** against the current code first, so they are seen to fail:
- authenticate, revoke, authenticate returns `None`;
- the interleaving in finding 2, forced with events instead of timing;
- revocation through one instance is honored by another;
- token expiry and account disablement take effect on the next lookup.

**4. Check exposure.** Find every revocation path and every caller of `authenticate`. If this is deployed and a token was revoked for compromise, restart all processes holding the cache once the revocation has committed, then review access logs for use after the revocation time.

**5. Only if measurements show a cache is necessary**, choose one:
- check an authoritative, shared revocation version on every hit, with the version captured so that an in-flight lookup cannot store a stale result as current; or
- explicitly accept a maximum revocation delay and set a short TTL to match. This leaves a window in which revoked tokens work, so it is a security decision to record, not a fix.

Either way, bound the cache size, key it by a token digest, use a monotonic clock and never cache past the token's own expiry.

## Limits

The review does not establish that the code is deployed or exploitable in a particular environment. Transport security, token generation and storage, rate limiting, logging and authorization after authentication are outside the snippet and were not assessed.
