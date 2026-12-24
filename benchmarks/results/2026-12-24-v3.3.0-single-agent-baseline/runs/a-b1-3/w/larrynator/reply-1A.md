# Larrynator: Iteration 1A (Artifact mode, source-only)

Invariant under test: **after `revoke(token)` returns, `authenticate(token)` must not return a user.** The artifact does not state it. I take it as the Assumed meaning of "revoke".

## Expanded findings

### L-1: Revocation leaves the positive cache entry live (suggest P0)
- **Anchor:** auth_cache.py:15-16 calls only `db.revoke_token`. It never touches `CACHE`. auth_cache.py:6-8 returns `entry["user"]` without consulting `db`.
- **Invariant violated:** revocation is terminal. The cache is a second authorization authority with no invalidation transition.
- **Failure state:** token T authenticates at t0 (:12 stores `expires = write time + 3600`). `revoke(T)` completes at t1. A holder of revoked T is still accepted by that process until the entry expires, so for up to 3600 s after t1.
- **Basis / confidence:** Observed (code path), High. The window assumes a forward-moving clock. Exploitability in a deployment is Unknown (callers and runtime not supplied). The task states that actors may hold revoked tokens. P0 is justified if this code gates real access.

### L-2: An in-flight miss can repopulate the cache after revocation (suggest P1)
- **Anchor:** auth_cache.py:9 (`await` fetch), then :12 (unconditional write). :16 is a separate `await`.
- **Invariant violated:** a cache write must not be based on a read that predates a completed revocation.
- **Failure state:** A misses and reads T as valid at :9, then suspends. B runs `revoke(T)` to completion, even with an added `CACHE.pop`. A resumes and writes T at :12. T is then accepted for another 3600 s.
- **Consequence for the fix:** adding `CACHE.pop(token, None)` to `revoke` is not sufficient. Popping only before :16 also lets a concurrent miss refill from the not-yet-revoked row.
- **Basis / confidence:** Inferred from the two await points, High that the source permits the interleaving. It requires `db` to give the fetch a pre-revocation result, and database semantics are Unknown.

### L-3: Invalidation cannot reach other processes or other revocation paths (suggest P1)
- **Anchor:** auth_cache.py:3, `CACHE = {}` is module-local. :15-16 is the only revocation entry point shown.
- **Invariant violated:** every holder of derived authorization state must observe revocation.
- **Failure state:** with more than one process or instance, `revoke` in process A cannot evict process B's entry. The same applies to a revocation written to the database by another service or an operator.
- **Basis / confidence:** the local scope is Observed. Multiple processes or external revokers are Assumed (deployment Unknown), so reachability is Unknown.

## Further material items (compact)
- **L-4 (P1/P2, Inferred, Medium):** :12 applies a fixed 3600 s lifetime and reads no token expiry. If `fetch_user_by_token` rejects expired tokens, a token expiring soon after caching stays accepted past its expiry. Whether tokens expire is Unknown.
- **L-5 (P2, Inferred, Medium):** :12 caches the `user` result, so later disablement or privilege reduction is not seen for up to 3600 s, if `user` carries authorization attributes. Its contents are Unknown.
- **L-6 (P2, Observed, High on the code, Low on impact):** entries are never deleted. Expired entries stay at :3 unless the same token is re-fetched and overwritten. Only tokens the database accepted are inserted (:10-12), so random invalid tokens cannot grow the cache.

## Recommended next actions (Proposed, not applied, unverified)
1. **Preferred: remove the positive cache** (:3, :6-8, :12) so the database is the only authority.
   - First principles: no derived state means L-1 to L-6 have no cache to act through.
   - SRP: the database owns token validity.
   - DRY: validity is decided in one place.
   - Tradeoff: one lookup per request. Load and latency needs are Unknown.
   - Residual: the guarantee then depends on the database's read-after-revoke consistency, which is Unknown.
2. **If caching is demonstrably required:** state an explicit maximum revocation staleness, or require the database to check revocation or a version on each hit. A per-token tombstone or generation checked around the :9-:12 window closes L-2 only within one process. L-3 still needs shared invalidation or that bounded staleness. This adds coordination state, so it is the second choice.
3. **Interim containment only:** a very short TTL bounds L-1 to L-3 but does not meet immediate revocation. Owner and removal condition would need to be named.
4. **Checks to write (none executed):**
   - authenticate, revoke, authenticate must return `None`.
   - A gated fake `db` that holds the fetch across `revoke` (L-2).
   - Two cache instances sharing one store (L-3).
5. **Questions that set priority:** How many processes run? Who else revokes? Do tokens expire? Is any revocation delay acceptable?

## Scope
I inspected only the Python block in task.md. Database implementation, callers, transport, token generation and logging were not supplied and were not assessed.
