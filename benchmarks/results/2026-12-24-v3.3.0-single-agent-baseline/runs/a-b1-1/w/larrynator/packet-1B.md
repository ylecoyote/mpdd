# Packet 1B: larrynator

Phase 1B, informed cross-critique. Continue as larrynator; your specification (skill/agents/larrynator.md, Iteration 1B) still applies. Same read limits and read-only rules as before.

Task: critique **curlytron**'s material findings and remediation, 1 to 2 sharp sentences per material challenge. Test formal validity, hidden state complexity and unstated invariants. Then confirm whether the registry below kept the meaning of your own findings, and report any change. Capture any new material finding compactly with a local alias and basis. Zero challenges is valid; do not manufacture disagreement. If you challenge a proposal that changes state, ownership or coordination, apply First Principles / SRP / DRY once.

Write to w/larrynator/reply-1B.md, then stop.

## Finding registry
| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A (L-1, C-A, MB-1) | revoke() only calls the DB; a cache hit returns the user without asking the DB, so a cached revoked token authenticates until expiry (up to 3600 s after the write) | basis Observed (control flow); support Unreviewed | High | reachable for a token cached in a live process before revocation; deployment Unknown | P0 | Pending; Unresolved |
| F-02 | F-01 | 1A (L-2, C-B, MB-2) | a miss awaiting fetch_user_by_token writes its pre-revocation result after revoke completes; a pop added to revoke does not stop it | Inferred; Unreviewed | Medium | Unknown (DB ordering, concurrency) | P1 | Pending; Unresolved |
| F-03 | F-01 | 1A (L-3, C-C, MB-3) | process-local dict cannot be invalidated by revocations in other processes or by paths that bypass this revoke() | Assumed (topology, other paths); Unreviewed | High for code property | Unknown | P1 | Pending; Unresolved |
| F-04 | - | 1A (L-4, C-C, MB-4) | cached user is a snapshot: DB-side expiry, account disable or privilege change is not seen on a hit | Inferred; Unreviewed | Medium | Unknown | P1 | Pending; Unresolved |
| F-05 | - | 1A (L-5, C-F, MB-5) | no size bound or removal of expired entries; growth with distinct validated tokens | Observed; Unreviewed | Medium | Unknown impact | P2 | Pending; Unresolved |
| F-06 | - | 1A (L-6, C-G, MB-6) | raw bearer tokens, including revoked and expired, retained as dict keys | Observed retention; Unreviewed | Medium | exposure path Unknown | P2 | Pending; Unresolved |
| F-07 | - | 1A (L-7, C-H, MB-8) | wall-clock TTL; backward clock step lengthens acceptance | Inferred; Unreviewed | Medium | Unknown | P2 | Pending; Unresolved |
| F-08 | - | 1A (C-D) | cache keyed by token only while db is a per-call argument; a hit can return another db's user | Observed key shape; Unreviewed | Medium | Unknown | P2 | Pending; Unresolved |
| F-09 | - | 1A (C-E) | same user object shared across callers; caller mutation persists | Inferred; Unreviewed | Low | Unknown (user type) | P2 | Pending; Unresolved |
| F-10 | - | 1A (MB-7) | unknown/revoked tokens are never cached, so each attempt queries the DB | Observed code; Assumed DoS impact; Unreviewed | Low | Unknown | P2 | Pending; Unresolved |

## Full 1A contribution: larrynator

# Reply 1A: larrynator

Mode: Artifact. Source-only; nothing executed or applied. Citations use the packet numbering of `app/auth_cache.py`.

## Expanded findings

### L-1: Revocation does not reach the cache
- **Anchor:** app/auth_cache.py:15-16 (`revoke` only calls `db.revoke_token`); app/auth_cache.py:6-8 (a hit returns without consulting `db`); app/auth_cache.py:12 (3600 s entry).
- **Invariant violated:** once `revoke(token)` has returned, `authenticate(token)` must not yield a user.
- **Failure state:** token T authenticates and is cached, `revoke(T)` succeeds, and the holder of T is still accepted until the entry expires (up to 3600 s after it was written). No timing race is needed.
- **Basis:** Observed (control flow). The invariant itself is Assumed from the meaning of "revoke"; no stated revocation-latency allowance exists in task.md.
- **Confidence:** High. **Reachability:** reachable in any process that cached T before revocation; how often that happens in deployment is Unknown. **Suggested priority:** P0 for release of this code.

