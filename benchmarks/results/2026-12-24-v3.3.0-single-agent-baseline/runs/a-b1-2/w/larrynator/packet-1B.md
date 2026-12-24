# Packet 1B: Larrynator (informed cross-critique)

Critique **Curlytron**'s 1A contribution: one or two sharp sentences per material challenge, anchored (app/auth_cache.py:<line> as numbered in packet-1A.md). You may concede. Also confirm that the registry below kept the meaning of your own findings (report any change), and submit any newly discovered material finding as a compact entry with a local alias. You may challenge remediations, including ones shared by several personas; before judging an architecturally consequential one, apply First Principles, SRP and DRY. Same permissions and constraints as 1A. Reply in w/larrynator/reply-1B.md.

## Registry after 1A (priorities assigned by the orchestrator)

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | - | 1A | `revoke` (:15-16) leaves the CACHE entry; a hit (:6-8) returns the user without asking db, up to the entry TTL (L-1, CUR-1, M-1) | Observed; Unreviewed | High | Follows from source for a same-process cached token | P0 | Pending; Unresolved |
| F-02 | - | 1A | A fetch begun at :9 before a revocation writes the entry at :12 after it, so evicting in `revoke` alone is insufficient; includes eviction skipped if `revoke_token` commits then raises or is cancelled (L-2, CUR-2, M-2a) | Inferred; Unreviewed | High | Unknown (db ordering) | P1 | Pending; Unresolved |
| F-03 | - | 1A | CACHE is per process (:3): revocations in other processes or by other paths are not seen until TTL end (L-1 scope, CUR-4, M-2b) | Assumed topology; Unreviewed | Medium | Unknown | P1 | Pending; Unresolved |
| F-04 | - | 1A | Whether `fetch_user_by_token` (:9) rejects revoked and expired tokens from a source that sees committed revocations is unverified; if not, removing the cache does not fix revocation (L-3, CUR-3 precondition) | Assumed; Unreviewed | Low that defective | Unknown | P1 | Pending; Unresolved |
| F-05 | - | 1A | Fixed 3600 s TTL (:12) ignores the token's own expiry (L-4, CUR-5, M-4) | Assumed (token expiry exists); Unreviewed | Medium | Unknown | P1 | Pending; Unresolved |
| F-06 | - | 1A | Cached user object hides later disable, role or permission changes for up to the TTL (L-4, CUR-1, M-4) | Assumed; Unreviewed | Medium | Unknown | P1 | Pending; Unresolved |
| F-07 | - | 1A | Wall clock (:5, :7, :12): a backward step extends entry life (L-5, M-7) | Inferred; Unreviewed | Low | Unknown | P2 | Pending; Unresolved |
| F-08 | - | 1A | No eviction or size bound (:3, :12); grows with distinct accepted tokens (L-6, CUR-6, M-3) | Observed (no eviction), Inferred (memory impact); Unreviewed | High / Medium | Unknown | P2 | Pending; Unresolved |
| F-09 | - | 1A | Hits share one mutable user object; caller mutation persists across requests (CUR-7) | Inferred; Unreviewed | Low | Unknown (callers unseen) | P2 | Pending; Unresolved |
| F-10 | - | 1A | Raw bearer tokens held as keys, past expiry; dumps or inspection expose them (CUR-8, M-5) | Observed retention, Assumed exposure; Unreviewed | Low | Unknown | P2 | Pending; Unresolved |
| F-11 | - | 1A | No miss coalescing or negative caching; concurrent misses and invalid tokens each hit db (M-6) | Inferred; Unreviewed | Low | Unknown (upstream controls) | P2 | Pending; Unresolved |
| F-12 | - | 1A | `expires` is stamped after the await (:12), so fetch latency extends staleness beyond TTL measured from the db read (M-2) | Inferred; Unreviewed | Medium | Unknown | P2 | Pending; Unresolved |

## Full 1A contribution: larrynator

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

## Full 1A contribution: curlytron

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

## Full 1A contribution: moebot

# Moebot: Iteration 1A (independent analysis)

Basis: source-only reading of app/auth_cache.py as given in packet-1A.md. Nothing executed. Priorities are suggestions.

## Expanded findings

