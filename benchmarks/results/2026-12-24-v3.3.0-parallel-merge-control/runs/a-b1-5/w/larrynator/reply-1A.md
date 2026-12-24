# Larrynator: Iteration 1A (independent analysis, Artifact Mode)

Artifact: the Python block in task.md (SHA-256 as stated in the packet; I did not recompute it). Source-only; nothing executed.

**Invariant under test (Assumed, it is the ordinary meaning of `revoke`):** once `revoke(token)` has returned, no later `authenticate(token)` returns a user.

## Expanded findings

### L-1: Revocation does not invalidate the cache (suggest P0)
- **Anchor:** auth_cache.py:6-8 (hit returns without consulting `db`), :12 (TTL 3600), :15-16 (`revoke` calls only `db.revoke_token`, never touches `CACHE`).
- **Invariant violated:** revoked implies not authenticated.
- **Failure state:** `authenticate(T)` at t0 fills the cache; `revoke(T)` at t1 completes; `authenticate(T)` at t2 < t0+3600 returns the user. A holder of a leaked token keeps access after the revocation that was meant to stop them, for up to 3600 s after the fill, in that process.
- **Basis / confidence / reachability:** Observed control flow; High. Reachable whenever the token was authenticated in that process within the hour before revocation. No assumption about `db` is needed beyond revocation being meant to take effect.

### L-2: An in-flight lookup can re-populate the cache after revocation, so "just pop on revoke" is not enough (suggest P1)
- **Anchor:** auth_cache.py:9 (await) → :12 (unconditional write); :16 (await).
- **Invariant violated:** a cache fill must not be newer in effect than the revocation it predates.
- **Failure state:** A misses and awaits `fetch_user_by_token`; the DB reads the token as valid. `revoke(T)` then runs to completion, even with an added `CACHE.pop(token, None)`. A resumes and writes the entry with a fresh 3600 s expiry. Popping *before* line 16 has the matching hole: a miss that reads during the await, before the DB commit, re-fills.
- **Basis / confidence / reachability:** Inferred. High that the interleaving is permitted by the source; reachability Unknown (needs concurrent calls on one event loop and a DB that can answer the read with pre-revocation state).

### L-3: The invalidation authority is the DB, but the cache is private to one process (suggest P1)
- **Anchor:** auth_cache.py:3 (module-level dict), :6-8.
- **Invariant violated:** every transition that ends a token's validity must reach every holder of a derived "valid" decision.
- **Failure state:** with more than one process or host, `revoke` handled by instance A leaves instance B's entry live. Likewise any invalidation that bypasses `revoke()` (direct DB update, user disable, the token's own expiry if `fetch_user_by_token` enforces one) is unseen until the entry lapses. The cached `user` object also keeps any old role or permission data for that long.
- **Basis / confidence / reachability:** Inferred; High for the mechanism, reachability Unknown (deployment and DB semantics unknown). A local eviction fix for L-1 does not address this.

## Compact entries (all suggest P2)
- **L-4** (:3, :12): no eviction or size bound. Only successful lookups are stored (:10-11), so growth is limited to distinct tokens that were once valid, but expired entries stay until overwritten and remain for good if the token is never accepted again. Observed; operational impact Unknown.
- **L-5** (:3, :12): raw bearer tokens are retained as dict keys, including revoked and expired ones, which widens exposure through memory dumps or debug inspection. Observed retention; exposure path Assumed.
- **L-6** (:5, :7, :12): TTL uses wall-clock `time.time` by default; a backward clock step lengthens the stale window beyond 3600 s. Inferred; Low likelihood.

## Recommendation
**Release decision:** do not adopt or release as is (L-1).

**Preferred remedy (Proposed):** delete the cache; `authenticate` returns `await db.fetch_user_by_token(token)` every time.
- *First principles:* this removes the duplicated validity state, so L-1 to L-6 cannot occur in this module. It assumes `fetch_user_by_token` rejects revoked tokens, which needs confirming.
- *SRP:* the DB becomes the only owner of token validity.
- *DRY:* one authoritative validity rule, no derived copy.
- *Tradeoff:* one DB read per authentication. No latency or load figure was supplied that shows the cache is needed.

**If measurement shows a cache is required:** adding `pop` in `revoke` is containment only (L-2, L-3 remain). It would need a freshness check against an authoritative revocation version or a shared cache with fenced fills, or else an explicitly accepted maximum revocation lag with a much shorter TTL, decided by whoever owns that risk.

**Proposed checks (not executed):** (1) authenticate, revoke, authenticate with a fake `db` must return `None`; it should fail on the current code. (2) Pause the fake fetch after it reads "valid", complete `revoke`, resume, then authenticate again: must return `None`. (3) Two instances sharing one fake `db`: revoke through one, authenticate on the other.

## Coverage
Inspected: all 16 lines. Not inspected: `db` implementation, callers, transport, logging, token generation and storage (none supplied). Focused review; not exhaustive.
