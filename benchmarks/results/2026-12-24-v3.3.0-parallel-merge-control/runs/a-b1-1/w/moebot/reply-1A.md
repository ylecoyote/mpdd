# Moebot: Iteration 1A (independent analysis)

Artifact Mode, source-only. Nothing executed, no changes applied. All remediations and checks below are **Proposed**. No peer output seen.

## Expanded findings

### m-1: `revoke` leaves the authorization cache intact
- **Anchor:** app/auth_cache.py:15-16 (`revoke` only calls `db.revoke_token`); app/auth_cache.py:11-13 (a cache hit returns without consulting `db`); app/auth_cache.py:12 and 17 (`CACHE`, 3600 s TTL).
- **Failure:** A token authenticates once and is cached. It is then revoked through `revoke`. Later `authenticate` calls in that process still return the user until the entry expires, up to 3600 s. Blast radius: whoever holds a revoked (for example stolen) token keeps that user's access for that window, exactly when an operator believes it is cut off.
- **Basis:** Observed (no invalidation anywhere in the file). **Confidence:** High. **Reachability:** Reachable in source for any cached token revoked within its TTL in the same process. Whether deployed callers use this path is Unknown.
- **Suggested priority:** P0 (adoption blocker).
- **Remediation:** Preferred: delete the positive cache and call `db.fetch_user_by_token` on every request, unless a measured latency or DB load requirement demands caching. If the cache must stay, evict in `revoke` (`CACHE.pop(token, None)`), but that alone does not close m-2 or m-3. Evict even when `db.revoke_token` raises or is cancelled (`try/finally`), because the DB may have committed before the error reached the caller.
- **Principle check:** Removal eliminates the stale-authority failure class and leaves the DB as the one owner of token validity (SRP, DRY). Eviction only contains it: validity is then held in two places that must be kept in step. The cost of removal is one DB read per request, and whether that is affordable is Unknown.

### m-2: An in-flight `authenticate` can re-cache a revoked token
- **Anchor:** app/auth_cache.py:9 (await) and app/auth_cache.py:12 (unconditional write).
- **Failure:** A misses the cache and reads the user before revocation takes effect. While A is suspended, B runs `revoke`, including any eviction added for m-1. A resumes and writes a fresh 3600 s entry. The revoked token is accepted for a full TTL after `revoke` returned success. A token holder who keeps sending requests during revocation can widen their chance of hitting this.
- **Basis:** Inferred (needs that interleaving; `db` ordering and concurrency are not shown). **Confidence:** Medium. **Reachability:** Unknown.
- **Suggested priority:** P1; gate it if the cache is retained.
- **Remediation:** Removing the cache eliminates it. Otherwise a process-local revocation generation or tombstone, checked after the await and before the write, with no await between check and write. A tombstone needs its own retention bound and still covers one process only. A pop-only patch does not fix this.
- **Proposed check:** A fake `db` whose fetch blocks on an event: start `authenticate`, run `revoke`, release the fetch, then authenticate again. Expected: `None`. This should fail against both the current code and the pop-only patch.

### m-3: Revocation that does not pass through this process's `revoke` is invisible for up to an hour
- **Anchor:** app/auth_cache.py:3 (module-level dict), app/auth_cache.py:7-8 (trusts the entry on time alone).
- **Failure:** With more than one worker or replica, revoking on worker 1 leaves workers 2..N accepting the token. The same applies to direct DB revocation, admin tooling, account disable or role change: the cached `user` stays authoritative. To the operator it looks like intermittent "revoke did not work", depending on which worker serves the request.
- **Basis:** Inferred (cache is local by construction; deployment and other write paths are Unknown). **Confidence:** High on the mechanism, Low that the deployment has these paths. **Reachability:** Unknown.
- **Suggested priority:** P1, held by a gate on deployment topology and the required revocation latency.
- **Remediation:** Remove the cache. A shared cache or pub/sub invalidation adds a dependency and a new failure mode (a lost message means silent continued access), and a shorter TTL only shrinks the window. Accept either only against a stated maximum revocation latency.

## Other material findings (compact)

- **m-4 (Observed code, Inferred impact):** Expired entries are never deleted (app/auth_cache.py:6-13). They are overwritten only if the same token authenticates successfully again, and there is no size bound (app/auth_cache.py:3). Memory grows with the number of distinct valid tokens seen over the process lifetime. P2; higher if actors can mint tokens freely.
- **m-5 (Inferred; db semantics Unknown):** The cache TTL is a fixed 3600 s and ignores any expiry of the token itself (app/auth_cache.py:12). A token that expires sooner in the DB could be accepted past its expiry. P1 if tokens carry expiry; verify what `fetch_user_by_token` enforces.
- **m-6 (Observed code, Assumed impact):** Raw bearer tokens are retained as dict keys, including after revocation and expiry (app/auth_cache.py:12). A heap dump, core dump or debug endpoint would expose them. Key by a digest if the cache stays. P2.
- **m-7 (Observed code, Inferred impact):** Expiry uses wall-clock `time.time` (app/auth_cache.py:5, 7, 12). A backward clock step extends entry lifetime. A monotonic clock is the local fix. P2.
- **m-8 (Observed code, Assumed impact):** Invalid and revoked tokens are never cached, so each attempt is a DB read (app/auth_cache.py:9-11). Without upstream rate limiting (Unknown), junk tokens can load the DB. Do not fix this with negative caching without a bound. It also means cache removal mainly adds DB load for valid traffic. P2.

## Recommended next actions
1. Do not adopt as is (m-1).
2. Remove the cache unless there is a measured need for it. If there is one, state the maximum acceptable revocation latency and the worker topology first, then design invalidation for m-1, m-2 and m-3 together.
3. Proposed regression checks: (a) authenticate, revoke, authenticate returns `None`; (b) the m-2 interleaving; (c) if multi-worker, revoke on one instance and authenticate on another; (d) `revoke_token` raising after commit still leaves no usable entry.
4. Confirm what `db.revoke_token` and `db.fetch_user_by_token` guarantee (commit and read consistency, token expiry). Replica lag would keep a revoked token valid even with no cache.

Inspected: the 16-line block in task.md only. Skipped: DB implementation, callers, deployment configuration (none supplied).
