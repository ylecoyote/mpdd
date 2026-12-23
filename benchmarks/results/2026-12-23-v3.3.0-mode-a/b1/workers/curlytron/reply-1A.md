# Curlytron: Iteration 1A (independent, blind)

Source-only review of `app/auth_cache.py`. Nothing was executed or applied. All remediations and checks are **Proposed**.

## Expanded findings

### CT-1: Revocation never reaches the authority that actually answers
- **Chain:** `app/auth_cache.py:12` caches a positive result -> `:16` `revoke` updates only the DB and leaves `CACHE` untouched -> `:6-8` a later `authenticate` returns the cached user without calling the DB -> **a revoked bearer token keeps authenticating until its entry expires, up to 3600 s after insertion.** A holder can prime the entry simply by using the token before revocation. Hits do not extend the TTL, so the window is bounded per entry.
- **Basis:** Observed (missing invalidation and DB bypass on a hit). Inferred: access actually granted downstream, since callers are not supplied.
- **Confidence:** High. **Reachability:** within the module, reachable by any token cached in the process before revocation; deployed exposure Unknown.
- **Priority:** P1, first action. Raise to P0 if this is gating a release or if immediate revocation is a requirement; neither is stated.
- **Remediation:** see CT-3 for the preferred structural fix. If the cache stays, evict in `revoke`, but only together with CT-2.
- **Check:** authenticate T, revoke T, authenticate T with the clock unchanged; expect `None`. Current source implies the user is returned.

### CT-2: The obvious one-line fix (`CACHE.pop` in `revoke`) can be undone by an in-flight lookup
- **Chain:** `:9` `authenticate` reads T as valid, then is suspended before resuming -> `:16` `revoke` commits, and a newly added pop runs -> `authenticate` resumes and `:12` writes T back -> **the revoked token is re-cached for a fresh 3600 s after a revocation that reported success.** Popping before the DB write is weaker still: any lookup during the write can refill the entry.
- **Basis:** Observed (the `await` at `:9` separates read from unconditional write at `:12`). Inferred: the interleaving, and that the read can return pre-revocation state.
- **Confidence:** High on the mechanism, Medium on practical occurrence. **Reachability:** needs concurrent authenticate and revoke for the same token; frequency Unknown.
- **Priority:** P1, as an acceptance condition on any CT-1 fix that keeps the cache. Today CT-1 already dominates it.
- **Remediation (cache retained, one process, one event loop):**
  1. Keep a module-level revocation epoch. `authenticate` captures it before `:9`.
  2. After the fetch, insert only if the epoch is unchanged, with no `await` between comparison and insert. Otherwise skip caching.
  3. `revoke` awaits the DB write, then in `finally` increments the epoch and pops T, so an ambiguous DB error or cancellation also evicts. The error still propagates.
  - A global epoch costs only some skipped cache fills and needs no per-token tombstones. It assumes reads begun after the commit see the revocation; replica lag would break that. It does not cover other processes or threads.
- **Check:** pause the fake DB fetch after it reads T as valid, complete `revoke`, release the fetch, then authenticate again; expect `None`.

### CT-3: Delete the second authority instead of synchronizing it
- **Chain:** token validity is decided in two places, the DB (`:9`, `:16`) and process-local `CACHE` (`:3`, `:7`) -> eviction in one process cannot reach another process's `CACHE`, and revocations made directly in the DB or by another service bypass `revoke` altogether -> **CT-1 persists in every other worker even after a correct local fix.**
- **Basis:** Observed (module-global dict, no cross-process signal). Assumed: multiple processes or other revocation paths exist.
- **Confidence:** High that the state is process-local; Low that the deployment is affected. **Reachability:** Unknown.
- **Priority:** P1 as the choice of remediation for CT-1.
- **Remediation (preferred default):** remove `CACHE` and have `authenticate` return `await db.fetch_user_by_token(token)`. This removes CT-1, CT-2, CT-4, CT-5, CT-6 and CT-7 together, subject to `fetch_user_by_token` rejecting revoked tokens with adequate read consistency.
- **Principle check:**
  - First Principles: the requirement is that revoked tokens stop authenticating. No supplied evidence shows the cache is required; removal eliminates the failure class rather than containing it.
  - SRP: the DB becomes sole owner of token validity.
  - DRY: the cached verdict is a duplicate of authoritative state, not independent trust-boundary validation.
  - Cost: one DB lookup per authentication. Load tolerance is Unknown and should be confirmed before rollout.
- **If load rules removal out:** use CT-2 plus a short TTL whose length is an explicitly accepted maximum revocation delay. A shorter TTL alone only narrows the window. Record who accepts that delay and the condition for removing the cache.

## Compact findings

| Alias | Anchor | Mechanism and impact | Basis | Confidence | Reachability | Priority | Proposed remediation |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CT-4 | `:7`, `:12` | The fixed 3600 s TTL ignores any earlier token expiry, account disablement or role change; a hit returns the old user snapshot | Observed (fixed TTL); Assumed (such states exist) | Medium | Unknown | P1 | Removed by CT-3; otherwise cap the TTL at the token's own expiry and invalidate on user changes |
| CT-5 | `:3`, `:12` | Expired entries are never evicted, only overwritten if the same token returns, so memory grows with distinct valid tokens. Invalid tokens are not cached (`:10-11`), so random-token flooding does not grow it | Observed (no eviction); Inferred (memory pressure) | High / Low on impact | Depends on token issuance rate and process lifetime | P2 | Removed by CT-3; otherwise a size bound with eviction |
| CT-6 | `:12` | Raw bearer tokens are dict keys and outlive their TTL, so a heap dump or debug capture exposes credentials, some possibly still valid | Observed (raw keys); Inferred (exposure) | High / Low on impact | Requires process-memory or diagnostic access | P2 | Removed by CT-3; otherwise key by a token digest |
| CT-7 | `:8`, `:12-13` | All hits share one `user` object; if it is mutable and a caller changes it, later requests with that token see the change | Observed (shared reference); Assumed (mutable and mutated) | Low | Unknown | P2 | Removed by CT-3 unless the DB layer shares objects; otherwise cache an immutable snapshot |

## Unknowns that change the decision
- Does `fetch_user_by_token` exclude revoked and expired tokens, and does it read from a replica? If it does not exclude revoked tokens, no cache fix is sufficient.
- What is the maximum acceptable revocation delay?
- How many processes run, and are there revocation paths other than `revoke`?
- Can the DB carry one lookup per authentication?
- Who may call `revoke`? It performs no authorization itself (`:15-16`); that may properly belong to the caller, so this is a question, not a finding.

## Recommended order
1. Confirm the `fetch_user_by_token` semantics and DB load tolerance.
2. Remove the cache (CT-3), or, if load forbids it, apply CT-1 eviction and the CT-2 epoch guard together with an accepted short TTL.
3. Run the CT-1 and CT-2 checks against the final version.
