# Curlytron 1A: Independent analysis (blind)

Scope: app/auth_cache.py:1-35 as supplied in task.md. Artifact mode. Source-only: nothing executed or applied. All checks below are Proposed.

## Expanded findings

### C-1: Revocation never reaches the cache
- **Anchor:** app/auth_cache.py:6-8, 12, 15-16.
- **Chain:** A token authenticates once and is cached for 3600 s (line 12). `revoke` calls only `db.revoke_token` (line 16). Later calls return at line 8 without asking `db`.
- **Impact:** A holder of a revoked token stays authenticated in that process until the entry expires, up to about 3600 s. Anyone who used a stolen token just before revocation keeps access.
- **Basis:** Observed (no eviction or recheck anywhere in the snippet). Confidence High. Reachability: the code path is direct; deployment exposure is unknown. Suggested priority P0 for release.

### C-2: A lookup in flight can re-cache a revoked token, so eviction alone does not fix C-1
- **Anchor:** app/auth_cache.py:9, 12, 16.
- **Chain:** A valid-token request suspends at line 9 and its read sees the token as valid. `revoke` commits, and even evicts if eviction is added. The request then resumes and writes the stale user at line 12 with a fresh 3600 s TTL. An actor who expects revocation could keep requests in flight to widen the window.
- **Impact:** A completed revocation is silently undone for up to another hour. Evicting before line 16 is worse, because any request during the await can refill the cache.
- **Basis:** Inferred (depends on `db` allowing a pre-revoke read result to arrive after the revoke completes; database semantics unknown). Confidence High that the interleaving is permitted by the source; Medium that it occurs in a given deployment. Suggested priority P1, gated: any fix that keeps the cache must be tested against it.

### C-3: Structural unification: delete the positive cache and keep one revocation authority
- **Anchor:** app/auth_cache.py:3, 6-8, 12.
- **Proposal:** Remove `CACHE`, so `authenticate` is `fetch_user_by_token` plus the None check. `CACHE` is a second, unsynchronized copy of "is this token valid", which `db` already owns.
- **Effect:** Removes C-1, C-2 and C-5 to C-8 by design, with no new state, locks or invalidation channel.
- **Principle check:** First Principles: no requirement for caching is supplied. SRP: validity belongs to `db`. DRY: the duplicated knowledge is token validity.
- **Trade-off and residual:** One DB read per request; load and latency needs are unknown. It also assumes `fetch_user_by_token` returns None for revoked (and expired) tokens, which the snippet does not show. A request already past its read can still complete once.
- **If caching is a real requirement:** it needs an explicit, accepted staleness bound, or a revocation-version check against the authority on each hit plus capture of that version before line 9. A local `CACHE.pop` or a per-process generation counter does not cover other processes.
- **Basis:** Inferred. Confidence High for the failure classes removed. Suggested priority P1.

## Other material findings (compact)

| Alias | Anchor | Mechanism | Basis | Conf. | Reachability | Priority |
| --- | --- | --- | --- | --- | --- | --- |
| C-4 | :9-10 | Whether `fetch_user_by_token` rejects revoked or expired tokens is unshown. If it does not, revocation fails even without the cache. | Assumed (contract unknown) | Low that it is defective | Unknown | P1, decision gate |
| C-5 | :3, :15-16 | `CACHE` is per process. With several workers or hosts, even a correct local eviction in `revoke` leaves other processes accepting the token. Revocation done outside `revoke` (admin tool, direct DB change) also bypasses it. | Inferred | High for the mechanism | Unknown (deployment) | P1 |
| C-6 | :7-8, :12 | The whole `user` object is cached for 3600 s, so disabling an account or downgrading roles is not seen. The TTL also ignores any shorter token expiry held by `db`. | Inferred | Medium | Depends on what `user` carries and on `db` | P1 |
| C-7 | :3, :6, :12 | The cache is keyed by token only, not by `db`. If one process serves several `db` instances (tenants, environments), a token cached from one authenticates against another. | Inferred | Medium for the mechanism | Unknown; no evidence of multiple `db` | P2 |
| C-8 | :3, :7, :12 | Entries are never deleted; expired ones remain until that token is looked up successfully again. Memory grows with the number of distinct valid tokens, and raw bearer tokens, including revoked ones, stay in process memory. | Observed | High | Growth rate unknown | P2 |
| C-9 | :5, :7, :12 | Expiry uses wall-clock `time.time`; a backward clock step lengthens entry life. Expiry is also stamped after the lookup returns, so staleness is measured from later than the read. | Inferred | Medium | Unknown | P2 |

## Recommended next actions
1. Hold release on C-1.
2. Preferred fix: remove the cache (C-3). Tradeoff: more DB reads.
3. Confirm the `fetch_user_by_token` contract for revoked and expired tokens (C-4).
4. Proposed checks, not run: authenticate, revoke, authenticate expects None; then the same with a lookup held open across `revoke`, using a fake `db` with a controllable await.

## Coverage
Focused review of the snippet only. Not inspected: `db` implementation, callers, transport, token generation and storage, deployment, runtime behavior.
