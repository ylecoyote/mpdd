# Larrynator: Iteration 1A (independent, blind)

Mode: Artifact. Support: Source-Checked against the supplied snippet only. Nothing was executed; all remediations and checks are **Proposed**.

**Governing invariant (I1):** once `revoke(t)` has completed successfully, no `authenticate(t)` call that starts afterwards may return a user. I1 is the ordinary meaning of "revoke", not a documented requirement (Assumed). If the owner formally accepts a revocation lag of up to one hour, L-1 and L-2 become an accepted-risk question.

## Expanded findings

### L-1: Revocation never reaches the cache
- **Anchor -> invariant -> failure:** `app/auth_cache.py:15-16` changes only the database, and `:6-8` returns a cached user without consulting it -> I1 violated -> a token cached at time T and revoked at T+1 s is still accepted in that process until its entry expires, up to 3600 s after it was cached (`:12`).
- **Basis:** Observed for the control flow (no write to `CACHE` in `revoke`; no DB read on a hit). Inferred for the impact: continued access by a holder of a revoked token.
- **Confidence:** High.
- **Reachability:** The path needs only one successful authentication less than 3600 s before the attempt, then revocation. No race is needed. Production exposure is Unknown: callers, deployment, and any other revocation check are not shown.
- **Bound:** Hits do not extend `expires`, so the window does not slide. The lag is at most 3600 s from the cache write, assuming the clock is not set backwards (L-7).
- **Proposed priority:** P0 if this code is deployed or is a release candidate, because a security control does not take effect; otherwise P1. The decision stage is not stated.
- **Proposed remediation:** see "Remediation" below.

### L-2: An in-flight lookup can re-cache a token after revocation
- **Anchor -> invariant -> failure:** `:9` awaits between the validity read and the unconditional write at `:12` -> I1 violated, because the write acts on a stale read -> this interleaving:
  1. `authenticate(t)` misses, and the DB reads `t` as valid.
  2. `revoke(t)` commits and returns.
  3. `authenticate(t)` resumes and writes `CACHE[t]` with a fresh 3600 s lifetime.
- **Why it matters separately:** adding `CACHE.pop(token, None)` to `revoke` fixes L-1 in the sequential case but not this one. The pop can run before step 3.
- **Basis:** Observed for the await and the unconditional write. Inferred for the interleaving.
- **Confidence:** High that the source permits it; Low on frequency.
- **Reachability:** Requires a cache miss to overlap a revocation. Actual concurrency is Unknown.
- **Proposed priority:** P1. It must be closed by whichever fix is chosen for L-1 if the cache stays.

### L-3: Local invalidation cannot cover multiple processes
- **Anchor -> invariant -> failure:** `:3` defines a module-level dict, so each process has its own -> I1 has no single owner across processes -> a revocation handled by worker A leaves worker B's entry valid until expiry, even after L-1 and L-2 are fixed locally.
- **Basis:** Observed for process-local state. Assumed for a multi-process deployment.
- **Confidence:** High on the mechanism; deployment is unknown.
- **Reachability:** Unknown. Not applicable if exactly one process serves both authentication and revocation.
- **Proposed priority:** P1, conditional on more than one process.

## Remediation (L-1, L-2, L-3)

**Preferred: remove the positive cache and validate each request against the database.** `authenticate` becomes `return await db.fetch_user_by_token(token)`.
- **Principle check:** I1 needs one authority for token validity. The database already is that authority, and the cache is a second, uncoordinated copy. Removal eliminates the failure class rather than compensating for it, and adds no state.
- **Conditions:** `fetch_user_by_token` must reject revoked tokens and read with read-after-revoke consistency. Both are Unknown.
- **Cost:** one DB lookup per authentication. Whether the DB can carry that load is Unknown, so check it before rollout.

**If measured load requires a cache, and only one process is involved:** invalidate and guard the write.

```python
CACHE = {}
_generation = 0

async def authenticate(token, db, now=time.time):
    entry = CACHE.get(token)
    if entry and entry["expires"] > now():
        return entry["user"]
    seen = _generation
    user = await db.fetch_user_by_token(token)
    if user is None:
        return None
    if seen == _generation:
        CACHE[token] = {"user": user, "expires": now() + 3600}
    return user

async def revoke(token, db):
    global _generation
    try:
        await db.revoke_token(token)
    finally:
        _generation += 1
        CACHE.pop(token, None)
```

- **Why it holds:** a lookup that started before the bump cannot write after it. A write made before the bump is removed by the pop. A lookup started after the bump reads post-commit state, given the consistency condition above.
- **Limits:** assumes one event loop on one thread. A lookup already in flight may still return the user once. If `revoke_token` times out or is cancelled but commits later, a stale entry can still be cached; the caller should retry the revocation.
- **Multiple processes:** this does not fix L-3. That needs per-request validation, or a shared store or invalidation channel with defined failure behaviour.

**Shortening the TTL** only contains the problem: the lag falls to the new TTL but I1 is still violated. Use it only as a stopgap, with a named owner and a removal condition.

## Other material findings (compact)

| Alias | Anchor | Mechanism | Basis | Confidence | Reachability | Priority | Proposed remediation |
| --- | --- | --- | --- | --- | --- | --- | --- |
| L-4 | `:8`, `:12` | The cached `user` is a snapshot. Account disablement, role changes, or a token's own expiry within the 3600 s window are not seen on a hit. | Observed (snapshot, fixed TTL); Assumed (that such state exists) | Medium | Unknown | P1 | Cache removal resolves it. Otherwise cap the lifetime at the token's own expiry and invalidate on account changes. |
| L-5 | `:3`, `:12` | Entries are never deleted; an expired entry is only overwritten if the same token is validated again. Memory grows with the number of distinct valid tokens. Invalid tokens are not cached, so random-token flooding does not grow it. | Observed (no eviction); Inferred (memory pressure) | High / Low on impact | Unknown; depends on token issuance rate | P2 | Cache removal, or a size bound with expiry eviction. |
| L-6 | `:12` | Raw bearer tokens are dict keys and stay in memory past expiry, so a heap dump or debug output would expose usable credentials. | Observed (raw keys); Inferred (exposure) | Medium | Unknown; needs memory or debug access | P2 | Cache removal, or key by a SHA-256 digest if tokens are high-entropy. |
| L-7 | `:5`, `:7`, `:12` | The default clock, `time.time`, is wall-clock time. A backward adjustment lengthens entry lifetime by the same amount. | Observed (clock); Inferred (effect) | Medium | Unknown | P2 | Default to `time.monotonic` for this in-process expiry. |

Not raised as a finding: a hit returns the same `user` object to every caller, so mutation by one would be visible to others. Whether `user` is mutable is Unknown.

## Proposed checks (none executed)
1. **L-1:** authenticate, revoke, authenticate again with a fake DB. Expect `None`; reading the current source, it would return the user.
2. **L-2:** pause the fake DB after it reads the token as valid, complete `revoke`, resume the lookup, then authenticate again. Expect `None`.
3. **L-3:** establish the process count and which processes handle revocation. If more than one, repeat check 1 across two processes.
4. **DB contract:** confirm that `fetch_user_by_token` rejects revoked and expired tokens, that `revoke_token` has committed when it returns, and that lookups do not read from a lagging replica.

## Recommended order
1. Establish whether this is deployed and whether an hour of revocation lag was ever accepted.
2. Remove the cache if the DB contract and load allow it; this closes L-1 to L-7 together, subject to check 4.
3. Otherwise apply the guarded version, resolve L-3 for the actual topology, and handle L-4 to L-7 individually.
