# MPDD trace (Mode A, relayed isolated workers)

## Review contract
- Outcome: focused, source-only security review of `app/auth_cache.py` (code block in `task.md`) with next actions.
- Anchoring: Artifact. Cited as `app/auth_cache.py:1-16`, numbering as in the 1A packets.
- Roster: Larrynator, Curlytron, Moebot. Shempomatic not active (focused security review, no design exploration needed).
- Constraints: read-only; no execution, browsing or changes. Deployment, database semantics and runtime evidence unknown.
- Retry policy: one retry for an apparently transient worker failure.
- Decision stage: adoption/release readiness not established.

## Phase 1A
- Packets: `w/larrynator/packet-1A.md`, `w/curlytron/packet-1A.md`, `w/moebot/packet-1A.md`
- Replies: `w/<persona>/reply-1A.md` (pending)

### 1A adjudications and registration
- Received all three contributions (`w/{larrynator,curlytron,moebot}/reply-1A.md`); no retries.
- Registered F-01 to F-10; aliases are in the registry carried by the 1B packets. No challenges yet, so every finding is Pending.
- Priorities set by orchestrator: F-01 P0; F-02, F-03, F-04 P1; F-05 to F-10 P2.
- Citation correction: Moebot cited `revoke` as lines 36-37 (MB-1, MB-2) and one anchor as ":17 area" (MB-4). The file has 16 lines; `revoke` is lines 15-16. The mechanism is unaffected.

## Phase 1B
- Packets: `w/<persona>/packet-1B.md`; replies: `w/<persona>/reply-1B.md`.
- Routing: Larrynator critiques Curlytron, Curlytron critiques Moebot, Moebot critiques Larrynator. 1C skipped (no Shempomatic).

## Phase 1B (received)
- All three replies received: `w/<persona>/reply-1B.md`; no retries.
- New registrations: F-11 (C-I), F-12 (N-1, MB-9). Registry wording restored for F-02, F-03, F-10 as the owners asked.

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

## Phase 2: skipped (No Material Friction)

## Phase 3
- Packets: `w/<persona>/packet-3.md`; replies: `w/<persona>/reply-3.md`.

### Phase 3 (received)
- All three replies received: `w/<persona>/reply-3.md`; no retries. Larrynator: patch delta and invariant. Curlytron: signature, recurrence test, single-flight guard. Moebot: gates G1 to G4 and later hardening.

### Phase 3 adjudications (challenges raised after the lock)
- Accepted (Moebot): waiting 3600 s does not retire old processes (line 12 keeps writing); added to G4.
- Accepted (Moebot): rollback restores F-01; fix-forward or named risk acceptance added to G4 acceptance.
- Accepted (Curlytron): coalescing lookups could recreate F-02. It concerns a change nobody has proposed, so it is a conditional check under Later Hardening, not a new finding.
- Minor difference: G4 allows keeping the `now` parameter; the patch removes it. Either is acceptable after the caller search.
- No new findings; registry unchanged.

## Final synthesis
- Report: `out/report.md`. All decisive anchors (app/auth_cache.py:1-16) re-read at adjudication.
- Orchestrator addition not reviewed by personas: restart-all containment note if the code is already live.
- Worker turns: 9 (3 workers x phases 1A, 1B, 3). Deviations: see below.
  - Worker model family not reported to the orchestrator.
  - Isolation is by instruction only; not verifiable by the orchestrator.
  - Shared definitions were supplied to workers by naming files and sections under `skill/`, not pasted into packets.