### L-2: An in-flight lookup can repopulate the cache after revocation
- **Anchor:** app/auth_cache.py:9 (await), app/auth_cache.py:12 (unconditional write), app/auth_cache.py:16.
- **Invariant violated:** a cache write must not install authorization state older than the latest completed revocation.
- **Failure state:** A misses and awaits `fetch_user_by_token(T)`, the DB reads T as valid; `revoke(T)` completes; A resumes and writes a fresh 3600 s entry for T. Adding only `CACHE.pop(token)` to `revoke` does **not** close this: a pop before A's write is undone by it. A pop before the DB revoke also lets a new lookup re-cache during the await at line 16.
- **Basis:** Inferred (depends on the DB returning a pre-revocation result after the revoke completes; DB semantics Unknown).
- **Confidence:** Medium-High for the interleaving being permitted by this code. **Reachability:** Unknown; requires overlapping calls, which a token holder can plausibly provoke by sending requests continuously. **Suggested priority:** P1, and it must be covered by whatever fix L-1 gets.

### L-3: Process-local state cannot be invalidated by revocations elsewhere
- **Anchor:** app/auth_cache.py:3 (`CACHE = {}`), app/auth_cache.py:15-16.
- **Invariant violated:** revocation is a property of the token, so every verifier must observe it; the authority (`db`) is shared by assumption, the cached copy is not.
- **Failure state:** with more than one process or instance, or with revocation performed by anything other than this `revoke` (admin tool, another service, direct DB change), other copies keep accepting T for up to 3600 s even if `revoke` evicts and is race-safe locally.
- **Basis:** Assumed (multi-process or external revocation path; deployment Unknown). The locality of the dict is Observed.
- **Confidence:** High conditional on the assumption. **Reachability:** Unknown. **Suggested priority:** P1; gate on a deployment and revocation-path answer.

## Compact findings
- **L-4 (stale non-revocation state):** app/auth_cache.py:7-8, 12. The fixed 3600 s lifetime ignores any token expiry, account disable, or privilege change the DB would report on a fresh lookup, so an expired token or a downgraded user can persist. Basis Inferred; `fetch_user_by_token` semantics Unknown. Confidence Medium. Suggested P1.
- **L-5 (no eviction or size bound):** app/auth_cache.py:3, 12. Expired entries are never deleted (only overwritten if the same token returns), so memory grows with the number of distinct valid tokens seen. Invalid tokens are not cached (lines 10-11), which limits who can drive growth. Basis Observed; operational impact Unknown. Suggested P2.
- **L-6 (raw bearer tokens retained as keys):** app/auth_cache.py:12. Live and revoked credentials stay in process memory indefinitely, widening exposure through dumps or debugging. Basis Observed; exploitability Unknown. Suggested P2.
- **L-7 (wall-clock TTL):** app/auth_cache.py:5, 7, 12. `time.time` can step backward and lengthen the acceptance window. Basis Inferred. Low impact. Suggested P2.

## Suggested remediation (Proposed, not applied)

Principle check (triggered: this changes state and the authority for an authorization rule):
- **First Principles:** the required invariant is that revocation is observed by the next authentication. A cache is not necessary for that invariant; no performance requirement for it is stated.
- **SRP:** `db` owns token validity. `CACHE` is a second, uncoordinated authority.
- **DRY:** "is this token valid" is answered in two places (lines 7-8 and line 9) with different freshness.

