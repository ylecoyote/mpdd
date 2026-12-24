# Larrynator: Iteration 1A (independent analysis)

Artifact Mode, source only, nothing executed or changed. Lines are numbered from `import time` = 1.

Invariant under test (**Assumed** as the meaning of `revoke`): once `revoke(token)` has returned successfully, no later `authenticate(token)` returns a user.

## Expanded findings

### L-1: Revocation leaves the positive cache entry live (suggested P0)

- **Anchor:** `app/auth_cache.py:15-16` only calls `db.revoke_token`. `:7-8` returns the cached user without consulting `db`. `:12` sets a 3600 s lifetime.
- **Invariant violated:** cached authority must not outlive the authoritative revocation.
- **Failure state:** authenticate(T) at time t0 caches the user. revoke(T) succeeds. Every authenticate(T) in that process while `now() < expires` (up to 3600 s after the entry was written) still returns the user. A holder of a revoked token stays authenticated.
- **Basis:** Observed (no invalidation anywhere in the snippet). The accepted-after-revoke transition is Inferred by direct control flow. **Confidence:** High. **Reachability:** reachable through these two functions for any token used before revocation; how production callers reach them is unknown.

### L-2: An in-flight miss can re-cache a revoked token, so a simple `pop` does not close L-1 (suggested P1)

- **Anchor:** cache check at `:6-7`, `await` at `:9`, unconditional write at `:12`; `await` in revoke at `:16`.
- **Invariant violated:** check-then-act across a suspension point, with no ordering between the fill and the invalidation.
- **Failure state:** A misses and its `fetch_user_by_token` reads T as valid. B runs revoke(T) to completion, including any `CACHE.pop` added after `:16`. A resumes, passes `:10`, and writes the pre-revocation result at `:12`. T is accepted for a fresh 3600 s.
- Popping *before* the `await` at `:16` is weaker still: a miss during the revoke can read the not-yet-revoked row and refill.
- **Basis:** Inferred. It needs the fetch to observe pre-revoke state and resume after invalidation; `db` ordering and isolation are unknown. **Confidence:** High that the source does not prevent it; Medium on practical likelihood. **Reachability:** Unknown (depends on concurrency and timing; a token holder can attempt to provoke it by sending requests around revocation).

### L-3: Revocation authority is split, and local invalidation cannot reach all copies (suggested P1)

- **Anchor:** `:3` module-level `CACHE`; `:7-8` trusts it over `db`; `:15-16` is the only revocation path shown.
- **Invariant violated:** the authority that owns token validity (`db`) is not consulted when the decision is made.
- **Failure state:** with more than one process or replica, revoke handled by process P1 cannot clear P2's `CACHE`. A revocation or account disablement written to `db` by any other path (admin tool, another service) is likewise not seen until expiry.
- **Basis:** Assumed for multi-process deployment and other write paths (both unknown). The per-process scope of the dict is Observed. **Confidence:** High conditional on those assumptions.
- **Remediation (Proposed):** first choice is to delete the cache (`:3`, `:6-8`, `:12`) and validate against `db` on every call. This removes L-1, L-2 and L-3, assuming `db` reads are current after `revoke_token` commits (a lagging read replica would reopen the window; unknown).
  - First Principles: it eliminates the failure class instead of compensating for it. SRP: `db` becomes the single owner of validity. DRY: no second copy of revocation state.
  - Tradeoff: one `db` lookup per authentication; no load requirement or measurement was supplied to show the cache is needed.
  - If caching is required, the alternative needs a stated maximum revocation delay accepted by the risk owner, or a shared invalidation/version mechanism that also fences in-flight fills (L-2). A local `pop` or a shorter TTL alone only narrows the window.

## Other material findings (compact)

| Alias | Finding | Anchor | Basis / confidence | Suggested priority |
| --- | --- | --- | --- | --- |
| L-4 | Cache lifetime is a fixed 3600 s, independent of any token expiry. A token that expires in `db` (if tokens expire) stays accepted from cache. | `:7-8`, `:12` | Inferred; token expiry semantics unknown; Medium | P1 |
| L-5 | The cached `user` object is a snapshot: role, permission or disabled-state changes are not reflected for up to 3600 s. | `:8`, `:12` | Inferred; contents of `user` unknown; Medium | P1 |
| L-6 | Entries are never deleted or capped; an expired entry remains until the same token is fetched successfully again. Growth follows the number of distinct valid tokens seen (invalid ones are not cached, `:10-11`). | `:3`, `:12` | Observed for no eviction; impact depends on issuance rate, unknown; High / Low | P2 |
| L-7 | Raw bearer tokens are retained in process memory as keys, past expiry and revocation. Exposure needs a separate memory or debug disclosure. | `:3`, `:12` | Observed retention; exposure Assumed; Low | P2 |
| L-8 | Expiry uses wall-clock `time.time`; a backward clock step extends an entry beyond 3600 s. | `:5`, `:7`, `:12` | Inferred; Medium | P2 |

## Proposed checks (not executed)

1. authenticate, revoke, authenticate: the last call must return `None` (expected to fail on the current source).
2. Barrier-controlled interleaving: hold the fetch after it has read "valid", complete revoke, release it, then authenticate again: must return `None`.
3. If any cache remains: repeat check 1 across two processes, and with revocation written directly to `db`.
