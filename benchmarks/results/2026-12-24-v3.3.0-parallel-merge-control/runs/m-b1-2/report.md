# Security review: `app/auth_cache.py`

**Verdict:** do not rely on this module to enforce revocation. A token cached before it is revoked keeps authenticating for up to an hour, and a lookup already in flight can stretch that further. The recommended fix is to remove the cache.

This is a source-only review of the supplied snippet. Nothing was executed or changed. Callers, the `db` implementation and the deployment were not seen.

## Findings

### 1. High: revoked tokens are still accepted from the cache (confirmed from source)

`revoke` calls `db.revoke_token(token)` and never touches `CACHE`. `authenticate` returns a cached user without asking the database.

1. A holder of token T authenticates, and T is cached for 3600 seconds.
2. T is revoked.
3. The holder presents T to the same process again and is accepted until the entry expires.

Cache hits do not extend the entry. This matters most when revocation is the response to a stolen token, because whoever is already using it keeps access.

### 2. High: a concurrent lookup can re-cache a revoked token

This is why adding `CACHE.pop(token, None)` to `revoke` is **not a sufficient fix**:

1. `authenticate` misses the cache and awaits `fetch_user_by_token`, which reads T as valid.
2. `revoke` completes and evicts the entry.
3. `authenticate` resumes and caches T for a fresh 3600 seconds.

The TTL starts when the lookup returns, not when the database was read, so a slow lookup can leave T accepted for more than an hour after revocation. The `await` points permit this ordering. Whether it happens depends on the database's read and commit behavior, which is unknown.

### 3. Conditional: other validity changes are hidden on cache hits

A hit checks only the cache's own expiry, and returns the stored `user` unchanged.

- A token whose own expiry falls within the hour can outlive it.
- Disabling or deleting a user, or reducing their roles, may not take effect if callers rely on the returned `user` or the lookup enforces those rules.

### 4. Conditional: eviction cannot cover every process or revocation path

`CACHE` is local to one process. With several workers or hosts, evicting where `revoke` is handled leaves the others accepting the token. Revocations that bypass this function (an admin tool, another service, a password reset, a direct database write) would not evict anything either. This is serious if it applies, and the deployment is unknown.

### 5. Lower priority

- **No eviction or size limit.** Expired entries stay until the same token is successfully looked up again. Invalid tokens are not cached, so growth depends on the number of distinct valid tokens seen.
- **Raw bearer tokens are dictionary keys.** They stay in process memory, including after expiry, where a memory dump or debug output could expose them.
- **The key ignores `db`.** If one process serves several tenants or databases, a token cached from one would be accepted for another. Whether that setup exists is unknown.
- **Wall-clock expiry.** If the system clock is set backwards, entries live longer.

## Recommended next actions

### 1. Remove the cache

Proposed change, not applied or run:

```python
async def authenticate(token, db, now=time.time):
    return await db.fetch_user_by_token(token)  # `now` kept for caller compatibility
```

Delete `CACHE` as well, after checking that nothing else references it. Keep `import time` while the `now` parameter remains.

This removes the cached-data problems in findings 1 to 5. The tradeoff is one database lookup per authentication. The load and latency cost is unknown, so check that the database can carry it.

### 2. Confirm the database contract

The fix depends on all of these:

- `fetch_user_by_token` rejects revoked and expired tokens and disabled users.
- It sees committed revocations, with no lagging replica or other cache in between.
- `revoke_token` has committed by the time it returns, and raises if it fails.

### 3. Decide the in-flight rule

Even without a cache, a request whose lookup ran just before the revocation committed may still succeed. If that is unacceptable for sensitive operations, their authorization check has to be atomic with the operation at commit time.

### 4. Add regression tests

The first two should fail against the current code.

- Authenticate, revoke, authenticate again: the result is `None`.
- Have a lookup read the token as valid and pause, revoke, then release it: the *next* authentication returns `None`. Run this against any eviction-based fix too.
- A revocation made outside `revoke` is honored on the next call.
- If there are multiple instances, revoke through one and authenticate through another.

### 5. Contain and assess, if this is deployed

- Until the fix ships, restarting **all** processes after an urgent revocation commits clears this cache. It helps only if the database itself rejects the token.
- When rolling out the fix, replace every running process so no old cache survives.
- Find all callers of `revoke`, any other revocation paths, and how many processes run.
- Where logs allow, look for successful authentications after a token's revocation time, especially in the following hour and for tokens revoked because of compromise.

### If measurements show a cache is required

First agree how long a revoked token may remain valid.

- **Not at all:** every hit needs a check against authoritative, shared revocation or version state, or invalidation that covers all processes and in-flight fills. Either must reject access when that state is unavailable, and either is considerably more work than removing the cache.
- **A short delay is acceptable:** use a short, documented TTL, measured from before the database read and capped at the token's own expiry. Eviction on revoke is a useful local addition but solves neither finding 2 nor finding 4. A short TTL limits exposure and does not give immediate revocation.

## Limits

There is no evidence here that the flaw has been exploited. Transport security, token generation and storage, rate limiting and logging are outside this snippet and were not reviewed.
