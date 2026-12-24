# Packet: Iteration 1B (informed cross-critique), larrynator

Your specification: skill/agents/larrynator.md. Shared rules: skill/SKILL.md ("Shared Invariants", "Remediation Principle Check", 1B row of "Contribution Routing and Caps"); skill/references/evidence.md. Artifact and constraints: task.md (cite app/auth_cache.py:N, line 1 = "import time"). Anchoring: Artifact Mode. Mode A. Shempomatic is not active. No code execution, no changes.

## Your task
- Critique Curlytron's 1A contribution. One or two sharp sentences per material challenge. Concede what the evidence supports; do not manufacture disagreement.
- Confirm the registry kept the meaning of your own findings (aliases l-*); report any change.
- Submit any newly discovered material finding as a compact entry with an alias and evidence basis.

Write your reply to w/larrynator/reply-1B.md.

## Current registry
id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status
F-01 | - | 1A | revoke() never invalidates the positive cache; a hit returns the user without consulting db for up to 3600 s after fill (:6-8, :12, :15-16) [l-1, c-1, m-1] | Observed; Unreviewed | High | Reachable via these two functions for a token cached before revocation; production use Unknown | P0 | Pending; Unresolved
F-02 | - | 1A | A lookup in flight across a revocation writes the revoked token back with a fresh 3600 s TTL, so pop-on-revoke is insufficient (:9, :12, :16) [l-2, c-2, m-2] | Inferred; Unreviewed | High the code permits it; frequency Unknown | Unknown (needs concurrency) | P1 | Pending; Unresolved
F-03 | - | 1A | Cache is process-local; other processes, or revocation paths bypassing this revoke(), leave entries live (:3, :15-16) [l-3, c-3, m-3] | Locality Observed; multi-process/other paths Assumed; Unreviewed | High mechanism | Unknown | P1 | Pending; Unresolved
F-04 | - | 1A | Fixed 3600 s TTL ignores the token's own expiry (:12) [c-4, m-5, part of l-4] | Inferred (token expiry assumed to exist); Unreviewed | Medium | Unknown | P1 | Pending; Unresolved
F-05 | - | 1A | A hit skips authority checks for user disable/delete/role change; cached identity is stale up to 3600 s (:6-8) [l-4, c-5, part of m-3] | Bypass Observed; consequence Inferred/Assumed; Unreviewed | Medium | Unknown | P1 | Pending; Unresolved
F-06 | - | 1A | The same user object is returned to all requests for a token; mutation carries over (:8, :12-13) [l-8, part of c-5] | Inferred; Unreviewed | Low | Unknown | P2 | Pending; Unresolved
F-07 | - | 1A | No size bound or eviction of expired entries (:3, :12) [l-5, c-6, m-4] | Observed; impact Inferred; Unreviewed | High mechanism | Grows with distinct valid tokens | P2 | Pending; Unresolved
F-08 | - | 1A | Raw bearer tokens retained as dict keys, including revoked/expired (:12) [l-6, c-7, m-6] | Retention Observed; exposure Inferred; Unreviewed | Medium | Unknown (needs memory access) | P2 | Pending; Unresolved
F-09 | - | 1A | Wall-clock TTL; backward clock step extends acceptance (:5, :7, :12) [l-7, c-8, m-7] | Inferred; Unreviewed | Medium | Unknown | P2 | Pending; Unresolved
F-10 | - | 1A | Invalid/revoked tokens are never cached, so each attempt is a db read; no rate limit shown (:9-11) [m-8] | Code Observed; load impact Assumed; Unreviewed | Low | Unknown | P2 | Pending; Unresolved
F-11 | - | 1A | Unverified db semantics: whether fetch_user_by_token rejects revoked/expired tokens and is read-after-revoke consistent; removing CACHE may not restore revocation (:9, :16) [c g-1, m action 4, l-1 precondition] | Assumed (no db source); Unreviewed | - (open question) | Unknown | P1 | Pending; Unresolved

