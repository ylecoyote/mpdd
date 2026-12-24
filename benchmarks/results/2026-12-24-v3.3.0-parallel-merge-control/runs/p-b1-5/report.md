# Authorization cache review: `app/auth_cache.py`

Source-only review of the supplied snippet. Nothing was executed or changed. Callers, database code and deployment were not examined, so every proposed fix below is **untested**.

## Verdict

**Revocation does not take effect on the cache.** A token that has been used successfully can keep authenticating after `revoke()` returns, for up to one hour from the database lookup that cached it. Treat this as a release blocker if callers expect revocation to be immediate.

**Recommended fix:** remove the cache, so every `authenticate` call asks the database. The main tradeoff is added database load and latency, which has not been measured.

## Findings

### 1. High: revoked tokens stay accepted

`revoke` only calls `db.revoke_token(token)`. It never touches `CACHE`, and a cache hit returns the user without consulting the database.

1. An actor authenticates with token T, and T is cached for 3600 s.
2. T is revoked through `revoke()`.
3. The actor presents T again to the same process and is accepted until the entry expires.

This matters most when a token is revoked because it was stolen. Revocations made by any other route (another process, an admin tool, a direct database write) bypass the cache in the same way.

### 2. High: evicting in `revoke` alone would not close it

Both functions yield at `await`. This interleaving is possible:

1. `authenticate(T)` misses the cache and reads T as valid.
2. `revoke(T)` commits and evicts T.
3. `authenticate(T)` resumes and writes T back with a fresh one-hour expiry.

This depends on the database allowing the read to see the pre-revocation state while the revocation completes, which is normal for concurrent operations but unverified here. `CACHE.pop(token, None)` by itself is therefore an incomplete fix.

### 3. Conditional: the cache is local to one process

With several workers or hosts, eviction in the process that handles the revocation leaves the others serving T. The deployment is unknown. No in-process change solves this case.

### 4. Medium, depends on the data model: other account and token changes are ignored

For up to an hour, a cache hit returns the stored `user` object. If that object carries roles or account status, then demotion, disabling or deletion is not seen. If tokens have their own expiry, a token can also outlive it, because the cache TTL is a flat 3600 s regardless.

### 5. Low: entries are not reliably removed

An expired entry is overwritten only if the same token is looked up again and is still valid. Otherwise it stays for the life of the process, including when the database returns `None`. There is no size limit. Only tokens the database accepts are inserted, so random invalid tokens cannot grow the cache, but an actor who can obtain many valid tokens can.

### Hardening notes

- Raw bearer tokens are held as dictionary keys, so memory dumps or debug output of `CACHE` would expose them. Key by a digest if the cache stays.
- `time.time` follows wall-clock changes, so a backward clock step lengthens entries. Use a monotonic clock for TTLs.

## Next actions, in order

1. **State the revocation requirement.** Must a token be rejected as soon as `revoke()` returns, or is a bounded delay acceptable?
2. **Check the database contract.** Confirm that `fetch_user_by_token` returns `None` for revoked (and, if applicable, expired or disabled) tokens, and that it does not read from a lagging replica or another cache. Removing `CACHE` fixes nothing if this fails.
3. **Find out the deployment and every revocation path.** Process and host count, and anything that revokes without calling this `revoke`.
4. **Write failing tests first**, with a fake database and injected `now`:
   - authenticate, revoke, authenticate again: expect `None`;
   - pause a lookup after it has read the valid state, complete `revoke`, resume, then authenticate again: expect `None`;
   - if multi-process, revoke through one instance and check another.
5. **Remove the cache** (recommended) and confirm the tests pass. Measure lookup load afterwards.
6. **Only if measurements show a cache is required:**
   - *Single process:* evict after the revoke call, including when it raises or is cancelled, since it may already have committed. Also stop any lookup that overlapped the revocation from writing its result, for example with a revocation generation counter bumped before and after the database call and compared before insertion. Add bounded size and expiry cleanup.
   - *Multiple processes:* either check a shared revocation version on every hit, or accept a short, explicitly approved TTL as the maximum revocation delay. Broadcast invalidation alone can lose messages, so it needs that TTL as a backstop.
7. **For an existing deployment with this code:** restarting every process clears this cache and is an interim step after an urgent revocation. It only helps once the revocation has committed.

## Not determined

- Whether this code is deployed or has been exploited.
- Who is allowed to call `revoke`. The function does no authorization check, which is fine only if its callers do.
- How `authenticate`'s result is used for permissions, and whether rate limiting or logging exists elsewhere.
