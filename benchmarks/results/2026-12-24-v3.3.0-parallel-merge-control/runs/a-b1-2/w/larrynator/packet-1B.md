# Packet 1B for Larrynator: Informed critique

Continue as Larrynator. Same access limits as 1A (skill/, task.md, w/larrynator/ only; no execution; write only your reply). Cite source as app/auth_cache.py:N (snippet in task.md, lines 1-16).

## Your task
Critique Curlytron: challenge Curlytron's formal validity, hidden state complexity, or unstated invariants. Use 1 to 2 sharp sentences per material challenge. Label each challenge (e.g. L-X1) with the F-id it targets. Do not manufacture disagreement; concede where the evidence holds.
Then confirm that the registry kept the meaning of your own findings (report any change), and give any position you dissent on (priority, mechanism, remedy). Submit any new material finding as a compact entry with alias and basis. Before supporting or rejecting a material remedy (R-1, R-2 or your own), apply the Remediation Principle Check from skill/SKILL.md once if not already done.

Write to w/larrynator/reply-1B.md.

## Registry (orchestrator-assigned; nothing adjudicated yet)
| id | parent_id | originating_round | mechanism | evidence_state (basis / support) | confidence | reachability | priority | status (adjudication / disposition) |
|---|---|---|---|---|---|---|---|---|
| F-01 (L-1, C-1, M-1) | - | 1A | revoke() writes only the DB (:15-16); cached hit (:6-8) keeps authenticating up to 3600 s from the cache write | Observed / Unreviewed | High | path direct in one process; deployment unknown | P0 | Pending / Unresolved |
| F-02 (L-2, C-2, M-2) | - | 1A | lookup suspended at :9 resumes after revoke and writes the pre-revocation user at :12, even if eviction is added | Inferred / Unreviewed | High permitted; occurrence unknown | needs concurrency and pre-revoke read delivered late | P1 | Pending / Unresolved |
| F-03 (L-3, C-5, M-3) | - | 1A | process-local CACHE (:3) is not reached by revocation in another process or outside revoke() | Inferred / Unreviewed | High mechanism | Unknown | P1 | Pending / Unresolved |
| F-04 (L-4, M-4, part C-6) | - | 1A | fixed 3600 s TTL (:12) ignores a shorter token expiry | Inferred / Unreviewed | Medium | Unknown | P1 | Pending / Unresolved |
| F-05 (L-5, M-5, part C-6) | - | 1A | cached user snapshot (:8, :12) hides account disable or role reduction | Inferred / Unreviewed | Medium | Unknown | P1 | Pending / Unresolved |
| F-06 (L-6, M-6, part C-8) | - | 1A | entries never evicted or bounded; None result (:10-11) leaves stale entry; memory grows with valid tokens seen | Observed / Unreviewed | High | reachable; impact unknown | P2 | Pending / Unresolved |
| F-07 (L-7, M-8, part C-8) | - | 1A | raw bearer tokens retained as dict keys (:12) | retention Observed, exposure Inferred / Unreviewed | Medium | Unknown | P2 | Pending / Unresolved |
| F-08 (L-8, M-9, part C-9) | - | 1A | wall-clock expiry; backward clock step extends acceptance (:5, :7, :12) | Inferred / Unreviewed | Medium-High | Unknown | P2 | Pending / Unresolved |
| F-09 (C-4) | - | 1A | whether fetch_user_by_token rejects revoked/expired tokens is unshown; if not, removing the cache does not fix revocation | Assumed / Unreviewed | Low that defective | Unknown | P1 | Pending / Unresolved |
| F-10 (C-7) | - | 1A | cache keyed by token only, not by db; cross-db (tenant) acceptance if one process serves several | Inferred / Unreviewed | Medium mechanism | Unknown | P2 | Pending / Unresolved |
| F-11 (M-10) | - | 1A | same mutable user object returned to all callers; one request's mutation visible to later ones | Inferred / Unreviewed | Low-Medium | Unknown | P2 | Pending / Unresolved |
| F-12 (part C-9) | - | 1A | expiry stamped after the lookup returns, so staleness is measured from later than the DB read | Inferred / Unreviewed | Medium | Unknown | P2 | Pending / Unresolved |
| F-13 (M-7) | - | 1A | no negative caching or throttling in this code; every unknown token costs a DB call (:9) | Inferred / Unreviewed | Medium | Unknown (upstream limits unknown) | P2 | Pending / Unresolved |

