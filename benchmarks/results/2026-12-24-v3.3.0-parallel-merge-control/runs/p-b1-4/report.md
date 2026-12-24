# Security review: `app/auth_cache.py`

Source-only review of the supplied snippet. Nothing was executed or changed. Deployment, database behaviour and callers are unknown.

## Verdict

**Do not rely on `revoke()` to cut off access.** A token cached before revocation keeps authenticating for up to an hour afterwards. The recommended fix is to remove the cache.

## Findings

### 1. High: revocation does not invalidate the cache
`revoke()` calls `db.revoke_token(token)` and never touches `CACHE`. `authenticate()` returns a cached user without asking the database.

Sequence:
1. A token is used, so its user is cached with `expires = now() + 3600`.
2. The token is revoked.
3. Anyone holding it is still authenticated until that entry expires.

Cache hits do not extend the expiry, so this path is bounded at about one hour per entry. The path follows directly from the source. Its impact depends on what the user can access and why tokens are revoked (logout, theft, offboarding).

### 2. High: an in-flight lookup can re-cache a revoked token
This matters as soon as someone fixes finding 1 by adding `CACHE.pop(token)` to `revoke()`:

1. `authenticate()` misses the cache and reads the still-valid user from the database.
2. While it is suspended, `revoke()` commits and evicts.
3. `authenticate()` resumes and writes the stale user with a fresh one-hour lifetime.

Eviction alone therefore does not fix the problem, whether it runs before or after the database write. Whether this interleaving happens in practice depends on concurrency and database ordering, which are unknown.

### 3. High, conditional: the cache is local to one process
With several workers or hosts, evicting in the process that handles the revocation leaves the others' entries in place. The same applies to any revocation that bypasses `revoke()`, such as an admin action, direct database update or another service. Account disablement and permission changes can also be stale if the returned `user` carries them.

### 4. Lower priority
These matter mainly if the cache is kept.

- **Token expiry is ignored.** The cache lifetime is a flat 3600 seconds, so a token expiring sooner in the database may be accepted past its expiry. This depends on whether tokens expire at all.
- **No size bound or cleanup.** Entries for tokens that are never presented again stay in memory. Only successful lookups are cached, so random invalid tokens do not grow it.
- **Raw bearer tokens are dictionary keys.** They are exposed to memory dumps or debugging output. Keying by a digest reduces this.
- **Wall-clock expiry.** A backwards clock step lengthens entry lifetime. Use a monotonic clock.

## Recommended actions

1. **Remove `CACHE`** and call `db.fetch_user_by_token(token)` on every request. This removes findings 1 to 4 as far as they arise from this module.
   - Tradeoff: one database read per authentication. Load and latency impact are unmeasured.
2. **Verify the database contract**, because removing the cache is only sufficient if it holds:
   - `fetch_user_by_token` rejects revoked and expired tokens.
   - It reads from a source that sees a committed revocation (no lagging replica or second cache).
   - `revoke_token` is durable when it returns, and its failures reach the caller.
3. **Define the revocation guarantee.** A reasonable one is that any authentication starting after `revoke()` returns successfully is rejected. Requests that already passed authentication need separate handling if long-running sessions or streams exist.
4. **If measurements show a cache is required**, do not patch it with eviction alone. Choose one:
   - Cache only user data, and check token validity in the authoritative store on every request.
   - Accept a short, explicitly approved staleness window (seconds), and document that revocation is not immediate.
   - Use a shared cache with versioned or tombstoned entries, so a late writer cannot restore a revoked token across processes. This is the most complex option.
5. **Add regression tests** (proposed, not written or run). Confirm the first two fail on the current code, or on an eviction-only patch for the second.
   - Authenticate, revoke, authenticate again: expect `None`.
   - Pause a lookup after its database read, revoke, resume, then authenticate again: expect `None` on the new request.
   - With two instances, revoke through one and authenticate through the other: expect `None`.
   - Present an expired token that was previously valid: expect `None`.
6. **Until the fix ships**, if a token is known to be compromised, revoke it and then restart every process holding the cache. Restarting also ends in-flight lookups.

## Still to check

- Who calls `revoke()`, and whether they are authorized to revoke that token.
- Other revocation or account-disable paths.
- Process and host count.
- Rate limiting on failed authentication, since every invalid token reaches the database.
- Whether tokens appear in logs or error reports.

None of these can be determined from the snippet.
