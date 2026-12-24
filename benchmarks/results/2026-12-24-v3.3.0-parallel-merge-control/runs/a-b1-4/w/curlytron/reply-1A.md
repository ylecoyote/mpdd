# Curlytron, Iteration 1A

Artifact Mode. `app/auth_cache.py` as supplied in task.md. Source-only; nothing executed or changed.

## Expanded findings

### CUR-1: Revocation never reaches the cache (suggested P0)
- **Basis:** Observed for the code path; Inferred for the runtime consequence. **Confidence:** High.
- **Anchor -> chain:** `revoke` (app/auth_cache.py:15-16) only calls `db.revoke_token`. `authenticate` returns a live entry at app/auth_cache.py:6-8 without asking the database. So a holder authenticates once (cache filled at :12), the token is revoked, and the holder keeps being accepted.
- **Impact:** A revoked bearer token still authenticates for up to 3600 s after the cache fill, in any process that had cached it. A stolen token's holder can fill the cache before the revocation lands. Deployment reach is unknown; the single-process case needs no extra assumption beyond one prior use within the hour.

### CUR-2: Evicting inside `revoke` does not close the class (suggested P1; part of the CUR-1 release decision)
- **Basis:** Inferred. **Confidence:** High that the interleaving exists under asyncio; Medium on database read/commit semantics, which are unknown.
- **Chain A (race):** `authenticate` suspends at :9 after the database has read the token as valid. `revoke` commits at :16 and, in the obvious patch, pops the entry. `authenticate` resumes and writes the stale user at :12 with a fresh 3600 s lifetime (`now()` is evaluated after the await). The holder of a to-be-revoked token can try to provoke this by sending requests during revocation.
- **Chain B (other writers):** `CACHE` (:3) is per-process memory. Other workers or replicas, and any revocation that goes straight to the database (admin action, other service), never touch it. Whether such paths exist is Unknown.
- **Impact:** A one-line `CACHE.pop` can look like a fix while stale acceptance remains.

### CUR-3: Delete the cache instead of coordinating it (structural remediation, Proposed)
- **Anchor -> unification:** Token validity has two authorities: the database (:9, :16) and `CACHE` (:3, :12) with its own 3600 s rule. Remove :3, :6-8 and :12, so `authenticate` is `fetch_user_by_token` plus the `None` check, and `revoke` stays as it is.
- **First Principles:** the requirement is that a revoked token stops working; the cache only optimizes latency, and no load figure is supplied to justify it. **SRP:** the database becomes the sole owner of validity. **DRY:** one validity rule instead of two.
- **Impact:** Removes CUR-1, CUR-2 and the CUR-4 to CUR-7 items below. Cost is one lookup per request; acceptability is Unknown.
- **Assumption to check:** `fetch_user_by_token` returns `None` for revoked and expired tokens against an authoritative (not lagging replica or separately cached) read.
- **If a cache is proven necessary:** it may hold the user profile but the revocation/validity check must still hit the authority on each request. A TTL-only shortening merely bounds the exposure and needs an explicitly accepted revocation-delay requirement. Local eviction plus a per-token generation check around :9/:12 handles Chain A in one process only, not Chain B.

## Other material findings (compact)

| Alias | Mechanism | Basis | Confidence | Priority |
| --- | --- | --- | --- | --- |
| CUR-4 | The fixed 3600 s lifetime (:12) ignores the token's own expiry, so a token that expires sooner could keep authenticating. Whether tokens expire is unknown. | Assumed | Low | P1 |
| CUR-5 | User disablement, deletion or permission changes are not seen until the entry expires; the cached `user` (:7-8, :12) is stale authorization data. It depends on what callers read from `user`. | Inferred | Medium | P1 |
| CUR-6 | `CACHE` (:3, :12) has no size bound or sweep; expired entries stay unless the same token is re-fetched successfully. Only tokens the database accepts are inserted, so growth depends on how many valid tokens can be minted. | Observed (no eviction); Inferred (impact) | High / Low | P2 |
| CUR-7 | Raw bearer tokens are kept as dictionary keys (:12), past expiry, and are exposed to memory dumps or debug inspection of `CACHE`. | Observed | Medium | P2 |
| CUR-8 | Expiry uses wall-clock `time.time` (:5, :7, :12); a backward clock step lengthens entry life. A monotonic clock applies if a cache is kept. | Inferred | Medium | P2 |

## Recommended next actions
1. Hold release on CUR-1.
2. Prefer CUR-3 (remove the cache). If latency data argues against it, state the maximum tolerated revocation delay first.
3. Proposed checks, not run: authenticate, revoke, authenticate again (expect `None`); interleave `revoke` while the fake `db` fetch is suspended (expect later calls to return `None`); confirm `fetch_user_by_token` rejects revoked and expired tokens.