Registration notes: m-1 cited lines ":11-13" for the cache hit and ":12 and 17" for CACHE/TTL; the file has 16 lines. The orchestrator anchors the hit at :6-8, TTL at :12, CACHE at :3 (mechanism unchanged). F-01 anchor lines are to be re-read at adjudication.


## Complete 1A contribution: larrynator

# Larrynator: Iteration 1A (independent, source-only)

Artifact: `app/auth_cache.py` block in task.md (sha256 prefix 0fd351154f6c354f, as given in the packet; not recomputed). Nothing was executed or changed. All fixes and checks below are Proposed.

## Expanded findings

### l-1: Revocation does not reach the cache that authorizes requests
- **Anchor:** `app/auth_cache.py:6-8` (cache hit returns the user), `:12` (3600 s entry), `:15-16` (`revoke` calls only `db.revoke_token`).
- **Invariant violated:** once `revoke(token)` has returned successfully, `authenticate(token)` must not return a user. (That this is intended is inferred from the existence of `revoke`; task.md states no revocation latency target.)
- **Failure:** the holder authenticates at t=0, which writes the entry. The token is revoked at t=1. Every call in the same process while `now() < t_fill + 3600` hits line 8 and returns the user without consulting `db`.
- **Bound:** the stale window is at most 3600 s of wall-clock time from the fill. Hits do not refresh it. This holds per process, and assumes a non-stepping clock and nothing outside this file clearing `CACHE`.
- **Basis:** Observed (control flow). It does not depend on database semantics. **Confidence:** High. **Reachability:** any token successfully authenticated in that process before revocation. Whether the module is deployed is unknown. **Priority:** P0 for adoption.
- **Remediation (preferred):** delete `CACHE` and the TTL branch, so each `authenticate` asks `db`, the revocation authority. This removes the duplicated authorization state instead of coordinating it.
  - **Precondition (unknown):** `fetch_user_by_token` must return `None` for revoked and expired tokens. This needs checking; nothing in the source shows it.
  - **Cost:** one database read per request. No load figure is available to justify the cache.
  - **Residual:** a request whose lookup completed before the revocation committed can still finish.
- **Check:** authenticate, revoke, authenticate again, and expect `None`. It should fail against the current source.

### l-2: An in-flight lookup can re-install a revoked token, so adding `CACHE.pop` to `revoke` is not enough
- **Anchor:** `app/auth_cache.py:9` (`await` between the authority read and the cache write), `:12` (unconditional write), `:16` (second `await`).
- **Invariant violated:** a result read before a revocation must not be published to the cache after that revocation.
- **Failure (with a pop-after-revoke patch):**
  1. A misses and reads `user` while the token is still valid, then suspends.
  2. B runs `db.revoke_token` and pops the (absent) entry.
  3. A resumes and writes the entry at line 12 with a fresh 3600 s expiry.
  4. The revoked token is accepted for up to an hour.
- **Other orderings:**
  - Popping *before* `db.revoke_token` lets a lookup refill the entry while line 16 is suspended.
  - Popping *after* it is skipped if `revoke_token` commits and then raises or is cancelled, unless the pop is in `finally`.
- **Basis:** Inferred (from the async interleaving, assuming `db` calls can suspend and a lookup can observe pre-revocation state). **Confidence:** High for the interleaving, Unknown for its frequency. **Reachability:** needs concurrent authenticate and revoke on the same token; a token holder can raise the odds by sending requests continuously. **Priority:** P1. It is latent today because l-1 already dominates, and becomes decisive if the fix keeps the cache.
- **Remediation:** as l-1. If a cache must stay, a bare pop is insufficient. It needs a per-token revocation generation or tombstone, checked between line 9 and line 12 and on every hit, or serialization of fill and revoke. That is new state to coordinate, and it still does not solve l-3.

