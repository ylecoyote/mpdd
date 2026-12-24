# Packet 3: Moebot (delta-only remediation)

Artifact: Decision Gates for F-01, F-02, F-03, F-04, F-05, F-06 and F-13 (claim, method, acceptance criterion, evidence status, value, consequence of failure; explicit cells for any empirical matrix) plus rollout and fail-closed checks. Leave unknown thresholds as open decisions.
At most three new bullets, about 180 words excluding code, decision gates and matrices. New detail only. Submit any new material finding compactly. Same permissions and constraints as before. Reply in w/moebot/reply-3.md.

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

## Current registry
As in packet-1B.md, with the updates and F-13 above.

## Full 1B contribution: larrynator

# Reply 1B: Larrynator (cross-critique, source only)

## Challenges to Curlytron

- **CUR-3 coverage is overstated:** deleting `:6-8` and `:12` removes CUR-1, CUR-2 and CUR-6 outright, but it covers CUR-4, CUR-5 and CUR-7 only if `fetch_user_by_token` (`:9`) reads current state, enforces expiry and returns a fresh object. A replica, identity map or cache inside `db` would keep the failure, so the stated precondition should include object freshness and no hidden caching.
- **CUR-3 invariant needs a boundary (this also corrects my L-1 and L-2 wording):** even without a cache, a request whose `:9` read precedes the revocation commit can return the user after `revoke` returns. The testable invariant is "calls to `authenticate` that *start* after `revoke` returns get `None`", so a check that releases an already in-flight call and expects `None` from that same call would fail the recommended fix too.
- **CUR-3 cache fallback:** a shared revocation-version check on every hit (`:6-8`) adds a remote read per request plus a new invalidation state that every revocation path must write. By First Principles, SRP and DRY, it is justified only if that check is measurably much cheaper than `:9` and one owner covers all revocation paths; neither is established.

Conceded: CUR-1, CUR-2 (including the pop-before and pop-after variants), and the preferred removal itself.

## Registry fidelity

My findings keep their meaning, including the split of L-4 into F-05 and F-06. One refinement to F-03: revocation by another path (for example, direct DB change while this process holds the entry at `:6-8`) does not depend on multi-process topology. Only the other-process half is conditional on deployment. The mechanism text already names both, so only the "Assumed topology" label is too narrow.

## New findings

None.

## Full 1B contribution: curlytron

# Curlytron 1B: cross-critique of Moebot (source-only, nothing executed)

## Challenges

1. **M-1, "assumption to confirm: revocation sooner than 1 hour" (`:12`, `:15-16`):** The question should not soften F-01, since a `revoke` operation that leaves the token usable is a defect for adoption unless a named owner accepts a staleness bound. A missing requirement is not tolerance.

2. **M-2 and next action 3, "database is the single authority" (`:9`):** I support deletion, but it restores revocation only if F-04 holds. A lagging replica or a cache inside `db` would be a surviving second copy, so F-04 must gate the remedy and not sit beside it.

3. **Next action 4, regression checks (`:9`, `:16`):** Once the cache is gone, checks (a) and (b) against a fake `db` pass because of how the fake is written, and say nothing about F-04. At least check (a) needs the real `fetch_user_by_token` and `revoke_token` against the deployed read topology.

4. **M-6, coalescing (`:6-9`):** Agreed that it should not be added, for a stronger reason: a caller arriving after `revoke` could join a fetch started before it and receive the revoked user, which extends F-02 to requests that never read stale data themselves.

## Concessions
- **M-2, TTL counted from before `:9`:** Correct and worth keeping. If a cache is retained and reads are current, this bounds F-02, F-03 and F-12 staleness with no invalidation coordination, provided elapsed time is measured monotonically (M-7). It is containment within an owner-stated bound, not "revoked means rejected".
- M-3 and M-5: no material challenge. Hashing keys (M-5) does nothing for staleness or growth.

## Remediation assessment: delete the cache
- **First Principles:** It eliminates the stale-copy class in this file; it does not cover staleness below `db` (F-04).
- **SRP:** Validity is owned by the database alone.
- **DRY:** It removes the duplicated validity rule. No new state or coordination is added.
- **Open cost:** one read per authentication, unmeasured.

## Registry check
- **F-02:** Meaning kept, but one variant from CUR-2 was dropped: evicting **before** `await db.revoke_token` (`:16`) also fails, because a concurrent `authenticate` can refill the entry before the commit. Please restore it, so that "pop first" is not taken as the fix.
- **F-01, F-03, F-04, F-05, F-06, F-08, F-09, F-10:** my meaning is kept.

## New findings
None.

## Full 1B contribution: moebot

# Moebot: Iteration 1B (critique of Larrynator)

Source-only; nothing executed. Line numbers are app/auth_cache.py.

## Challenges

- **L-1 / F-01, L-2 / F-02:** Concede both, including that `CACHE.pop` alone leaves the :9 to :12 window open.
- **L-1 invariant:** "Once `revoke` returns, `authenticate` must not return a user" is too strong: with no cache at all, a call already suspended at :9 can still return the pre-revocation user after `revoke` (:16) finishes. State it for calls that *begin* after `revoke` returns, or the preferred fix fails its own invariant and the gated-fetch check expects the wrong result for the in-flight call (only the following call must be `None`).
- **Remediation 1, "removes L-1, L-2, L-4, L-5, L-6":** The token-expiry and user-state part of L-4 is removed only if :9 enforces or reflects them from a source that sees committed writes (F-04), so that check is a precondition of adopting the fix, not a side item.
- **Remediation 1, cost:** "One DB read per request" understates the operational change: every authentication now depends on DB latency and availability, where cached users currently ride through a blip. I still recommend removal, but the rollout needs a peak auth rate against DB headroom check and an explicit fail-closed decision on DB errors.
- **Remediation 2:** A revocation generation captured before :9 is another piece of process-local state: it cannot see other processes or other revocation paths, and if bumped only after `revoke_token` returns it is skipped on commit-then-raise or cancel. On First Principles, SRP and DRY it duplicates validity authority the DB already owns; do not offer it as a ready recipe without a measured need and a shared version checked on every hit.
- **L-5 / F-07:** Switching to `time.monotonic` is harmless but moot if the cache is deleted; do not let it become a separate patch that makes the cache look repaired.

## Registry check

Meaning of M-1, M-2 (F-02, F-03, F-12), M-3, M-6 and M-7 is kept. Two basis changes to report:
- F-05 / F-06: I registered M-4 as **Inferred** (confidence Medium); the registry shows Assumed. The fixed TTL (:12) and unchanged stored object (:8) are in source; only the existence of expiry and user attributes is assumed. I accept the split if that distinction is recorded.
- F-10: my M-5 had raw-token keys Observed and impact **Inferred**; the registry says Assumed exposure. No objection to the weaker label.

## New entry

- **M-8** (suggested P2; basis Inferred; confidence Medium; concerns the proposed removal): Deleting the cache moves all authentication traffic, including repeat valid tokens, onto `db.fetch_user_by_token` (:9). Capacity and latency headroom are Unknown; an overloaded DB would turn into auth-wide failures. Gate the rollout on a load check; this does not justify keeping the current cache.
