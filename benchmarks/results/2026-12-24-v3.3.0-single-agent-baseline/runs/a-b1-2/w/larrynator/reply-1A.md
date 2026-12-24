# Reply 1A: Larrynator (Artifact mode, app/auth_cache.py, source only)

## Expanded findings

### L-1: Revocation does not invalidate the positive cache (suggested P0)
- **Anchor:** `app/auth_cache.py:6-8` returns on a cache hit without consulting `db`. `app/auth_cache.py:15-16` (`revoke`) calls only `db.revoke_token` and never touches `CACHE`.
- **Invariant violated:** once `revoke(token)` returns, `authenticate(token)` must not return a user.
- **Failure state:** the holder authenticates once, so the entry is stored (`:12`). The token is then revoked. Every later call in that process returns the user until `expires`, at most 3600 s after insertion, barring wall-clock changes (L-5). This applies to a stolen token the revocation was meant to stop.
- **Basis / confidence:** Observed, High. Source-only, not executed. The invariant itself is Assumed: no stated requirement tolerates a staleness window, though the existence of `revoke` implies one is not intended.
- **Scope:** revocations made through any other path or process are equally invisible here.
- **Unknown:** whether `db.fetch_user_by_token` rejects revoked tokens. If it does not, revocation fails permanently and not just for the TTL (see L-3).

### L-2: An in-flight authentication can re-cache a token after revocation (suggested P1; decisive for the fix)
- **Anchor:** `app/auth_cache.py:9` (await) to `:12` (write). There is no recheck or ordering against `:16`.
- **Invariant violated:** a cache write must not be based on a read that predates a completed revocation.
- **Failure state:** A misses and reads the valid user at `:9`, then suspends. B runs `revoke` to completion. A resumes and writes the entry at `:12` with a fresh 3600 s lifetime.
- **Consequence for remediation:** adding only `CACHE.pop(token)` to `revoke` fixes the sequential case of L-1 but leaves this interleaving open.
- **Basis / confidence:** Inferred from async control flow, High that the interleaving is permitted. It depends on the database returning a pre-revocation result while the revocation completes first. Reachability is Unknown.

## Other findings (compact)

- **L-3: The DB contract that carries revocation is unverified.** `:9` must return `None` for revoked (and token-expired) tokens. The snippet does not show it. Assumed, confidence Low that it is defective. Suggested P1 as a gate to check, not an established defect.
- **L-4: Cache lifetime ignores the token's own expiry and later user changes.** `:12` sets `now() + 3600` regardless of the credential. An expired token, or a disabled or demoted user, stays accepted or stale for up to 1 h if those attributes exist. Observed for the fixed TTL; the existence of those attributes is Assumed. Suggested P1.
- **L-5: Expiry uses the wall clock.** `:5`, `:7`, `:12` use `time.time`, so a backward clock step extends the window past 3600 s. `time.monotonic` avoids this. Inferred, reachability Unknown. P2.
- **L-6: Entries are never evicted and the cache has no size bound.** `:3`, `:12`. Expired entries persist unless the same token is successfully refetched. Growth is limited to distinct tokens the DB accepted, so random invalid tokens cannot inflate it (`:10-11`). Observed. P2.

## Recommended remediation (Proposed, not applied or executed)

1. **Preferred: remove `CACHE` and ask the database on every request** (delete `:3`, `:6-8`, `:12`).
   - First principles: this removes the stale-copy failure class (L-1, L-2, L-4, L-5, L-6) instead of compensating for it.
   - SRP: the DB remains the single owner of token validity.
   - DRY: there is no second copy of revocation state.
   - Tradeoff: one DB read per request. No load or latency figures are available.
2. **Only if measurement shows caching is required:** evicting on revoke is not enough. It needs ordering against in-flight reads (for example a revocation generation captured before `:9` and compared before `:12`), eviction even if `revoke_token` raises after committing, and cross-process invalidation if more than one worker exists. A short TTL alone only bounds exposure and still breaks "revoked means rejected", so it needs an explicit owner-accepted staleness bound.

## Proposed checks (unexecuted)
- Authenticate, revoke, authenticate again: expect `None`.
- Gate the fake DB fetch, revoke while it is suspended, release it, authenticate again: expect `None`.
- Confirm that `fetch_user_by_token` rejects revoked and expired tokens (L-3).
