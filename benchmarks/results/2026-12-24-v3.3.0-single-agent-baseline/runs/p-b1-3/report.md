# Security review: `app/auth_cache.py`

Source-only review of the supplied snippet. Nothing was executed or changed. Deployment, `db` semantics and runtime behavior are unknown.

## Verdict

Fix before relying on revocation. `revoke()` leaves the authentication cache untouched, so a revoked token can keep authenticating.

## Findings

### 1. Revoked tokens stay accepted from the cache (High; confirmed from source)

`revoke()` only calls `db.revoke_token(token)`. `authenticate()` returns a cached user without consulting the database while `expires > now()`.

- **Sequence:** a token is used once (cached), then revoked, then presented again. The cached user is returned.
- **Window:** up to 3600 seconds from the time the entry was written. Hits do not extend it.
- **Impact:** the holder of a revoked (for example stolen or logged-out) token keeps that user's access for the rest of the window.
- **Precondition:** the token was cached in the process that serves the later request.

### 2. A lookup in flight during revocation can re-cache the token (High; possible, depends on `db`)

Adding `CACHE.pop(token)` to `revoke()` is not enough. `authenticate()` awaits the database and then writes the cache unconditionally:

1. `authenticate()` misses and awaits `fetch_user_by_token`, which reads the token while it is still valid.
2. `revoke()` commits and evicts the entry.
3. `authenticate()` resumes and caches the old result for a new hour.

Popping *before* `await db.revoke_token` is also open: a request arriving during the await can read the not-yet-revoked row and cache it. Whether these orderings occur depends on the database client's concurrency and isolation behavior, which I don't know.

### 3. Eviction is local to one process (High if multi-instance; deployment unknown)

`CACHE` is a module-level dict. With several workers or hosts, eviction in the process handling revocation leaves other processes' entries in place. The same applies to any revocation that bypasses `revoke()`, such as an admin SQL change, another service, or account disablement.

### 4. Cached lifetime ignores the token's own expiry (Medium; conditional)

The TTL is a fixed `now() + 3600`. If tokens can expire sooner, a cached entry outlives them, unless no such expiry exists. What `fetch_user_by_token` returns and enforces is unknown. The cached `user` object also means role or status changes may not be seen for up to an hour.

### Lower priority

- **Unbounded cache (Low):** expired entries are removed only if overwritten by a later successful lookup. Growth is limited to tokens that resolved to a user, so arbitrary invalid tokens cannot fill it. An actor who can mint many valid tokens could.
- **Raw bearer tokens as keys (Low, hardening):** they can show up in memory dumps or debugging output. Keying by a hash reduces that.
- **Wall clock (Low):** `time.time` can jump. A backward step lengthens entry life. `time.monotonic` suits an in-process TTL.

## Recommended next actions

1. **Remove the positive cache (recommended).** Check the database on every request. This removes findings 1 to 3 at their source, provided the lookup reads authoritative, current data (not a lagging replica). Tradeoff: more database load and latency, so measure whether that is acceptable.
2. **If caching is required,** decide the maximum acceptable revocation delay first.
   - If some delay is acceptable, use a short TTL capped at the token's expiry. This bounds exposure but does not eliminate it.
   - If revocation must be immediate, every cache hit needs an authoritative revocation or version check that all instances share. Pub/sub invalidation alone has delivery and ordering gaps.
   - Do not treat a local `CACHE.pop()` as the fix. It leaves findings 2 and 3. It is a reasonable interim mitigation if done after the revoke commits, ideally with a generation check before the cache write.
3. **Add tests** (with a fake `db` and injected clock):
   - authenticate, revoke, authenticate returns `None`;
   - revoke while a lookup is paused, then confirm later calls are rejected;
   - two separate cache instances or processes, if multi-instance;
   - token expiry earlier than the cache TTL.
4. **Confirm the unknowns:** process and instance count, whether `revoke()` is the only revocation path, what `fetch_user_by_token` checks (revoked, expired, disabled), replica or isolation behavior, and the required revocation latency. Also confirm what happens if `revoke_token` fails or is cancelled after committing, since an eviction placed after it would then be skipped unless handled.
5. **If a revoked or compromised token matters now,** restarting all instances clears their in-memory caches. Check logs for use of tokens after their revocation time.

## Limits

No callers, database layer, tests or configuration were reviewed. Exploitability in a real deployment has not been demonstrated.