Remediation proposals (not findings): R-1 remove the positive cache (L, C-3, M; preferred by all three, Proposed). R-2 if a cache is required: owner-defined max revocation delay, then a short TTL as stated bound or an authoritative version check per hit (Proposed).

## All 1A contributions, complete

---
### Larrynator 1A

# Larrynator 1A: independent analysis

Artifact Mode. Source-only: nothing executed, nothing changed. Evidence basis: task.md snippet as `app/auth_cache.py`.

Invariant under test: once revocation of token T completes, no later `authenticate(T)` returns a user. The snippet states no invariant, so this is Assumed as the ordinary meaning of `revoke`.

## Expanded findings

### L-1: Revocation does not invalidate the positive cache (suggested P0)
- **Anchor:** `app/auth_cache.py:15-16` writes only to the DB. `:6-8` returns a cached user without consulting the DB. `:12` sets a 3600 s lifetime.
- **Invariant violated:** revoked credentials must not authenticate. `CACHE` is a second authority that the revocation transition never updates.
- **Failure state:** authenticate(T) succeeds and caches; revoke(T) completes; authenticate(T) still returns the user until `expires`, up to 3600 s after the cache write. A holder of a revoked token can do this.
- **Basis:** Observed (control flow). **Confidence:** High. **Reachability:** reachable in one process whenever T was cached before revocation. Traffic and deployment are Unknown.

### L-2: An in-flight lookup can re-cache T after revocation (suggested P1)
- **Anchor:** `:9` suspends between the DB read and the cache write at `:12`, with no recheck or ordering against `revoke` (`:15-16`).
- **Failure state:** authenticate(T) misses and reads "valid"; revoke(T) commits, and even a cache pop runs; the lookup then resumes and writes T with a fresh 3600 s lifetime. All later calls accept T.
- **Consequence for the fix:** adding `CACHE.pop` to `revoke` does not close this. Popping only before the DB await lets a concurrent miss repopulate from the not-yet-revoked DB. Popping only after it is skipped if `revoke_token` raises or is cancelled after committing.
- **Basis:** Inferred. **Confidence:** High that the interleaving is permitted by the code. **Reachability:** needs concurrent calls and a DB that can deliver the pre-revocation result after revocation completes; database semantics are Unknown.

### L-3: A process-local cache has no channel for revocations made elsewhere (suggested P1)
- **Anchor:** `:3` is a module-level dict; `:6-8` trusts it.
- **Failure state:** with several workers or hosts, `revoke` handled by one leaves the others' entries live. The same applies to any revocation or account disablement that bypasses `revoke` (admin action, direct DB write).
- **Basis:** Inferred. **Confidence:** High for the mechanism. **Reachability:** Unknown (deployment and other revocation paths unknown).

## Other material findings (compact)

| Alias | Mechanism | Basis | Confidence | Reachability | Suggested priority |
| --- | --- | --- | --- | --- | --- |
| L-4 | `:12` fixes the lifetime at now+3600 regardless of the token's own expiry; a token expiring sooner stays accepted | Inferred (assumes tokens can expire and the DB enforces it) | Medium | Unknown | P1 |
| L-5 | `:8` serves the `user` snapshot, so role or permission reductions are not seen for up to 3600 s if callers authorize from it | Inferred | Medium | Unknown | P1 |
| L-6 | `:12` entries are never evicted; `:7` expiry only triggers a refetch, and a None result (`:10-11`) leaves the stale entry. Growth is bounded only by distinct tokens that ever authenticated | Observed | High | Reachable; exhaustion impact Unknown | P2 |
| L-7 | `:12` retains raw bearer tokens as dictionary keys, extending their exposure in memory or dumps | Observed retention; exposure Inferred | Medium | Unknown | P2 |
| L-8 | `:5,7,12` use wall-clock time; a backward clock step extends acceptance | Inferred | High | Unknown | P2 |