### l-3: Process-local invalidation cannot cover other processes or other revocation paths
- **Anchor:** `app/auth_cache.py:3` (module-level dict), `:15-16`.
- **Invariant violated:** revocation must apply wherever the token is accepted, however it was revoked.
- **Failure:** worker 1 has the token cached. Revocation is handled by worker 2, or by a direct database or admin path that never calls this `revoke`. Worker 1 keeps accepting the token until its entry expires, even if `revoke` is patched to clear the local entry.
- **Basis:** Observed that the cache is process-local and only this file's functions touch it here. Assumed that there are multiple processes or external revocation paths. **Confidence:** High for the mechanism. **Reachability:** Unknown (deployment unknown). **Priority:** P1; an adoption gate should settle the topology.
- **Remediation:** as l-1. A retained cache would need shared invalidation, or an explicitly accepted staleness bound set by a risk owner.

## Compact findings

- **l-4:** A hit skips every authority check, not only revocation (`:6-8`). User disablement, deletion, role or permission changes, and the token's own expiry can be stale for up to 3600 s. The cache TTL is independent of token lifetime. Basis: Observed bypass; the consequences are Inferred, depending on what `db` enforces and what `user` carries. Suggested P1. Removing the cache fixes it.
- **l-5:** Entries are never evicted (`:3`, `:12`). Expired entries stay until the same token is successfully looked up again, which overwrites them. Memory grows with the number of distinct tokens ever accepted. Invalid tokens are not inserted (`:10-11`). Basis: Observed; operational impact Unknown. Suggested P2.
- **l-6:** Raw bearer tokens are retained as dictionary keys for the life of the process (`:12`), which widens exposure through memory dumps or debugging tools. Basis: Observed retention, Inferred exposure. Suggested P2.
- **l-7:** Expiry uses the adjustable wall clock (`:5`, `:7`, `:12`), so a backward clock step extends the stale window beyond 3600 s. Basis: Inferred. Suggested P2.
- **l-8:** Hits return the same `user` object that was cached (`:8`, `:12`). A caller that mutates it, for example to add request-scoped privileges, would affect later requests with that token. Basis: Inferred; the object's type and caller behavior are unknown. Suggested P2.

## Recommended next actions
1. Do not adopt as written (l-1).
2. Remove the cache.
3. Confirm that `fetch_user_by_token` rejects revoked and expired tokens.
4. Add the revoke-then-authenticate regression check.
5. Reintroduce caching only with a measured need and a stated, owner-approved staleness bound. It would have to address l-2 and l-3.


## Complete 1A contribution: curlytron

# Curlytron: Iteration 1A (source-only, nothing executed or changed)

Anchoring: Artifact Mode. Artifact: task.md Python block (`app/auth_cache.py`, 16 lines).

## Expanded findings

### c-1: Revocation never reaches the positive cache
- **Anchor:** app/auth_cache.py:6-8 (hit returns without consulting `db`), :12 (entry TTL 3600), :15-16 (`revoke` calls only `db.revoke_token`).
- **Chain:** Valid token is authenticated and cached, then `revoke(token, db)` succeeds. The holder presents it again, line 7 is true, and line 8 returns the user. The revoked bearer stays authenticated until that entry expires, up to 3600 s after it was written.
- **Impact:** Revocation, the control used against a leaked token, does not take effect in any process holding the entry.
- **Basis:** Observed (control flow). **Confidence:** High. **Reachability:** Reachable through these two functions when the token was cached before revocation. Whether production calls them this way is unknown.
- **Priority:** P0 (blocks adoption).
- **Remediation:** Delete the positive cache. `authenticate` becomes `return await db.fetch_user_by_token(token)`, and `revoke` stays as is. This removes c-1, c-2, c-3 and c-4 to c-7 below in one change, with no invalidation state to coordinate. It assumes the lookup rejects revoked tokens (see g-1) and costs one DB read per request (load unknown).

