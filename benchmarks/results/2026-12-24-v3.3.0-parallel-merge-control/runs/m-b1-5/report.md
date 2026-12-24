# Security review: `app/auth_cache.py`

Source-only review of the supplied snippet. Nothing was executed or changed. Callers, deployment, database semantics and runtime behaviour are unknown.

## Verdict

**Do not rely on this code where revocation has to take effect promptly.** `revoke()` updates the database but leaves the cache alone, so a cached token keeps authenticating until its entry expires, up to an hour.

## Findings

### 1. High: revocation does not invalidate the cache (confirmed from source)

`revoke()` calls `db.revoke_token(token)` and never touches `CACHE`. A cache hit returns the user without consulting the database.

A token authenticates and is cached, is revoked, and is presented again to the same process. It is accepted until the entry expires, at most 3600 seconds after it was filled (hits do not extend it). Someone holding a stolen token keeps access through the action meant to cut it off.

Severity assumes revocation is meant to take effect promptly. No accepted delay is stated.

### 2. High: removing the entry in `revoke()` would still leave a race

1. `authenticate()` misses the cache and awaits the lookup, which reads the token as valid.
2. `revoke()` commits and removes any cache entry.
3. The earlier `authenticate()` resumes and caches the user for a fresh hour.

So a one-line `CACHE.pop` is not a complete fix. Evicting only before the database call fails too, because a lookup can refill the entry while revocation is pending. The source permits this ordering; whether it occurs depends on database and concurrency behaviour.

### 3. High if there is more than one process or revocation path (deployment unknown)

`CACHE` is local to one process. Eviction cannot reach other workers or hosts, and nothing in `revoke()` covers revocation that bypasses it, such as an admin tool, a direct database update or an account disable. The impact equals finding 1; only its applicability is unconfirmed.

### 4. Conditional: other authorization state can be stale

Every entry gets a fixed 3600 seconds and holds the whole `user` result. Token expiry, account disablement or role changes could go unnoticed for that long, depending on the data model and what callers read from `user`. A cache hit also ignores which `db` was passed, which matters if one process serves several databases or tenants.

### 5. Low: hardening

- **Growth:** there is no size limit or sweep. Expired entries are only replaced by a later successful lookup of the same token. Failed lookups are not cached, so invalid-token spam does not grow the cache, but many valid tokens would.
- **Raw tokens in memory:** bearer tokens are dictionary keys and remain after expiry, exposing them in memory dumps or debug output.
- **Wall clock:** a backward step in `time.time` lengthens entry lifetimes.
- **Invalid tokens:** each attempt reaches the database. Rate limiting may exist elsewhere; it is not visible here.

## Recommended next actions

### 1. Remove the cache (recommended)

Call `fetch_user_by_token` on every request. This removes the cache-induced problems in findings 1 to 4 and the growth, retention and clock issues, with no coordination logic. The tradeoff is one database read per request, with more latency, load and dependence on database availability. That load has not been measured, and nothing here shows the cache is needed.

This is only correct if the lookup rejects revoked and expired tokens and disabled users, and reads authoritative state (not a lagging replica or a cache inside `db`). **Verify both.** A request already in flight when revocation happens may still complete; if that is unacceptable, enforce the check at the protected operation itself.

### 2. If this is deployed, contain and check exposure

- Treat revocation of a compromised token as possibly ineffective for up to an hour in each process.
- Ship the removal as an urgent fix. Until then, restarting every process after a revocation commits clears the caches. This is a stopgap with availability cost, so it needs the operator's decision.
- Look for successful requests made with a token after its revocation time, without copying raw tokens into logs or the investigation.

### 3. Keep a cache only if measurement shows it is needed

First state the guarantee: immediate revocation, or an explicitly accepted maximum delay.

- **Bounded delay is acceptable:** use a short TTL measured from before the database read, capped at the token's own expiry. Revoked tokens are still accepted within that window.
- **Immediate, single process, all revocations through `revoke()`:** evict and also block stale refills. Untested sketch:

  ```python
  GENERATION = 0

  # authenticate(), on a cache miss
  seen = GENERATION
  user = await db.fetch_user_by_token(token)
  if user is None:
      return None
  if seen == GENERATION:
      CACHE[token] = {"user": user, "expires": now() + 3600}
  return user

  async def revoke(token, db):
      global GENERATION
      GENERATION += 1
      CACHE.pop(token, None)
      try:
          await db.revoke_token(token)
      finally:  # also runs if the outcome is uncertain
          GENERATION += 1
          CACHE.pop(token, None)
  ```

  Invalidating before the call as well as after stops existing entries being served while revocation is pending. A request already in flight may still succeed once. A cancelled or timed-out revocation that commits *later* needs separate handling.
- **Immediate, multiple processes or outside revocation paths:** local eviction is insufficient. Check an authoritative revocation state or version on every hit and fill, and fail closed. Broadcast eviction alone can be delayed or lost and does not close the race. Compare this cost with removing the cache.

In any retained cache, also bound its size, key on a hash of the token and use `time.monotonic`. Hashing and the clock change do not fix revocation.

### 4. Add regression tests

Use a fake database and controlled clock.

- Authenticate, revoke, authenticate: the last call returns `None`. This should fail on the current code.
- Pause a lookup after it reads "valid", revoke, resume: later calls return `None`. Also run this against an evict-only patch to confirm it catches the race.
- `revoke_token` commits and then raises: the token is not served from cache.
- Expired tokens and disabled users are rejected, including when token expiry is earlier than the TTL.
- If multi-process, revoke through one instance and check another. These must be separate processes or module copies, since `CACHE` is module-global.

### 5. Establish the unknowns

Process and replica count, every revocation path, who is authorized to call `revoke()`, token lifetime, database read consistency, and which `user` fields drive authorization.

## Not assessed

Callers, the database implementation, token issuance and entropy, transport, logging, endpoint authorization and runtime behaviour.
