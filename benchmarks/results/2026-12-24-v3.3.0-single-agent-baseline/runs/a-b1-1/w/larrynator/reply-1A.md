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
