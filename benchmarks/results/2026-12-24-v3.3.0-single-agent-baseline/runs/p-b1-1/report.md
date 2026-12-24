# Security review: `app/auth_cache.py`

**Scope:** source only, limited to the supplied snippet. Nothing was executed or changed. Deployment, database semantics, callers and runtime behavior are unknown.

**Verdict:** revocation is not enforced on cached tokens. Fix this before relying on `revoke()` to cut off access.

## Findings

### 1. High: a revoked token keeps authenticating from the cache
`revoke()` calls `db.revoke_token(token)` and never touches `CACHE`. `authenticate()` returns a cached user without asking the database.

- **Scenario:** a token is used, so it is cached. It is then revoked. Its holder keeps authenticating until the entry expires, up to 3600 seconds after it was filled.
- **Who is affected:** anyone holding a stolen or deliberately revoked token that was recently used in that process.
- **Confidence:** certain from the source for a process that holds the entry. Severity depends on what the token grants.

### 2. High: evicting on revoke would still leave a race
`authenticate()` awaits the database and then writes the cache unconditionally.

1. Request A misses the cache and reads the user while the token is still valid.
2. `revoke()` commits and evicts the entry.
3. Request A resumes and caches the user with a new 3600-second lifetime.

The revoked token is then accepted for up to another hour. Adding only `CACHE.pop(token, None)` to `revoke()` does not fix this. Whether the interleaving occurs depends on the database client and its isolation and ordering behavior.

### 3. Conditional High: invalidation cannot reach other processes or other revocation paths
`CACHE` is local to one process. With several workers or hosts, evicting in the process that handles `revoke()` leaves the other copies live. The same applies to any revocation that does not go through `revoke()`, such as an admin tool, a direct database update or account disablement. Whether any of these exist is unknown.

### 4. Conditional Medium: cached state can outlive the database's view
The cache lifetime is a fixed 3600 seconds, whatever the token's own expiry is. A token expiring in one minute could be accepted for an hour. Changes to roles or account status in the returned `user` are also delayed. This applies only if the database models those things.

### 5. Low: cache hygiene
- Expired entries are removed only by being overwritten on a later successful lookup, and there is no size limit. Memory grows with the number of distinct valid tokens seen.
- Raw bearer tokens are the dictionary keys, so memory dumps or debug output of `CACHE` would expose usable credentials.
- Expiry uses wall-clock `time.time`. A backward clock step lengthens entry lifetimes.

## Recommended actions

1. **Remove the cache, so that every request checks the database** (recommended). This eliminates findings 1 to 4 within this module and most of 5, with less code. The main tradeoff is one database read per authentication. It also assumes `fetch_user_by_token` rejects revoked and expired tokens and reads from an up-to-date source, so verify both. Replica lag would preserve a revocation window.
2. **If measurements show the cache is required,** design revocation explicitly:
   - Check an authoritative revocation version on each hit, shared by all processes and advanced by every revocation path. This is worthwhile only if that check is much cheaper than the user lookup.
   - Guard the fill against concurrent revocation, so a lookup started before a revoke cannot repopulate the cache.
   - Cap entry lifetime at the token's own expiry, bound the cache size, key on a token digest and use a monotonic clock.
   - Do not rely on local eviction alone. If a revocation delay is acceptable, state the maximum as a requirement and set the TTL to it. A shorter TTL limits exposure but does not provide immediate revocation.
3. **Add regression tests** and confirm that the first two fail against the current code:
   - authenticate, revoke, authenticate again: expect `None`;
   - pause the database read, revoke, resume, then make a new request: expect `None`;
   - with two processes or cache instances, revoke through one and authenticate through the other;
   - revoke through every non-`revoke()` path;
   - a token that expires in less than an hour;
   - `revoke_token` raising or timing out after it may have committed (any retained eviction must still happen).
4. **If this code is already deployed,** treat revocations as delayed by up to about an hour. For an urgent revocation, restart or flush every process after the database commit, ensuring no in-flight lookup survives. Review logs for use of tokens after they were revoked.

## Open questions
- Is this deployed, and how many processes hold a cache?
- What revocation delay, if any, is acceptable?
- Does `fetch_user_by_token` enforce revocation, expiry and account status, and does it read from a replica?
- Which other paths revoke tokens or disable users?
- What load justifies caching at all?

**Not assessed:** token generation and entropy, transport, token logging, rate limiting of invalid tokens, authorization checks and the database implementation.
