# Packet 3: curlytron

Phase 3, delta-only remediation and proof (your specification, Iteration 3). Same read limits and read-only rules; nothing is executed. Your assigned artifact: new simplifications or unifications only (for example what stops a second validity cache from recurring, or what happens to the signature and revoke wrapper), with concrete mechanics. Say so if there is nothing to add. At most three new bullets, about 180 words excluding code, gates and matrices. Do not restate converged analysis.

Write to w/curlytron/reply-3.md, then stop.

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


## 1B critique by moebot

# Reply 1B: moebot

## Challenges to larrynator

**CH-1 (L-1 invariant, L-2, F-01/F-02).** "Once `revoke(token)` has returned, `authenticate(token)` must not yield a user" cannot be met by cache removal alone: a call whose `db.fetch_user_by_token` (:9) read "valid" before the revoke committed can still return that user afterwards. Restate it for calls that start after `revoke` returns, and make treatment of in-flight calls a separate requirement decision (basis Inferred; DB ordering unknown).

**CH-2 (remediation 1).** Removing the cache is the right default, but "tradeoff: one DB read" understates the rollout risk: DB read volume rises by an unmeasured factor and cached tokens no longer ride out a DB outage. Release needs a load and DB-availability answer as a gate, so that an incident does not lead someone to put the unfixed cache back.

**CH-3 (remediation 2).** A generation check that only rejects stale writes (:12) does nothing to an entry written before another process revokes; the shared revocation state must also be read on every hit (:6-8), with defined fail-closed behavior when it is unreachable.
- Principle check, once: First Principles, this compensates for a copy that need not exist; SRP, it adds a second invalidation owner beside `db`; DRY, validity would live in `db`, the cache and the generation store. Reject unless measured load shows that a shared per-hit read is materially cheaper than `fetch_user_by_token`.

**CH-4 (proposed checks).** All three checks can pass in one process against a fake `db` while F-03, F-04 and a lagging replica remain. Add a two-process revoke case, a revocation made outside this `revoke`, and a run against the real `db` read path; without these, L-3 has no test.

No challenge to L-4 through L-7.

## New material finding

**MB-9 (parent F-01).** A candidate fix that evicts after `await db.revoke_token(token)` (:16) skips eviction if that await raises or is cancelled after the revoke has committed, leaving the revoked token cached while the DB shows it revoked. Any cache-keeping fix needs eviction in `finally` plus a fault-injection check. Basis: Inferred (failure semantics of `revoke_token` unknown). Confidence: Medium. Reachability: Unknown. P2, and moot if the cache is removed.

## Registry confirmation

Meaning of my findings was kept in F-01 to F-07. Corrections and changes:

1. **My anchor error:** in reply-1A, MB-1 and MB-2 cite `revoke` as app/auth_cache.py:36-37. The correct lines are **15-16** (I used line numbers of the packet file, not of the listing). The ":17 area" in MB-4 is also spurious; its anchors are :6-8 and :12. Mechanisms are unchanged.
2. **F-10:** my qualification was dropped. "Unknown/revoked tokens are never cached" holds only for a token with no existing entry; a token cached before revocation stays cached (F-01), and F-02 can cache one during revocation. Suggested wording: "a DB result of None is never cached."
3. **F-03:** my basis for MB-3 was Inferred; the registry has Assumed. I accept Assumed for topology and external revocation paths; the process-locality of :3 is Observed.
4. **F-02:** my High confidence was only that the source permits the interleaving; Medium for actual occurrence is consistent with that.

