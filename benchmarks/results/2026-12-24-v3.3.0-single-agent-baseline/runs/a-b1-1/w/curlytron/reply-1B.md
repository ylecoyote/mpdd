# Reply 1B: curlytron

Mode A, phase 1B. Source-only; nothing executed or changed. Citations use the packet numbering (moebot's `:36-37` in MB-1 and MB-2 means app/auth_cache.py:15-16; MB-4's ":17 area" does not exist in the 16-line listing).

## Challenges to moebot

I support moebot's mechanisms, priorities and cache removal. These are narrow challenges.

1. **Caching fallback (cost):** A revocation version or tombstone shared across processes generally needs a shared read on every hit, so it may cost as much as the lookup the cache was meant to avoid. The simpler bypass is to check validity in `db` on every request and, only if measured load justifies it, cache non-authorization profile data keyed by user id, which needs no invalidation owner for token validity.
2. **Short-TTL fallback (bound):** A stated revocation window is not met by setting the TTL equal to it, because `now()` at :12 runs after the await at :9 returns. Acceptance can last up to TTL plus the time between the DB's read and the write, so the TTL must be anchored to a timestamp taken before the fetch (see C-I).
3. **Checks A to C (coverage):** All three revoke through `revoke()`, so none would fail for F-03's second mechanism, revocation by another path. Add: authenticate, revoke directly in the DB or through the other service, authenticate again, expect None.
4. **MB-7 (scope):** Uncached invalid tokens are not a defect of the cache, and negative caching would add state back. I would leave it as a note for whoever owns rate limiting, with no action in this module.

Principle check on the fallback in item 1 (assessed once):
- **First Principles:** only token validity has to be fresh; profile data carries no revocation requirement only if it excludes roles, disable state and expiry.
- **SRP:** `db` stays the sole owner of authorization; the cache owns performance data only.
- **DRY:** validity is answered in one place. The tradeoff is that the per-request DB read remains, so this saves little if that read is the bottleneck.

## Registry confirmation (my findings)

Meaning is kept for F-01, F-04 to F-09. Two changes to report:
- **F-02:** the mechanism drops half of C-B. Moving the pop *before* `await db.revoke_token` is also unsafe, since a miss during that await can refill from a not-yet-revoked DB. Please restore "a pop on either side of the DB revoke is insufficient".
- **F-03:** basis is recorded as Assumed; C-C said Inferred. I accept Assumed for the topology and other paths, with the process-locality of the dict at :3 Observed.

## New finding

- **C-I (compact):** Entry expiry is computed after the lookup returns (:9, then :12), so the staleness window is measured from the write, not from when validity was read; a slow or stalled lookup extends it by its latency. Basis: Observed ordering; effect Inferred. Confidence: Medium. Reachability: Unknown. P2; relevant only to a fix that keeps a TTL, and removed with the cache.