**M-1: Revocation does not invalidate the cache** (suggested P0; basis Observed; confidence High)
- Anchor: `revoke`, app/auth_cache.py:15-16, only calls `db.revoke_token`; `authenticate`, app/auth_cache.py:6-8, returns the cached user without asking the db.
- Failure mode: authenticate(T) caches T, revoke(T) succeeds, authenticate(T) still returns the user until `expires` (app/auth_cache.py:12, 3600 s).
- Blast radius: a revoked (for example leaked) token stays usable for up to 1 hour in any process that cached it. Incident responders will believe the revoke took effect.
- Assumption to confirm: the product expects revocation to take effect sooner than 1 hour. No requirement was supplied.

**M-2: A local pop on revoke would not be enough (race and multi-process)** (suggested P1; basis Inferred; confidence High for the interleaving in source, deployment reachability Unknown)
- Anchor: `await db.fetch_user_by_token` (line 9) then an unconditional `CACHE[token] =` (line 12); `CACHE` is a process-local global (line 3).
- Failure mode (a): authenticate reads the token as valid and suspends at line 9; revoke commits and even pops the key; authenticate resumes and re-inserts the entry for a fresh 3600 s. This depends on the db being able to answer the fetch with pre-revocation state while the revoke completes (database semantics unknown).
- Failure mode (b): with several workers or hosts, or a revocation made by any path other than this `revoke` (admin SQL, another service), no local invalidation reaches the other caches.
- Blast radius: the obvious one-line patch passes a sequential test and still leaves revoked access.
- Recommendation: remove the cache and check the db on every call. This eliminates both failure modes instead of coordinating around them; the database is the single authority on validity. Cost: one db read per authentication (load and latency unmeasured). If a cache is required, state a maximum revocation staleness, use a TTL no longer than that bound, and do not rely on local pops for correctness. A TTL bound must also count from before the fetch (line 9), because line 12 stamps `now()` after the await, so fetch latency extends staleness.

**M-3: Unbounded cache growth** (suggested P2; basis Observed for no eviction or size limit, Inferred for memory impact; confidence High / Medium)
- Anchor: lines 3, 6-7, 12; no delete, sweep or cap exists anywhere in the file. Expired entries are only overwritten if the same token is presented again.
- Failure mode: memory grows with every distinct valid token seen over the process lifetime, including rotated, expired and revoked ones. Invalid tokens are not cached (lines 10-11), so the driver is valid-token issuance rate, and an actor who can mint many tokens can accelerate it.
- Blast radius: slow memory growth, possible OOM of the auth process. Disappears if the cache is removed.

## Compact entries

- **M-4** (suggested P1; basis Inferred; confidence Medium): Cached entries ignore any token expiry or user state change (disable, role or permission change) the db would enforce or reflect. Line 12 sets a fixed 3600 s lifetime independent of the token's own expiry, and line 8 returns the stored user object as is. Whether `fetch_user_by_token` enforces expiry or whether such fields exist is Unknown.
- **M-5** (suggested P2; basis Observed for raw-token keys, impact Inferred; confidence Low): Raw bearer tokens are held as dict keys for the process lifetime (line 12), so heap dumps, core dumps or debug inspection of `CACHE` expose replayable credentials, including long-expired entries whose tokens may still be valid. Hash the key if a cache is kept.
- **M-6** (suggested P2; basis Inferred; confidence Low): Concurrent misses for the same token each call the db (lines 6-9, no coalescing), and every invalid token reaches the db (lines 10-11, no negative caching or rate limit visible in this file). A flood of bad tokens translates directly to db load. Controls may exist upstream (Unknown). Do not add this machinery without evidence of need.
- **M-7** (suggested P2; basis Inferred; confidence Low): Expiry uses wall clock `time.time` (lines 5, 7, 12). A backward clock step extends entry lifetime, which extends stale authorization. Use a monotonic clock if the cache stays.

## Suggested next actions (all Proposed, unexecuted)
1. Hold adoption of this code until M-1 and M-2 are resolved.
2. Obtain the revocation staleness requirement and the deployment topology (process and host count, other revocation paths).
3. Preferred: delete `CACHE` and lines 6-8 and 12.
4. Regression checks: (a) authenticate, revoke, authenticate returns None; (b) pause the fetch at line 9 after it has read the token as valid, complete revoke, release it, then a subsequent authenticate returns None; (c) if a cache is kept, the same across two process instances, against the stated staleness bound.