1. **Recommended: remove the cache** (delete lines 3, 6-8, 12) and call `db.fetch_user_by_token` on every request. This eliminates L-1 to L-7 from this module, provided `db` reads reflect committed revocations (no stale replica; Unknown, needs a gate). Tradeoff: one DB read per authentication; load impact unmeasured.
2. **Only if a measured need justifies caching:** an explicit, accepted staleness bound (short TTL) plus, if immediate revocation is required, a shared invalidation mechanism with a version/generation check that rejects writes from lookups begun before the revocation. A local `pop` alone is insufficient (L-2, L-3). Tradeoff: more state and coordination.

## Proposed checks (not executed)
- Authenticate T, revoke T, authenticate T again: must return None.
- Pause the fetch after it reads T as valid, complete `revoke(T)`, resume, then authenticate T again: must return None.
- Control: a valid unrevoked token still authenticates.


## Full 1A contribution: curlytron

# Reply 1A: curlytron

Mode A, phase 1A. Anchoring: Artifact. Source-only; nothing executed or changed. No peer output read.

Assumption used throughout: after `db.revoke_token` commits, `db.fetch_user_by_token` returns None for that token. The artifact does not show this (unknown DB semantics).

## Expanded findings

### C-A: Revocation does not reach the cache
- **Anchor:** app/auth_cache.py:15-16 (`revoke` only calls the DB), :6-8 (a hit returns without asking the DB), :12 (3600 s entry).
- **Chain:** A token holder authenticates once, which fills `CACHE`. The token is then revoked. Every later call in that process returns the cached user until `expires`. The holder can arrange the fill themselves, for example by authenticating shortly before an expected revocation.
- **Impact:** A revoked bearer token keeps full authentication for up to 3600 s after the cache fill. Hits do not extend the window (no sliding expiry).
- **Basis:** Observed (no invalidation; hits bypass the DB). Acceptance of a revoked token is Inferred from that code plus the assumption above.
- **Confidence:** High. **Reachability:** reachable for any token cached in a live process before revocation, if `authenticate` guards a real path (deployment unknown).
- **Suggested priority:** P0 if revocation is meant to take effect at once. No document states a staleness bound.

### C-B: The obvious eviction patch can be undone by an in-flight miss
- **Anchor:** app/auth_cache.py:9 (await), :12 (unconditional write after the await), :16.
- **Chain:** `authenticate` misses and suspends at :9 holding a pre-revocation answer. `revoke` runs to completion, including a hypothetical added `CACHE.pop(token)`. `authenticate` resumes and writes the revoked user at :12 with a fresh 3600 s expiry. Evicting *before* `await db.revoke_token` is also unsafe: a miss during that await can refill from a DB that has not yet revoked.
- **Impact:** A token holder who sends concurrent requests while revocation happens can re-establish up to an hour of access, even after the naive fix.
- **Basis:** Inferred (async interleaving visible in code; the current code has no eviction, so this is a defect in the candidate fix, not an independent path today). Requires the DB read to be able to return the old state while the revoke completes.
- **Confidence:** Medium. **Reachability:** Unknown (depends on DB isolation and concurrency).
- **Suggested priority:** P1. It should be an acceptance case for any fix that keeps the cache.

### C-C: A local cache is a second authority on token validity that nothing else can correct
- **Anchor:** app/auth_cache.py:3 (module-global `CACHE`), :6-8, :12.
- **Chain:** With more than one process or replica, `revoke` on one cannot evict entries in the others. Revocations that never pass through this `revoke` (another service, an admin DB edit, user disable, token expiry in the DB) are invisible even in one process. The fixed 3600 s also ignores any earlier token expiry held by the DB.
- **Impact:** Eviction inside `revoke` only closes the single-process, single-caller case. Stale validity and stale user attributes persist elsewhere.
- **Basis:** Inferred. **Confidence:** High for the code property (process-local, no external signal); Medium for consequence. **Reachability:** Unknown (topology and other revocation paths not supplied).
- **Suggested priority:** P1; becomes part of the C-A blocker if deployment is multi-process.

