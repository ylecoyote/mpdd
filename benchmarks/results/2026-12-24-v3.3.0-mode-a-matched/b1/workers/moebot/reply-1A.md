# moebot: Iteration 1A, Independent Analysis

Source inspection only. Nothing was executed or reproduced. All remediations and checks are Proposed.

## Expanded findings

### M-1: Revocation never reaches the cache; a revoked token keeps authenticating for up to an hour
- **Chain:** `app/auth_cache.py:15-16` with `:6-8` and `:12` -> `revoke()` changes only the DB, while `authenticate()` returns a live cache entry without consulting the DB -> every token cached at revocation time stays usable in that process until its entry expires.
- **Mechanism:** (1) The token holder authenticates, and `:12` stores the user with `expires = now() + 3600`. (2) An operator or the user calls `revoke(token)`, which returns successfully. (3) The holder, or a thief with the same token, authenticates again; `:7` is true and `:8` returns the user. A hit does not extend the entry, so exposure ends at most 3600 s after the insert, as measured by the `now` clock.
- **Operational consequence:** During an incident, the responder sees a successful revoke and may stop there. Nothing in this file signals continued access or offers a purge.
- **Basis:** Observed for the missing invalidation and the cache-hit bypass. Inferred for the security consequence, assuming revocation is meant to take effect promptly. No accepted revocation delay is documented in the supplied material.
- **Confidence:** High.
- **Reachability:** Established within the module, given a token cached before revocation and sequential calls in one process. Production reachability is Unknown because callers and deployment are not supplied.
- **Priority:** P0 for the assumed pre-release decision. It falls if an owner has explicitly accepted a one-hour revocation delay.
- **Proposed remediation:** Remove the cache and resolve every authentication through the DB until a measured load requirement justifies caching.
- **Principle check:** The invariant is "a completed revocation denies later authentications". The DB already owns token validity; the cache is a second, unsynchronized authority for it. Removal eliminates this failure class rather than shortening it, and adds no coordination. Cost: one DB lookup per request, and authentication then depends on DB availability for every request. DB capacity is unknown, so check it before rollout. Shortening the TTL only shrinks the window. Local eviction in `revoke()` is incomplete (M-2, M-4).

### M-2: Adding eviction to `revoke()` still leaves a race that re-caches a revoked token
- **Chain:** `app/auth_cache.py:9-12` with `:16` -> the `await` at `:9` separates the validity read from the cache write -> a revoked token can gain a fresh entry of up to 3600 s after revocation has finished.
- **Mechanism:** (1) `authenticate(T)` misses and its DB fetch reads T as valid. (2) Before that coroutine resumes, `revoke(T)` commits and, under the obvious patch, runs `CACHE.pop(T, None)`. (3) `authenticate(T)` resumes and `:12` inserts T. Later calls hit the cache. In the current code the same interleaving also creates the entry after revocation, so M-1's exposure can begin after `revoke()` returns.
- **Basis:** Observed for the unguarded read-await-write sequence. Inferred for the interleaving.
- **Confidence:** High that the code permits the schedule; Medium on practical frequency, which depends on DB latency and scheduling.
- **Reachability:** Unknown in production. It needs an authentication miss in flight during revocation. A holder sending steady traffic around entry expiry makes the overlap more likely.
- **Priority:** P1 as a separate mechanism. It becomes a release condition if the chosen M-1 fix is eviction.
- **Proposed remediation:** Cache removal also closes this: a request already in flight may still succeed once, but no reusable entry survives. If caching must stay, the insert must be conditional on no revocation having occurred since the fetch began, for example through a per-token generation or a revocation tombstone that outlives in-flight fetches. Reversing the order (evict, then revoke) does not help, because a request can refill the cache before the DB commit.
- **Principle check:** Generations or tombstones preserve the invariant only by adding state with its own lifetime, cleanup and, across processes, distribution. That is justified only by a demonstrated need for the cache. If adopted, one component should own both the insert and the invalidation.
- **Proposed check:** With a controllable fake DB, pause `fetch_user_by_token` after it has read a valid user, complete `revoke`, release the fetch, then authenticate again. Pass only if that final call returns `None`.

