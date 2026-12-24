# Security review: `app/auth_cache.py`

**Scope:** source-only review of the supplied snippet. Nothing was executed or changed. Callers, `db` behaviour and deployment are unknown.

**Verdict:** revocation is not enforced by the cache. A token that has been cached keeps authenticating after `revoke()` returns. Fix this before relying on `revoke` for logout or compromise response.

## Findings

### 1. A revoked token is still accepted from cache (High, confirmed from source)
`revoke()` (lines 20-21 of the snippet) calls `db.revoke_token(token)` and never touches `CACHE`. `authenticate()` returns `entry["user"]` while `entry["expires"] > now()`, without consulting `db`.

- **Path:** the holder authenticates, the token is revoked, the holder presents it again to the same process and receives the user.
- **Window:** up to 3600 s after the entry was filled. Cache hits do not extend it.
- **Impact:** a stolen or withdrawn token stays usable for up to an hour after revocation.

### 2. An in-flight lookup can re-cache a revoked token (High, conditional)
Adding `CACHE.pop(token)` to `revoke()` is not enough. `authenticate()` awaits `db.fetch_user_by_token` and then writes the cache unconditionally.

- **Interleaving:** A starts the fetch and reads the token as valid. B revokes and evicts. A resumes and writes a fresh 3600 s entry.
- **Condition:** the database can return a pre-revocation result to a fetch that completes after eviction. This depends on unknown database semantics, but the code does nothing to prevent it.
- Evicting only *before* `await db.revoke_token` has the same problem: a concurrent miss can refill the entry while the revoke is pending.

### 3. Other processes and other revocation paths are not covered (High if applicable, deployment unknown)
`CACHE` is per process. With several workers or hosts, local eviction leaves other processes accepting the token. Revocation or user changes made directly in the database, by an admin tool or another service, never reach the cache either. The cached `user` object, including any roles or disabled flag it carries, can also be stale for up to an hour.

### 4. Cache retention (Low)
- Expired entries are removed only if overwritten by a later successful lookup, so entries for tokens that are never reused, or that are now rejected, stay forever. Memory grows with the number of distinct valid tokens. Invalid tokens are not cached, so random tokens cannot fill it.
- Raw bearer tokens are the dictionary keys, so they persist in memory beyond their useful life and would appear in a heap or core dump. This matters only to someone who can already read process memory.

### 5. Things to confirm (not findings from this source)
- **Token expiry:** the cache TTL ignores any expiry the token has. If `fetch_user_by_token` rejects expired tokens, a cached token can still outlive its own expiry by up to 1 h.
- **`fetch_user_by_token` and `revoke_token`:** confirm that the fetch rejects revoked tokens (otherwise revocation fails even without the cache), and that the revoke is committed and visible to later reads when it returns (check replicas).
- **`revoke` authorization:** it checks none. Confirm that callers do.

## Recommended actions, in order

1. **Remove the positive cache (recommended).** Call `db.fetch_user_by_token(token)` on every request. This closes findings 1, 3 and 4 and the race in finding 2 within this module, provided the database reads are current. The tradeoff is one database lookup per request; measure that before rejecting it.
2. **If caching is required,** do not treat a local `pop` as the fix. Use a design where each hit checks an authoritative, shared revocation state or version, or where a shared cache makes revocation and insertion atomic (a revocation tombstone that blocks later inserts). Either needs every revocation path to update that state. If a bounded delay is acceptable instead, make it an explicit, documented security decision with a TTL of seconds, not an hour.
3. **Interim mitigation,** if neither can ship soon: cut the TTL sharply, and during an incident restart **all** processes after revoking. This limits exposure but does not remove it.
4. **If the cache stays,** also bound its size, evict expired entries, key on a hash of the token, and cap each entry at the token's own expiry.
5. **Add tests** (not written or run here):
   - authenticate, revoke, authenticate: the last call must return `None`;
   - a fetch paused before it returns, revoke completes, fetch resumes: no later call may succeed;
   - the same across two cache instances or processes;
   - a `revoke_token` failure surfaces to the caller;
   - token expiry earlier than the cache TTL is honoured.
6. **Verify the unknowns:** process and host count, database consistency and replica use, every path that revokes tokens or changes users, and whether revoked tokens have been used after revocation (from access logs, if they exist).