L-4 and L-5 describe staleness from the same cache; they are kept separate because their triggers differ.

## Recommended actions (all Proposed, unimplemented)

1. **Preferred: remove the positive cache** (`:3, :6-8, :12`) and ask the DB on every call. This eliminates the L-1, L-2, L-3, L-5, L-6, L-7 and L-8 mechanisms, and L-4 if the DB enforces expiry. It assumes `fetch_user_by_token` rejects revoked tokens consistently after `revoke_token` returns, which must be confirmed. Cost: one DB read per request; capacity is Unknown.
   - Principle check: the DB is the single authority for validity. The cache duplicates that rule and nothing supplied requires it.
2. **Only if a measured latency or load requirement demands a cache:** define a maximum revocation delay (an owner's decision; do not assume one), then either accept a short TTL as that stated bound or use an authoritative revocation version checked on each hit. A short TTL bounds L-1 and L-3 but does not remove them, and the bound must be measured from the DB read, not from the cache write. A local pop plus in-process generation counter can address L-1 and L-2 in one process only.
3. **Proposed checks:** (a) authenticate, revoke, authenticate returns None; (b) hold the fetch open, revoke, release, then assert later calls return None; (c) revoke through a second process or directly in the DB, assert rejection; (d) a token expiring inside the TTL is rejected after expiry. Check (b) should also state what the already in-flight call may return.

## Unknowns
Deployment topology, DB consistency and read-replica behavior, token expiry semantics, what `user` carries, and whether callers or a gateway add their own revocation check.


---
### Curlytron 1A

# Curlytron 1A: Independent analysis (blind)

Scope: app/auth_cache.py:1-35 as supplied in task.md. Artifact mode. Source-only: nothing executed or applied. All checks below are Proposed.

## Expanded findings

### C-1: Revocation never reaches the cache
- **Anchor:** app/auth_cache.py:6-8, 12, 15-16.
- **Chain:** A token authenticates once and is cached for 3600 s (line 12). `revoke` calls only `db.revoke_token` (line 16). Later calls return at line 8 without asking `db`.
- **Impact:** A holder of a revoked token stays authenticated in that process until the entry expires, up to about 3600 s. Anyone who used a stolen token just before revocation keeps access.
- **Basis:** Observed (no eviction or recheck anywhere in the snippet). Confidence High. Reachability: the code path is direct; deployment exposure is unknown. Suggested priority P0 for release.

### C-2: A lookup in flight can re-cache a revoked token, so eviction alone does not fix C-1
- **Anchor:** app/auth_cache.py:9, 12, 16.
- **Chain:** A valid-token request suspends at line 9 and its read sees the token as valid. `revoke` commits, and even evicts if eviction is added. The request then resumes and writes the stale user at line 12 with a fresh 3600 s TTL. An actor who expects revocation could keep requests in flight to widen the window.
- **Impact:** A completed revocation is silently undone for up to another hour. Evicting before line 16 is worse, because any request during the await can refill the cache.
- **Basis:** Inferred (depends on `db` allowing a pre-revoke read result to arrive after the revoke completes; database semantics unknown). Confidence High that the interleaving is permitted by the source; Medium that it occurs in a given deployment. Suggested priority P1, gated: any fix that keeps the cache must be tested against it.

### C-3: Structural unification: delete the positive cache and keep one revocation authority
- **Anchor:** app/auth_cache.py:3, 6-8, 12.
- **Proposal:** Remove `CACHE`, so `authenticate` is `fetch_user_by_token` plus the None check. `CACHE` is a second, unsynchronized copy of "is this token valid", which `db` already owns.
- **Effect:** Removes C-1, C-2 and C-5 to C-8 by design, with no new state, locks or invalidation channel.
- **Principle check:** First Principles: no requirement for caching is supplied. SRP: validity belongs to `db`. DRY: the duplicated knowledge is token validity.
- **Trade-off and residual:** One DB read per request; load and latency needs are unknown. It also assumes `fetch_user_by_token` returns None for revoked (and expired) tokens, which the snippet does not show. A request already past its read can still complete once.
- **If caching is a real requirement:** it needs an explicit, accepted staleness bound, or a revocation-version check against the authority on each hit plus capture of that version before line 9. A local `CACHE.pop` or a per-process generation counter does not cover other processes.
- **Basis:** Inferred. Confidence High for the failure classes removed. Suggested priority P1.

## Other material findings (compact)

| Alias | Anchor | Mechanism | Basis | Conf. | Reachability | Priority |
| --- | --- | --- | --- | --- | --- | --- |
| C-4 | :9-10 | Whether `fetch_user_by_token` rejects revoked or expired tokens is unshown. If it does not, revocation fails even without the cache. | Assumed (contract unknown) | Low that it is defective | Unknown | P1, decision gate |
| C-5 | :3, :15-16 | `CACHE` is per process. With several workers or hosts, even a correct local eviction in `revoke` leaves other processes accepting the token. Revocation done outside `revoke` (admin tool, direct DB change) also bypasses it. | Inferred | High for the mechanism | Unknown (deployment) | P1 |
| C-6 | :7-8, :12 | The whole `user` object is cached for 3600 s, so disabling an account or downgrading roles is not seen. The TTL also ignores any shorter token expiry held by `db`. | Inferred | Medium | Depends on what `user` carries and on `db` | P1 |
| C-7 | :3, :6, :12 | The cache is keyed by token only, not by `db`. If one process serves several `db` instances (tenants, environments), a token cached from one authenticates against another. | Inferred | Medium for the mechanism | Unknown; no evidence of multiple `db` | P2 |
| C-8 | :3, :7, :12 | Entries are never deleted; expired ones remain until that token is looked up successfully again. Memory grows with the number of distinct valid tokens, and raw bearer tokens, including revoked ones, stay in process memory. | Observed | High | Growth rate unknown | P2 |
| C-9 | :5, :7, :12 | Expiry uses wall-clock `time.time`; a backward clock step lengthens entry life. Expiry is also stamped after the lookup returns, so staleness is measured from later than the read. | Inferred | Medium | Unknown | P2 |

## Recommended next actions
1. Hold release on C-1.
2. Preferred fix: remove the cache (C-3). Tradeoff: more DB reads.
3. Confirm the `fetch_user_by_token` contract for revoked and expired tokens (C-4).
4. Proposed checks, not run: authenticate, revoke, authenticate expects None; then the same with a lookup held open across `revoke`, using a fake `db` with a controllable await.

## Coverage
Focused review of the snippet only. Not inspected: `db` implementation, callers, transport, token generation and storage, deployment, runtime behavior.


---
### Moebot 1A

# Moebot 1A: independent analysis (blind, source-only)

Artifact: `app/auth_cache.py` (snippet in task.md). Mode: Artifact. Nothing executed or changed. No peer output seen. Priorities are suggestions.

## Expanded findings

**M-1: Revocation never reaches the cache (suggest P0)**
- `app/auth_cache.py:15-16` calls only `db.revoke_token(token)`; `:6-8` returns the cached user without asking the DB -> a token revoked after being cached keeps authenticating for up to 3600 s from the cache write (`:12`) -> the holder of a leaked or logged-out token keeps that user's access. Pressing "revoke" during an incident appears to succeed while access continues.
- Basis: Observed (control flow). Assumption: `db.revoke_token` cannot reach `CACHE` (nothing in the snippet passes it in). Confidence: High. Reachability: any process that cached the token before revocation and receives it again before expiry.

**M-2: An in-flight authentication can re-cache a token after revocation (suggest P1)**
- `:9` awaits the DB; `revoke` can complete during that await; `:12` then stores the pre-revocation user with a fresh 3600 s TTL -> the obvious patch (`CACHE.pop` inside `revoke`) still leaves a revoked token live for up to an hour. A token holder can widen the chance by sending requests continuously while revocation happens.
- Basis: Inferred (asyncio interleaving; needs the fetch to read pre-revocation state). Confidence: Medium-High. Reachability: Unknown (DB ordering/isolation and concurrency unknown). This constrains M-1's remedy: eviction before or after the DB call is not enough on its own.

**M-3: The cache is process-local and blind to other revocation paths (suggest P1)**
- `:3` `CACHE` lives in one interpreter; other workers or hosts, and any revocation or account disable done outside this `revoke` (admin tool, direct DB write, another service), cannot evict it -> revocation behaves differently depending on which worker answers; at 2 AM it looks intermittent. A restart of every worker is the only flush visible in this code.
- Basis: Observed (process-local dict); multi-process deployment and other revocation paths are Assumed. Confidence: High on the mechanism. Reachability: Unknown.

## Other findings (compact)

| alias | finding | basis / confidence / reachability | priority |
|---|---|---|---|
| M-4 | `:12` sets TTL to now+3600 regardless of the token's own expiry; a token expiring in the DB sooner stays accepted from cache. | Inferred / High on the code / Unknown (whether tokens expire and whether `fetch_user_by_token` enforces it) | P1 |
| M-5 | `:8`, `:13` cache the whole user object for up to 1 h; disable, deletion or role downgrade is not seen. | Inferred / Medium / Unknown (what `user` carries and who reads it) | P1 |
| M-6 | `CACHE` has no size bound or sweep. Expired entries are removed only by overwrite; `:10-11` returns without popping a stale entry. Memory grows with distinct valid tokens seen over the process lifetime. Invalid tokens are not cached, so random-token floods do not grow it. | Observed / High / growth rate Unknown | P2 |
| M-7 | No negative caching or throttling here: every unknown or revoked-and-expired token costs a DB call (`:9`). Upstream rate limiting is unknown. | Inferred / Medium / Unknown | P2 |
| M-8 | Raw bearer tokens are retained as dict keys (`:12`); heap dumps or debug inspection of `CACHE` expose live credentials. | Observed (retention); exposure Inferred / Medium / Unknown | P2 |
| M-9 | `:7`, `:12` use wall-clock `time.time`; a backward clock step lengthens every cached entry's life. | Inferred / High on mechanism / low likelihood, Unknown | P2 |
| M-10 | The same `user` object is returned to every caller (`:8`); if it is mutable, one request's mutation (for example added permissions) is visible to later requests. | Inferred / Low-Medium / Unknown | P2 |

## Recommended next actions (Proposed, unverified)

1. **Remove the cache** (`:3`, `:6-8`, `:12`) and ask the DB on each request. Recommended. It eliminates M-1, M-2, M-3, M-5, M-6, M-8, M-9 and M-10, and M-4 if the DB enforces expiry. Tradeoff: one DB read per authentication. No load requirement in the inputs justifies the cache.
   - First principles: the requirement is that a revoked token stops authenticating; a cache is a second copy of validity that must be kept in step. SRP: the DB (the revocation writer) owns validity. DRY: removes the duplicate of that rule.
2. Only if measured load requires caching: first decide the acceptable revocation staleness. If it is zero, a local evict is insufficient; it needs a revocation/version check against an authoritative shared source on each hit, which may cost as much as the lookup it saves. If it is nonzero, set a short TTL to that bound, cap TTL at token expiry, bound the size, and measure the TTL from before the fetch.
3. Do not ship "`CACHE.pop` in `revoke`" as the whole fix (M-2, M-3).

## Checks and decisions (Proposed)

- G-1 (M-1): authenticate T, revoke T, authenticate T with a fake DB and frozen `now`; must return `None`. Expected to fail on the current source; not run.
- G-2 (M-2): hold `fetch_user_by_token` after it has read the valid state, complete `revoke`, release, then authenticate again; the second call must return `None`.
- G-3 (M-3, M-4): owner states the worker topology, all revocation paths, token expiry semantics and allowed revocation delay.

