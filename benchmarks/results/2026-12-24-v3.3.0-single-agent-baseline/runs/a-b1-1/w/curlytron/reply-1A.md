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
