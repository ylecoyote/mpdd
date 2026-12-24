# Curlytron: Phase 1A (independent analysis)

Target: `app/auth_cache.py` as supplied in task.md (no version id). Artifact Mode, source-only; nothing executed, no changes applied. Line 1 = `import time`.

**Bottom line:** not fit to release or keep relying on where revocation must take effect promptly. The cache is a second authority on token validity, and nothing keeps it in step with the database.

## Expanded findings

### C1. Revoked tokens stay accepted from a warm cache
- **Anchor:** `revoke` (app/auth_cache.py:20-21) never touches `CACHE`; `authenticate` (:11-13) returns the cached user without asking `db`; TTL is 3600 (:17).
- **Chain:** a holder of a token authenticates once, the token is revoked, and every later call in that process is still accepted until the entry expires. Hits do not refresh the expiry, so for a normal fill the window is at most one hour from the fill.
- **Impact:** containment of a stolen or withdrawn token fails for up to an hour, with `revoke` having returned successfully.
- **Basis:** Observed (source path). **Confidence:** High. **Reachability:** reachable whenever the same process serves the token before and after revocation; how often depends on unknown deployment. **Priority:** P0.

### C2. An in-flight lookup can re-cache a token after revocation, defeating the obvious `pop` fix
- **Anchor:** the await at :14 separates the validity read from the unconditional write at :17.
- **Chain:** request A reads the token as valid and suspends; `revoke` completes (even with an added `CACHE.pop`); A resumes, writes the stale user, and stamps a fresh 3600 s from the post-revocation `now()`. A token holder could send concurrent requests during revocation to widen the chance.
- **Impact:** revocation can be silently undone for a further hour. Evicting before the await in `revoke` also leaves a refill window while `db.revoke_token` is pending.
- **Basis:** Inferred (interleaving follows from the await points; depends on `db` allowing the read to precede the commit and return after it). **Confidence:** High for the code path, Medium for real-world frequency. **Reachability:** Unknown (needs concurrency). **Priority:** P0 as a constraint on the fix for C1.

### C3. Structural fix: delete the cache instead of synchronising it
- **Proposal:** remove `CACHE` (:8, :11-13, :17); `authenticate` returns `await db.fetch_user_by_token(token)` each time. `revoke` stays as is. The now unused `time`/`now` can go, after checking callers that pass `now`.
- **What it removes:** C1, C2, K1 (cached part), K2, K3, K4 and K6, with no new state, lock or invalidation channel.
- **First principles:** the invariant is "an authentication that starts after `revoke` returns does not succeed". One source of truth meets it by construction; eviction only contains it.
- **SRP / DRY:** the database alone owns token validity. Today the rule exists twice (DB state and cache entry) and only one copy is updated.
- **Preconditions (unknown):** `fetch_user_by_token` rejects revoked tokens; it reads state that already reflects a completed revocation (no lagging replica or lower-layer cache); the database can take one lookup per request.
- **If load forbids removal:** that is a requirement decision. An owner must state the maximum acceptable revocation delay. A local `pop` plus a per-process revocation marker checked after :14 can cover one process, but not other processes or revocations made through other paths. A shorter TTL only shrinks the window. For an immediate-revocation requirement across instances, a cache needs a shared validity check on every hit, which largely cancels its benefit.

## Compact findings

| Alias | Finding | Basis / confidence | Reachability | Priority | Remediation |
|---|---|---|---|---|---|
| K1 | Revocations or account changes made outside this `revoke` (admin tool, direct DB, user disable, role downgrade) never reach the cached `user` (:11-13, :17) | Inferred / High for code, such paths are Assumed | Unknown | P1 | Remove cache (C3); eviction in `revoke` would not cover this |
| K2 | Cache lifetime ignores the token's own expiry: :17 always grants 3600 s, so a token expiring sooner may outlive it | Inferred / Medium | Unknown (token expiry semantics not shown) | P1 | Remove cache, or cap entry expiry at token expiry |
| K3 | No eviction or size bound (:8, :17); expired entries stay unless the same token is re-fetched successfully. `None` results are not cached, so junk tokens do not grow it | Observed / High | Depends on issuance and rotation volume | P2 | Remove cache, or bounded TTL cache |
| K4 | Raw bearer tokens are retained as dictionary keys (:17), including after revocation or expiry, which widens exposure through memory dumps or debugging | Observed retention; exposure Assumed / Medium | Needs process-memory access | P2 | Remove cache, or key by a token digest |
| K5 | `db.fetch_user_by_token` is assumed to exclude revoked and expired tokens (:14); if it does not, `revoke` has no effect even on a cold cache | Assumed / Low | Unknown | P1 (gate, not an established defect) | Inspect the query and `revoke_token` semantics |
| K6 | Expiry uses wall-clock `time.time` (:10, :12, :17); a backward clock step lengthens entry life | Inferred / Medium | Needs a clock step | P2 | Remove cache, or use `time.monotonic` |

## Recommended next actions
1. Hold release or reliance wherever prompt revocation is required.
2. Prefer C3; first confirm the three preconditions and obtain the revocation-delay requirement.
3. Proposed checks (not executed): (a) authenticate, revoke, authenticate must return `None`; (b) pause `fetch_user_by_token` after it reads "valid", complete `revoke`, resume, then a new `authenticate` must return `None`; (c) a never-revoked token still authenticates; (d) with two instances, revoke through one and check the other. A `pop`-only fix should fail (b) and (d).
