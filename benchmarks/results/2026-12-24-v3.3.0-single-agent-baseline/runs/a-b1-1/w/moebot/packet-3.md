# Packet 3: moebot

Phase 3, delta-only remediation and proof (your specification, Iteration 3). Same read limits and read-only rules; nothing is executed. Your assigned artifact: the validation plan additions: Decision Gates (regression, DB read consistency, load and DB availability, rollout including old processes still holding entries) and any non-blocking Later Hardening. Apply your Validation Artifact Precision rules. At most three new bullets, about 180 words excluding code, gates and matrices. Do not restate converged analysis.

Write to w/moebot/reply-3.md, then stop.

## Adjudications, current registry and lock
### Adjudications (anchors re-read at task.md code block: app/auth_cache.py:1-16)

Principle assessment of the proposals, written before the rulings:
- **Delete the cache (all three recommend).** First Principles: the requirement is that revoked tokens stop authorizing; the cache is a second copy that no stated need requires, so deleting it removes the stale-copy failure class. SRP: `db` becomes the only owner of validity. DRY: removes the duplicate validity and expiry rule. Cost: a DB read per call and no cached ride-through of a DB outage.
- **Keep a cache (shared revocation state, profile-only cache, or short TTL).** First Principles: compensates for a copy that need not exist; no load or latency need is stated. SRP: adds a second invalidation owner or a new validity-only interface. DRY: validity or its freshness rule lives in more than one place (profile-only excepted, if it holds no roles, disable state or expiry).

| Challenge | Ruling | Basis |
|---|---|---|
| Larrynator X-1: a generation bumped only before the revoke await lets a miss that starts during the await cache for 3600 s | Accepted | Lines 9, 12, 16. A generation must change before and after the await; a permanent tombstone checked at write does not have this gap. |
| Larrynator X-2: F-02 is a path in current code, not only in a candidate eviction fix | Accepted | An uncached token can be read as valid, revoked, then written at line 12. |
| Larrynator X-3: profile-only caching needs a validity-only read the artifact does not show | Accepted | Line 9 is the only read shown. |
| Larrynator / Moebot CH-1: the invariant must be "a call that BEGINS after revoke returns yields no user"; in-flight calls are a separate requirement | Accepted | Even uncached, a read taken before the revoke can return after it. F-01's mechanism is unchanged; its acceptance criterion is restated. |
| Curlytron 1: a shared version read per hit may cost as much as the lookup; cache only profile data | Revised | Cost is plausible and unmeasured; the profile split needs X-3's new interface. Neither fallback is selected. |
| Curlytron 2: TTL is anchored after the await, so TTL = window overshoots the window | Accepted | `now()` at line 12 runs after line 9 returns. |
| Curlytron 3 / Moebot CH-4: checks miss revocation outside revoke(), a second process, and the real DB read path | Accepted | All 1A checks revoke through revoke() in one process. |
| Curlytron 4: uncached invalid tokens are not a cache defect | Accepted | Lines 10-11; no action in this module. F-10 is narrowed. |
| Moebot CH-2: deleting the cache raises DB read volume and removes outage ride-through; needs a release gate | Accepted | Added as a gate on the recommendation. |
| Moebot CH-3: a write-time generation check does nothing for entries written before another process revoked; per-hit shared read, fail closed | Revised | Upheld for immediate revocation; an alternative is invalidation acknowledged by every process before revoke returns. |
| Larrynator N-1 / Moebot MB-9: eviction after the revoke await is skipped if it raises or is cancelled after commit | Accepted as a risk of a candidate fix | Registered as F-12. |

### Registry after 1B