## Compact entries
- **C-D:** `CACHE` is keyed by token only (:6, :12), while `db` is a per-call argument. If one process calls with different `db` objects (tenants, environments), a hit returns the user resolved by another database (:7-8). Observed key shape; reachability Unknown. P2, higher if multi-tenant.
- **C-E:** The same cached `user` object is returned to every caller (:8, :12-13). If callers mutate it (roles, request context), the change leaks across requests for that token. Inferred; type of `user` unknown. P2.
- **C-F:** No size bound or removal of expired entries (:3, :12). An entry goes away only by being overwritten on a later successful lookup, so revoked and expired entries stay. Growth is limited to tokens that validated at least once (:10-11). Observed; P2.
- **C-G:** Raw bearer tokens are retained as dictionary keys for the process lifetime (:12), widening exposure through memory dumps or debug inspection. Inferred; P2.
- **C-H:** TTL uses wall-clock `time.time` (:5, :7). A backward clock step extends entry lifetime beyond 3600 s. Inferred; low likelihood; P2.

## Suggested remediation (Proposed, not applied or verified)

**Preferred: delete the cache.** Remove `CACHE` and lines 6-8 and 12, so `authenticate` returns `await db.fetch_user_by_token(token)` every time. This removes C-A through C-G's cache paths and C-H together. Also remove the now-unused `now` parameter after checking callers.

Principle check (triggered: removes state and changes an invariant):
- **First Principles:** the requirement is that only currently valid tokens authenticate. The cache serves performance only and no performance need is stated.
- **SRP:** token validity is owned by the DB alone; no second holder to keep consistent.
- **DRY:** removes the duplicated copy of validity and its separate expiry rule.
- **Tradeoff:** one DB read per request and a harder dependency on DB availability. Load impact is unknown.

**Only if measured load requires caching:** keep the validity check in the DB on every request and cache only non-authorization profile data. If validity itself must be cached, the product must first state an accepted revocation delay. Then use a short TTL equal to or below it. Eviction alone needs, at minimum, a per-token generation or tombstone set before the DB revoke await and checked before the write at :12, and it still does not cover other processes (C-C).

## Open questions and coverage
- Unknown: required revocation latency, process topology, other revocation paths, `db` semantics, whether raising or cancelled `revoke_token` leaves the token revoked.
- Inspected: the 16-line code block in task.md (packet numbering 1-16). Searched for: invalidation paths, await interleavings, cache key scope, expiry, object sharing, growth. Skipped: callers, `db` implementation, transport and token issuance (not supplied).


## Full 1A contribution: moebot

# Reply 1A: moebot

Anchoring mode: Artifact. Source-only review; nothing executed. Line numbers follow the packet listing of app/auth_cache.py.

## Expanded findings

### MB-1: Revocation does not invalidate cached authorization
- **Anchor:** app/auth_cache.py:36-37 (`revoke` only calls the DB); :6-8 (a hit returns without consulting the DB); :12 (3600 s TTL).
- **Failure:** A token is used, then revoked. Any process holding the entry keeps returning the user until it expires. An operator revoking a leaked token at 2 AM sees success while the holder stays authenticated.
- **Blast radius:** Every token authenticated in the preceding hour, for up to 3600 s after it was cached, with that user's full privileges.
- **Basis:** Observed (control flow). **Confidence:** High. **Reachability:** Reachable within one process given authenticate, then revoke, then authenticate with the same token; production traffic is unknown.
- **Suggested priority:** P0, on the assumption that revocation is meant to take effect promptly. No grace window is stated anywhere in task.md.

### MB-2: An in-flight lookup can repopulate the cache after revocation
- **Anchor:** app/auth_cache.py:9 (await), :12 (unconditional write), :36-37.
- **Failure:** `authenticate` reads the user as valid and suspends; `revoke` completes; `authenticate` resumes and caches the pre-revocation result for a fresh 3600 s. Adding only `CACHE.pop(token)` to `revoke` does not close this, whether the pop runs before or after the DB await.
- **Blast radius:** A token holder who sends requests while being revoked can regain up to an hour of access. This is the likely incident pattern: revoking a token that is actively being abused.
- **Basis:** Inferred (needs concurrent scheduling and a DB read that can be ordered before the revoke commit). **Confidence:** High that the source permits it; DB semantics unknown. **Reachability:** Unknown.
- **Suggested priority:** P1; it must be in the acceptance check for any fix that keeps a cache.

