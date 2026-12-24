# Security review: `app/auth_cache.py`

**Scope:** source only, limited to the supplied snippet. Nothing was executed or changed. Database behavior, deployment, callers and runtime evidence are unknown.

**Verdict:** revocation is not enforced on cached tokens. Fix this before relying on `revoke` as a security control.

## Findings

### 1. A revoked token keeps authenticating from the cache (High)
`revoke` updates the database but never touches `CACHE`. `authenticate` returns a cached user without consulting the database until `expires`.

- **Path:** a token authenticates, is revoked, and is presented again to the same process. It is accepted.
- **Window:** up to 3600 seconds after the entry was written. Hits do not extend it.
- **Impact:** the holder of a leaked or revoked token keeps that user's access, including after a logout or incident-response revocation.

This follows directly from the code, unless something outside this file clears `CACHE`.

### 2. An in-flight lookup can re-cache a revoked token (High, affects the obvious fix)
Adding `CACHE.pop(token, None)` to `revoke` is not enough:

1. `authenticate` misses and awaits `fetch_user_by_token`, which reads the token as still valid.
2. `revoke` commits and evicts.
3. `authenticate` resumes and writes the stale user into `CACHE` for another hour.

Whether the read can precede the commit in this way depends on database and concurrency behavior. Nothing in this code prevents it.

### 3. A process-local cache cannot see revocations made elsewhere (High if it applies)
With several workers or hosts, `revoke` could only evict from the process that handles it. Revocations made by another service, an admin tool or a direct database write never reach this cache. The deployment is unknown.

### 4. Other account and token changes are also masked (Medium, conditional)
The cache holds the `user` result for an hour without rechecking. If the database lookup enforces token expiry, account disablement or current roles, those changes are delayed too. A token due to expire in one minute can still be cached for 60.

### 5. Lower-priority hardening
- **Growth:** there is no size limit or sweep. Expired entries stay unless the same token is presented and found valid again. Memory grows with the number of distinct valid tokens seen, so it matters if tokens are numerous or easy to mint. Unknown tokens are not cached, so random strings do not grow it.
- **Raw tokens as keys:** live credentials stay in process memory and could appear in heap dumps or debug output.
- **Wall clock:** `time.time` can be stepped backwards, which lengthens entry lifetime. A monotonic clock is better for a TTL.

## Recommended next actions

1. **Remove the cache (recommended).** Call `db.fetch_user_by_token` on every request. This closes findings 1 to 4 within this module and removes the growth and key-storage concerns. The tradeoff is more database load and latency, which has not been measured. It assumes the lookup itself rejects revoked tokens and reads current data, not a lagging replica.
2. **Confirm those database semantics.** Check that `revoke_token` is durable when it returns, and that `fetch_user_by_token` rejects revoked, expired and disabled cases.
3. **If caching is required, decide the revocation guarantee first.**
   - *Immediate revocation:* check authoritative revocation state (a token or user version) on every cache hit. Local eviction alone does not provide this.
   - *Bounded delay accepted:* get explicit sign-off on the maximum delay, shorten the TTL to match, and measure it from before the database read, not after. Document that `revoke` is not immediate.
   - *Single process guaranteed:* eviction also needs protection against finding 2, such as a per-token generation check or lock. It must still evict when `revoke_token` raises, because the commit may have happened.
4. **Add regression tests** with a fake database and injected clock:
   - authenticate, revoke, authenticate returns `None`;
   - a lookup paused across a revoke does not restore access;
   - two cache instances or workers, if the deployment has more than one;
   - token expiry or account disablement inside the TTL.

   Confirm that the first two fail against the current code.
5. **Assess exposure.** Find out whether this code is deployed and whether any revoked token was used within an hour of revocation. If an urgent revocation is pending, restarting every process clears this cache, but it does not fix the defect.

## Not established
- Whether the code is deployed or exploited.
- How many processes run it.
- What `user` contains and how callers authorize with it.
- Whether tokens have their own expiry.
- Whether anything elsewhere invalidates or limits `CACHE`.
- Transport security, token generation and rate limiting, which are outside this file.