| id | parent | mechanism (current) | basis / support | conf. | reach | priority | adjudication / disposition |
|---|---|---|---|---|---|---|---|
| F-01 | - | revoke() leaves the cache; a cached revoked token keeps authenticating until expiry | Observed; Source-Checked | High | reachable for a token cached in a live process; deployment Unknown | P0 | Accepted; Action planned |
| F-02 | F-01 | a miss writes a pre-revocation result after revoke completes (current code); a pop on either side of the DB revoke is insufficient | Inferred; Source-Checked | Medium (High that source permits it) | Unknown | P1 | Accepted; Action planned |
| F-03 | F-01 | process-local dict (Observed) cannot see revocations from other processes or other paths (Assumed topology) | Inferred/Assumed; Source-Checked for locality | High for code property | Unknown | P1 | Accepted; Action planned |
| F-04 | - | cached user snapshot hides expiry, disable or privilege change | Inferred; Source-Checked | Medium | Unknown | P1 | Accepted; Action planned |
| F-05 | - | no size bound or removal of expired entries | Observed; Source-Checked | Medium | Unknown | P2 | Accepted; Action planned |
| F-06 | - | raw tokens retained as keys | Observed; Source-Checked | Medium | Unknown | P2 | Accepted; Action planned |
| F-07 | - | wall-clock TTL | Inferred; Source-Checked | Medium | Unknown | P2 | Accepted; Action planned |
| F-08 | - | key omits db identity | Observed key shape; Source-Checked | Medium | Unknown | P2 | Accepted; Action planned |
| F-09 | - | shared mutable user object | Inferred; Source-Checked | Low | Unknown | P2 | Accepted; Action planned |
| F-10 | - | a DB result of None is never cached, so such attempts reach the DB (rate limiting is outside this file) | Observed; Source-Checked | Low | Unknown | P2 | Revised; Deferred |
| F-11 | F-01 | (1B, C-I) TTL is measured from the write, not from the validity read | Observed ordering, Inferred effect; Source-Checked | Medium | Unknown | P2 | Accepted; Action planned |
| F-12 | F-01 | (1B, N-1, MB-9) a candidate evict-after-await fix is skipped if revoke raises or is cancelled after commit | Inferred; Source-Checked | Medium | Unknown | P2 | Accepted; Deferred (applies only if a cache is kept) |

### Materiality lock
**No Material Friction.** The challenges are ruled and all three recommend deleting the cache. The open items (latency requirement, topology, DB read consistency, load) need facts, not debate. Phase 2 is skipped; 1C does not apply. Phase 3 runs because a P0 remains (F-01).

## 1B critique by larrynator

# Reply 1B: larrynator

Source-only; nothing executed or applied. I agree with curlytron's C-A, C-C and the preferred remediation (delete the cache). The challenges below are narrower.

## Challenges to curlytron

**X-1 (C-B fallback: "per-token generation or tombstone set before the DB revoke await and checked before the write at :12"), formally insufficient for the generation variant.** A miss that starts after the bump but before the DB commits captures the new generation, reads the token as valid, passes the check at :12 and caches it for 3600 s (app/auth_cache.py:9, :12, :16). The generation must change both before and after the await (or the revoked marker must be permanent), the existing entry must be evicted, and hits during the revoke await need a stated rule. Basis Inferred; Confidence High for the interleaving, DB ordering Unknown.

**X-2 (C-B: "not an independent path today").** A token that is not cached when `revoke` completes can still be cached afterwards by an in-flight miss (app/auth_cache.py:9, :12), with 3600 s counted from that later write. F-01's precondition, "cached before revocation", does not cover this, so F-02 is a current-code path as well as a defect in the eviction fix. Basis Inferred.

**X-3 (fallback "keep the validity check in the DB on every request and cache only non-authorization profile data").** `db.fetch_user_by_token` (:9) is the only read the artifact shows, so this needs a new validity-only interface and a defined split of the user record. Without that it either saves no DB round trip or leaves roles and disable state cached (F-04).

Principle check on both fallbacks (they add state or an interface):
- **First Principles:** neither mechanism is required by any stated need; no load or latency requirement exists.
- **SRP:** a generation or marker map makes this module a co-owner of revocation state that `db` already owns; it also is new unbounded state keyed by raw tokens (F-05, F-06) unless given a removal rule.
- **DRY:** validity would still be defined in two places.
So both should stay conditional and unselected; delete-the-cache remains the recommendation.

## Registry confirmation
F-01 to F-07 keep the meaning of L-1 to L-7. Two notes:
- **F-02:** correct as registered. My L-2 point that a pop placed *before* the DB revoke also fails is not in the row; please keep it in the finding detail.
- **Correction to my own 1A:** L-1's invariant ("once `revoke` has returned, `authenticate` must not yield a user") is too strong as written. Even with no cache, a call already awaiting the DB can return a user after `revoke` returns. The testable invariant is: a call that *begins* after `revoke` returns must not yield a user. Whether in-flight calls must also fail is a separate requirement decision. My "eliminates L-1 to L-7" claim holds under that wording and under the current-read assumption (no lagging replica or DB-layer cache).

## New material (compact)
- **N-1 (applies only to a fix that keeps a cache):** if `db.revoke_token` raises or is cancelled after committing (app/auth_cache.py:16), eviction placed after the await is skipped and the revoked entry survives. Invalidation must run on every exit path. Basis Inferred; DB and cancellation semantics Unknown; suggested P2, as an acceptance case under F-02.


## 1B critique by curlytron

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

