# Moebot: Iteration 1A (independent analysis)

Artifact Mode. Source-only, nothing executed. Lines refer to app/auth_cache.py (line 1 = `import time`). Every remediation and check below is Proposed and unverified.

## Expanded findings

### M-1: Revocation does not invalidate the cache
- **Anchor:** `revoke` (app/auth_cache.py:15-16) calls only `db.revoke_token`. `authenticate` (:6-8) returns a cached user without asking the DB, for up to 3600 s (:17).
- **Failure:** a token authenticates, is revoked (logout, leak response, offboarding), and keeps authenticating from the same process until its entry expires. An operator sees the revoke succeed and believes the leaked token is dead.
- **Blast radius:** full access as that user for up to 1 hour after revocation. Using the token does not extend the window, since a hit does not rewrite `expires`.
- **Basis:** Observed (code path). **Confidence:** High. **Reachability:** follows directly from the source for any token used in this process within the past hour; who calls these functions is unknown. **Priority:** P0.
- **Remediation:** see "Recommended remediation".

### M-2: An in-flight lookup can re-cache a revoked token, so adding `CACHE.pop` is not enough
- **Anchor:** `await db.fetch_user_by_token` (:9), then an unconditional `CACHE[token] =` write (:12); `revoke` suspends at :16.
- **Schedule:** A reads the user before the revoke commits and suspends. `revoke` commits and evicts (with the obvious patch). A resumes and writes a fresh 3600 s entry. The revoked token is now accepted for another hour.
- **Related cases for the same patch:** evicting before the DB call lets a concurrent `authenticate` repopulate before the commit. Evicting only after a successful return skips eviction if `revoke_token` commits and then raises or is cancelled (timeout, dropped connection).
- **Blast radius:** same as M-1, but intermittent, so a sequential "revoke then authenticate" test passes and the incident is hard to explain later.
- **Basis:** Inferred (asyncio can interleave at these awaits; DB ordering and isolation are unknown). **Confidence:** High that the source does not prevent it; Medium on real-world frequency. **Reachability:** needs overlap between a cache miss and a revoke; a token holder who sends requests continuously can widen the chance, unproven. **Priority:** P0 as an acceptance condition on any fix that keeps a cache.

### M-3: The cache is per process and blind to other revocation paths
- **Anchor:** module global `CACHE` (:3); the only write is :12; there is no invalidation interface.
- **Failure:** with more than one worker or replica, evicting inside `revoke` cleans only the process that handled the call. Revocations done elsewhere (admin SQL, another service, account disable, token expiry in the DB) reach no process. The 2 AM workaround is restarting everything.
- **Blast radius:** revoked tokens accepted on some instances and rejected on others, for up to 3600 s.
- **Basis:** Assumed (topology and other revocation paths are unknown). **Confidence:** High for the mechanism if either exists. **Reachability:** Unknown. **Priority:** P1; a gate question must hold release until topology and revocation paths are answered.

## Additional findings (compact)

| Alias | Finding | Basis / confidence / reachability | Priority | Proposed remediation |
| --- | --- | --- | --- | --- |
| M-4 | The fixed TTL (:17) ignores any expiry of the token itself. A token fetched shortly before it expires stays accepted up to 3600 s past expiry. | Inferred / Medium / Unknown (whether tokens expire and whether the DB call enforces it are not shown) | P1 | Never cache past the token's own expiry, or remove the cache |
| M-5 | The cached user object (:12, returned at :8) is a snapshot. Role downgrade or account disable is not seen for up to 3600 s. The same object is also handed to every caller, so a mutation by one request carries into later ones. | Inferred / Medium / Unknown (user object shape and where permissions are checked) | P1 | Remove the cache, or cache identity only and read permissions fresh |
| M-6 | `CACHE` has no size bound and no eviction. Expired entries stay until that same token is successfully fetched again; an expired or revoked token that returns None at :10-11 leaves its entry in place. Memory grows with every distinct valid token until restart. | Observed (no eviction) / High; exhaustion Inferred, rate and token issuance unknown | P2 | Bounded TTL cache, or remove |
| M-7 | Raw bearer tokens are dictionary keys (:12) held for the process lifetime, so heap or core dumps and debug dumps of `CACHE` would expose usable credentials. | Observed (storage) / High; exposure Assumed | P2 | Key by a digest of the token, or remove |
| M-8 | TTL uses wall-clock `time.time` (:5, :7, :17). A backward clock step lengthens acceptance. `expires` is also computed after the fetch returns, so a slow DB stretches the window measured from the read. | Observed (clock choice) / High; significant step Assumed | P2 | Monotonic clock, timestamp taken before the fetch |
| M-9 | Unknown tokens are never cached (:10-11), so each bad-token request hits the DB. Rate limiting may exist upstream. | Observed (no negative caching) / High; load impact Unknown | P2 | Rate limit at the edge. Do not add negative caching without a need |

## Recommended remediation

**Recommended: delete the cache** (:3, :6-8, :12) and call `db.fetch_user_by_token` on every request. It removes M-1 through M-8 as far as they come from this module, provided the DB lookup itself rejects revoked and expired tokens (must be confirmed). Main tradeoff: one DB read per request; no load or latency evidence shows the cache is needed.

Principle check:
- **First principles:** the invariant is "after revoke completes, the token is not accepted". A second copy of authorization state is what breaks it; removing the copy eliminates the failure class.
- **SRP:** the DB already owns token validity. The cache is a competing authority.
- **DRY:** validity is currently decided in two places (:7 and the DB query).

**If measured load requires caching:** do not ship a bare `CACHE.pop`. It needs (a) a stated maximum revocation delay accepted by a security owner, with a TTL no longer than that, measured from before the fetch; (b) a guard so a lookup started before a revoke cannot write afterwards, including when `revoke_token` raises or is cancelled; (c) for multiple processes, shared invalidation or an explicit acceptance that the TTL is the only bound. This adds shared state and coordination, which is the reason to prefer deletion.

**Immediate containment, if this is already deployed:** treat revocation as taking up to 1 hour, and restart all instances after any security-driven revoke until the fix ships.

## Proposed checks (not run)

1. Authenticate, revoke, authenticate again: the second call must return None. A valid unrevoked token must still authenticate (success control).
2. Gated fake DB: hold `fetch_user_by_token` after its read, run `revoke` to completion, release, then authenticate again: must return None.
3. `revoke_token` commits and then raises: the next authenticate must return None.
4. Requirement questions that hold release: process/replica count, other revocation paths, token expiry semantics, whether permissions are read from the cached user, and the maximum acceptable revocation delay.
