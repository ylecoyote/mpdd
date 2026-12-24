# Curlytron 1A: independent analysis (source-only, nothing executed)

## Expanded findings

### CUR-1: Revocation never reaches the cache (suggested P0 for assumed adoption)
- **Anchor:** `app/auth_cache.py:6-8` (hit returns without consulting `db`), `:12` (3600 s entry), `:15-16` (`revoke` only calls `db.revoke_token`).
- **Chain:** A token holder authenticates, which fills `CACHE[token]`. The token is then revoked through `revoke()`. Later calls to `authenticate` in the same process return the cached user until `expires`, for up to 3600 s after the fill.
- **Impact:** A revoked bearer token keeps authenticating. This matters most when revocation is the response to token theft. Any change to the user record (disable, role reduction), and any revocation that bypasses `revoke()`, is masked for the same window.
- **Basis / confidence:** Observed for the code path, High. Changes made outside `revoke()` are Inferred, since database semantics are unknown.

### CUR-2: The obvious fix (`CACHE.pop` in `revoke`) still leaves a resurrection race (suggested P1)
- **Anchor:** `:9` (await), `:12` (unconditional cache write), `:16` (await).
- **Chain:** A runs `fetch_user_by_token` and reads the token as valid, then suspends. B runs `revoke`: the database commits and a hypothetical pop finds nothing. A resumes and writes `CACHE[token]` at `:12`. The revoked token is now cached for a full 3600 s. A holder of a soon-to-be-revoked token can widen the window by sending concurrent requests while the entry is cold.
- **Variants:** Popping before the await lets a concurrent `authenticate` refill the cache before the commit. Popping only after the await is skipped if `revoke_token` commits and then raises or the task is cancelled.
- **Impact:** A patch that looks correct and passes a sequential revoke test can still leave revoked access.
- **Basis / confidence:** Inferred from the two await points, Medium-High. It depends on the database allowing the read to precede the commit while the result arrives after the revoke.

### CUR-3: Delete the cache instead of coordinating it (structural remediation, covers CUR-1, CUR-2, CUR-4, CUR-5, CUR-6, CUR-7)
- **Operation (Proposed, not applied):** Remove `CACHE`, the `entry` branch (`:6-8`) and the write (`:12`). `authenticate` becomes `return await db.fetch_user_by_token(token)`. The `now` parameter goes too; check callers first, since they are not visible here.
- **First Principles:** The requirement is that a revoked token stops authenticating. The cache is a performance device, and no load or latency requirement is supplied that justifies it.
- **SRP:** The database becomes the only owner of token validity.
- **DRY:** Validity is currently defined twice (the database record and the cache's TTL entry). Removing the copy removes the divergence.
- **Precondition (Assumed):** `fetch_user_by_token` excludes revoked (and expired) tokens, reading from a source that sees committed revocations (not a lagging replica). Confirm this; it is the decision gate.
- **Cost:** One database round trip per authentication.
- **If a cache is proven necessary:** Local pop is not enough. It needs a shared invalidation or revocation-version check on every hit, plus a guard that rejects fills begun before a revocation, plus a stated maximum staleness. A shorter TTL only narrows the window and is containment, not a fix.

## Other findings (compact)

- **CUR-4: Per-process cache.** `:3`. With more than one worker or instance, a local invalidation in the revoking process leaves other processes serving the token until their TTL ends. Deployment is unknown. Basis: Assumed topology. Suggested P1, gated on deployment.
- **CUR-5: Cache TTL ignores the token's own expiry.** `:12`. A token expiring sooner than 3600 s would still be accepted from the cache. Whether tokens carry expiry, and whether `fetch_user_by_token` enforces it, is unknown. Basis: Assumed. Suggested P1, gated on database semantics.
- **CUR-6: No eviction or size bound.** `:3`, `:12`. Expired entries are only overwritten if the same token returns, so memory grows with the number of distinct valid tokens seen. Unknown tokens are not cached (`:10-11`), so random-token flooding does not grow it. An actor who can mint many tokens could. Basis: Observed for no eviction; impact Inferred. Suggested P2.
- **CUR-7: Shared mutable user object.** `:8`, `:12-13`. All hits return the same object, so a caller that mutates it (for example, adds a per-request permission) affects later requests with that token. Callers are not visible. Basis: Inferred. Suggested P2.
- **CUR-8: Raw bearer tokens held as dictionary keys.** `:12`. A memory dump or debug inspection of `CACHE` exposes usable tokens, retained past expiry because of CUR-6. Basis: Observed retention; exposure path Assumed. Suggested P2.

## Recommended next actions
1. Do not adopt as written (CUR-1).
2. Remove the cache (CUR-3), after confirming the database lookup rejects revoked and expired tokens.
3. Proposed checks, not executed: authenticate, revoke, authenticate expects `None`. If any cache is kept, also an interleaved test that holds the fetch open across `revoke`, and a two-instance test.