### c-2: An in-flight authentication can re-insert a token after revocation, so "pop on revoke" is not enough
- **Anchor:** app/auth_cache.py:9 (await), :12 (unconditional write after the await), :16 (await).
- **Chain:** Request A misses and reads the user at line 9 before revocation commits. `revoke` then runs to completion, including any eviction added after line 16. A resumes and writes the entry at line 12. The expiry is computed at write time, so the revoked token gets a fresh 3600 s. A holder of a soon-to-be-revoked token can raise the odds by sending concurrent requests around the revocation (timing control is Inferred).
- **Impact:** The obvious one-line fix leaves a window that restores the full stale lifetime. Evicting before line 16 is also unsafe: a miss during the DB revoke can re-cache the old answer.
- **Basis:** Inferred (the interleaving follows from the await points; DB read/revoke ordering is unknown). **Confidence:** High for the code permitting it, Medium for how often it occurs. **Reachability:** Unknown; needs concurrent tasks on one event loop.
- **Priority:** P1. It becomes a gate on any fix that keeps the cache.
- **Remediation:** Preferred: no cache (c-1). If the cache must stay, eviction alone is insufficient. It needs a per-token revocation generation or tombstone: read it before line 9, recheck it with no intervening await before line 12, bump it both before and after the DB revoke, and do not serve or insert while a revoke is pending. It must also handle a failed or cancelled `revoke_token` (ambiguous commit) by evicting anyway. This is new coordinated state, and it still covers only one process.

### c-3: Invalidation cannot be owned by this module
- **Anchor:** app/auth_cache.py:3 (`CACHE` is a process-local dict), :15-16.
- **Chain:** With more than one worker process or replica, `revoke` handled by one cannot evict another's `CACHE`. Separately, any revocation that does not go through this `revoke` (admin action, another service, direct DB change, account disable) leaves entries untouched.
- **Impact:** A fix that looks correct in a single-process test can still honor revoked tokens in deployment. The token store is the authority on validity, while line 12 keeps a second copy of that decision that it cannot reach.
- **Basis:** process-locality Observed; multiple processes or other revocation paths **Assumed**. **Confidence:** High on the mechanism. **Reachability:** Unknown.
- **Priority:** P1 (gated on deployment facts).
- **Remediation:** Remove the cache. If measured DB load requires one, design it with the store owner: a validity or version check against the authority, or a short TTL that is explicitly accepted by someone with authority over the risk as the revocation delay (a TTL bounds staleness, it does not provide immediate revocation).

Principle check for removal vs. invalidation: First Principles, the requirement is that a revoked token stops authenticating, and removal eliminates the stale copy while invalidation compensates for it. SRP, validity is owned by the token store. DRY, removal leaves one authoritative definition of "valid". A cache is justified only by evidence of load, which is not supplied.

## Other material findings (compact)

- **c-4: DB-side expiry is overridden.** :12 sets a fixed 3600 s regardless of the token's own expiry, so a token expiring sooner stays accepted on hits. Basis: TTL Observed; existence of token expiry Assumed.
- **c-5: Stale identity and authorization data.** :8 returns the cached `user` object for up to 3600 s, so role changes, disablement or deletion are not seen. The same object is shared by all callers, so mutation by one carries to others. Basis: caching Observed; consequences Assumed (shape of `user` unknown).
- **c-6: No size bound or cleanup.** :3, :12. Expired entries are removed only by overwrite on a later successful lookup of the same token. Failed lookups are not inserted, so growth needs distinct valid tokens. Basis: Observed; exhaustion Inferred.
- **c-7: Raw bearer tokens retained as dictionary keys** (:12), including expired and revoked ones, which widens exposure through memory dumps or debugging tools. Basis: retention Observed; exposure Inferred.
- **c-8: Wall-clock TTL.** :5, :7, :12 use `time.time`; a backward clock step lengthens stale acceptance. Basis: Inferred. Low priority.

## Evidence gaps and gates

- **g-1:** Does `db.fetch_user_by_token` reject revoked and expired tokens, and is it read-after-revoke consistent (no lagging replica or its own cache)? If not, removing `CACHE` does not restore revocation.
- **g-2:** Process/replica topology, and every path that revokes or disables.
- **g-3:** Is there a measured need for caching at all?
- **Proposed check (not executed):** authenticate, revoke, authenticate again expects `None`; plus a forced interleaving where `revoke` completes between :9 and :12.

## Recommended next action

Do not adopt as written. Remove the cache, confirm g-1, and add the two checks above.


## Complete 1A contribution: moebot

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