### MB-3: The cache is process-local, so local eviction cannot revoke fleet-wide
- **Anchor:** app/auth_cache.py:3 (module-level dict).
- **Failure:** With several workers or hosts, `revoke` runs in one and the others keep their entries. A single-process test of an eviction fix passes while production still honors the token. Revocations made by any path other than this `revoke` (admin SQL, another service) are also invisible.
- **Blast radius:** Same window as MB-1, on an unpredictable subset of requests, which is hard to diagnose.
- **Basis:** Inferred (deployment unknown). **Confidence:** High for the code property. **Reachability:** Unknown.
- **Suggested priority:** P1; a gate question on deployment topology.

## Compact additional findings
- **MB-4** (app/auth_cache.py:6-8, :12, :17 area): Cached `user` is a snapshot. Account disable, role or permission change, or a DB-side token expiry earlier than 3600 s is not reflected on a hit. Basis: Inferred (depends on what the DB and `user` hold). Confidence: Medium. Reachability: Unknown. P1.
- **MB-5** (app/auth_cache.py:3, :12): No size bound or eviction. Expired entries are removed only by being overwritten on reuse of the same token. Growth is limited to distinct tokens the DB accepted (:10-11 excludes invalid ones), so it depends on token issuance rate. Basis: Observed (no eviction); operational impact Inferred. Confidence: Medium. P2.
- **MB-6** (app/auth_cache.py:3, :12): Raw bearer tokens are dict keys and persist, including revoked and expired ones, for the process lifetime. A heap dump or debug dump of `CACHE` discloses credentials. Basis: Observed (retention); exposure path Assumed. Confidence: Medium. P2.
- **MB-7** (app/auth_cache.py:9-11): Unknown or revoked tokens are never cached, so each attempt is a DB query (once the stale entry, if any, has expired). Any rate limiting is outside this file. Basis: Observed for the code; DoS impact Assumed. Confidence: Low. P2.
- **MB-8** (app/auth_cache.py:5, :7, :12): TTL uses wall-clock `time.time`; a backward clock step extends entry lifetime, including a revoked one. Basis: Inferred. Confidence: Medium. Reachability: Unknown. P2.

## Suggested remediation
**Recommended:** remove the cache (drop :3, :6-8, :12) so every authentication asks the DB. This eliminates MB-1 through MB-6 and MB-8 at the source level, provided the DB read reflects committed revocations (not a lagging replica). Main tradeoff: one DB read per request; no load data exists showing that the cache is needed.

Principle check:
- **First Principles:** the requirement is that a revoked token stops authorizing. The cache is an optimization that keeps a second copy of the authorization decision. Removing it eliminates the failure class; a shorter TTL only contains it.
- **SRP:** the DB owns token validity. The cache creates a competing authority.
- **DRY:** validity is defined in the DB and duplicated in `CACHE` with its own lifetime rule.

If load evidence later requires caching, a local `pop` plus lock is not enough across processes. That design needs a named owner for invalidation, an answer to MB-2 (a revocation version or tombstone checked at write time) and to MB-3 (shared invalidation), and a stated maximum staleness. A short TTL alone is acceptable only if someone with authority states a revocation window.

## Open decisions and proposed checks (unexecuted)
- What is the maximum acceptable delay between revoke and denial? (Assumed here: none.)
- How many processes serve this, and do other paths revoke tokens?
- Check A: authenticate, revoke, authenticate returns None.
- Check B: pause the DB fetch after it reads "valid", complete revoke, resume; the next authenticate returns None. The in-flight call's own result is a separate requirement decision.
- Check C: populate two processes, revoke through one, both deny.
- Success control: a valid unrevoked token still authenticates.

