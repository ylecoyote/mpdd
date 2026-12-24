# curlytron: Iteration 1A (independent analysis)

Artifact Mode, source-only. Artifact: Python block in task.md (SHA-256 as given in the packet; not recomputed). Nothing was executed. No peer output was read. Priorities are suggestions.

## Expanded findings

### CUR-1: Revocation never reaches the cache (suggested P0)
- **Anchor:** `auth_cache.py:15-16` (`revoke` only calls `db.revoke_token`), `:6-8` (a cache hit returns without asking the db), `:12` (entry lives 3600 s).
- **Chain:** A holder of a valid token authenticates once, which primes `CACHE`. The token is revoked. Later calls in the same process return the cached user until the entry expires. Someone who holds a stolen token can prime the entry before the victim reacts.
- **Impact:** A revoked bearer token keeps authenticating for up to 3600 s after its entry was written.
- **Basis:** Observed for the control flow. Confidence High. Reachable whenever an entry exists in the process when revocation happens. No assumption about db semantics is needed for the cache-hit path.

### CUR-2: An in-flight lookup can write the entry back after revocation (suggested P1)
- **Anchor:** `:9` (await), `:12` (unconditional write, with `now()` evaluated after the await), `:15-16`.
- **Chain:** A: `authenticate` misses, and the db read sees the token as valid. B: `revoke` completes (and, in a naive fix, pops `CACHE[token]`). A: resumes and writes the stale user with a fresh 3600 s expiry.
- **Impact:** The obvious fix (`CACHE.pop` in `revoke`) still allows a revoked token for a full TTL. A token holder can widen the window by sending concurrent requests around the time of revocation.
- **Basis:** Inferred. It depends on the read and the revoke being able to interleave, so that a read ordered before the revocation resumes after it. Confidence Medium-High. Db concurrency semantics are Unknown.

### CUR-3: Delete the cache instead of adding invalidation (structural simplification, for CUR-1, CUR-2 and M-1)
- **Anchor:** `:3`, `:6-8`, `:12` hold a second copy of token validity, whose authority is the db (`:9`, `:16`).
- **Unification:** Remove `CACHE`. `authenticate` becomes `return await db.fetch_user_by_token(token)`, and `revoke` stays as it is. The token store is then the single owner of validity.
- **Principle check:** First Principles: the requirement is to reject revoked tokens; the cache serves only performance, and the supplied material shows no latency or load need. SRP: validity moves back to one owner. DRY: the duplicated validity state is deleted, not synchronized.
- **Impact / tradeoff:** This removes the classes behind CUR-1, CUR-2, M-1 and M-3 in this module, at the cost of one db read per request. It holds only if `fetch_user_by_token` rejects revoked tokens against current state (no lagging replica and no cache of its own). That is **Assumed** and must be checked (M-2).
- **If caching is proven necessary:** a local `pop` is not enough. It needs a revocation signal that every instance checks, plus protection against the CUR-2 write-back (for example, a per-token revocation generation captured before the fetch and rechecked before the write and on each hit). Checking that generation in a shared store costs a round trip, which may cancel the benefit of the cache.

## Compact additional findings

- **M-1 (suggested P1; gate on deployment):** `CACHE` at `:3` is process-local. With more than one worker or instance, or with revocation that bypasses `revoke` (admin tool, direct db change, another service), even a `pop` in `revoke` does not invalidate the other copies. Basis: Observed (locality); Inferred (impact); topology Unknown.
- **M-2 (suggested P1 gate):** The contracts of `fetch_user_by_token` and `revoke_token` (`:9`, `:16`) are not supplied: whether revoked or expired tokens return `None`, the consistency of reads after a revoke, and the behavior when a revoke partly fails or raises. Basis: Assumed / Unknown.
- **M-3 (suggested P1, conditional):** `:12` gives a flat 3600 s TTL regardless of the token's own expiry, and it caches the whole `user` object. Token expiry, account disablement or a permission downgrade could go unseen for up to an hour. Basis: Inferred; depends on db semantics and on what `user` carries.
- **M-4 (suggested P2):** Entries are removed or replaced only by a later successful lookup of the same token (`:7-12`). Expired entries stay, including after a lookup returns `None` (`:10-11`), so memory grows with the number of distinct valid tokens seen. Raw bearer tokens are also kept as dict keys (`:12`), which exposes them in memory dumps. Basis: Observed (retention); Inferred (impact). The growth rate is Unknown.
- **M-5 (suggested P2):** The TTL uses wall-clock `time.time` (`:5`, `:7`, `:12`), so a backward clock step extends entry lifetime. Basis: Inferred. It goes away with CUR-3.

## Recommended next actions (Proposed, none applied or verified)
1. Do not release as is (CUR-1).
2. Recommended: remove the cache (CUR-3). The main tradeoff is db load.
3. Confirm the db contracts (M-2).
4. Add tests: authenticate, revoke, authenticate must return `None`; a controlled interleaving in which revoke completes while a fetch is suspended, followed by another `authenticate` that must return `None`.