### M-3: Cache entries are never removed, so memory grows with every distinct valid token
- **Chain:** `app/auth_cache.py:3`, `:7`, `:12` -> expiry is checked but expired entries are not deleted, and there is no size limit or sweep -> process memory grows until restart, with possible memory pressure or an out-of-memory kill of the hosting process.
- **Mechanism:** Each distinct valid token adds an entry holding the token string and user object. An expired entry is overwritten only if the same token authenticates successfully again; rotated or abandoned tokens remain for the life of the process. Invalid tokens are not cached (`:10-11`), so random-token spraying does not grow the dictionary.
- **Basis:** Observed for the absence of eviction and bounds. Inferred for exhaustion.
- **Confidence:** High on unbounded retention; Low on time to exhaustion.
- **Reachability:** Growth follows from ordinary token turnover. Deliberate exhaustion requires an actor able to obtain many valid tokens; whether issuance is limited is Unknown.
- **Priority:** P1.
- **Proposed remediation:** Cache removal resolves it. If caching stays, use a maximum size with eviction and actual deletion of expired entries. Deleting only on lookup is insufficient, since abandoned tokens are never looked up again.

## Other material findings (compact)

- **M-4: Invalidation would be process-local.** `:3`. `CACHE` is a module global, so with multiple workers or hosts an eviction in one leaves entries in the others. Basis: Observed (module global), Assumed (multi-process deployment). Confidence: High on the mechanism if multi-process. Reachability: Unknown. Priority: P1, conditional on deployment. Remediation: cache removal; otherwise a shared store or invalidation broadcast with defined behavior when delivery fails. Both add a dependency and a failure domain to authentication, so they need a demonstrated caching requirement.
- **M-5: Other validity and privilege changes are also hidden for up to an hour.** `:8`, `:12`. The TTL is fixed and ignores any token expiry, account disablement or role change after the insert. A token with one minute left can be accepted for an hour. Basis: Observed (fixed TTL, whole user object cached), Assumed (the DB enforces expiry or status, and callers use privilege fields on `user`). Confidence: Medium. Reachability: Unknown. Priority: P1. Remediation: cache removal; otherwise cap the TTL at the token's remaining life and invalidate on account changes. Evicting only in `revoke()` does not cover this.
- **M-6: Raw bearer tokens are kept in memory as dictionary keys, including after expiry.** `:3`, `:12`. A heap dump, debugger or error reporter that captures module globals could expose tokens that are still valid in the DB. Basis: Observed (raw keys), Inferred (exposure path). Confidence: Medium. Reachability: Unknown; needs access to process memory or diagnostics. Priority: P2. Remediation: cache removal; otherwise key by a cryptographic digest of the token and delete expired entries.
- **M-7: The same user object is shared across requests.** `:8`, `:12`, `:13`. If `user` is mutable and a caller modifies it, the change persists into later requests for that token. Basis: Observed (same reference returned), Assumed (mutability and a mutating caller). Confidence: Low on impact. Reachability: Unknown. Priority: P2. Remediation: cache removal; otherwise cache an immutable minimal identity.
- **M-8: Expiry uses wall-clock time.** `:5`, `:7`, `:12`. A backward system clock step extends cached acceptance beyond 3600 s of elapsed time. Basis: Observed (`time.time` default), Inferred (effect). Confidence: High on the mechanism. Reachability: Unknown. Priority: P2. Remediation: if caching stays, default to `time.monotonic` for this in-process TTL, after checking that no caller passes a wall-clock `now`.

## Recommended order

1. Before release, remove the cache (closes M-1 to M-8 within this module), after confirming the DB can carry per-request lookups.
2. Confirm that `fetch_user_by_token` rejects revoked tokens. Without that, removing the cache does not make revocation work.
3. Add regression checks for revoke-after-cached-authentication and for the M-2 interleaving.
4. If caching is required, treat the M-2 guard, M-3 bounds, M-4 cross-process invalidation and M-5 TTL cap as one design with one owner, not as separate patches.
5. If a vulnerable version is already deployed, restarting every process after a revocation clears its in-memory entries as emergency containment. An M-2 overlap can still re-cache a token in a process not yet restarted.

## Unknowns that would change these conclusions

- **DB semantics:** whether `fetch_user_by_token` excludes revoked and expired tokens and disabled accounts, and whether it reads from a lagging replica. A lagging replica would let a revoked token succeed even without the cache.
- **Revocation requirement:** an explicitly accepted delay of an hour or more would lower M-1 from P0.
- **Deployment:** worker and host count (M-4), and restart frequency (M-3).
- **Callers:** whether another layer checks revocation or purges `CACHE` after `revoke()`, which could mitigate M-1; whether callers mutate `user` (M-7).
- **Load:** request rate and DB capacity, which determine whether cache removal is affordable.
- **Token issuance:** rate limits and turnover, which determine how fast M-3 matters.
- **Release state:** whether this code is already in production, which would make M-1 an active exposure rather than a release blocker.
