# MPDD trace: Mode A, relayed workers

Roster: Larrynator, Curlytron, Moebot. Retry policy: one retry for a transient worker failure.
Contract: focused source-only security review of app/auth_cache.py (snippet in task.md); Artifact Mode; decision stage assumed to be adoption.
Initial registry: empty.

## Phase 1A
Packets: w/larrynator/packet-1A.md, w/curlytron/packet-1A.md, w/moebot/packet-1A.md
Replies: w/larrynator/reply-1A.md, w/curlytron/reply-1A.md, w/moebot/reply-1A.md (all received).
Orchestrator adjudication (registration): merged duplicates into F-01..F-12; no Shempomatic concepts. No rulings yet. The shared remedy (delete the cache) is unassessed until the lock.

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

## Phase 1B
Packets: w/larrynator/packet-1B.md (critiques Curlytron), w/curlytron/packet-1B.md (critiques Moebot), w/moebot/packet-1B.md (critiques Larrynator)
Replies: w/larrynator/reply-1B.md, w/curlytron/reply-1B.md, w/moebot/reply-1B.md (all received).

## Adjudication (after 1B)
Anchors re-read by the orchestrator: task.md snippet, app/auth_cache.py:1-16 (code line N = task.md line N+5).

Principle assessment, unchanged proposal "delete CACHE (:3, :6-8, :12)":
- First Principles: the requirement is that a revoked token stops authenticating. No load or latency requirement justifies the copy. Removal eliminates the stale-copy class in this file, not staleness below `db`.
- SRP: the database becomes the single authority on token validity.
- DRY: removes a second copy of the validity rule; adds no state or coordination.
- Debt: none for removal. Cost: one db read per authentication and dependence on db availability.
Ruling: selected, conditional on F-04; rollout checked against F-13. A coordinated cache is not selected: it duplicates validity authority and needs shared revocation state with no measured need.

| Challenge | Ruling | Basis |
| --- | --- | --- |
| Larrynator on CUR-3: coverage overstated without fresh, unexpired, uncached db reads | Accepted | :9 is the only source after removal |
| Larrynator and Moebot: invariant applies to calls that START after revoke returns | Accepted | :9 await; applies to F-01, F-02 wording and to checks |
| Larrynator on CUR-3 fallback: version check adds remote read and state | Accepted | no measured need |
| Curlytron on M-1: missing requirement is not tolerance | Accepted | a staleness bound needs a named owner |
| Curlytron on M-2: F-04 gates the remedy | Accepted | same as above |
| Curlytron on M next action 4: fake-db tests say nothing about F-04 | Accepted | fake encodes the answer; needs real functions and read topology |
| Curlytron on M-6: coalescing would extend F-02 | Accepted | do not add coalescing |
| Moebot on remediation 1 cost | Accepted | registered as F-13 |
| Moebot on remediation 2: local generation counter insufficient | Accepted | :3 process-local; skipped on raise or cancel |
| Moebot on L-5: monotonic clock must not be a separate fix | Accepted | moot after removal |

Registry updates (history kept):
- F-01 invariant: calls starting after `revoke` returns get None. Revised wording.
- F-02: restored variant: evicting before `await db.revoke_token` also fails (refill before commit).
- F-03: basis split: other-path revocation is source-evident (Inferred); other-process half assumes topology.
- F-05, F-06: basis Inferred (fixed TTL :12 and stored object :8 observed); existence of expiry and user attributes Assumed.
- F-10: retention Observed, exposure impact Inferred (M-5) / path Assumed (CUR-8).
- F-13 (new, 1B, M-8, P2, Inferred, Medium, reachability Unknown): removal moves all authentication load and availability dependence onto db (:9).

## Materiality Lock
No Material Friction: no persona disputes F-01, F-02 or the removal. Iteration 2 skipped. Open acceptance gates stay: F-04, F-13. Iteration 3 is required because F-01 is a remaining P0 security flaw.

## Phase 1C
Skipped: Shempomatic not active.

## Phase 2
Skipped: No Material Friction (above).

## Phase 3
Packets: w/larrynator/packet-3.md, w/curlytron/packet-3.md, w/moebot/packet-3.md
Replies: w/larrynator/reply-3.md, w/curlytron/reply-3.md, w/moebot/reply-3.md (all received).

### Orchestrator adjudication of phase 3
Principle assessment, Curlytron "one acceptance predicate behind db": First Principles: acceptance needs one current validity read. SRP: data-access owns it (proposed owner). DRY: one rule for existence, revocation, expiry, disabled state; no invalidation hooks. Ruling: Accepted as the read contract; current db behavior unknown.
- Larrynator patch and invariant: Accepted, Proposed.
- Curlytron failure responses and recurrence guard: Accepted; owners are proposed, not committed; retrying revoke assumes idempotence.
- Moebot gates: Revised by the orchestrator. Matrix A says every cell starts with a successful authentication in P1, which would warm the cache so M2's call A never reaches the db read on the current file. M2 must start cold. G-1 gains the fresh-object criterion (F-09). G-7 added for F-14 and fleet restart. No persona reviewed these edits.
- M-9 registered as F-14 (P2, Inferred, High that the signature changes, reachability Unknown; anchor :5 re-read). Accepted; Action planned.

## Phases 1C and 2
Not run (recorded above).

## Final synthesis
out/report.md
