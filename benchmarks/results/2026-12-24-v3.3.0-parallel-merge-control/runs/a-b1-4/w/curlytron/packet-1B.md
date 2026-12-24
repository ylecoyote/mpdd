# Packet: phase 1B (informed cross-critique) - Curlytron

Same review contract, constraints and permitted reads as your packet-1A.md. Shempomatic is not active. Do not execute code or apply changes.

## Task
- Challenge Moebot: conservative operational bottlenecks, with lateral architectural bypasses. Use 1-2 sharp sentences per material challenge; give each a short label. Concede where evidence resolves a concern; do not manufacture disagreement.
- Confirm the registry below kept the meaning of your own findings; report any change.
- Say whether you support or dispute each registered priority where it matters, and submit any new material finding compactly with an evidence basis.
- Apply the Remediation Principle Check (SKILL.md) to any architecturally consequential proposal you materially dispute or revise.

Write your reply to {workspace}/runs/a-b1-4/w/curlytron/reply-1B.md

## Registry after 1A (orchestrator priorities; challenges not yet ruled)
Line numbers count "import time" as 1. Moebot's 1A mixes these with task.md line numbers (its ":11-13" is snippet :6-8, its ":17" is snippet :12, ":12-13" is :7-8/:12); the registry uses snippet numbering. Mechanisms are unchanged.

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | - | 1A (L-1, CUR-1, M-1) | revoke (:15-16) never invalidates CACHE; a hit (:6-8) returns the user without db, up to 3600 s after fill (:12) | Observed code path, Inferred runtime; Unreviewed | High | single process, after one prior use; production callers unknown | P0 | Pending / Unresolved |
| F-02 | - | 1A (L-2, CUR-2 chain A, M-2) | fetch in flight at :9 reads pre-revoke state, resumes after revoke (and any eviction) and writes a fresh entry at :12; evicting before the await at :16 is also refillable | Inferred; Unreviewed | High not prevented by source, Medium practical | Unknown (timing, db semantics) | P1 | Pending / Unresolved |
| F-03 | - | 1A (L-3, CUR-2 chain B, M-3) | per-process CACHE (:3): other workers/replicas and direct db revocations never invalidate it | Observed process-local, Assumed deployment/writers; Unreviewed | High mechanism | Unknown | P1 | Pending / Unresolved |
| F-04 | - | 1A (L-4, CUR-4, M-6) | flat 3600 s lifetime ignores any token expiry | Assumed expiry semantics; Unreviewed | Low-Medium | Unknown | P1 | Pending / Unresolved |
| F-05 | - | 1A (L-5, CUR-5, M-6) | cached user snapshot hides disable, deletion, role or permission change up to 3600 s | Inferred; Unreviewed | Medium | Unknown (user contents) | P1 | Pending / Unresolved |
| F-06 | - | 1A (L-6, CUR-6, M-4) | no size bound or sweep; expired entries remain unless the same token refetches successfully | Observed no eviction, Inferred impact; Unreviewed | High mechanism, Low impact | depends on valid-token issuance | P2 | Pending / Unresolved |
| F-07 | - | 1A (L-7, CUR-7, M-7) | raw bearer tokens retained as dict keys past expiry/revocation | Observed retention, Assumed exposure; Unreviewed | Low-Medium | needs separate memory/debug disclosure | P2 | Pending / Unresolved |
| F-08 | - | 1A (L-8, CUR-8, M-8) | wall-clock time.time (:5,:7,:12); backward step extends entries | Inferred; Unreviewed | Medium | Unknown | P2 | Pending / Unresolved |
| F-09 | - | 1A (M-5) | no negative caching, single-flight or visible throttle (:9-11); unknown tokens and concurrent misses each query db | Inferred; Unreviewed | Medium-Low | upstream limits unknown | P2 | Pending / Unresolved |
| F-10 | - | 1A (M limits, CUR-3 assumption, L-3) | db.fetch_user_by_token may not reject revoked/expired tokens authoritatively (lagging replica or own cache), which would defeat cache removal | Assumed; Unreviewed | Low (no evidence either way) | Unknown (db not supplied) | P1 | Pending / Unresolved |


## Complete 1A contributions

### 1A contribution: larrynator

# Larrynator: Iteration 1A (independent analysis)

Artifact Mode, source only, nothing executed or changed. Lines are numbered from `import time` = 1.

Invariant under test (**Assumed** as the meaning of `revoke`): once `revoke(token)` has returned successfully, no later `authenticate(token)` returns a user.

## Expanded findings

### L-1: Revocation leaves the positive cache entry live (suggested P0)

- **Anchor:** `app/auth_cache.py:15-16` only calls `db.revoke_token`. `:7-8` returns the cached user without consulting `db`. `:12` sets a 3600 s lifetime.
- **Invariant violated:** cached authority must not outlive the authoritative revocation.
- **Failure state:** authenticate(T) at time t0 caches the user. revoke(T) succeeds. Every authenticate(T) in that process while `now() < expires` (up to 3600 s after the entry was written) still returns the user. A holder of a revoked token stays authenticated.
- **Basis:** Observed (no invalidation anywhere in the snippet). The accepted-after-revoke transition is Inferred by direct control flow. **Confidence:** High. **Reachability:** reachable through these two functions for any token used before revocation; how production callers reach them is unknown.

### L-2: An in-flight miss can re-cache a revoked token, so a simple `pop` does not close L-1 (suggested P1)

- **Anchor:** cache check at `:6-7`, `await` at `:9`, unconditional write at `:12`; `await` in revoke at `:16`.
- **Invariant violated:** check-then-act across a suspension point, with no ordering between the fill and the invalidation.
- **Failure state:** A misses and its `fetch_user_by_token` reads T as valid. B runs revoke(T) to completion, including any `CACHE.pop` added after `:16`. A resumes, passes `:10`, and writes the pre-revocation result at `:12`. T is accepted for a fresh 3600 s.
- Popping *before* the `await` at `:16` is weaker still: a miss during the revoke can read the not-yet-revoked row and refill.
- **Basis:** Inferred. It needs the fetch to observe pre-revoke state and resume after invalidation; `db` ordering and isolation are unknown. **Confidence:** High that the source does not prevent it; Medium on practical likelihood. **Reachability:** Unknown (depends on concurrency and timing; a token holder can attempt to provoke it by sending requests around revocation).

### L-3: Revocation authority is split, and local invalidation cannot reach all copies (suggested P1)

- **Anchor:** `:3` module-level `CACHE`; `:7-8` trusts it over `db`; `:15-16` is the only revocation path shown.
- **Invariant violated:** the authority that owns token validity (`db`) is not consulted when the decision is made.
- **Failure state:** with more than one process or replica, revoke handled by process P1 cannot clear P2's `CACHE`. A revocation or account disablement written to `db` by any other path (admin tool, another service) is likewise not seen until expiry.
- **Basis:** Assumed for multi-process deployment and other write paths (both unknown). The per-process scope of the dict is Observed. **Confidence:** High conditional on those assumptions.
- **Remediation (Proposed):** first choice is to delete the cache (`:3`, `:6-8`, `:12`) and validate against `db` on every call. This removes L-1, L-2 and L-3, assuming `db` reads are current after `revoke_token` commits (a lagging read replica would reopen the window; unknown).
  - First Principles: it eliminates the failure class instead of compensating for it. SRP: `db` becomes the single owner of validity. DRY: no second copy of revocation state.
  - Tradeoff: one `db` lookup per authentication; no load requirement or measurement was supplied to show the cache is needed.
  - If caching is required, the alternative needs a stated maximum revocation delay accepted by the risk owner, or a shared invalidation/version mechanism that also fences in-flight fills (L-2). A local `pop` or a shorter TTL alone only narrows the window.

## Other material findings (compact)

| Alias | Finding | Anchor | Basis / confidence | Suggested priority |
| --- | --- | --- | --- | --- |
| L-4 | Cache lifetime is a fixed 3600 s, independent of any token expiry. A token that expires in `db` (if tokens expire) stays accepted from cache. | `:7-8`, `:12` | Inferred; token expiry semantics unknown; Medium | P1 |
| L-5 | The cached `user` object is a snapshot: role, permission or disabled-state changes are not reflected for up to 3600 s. | `:8`, `:12` | Inferred; contents of `user` unknown; Medium | P1 |
| L-6 | Entries are never deleted or capped; an expired entry remains until the same token is fetched successfully again. Growth follows the number of distinct valid tokens seen (invalid ones are not cached, `:10-11`). | `:3`, `:12` | Observed for no eviction; impact depends on issuance rate, unknown; High / Low | P2 |
| L-7 | Raw bearer tokens are retained in process memory as keys, past expiry and revocation. Exposure needs a separate memory or debug disclosure. | `:3`, `:12` | Observed retention; exposure Assumed; Low | P2 |
| L-8 | Expiry uses wall-clock `time.time`; a backward clock step extends an entry beyond 3600 s. | `:5`, `:7`, `:12` | Inferred; Medium | P2 |

## Proposed checks (not executed)

1. authenticate, revoke, authenticate: the last call must return `None` (expected to fail on the current source).
2. Barrier-controlled interleaving: hold the fetch after it has read "valid", complete revoke, release it, then authenticate again: must return `None`.
3. If any cache remains: repeat check 1 across two processes, and with revocation written directly to `db`.


### 1A contribution: curlytron

# Curlytron, Iteration 1A

Artifact Mode. `app/auth_cache.py` as supplied in task.md. Source-only; nothing executed or changed.

## Expanded findings

### CUR-1: Revocation never reaches the cache (suggested P0)
- **Basis:** Observed for the code path; Inferred for the runtime consequence. **Confidence:** High.
- **Anchor -> chain:** `revoke` (app/auth_cache.py:15-16) only calls `db.revoke_token`. `authenticate` returns a live entry at app/auth_cache.py:6-8 without asking the database. So a holder authenticates once (cache filled at :12), the token is revoked, and the holder keeps being accepted.
- **Impact:** A revoked bearer token still authenticates for up to 3600 s after the cache fill, in any process that had cached it. A stolen token's holder can fill the cache before the revocation lands. Deployment reach is unknown; the single-process case needs no extra assumption beyond one prior use within the hour.

### CUR-2: Evicting inside `revoke` does not close the class (suggested P1; part of the CUR-1 release decision)
- **Basis:** Inferred. **Confidence:** High that the interleaving exists under asyncio; Medium on database read/commit semantics, which are unknown.
- **Chain A (race):** `authenticate` suspends at :9 after the database has read the token as valid. `revoke` commits at :16 and, in the obvious patch, pops the entry. `authenticate` resumes and writes the stale user at :12 with a fresh 3600 s lifetime (`now()` is evaluated after the await). The holder of a to-be-revoked token can try to provoke this by sending requests during revocation.
- **Chain B (other writers):** `CACHE` (:3) is per-process memory. Other workers or replicas, and any revocation that goes straight to the database (admin action, other service), never touch it. Whether such paths exist is Unknown.
- **Impact:** A one-line `CACHE.pop` can look like a fix while stale acceptance remains.

### CUR-3: Delete the cache instead of coordinating it (structural remediation, Proposed)
- **Anchor -> unification:** Token validity has two authorities: the database (:9, :16) and `CACHE` (:3, :12) with its own 3600 s rule. Remove :3, :6-8 and :12, so `authenticate` is `fetch_user_by_token` plus the `None` check, and `revoke` stays as it is.
- **First Principles:** the requirement is that a revoked token stops working; the cache only optimizes latency, and no load figure is supplied to justify it. **SRP:** the database becomes the sole owner of validity. **DRY:** one validity rule instead of two.
- **Impact:** Removes CUR-1, CUR-2 and the CUR-4 to CUR-7 items below. Cost is one lookup per request; acceptability is Unknown.
- **Assumption to check:** `fetch_user_by_token` returns `None` for revoked and expired tokens against an authoritative (not lagging replica or separately cached) read.
- **If a cache is proven necessary:** it may hold the user profile but the revocation/validity check must still hit the authority on each request. A TTL-only shortening merely bounds the exposure and needs an explicitly accepted revocation-delay requirement. Local eviction plus a per-token generation check around :9/:12 handles Chain A in one process only, not Chain B.

## Other material findings (compact)

| Alias | Mechanism | Basis | Confidence | Priority |
| --- | --- | --- | --- | --- |
| CUR-4 | The fixed 3600 s lifetime (:12) ignores the token's own expiry, so a token that expires sooner could keep authenticating. Whether tokens expire is unknown. | Assumed | Low | P1 |
| CUR-5 | User disablement, deletion or permission changes are not seen until the entry expires; the cached `user` (:7-8, :12) is stale authorization data. It depends on what callers read from `user`. | Inferred | Medium | P1 |
| CUR-6 | `CACHE` (:3, :12) has no size bound or sweep; expired entries stay unless the same token is re-fetched successfully. Only tokens the database accepts are inserted, so growth depends on how many valid tokens can be minted. | Observed (no eviction); Inferred (impact) | High / Low | P2 |
| CUR-7 | Raw bearer tokens are kept as dictionary keys (:12), past expiry, and are exposed to memory dumps or debug inspection of `CACHE`. | Observed | Medium | P2 |
| CUR-8 | Expiry uses wall-clock `time.time` (:5, :7, :12); a backward clock step lengthens entry life. A monotonic clock applies if a cache is kept. | Inferred | Medium | P2 |

## Recommended next actions
1. Hold release on CUR-1.
2. Prefer CUR-3 (remove the cache). If latency data argues against it, state the maximum tolerated revocation delay first.
3. Proposed checks, not run: authenticate, revoke, authenticate again (expect `None`); interleave `revoke` while the fake `db` fetch is suspended (expect later calls to return `None`); confirm `fetch_user_by_token` rejects revoked and expired tokens.


### 1A contribution: moebot

# Moebot — Iteration 1A (independent analysis)

Artifact Mode. Target: `app/auth_cache.py` as supplied in task.md. Source-only; nothing executed, no checks run. No peer output seen.

## Expanded findings

### M-1: Revocation does not invalidate the cache (suggested P0)
- **Anchor:** app/auth_cache.py:15-16 (`revoke` only calls `db.revoke_token`); :11-13 (a hit returns without consulting `db`); :17 (TTL 3600).
- **Failure:** A token is used, then revoked. Every later `authenticate` in that process returns the cached user until `expires`. No line in the file removes or overrides the entry.
- **Blast radius:** A holder of a leaked or revoked token keeps access for up to 3600 s after the token was last loaded. Incident response ("we revoked it") reports success while access continues.
- **Basis:** Observed (control flow). Inferred: exploitability, which needs a prior successful authentication in the same process. Confidence: High.
- **Note:** Popping the entry in `revoke` is not sufficient on its own, see M-2 and M-3.

### M-2: In-flight authentication can re-cache a revoked token (suggested P1)
- **Anchor:** app/auth_cache.py:9 (await), :17 (unconditional write), :16 (await).
- **Failure:** Request A misses and awaits the lookup, which reads the pre-revocation state. Revoke B then completes (including any eviction added to it). A resumes and writes a fresh 3600 s entry. `now()` at :17 is read after the await, so the TTL starts from the write, not from the DB read.
- **Blast radius:** The naive fix for M-1 still leaves a revoked token valid for up to an hour. An attacker who keeps sending requests during revocation raises the chance of hitting the window.
- **Basis:** Inferred. It depends on concurrent tasks on one loop and on DB ordering that is unknown. Confidence: Medium.

### M-3: Per-process cache; other workers and direct DB revocations are never invalidated (suggested P1)
- **Anchor:** app/auth_cache.py:3 (module-level dict), :16.
- **Failure:** With more than one worker or replica, a revoke handled by process X cannot evict Y's entry. A revocation made by an admin script, another service or a DB edit bypasses `revoke` entirely.
- **Blast radius:** Authorization depends on which replica the load balancer picks. An on-call engineer testing one replica can see "revoked" while others still accept the token. The only source-evident way to clear it is restarting every process.
- **Basis:** Observed (cache is process-local). Assumed: multiple processes or out-of-band revocation exist (deployment unknown). Confidence: High on mechanism, Unknown on reachability.

## Other material findings (compact)

- **M-4: Unbounded cache growth.** :3, :12, :17. An expired entry is replaced only if the same token is looked up again and still resolves; nothing deletes entries or caps size. Memory grows with the number of distinct valid tokens seen over process lifetime, faster with frequent rotation or cheap token issuance. Invalid tokens are not cached (:10-11). Observed mechanism; Inferred impact. Confidence High. P2.
- **M-5: No negative caching or visible throttle.** :9-11. Every unknown or revoked-and-evicted token costs a DB round trip, so random-token floods hit the DB. Concurrent misses for one token also each query (no single-flight). Upstream rate limiting is unknown. Inferred, Medium-Low. P2.
- **M-6: Token-intrinsic expiry and user changes can be outlived.** :12-13, :17. The entry gets a flat 3600 s regardless of the token's own expiry, and the cached `user` object is returned as is, so disable, role downgrade or deletion can lag by up to an hour. Whether tokens expire, or `user` carries privileges, is Assumed. Confidence Medium. P1 if either holds.
- **M-7: Raw bearer tokens retained as dictionary keys.** :17. Valid and revoked credentials stay in process memory, exposed through heap dumps or debug inspection of `CACHE`. Observed retention; Inferred exposure. Low-Medium. P2.
- **M-8: Wall-clock TTL.** :5, :7, :17. `time.time` can step backwards (clock correction), extending entries past 3600 s. `time.monotonic` avoids this. Inferred, Medium. P2.

## Recommended direction
Cheapest correct option: **remove the cache** and call `db.fetch_user_by_token` on every request. This eliminates M-1, M-2, M-3, M-4, M-7 and M-8 (and most of M-6) without new state or coordination. Tradeoff: one DB read per authenticated request; no load data exists showing the DB cannot take it. If a cache is required, state an accepted revocation-lag bound first. A short TTL bounds lag across processes; cross-process invalidation adds a shared failure domain that needs an owner, and a local evict needs a guard against M-2.

**Decision question for the owner:** what is the maximum acceptable time between revocation and rejection? If it is zero, caching the authorization decision without an authoritative check is not acceptable.

## Limits
Unknown: `db.revoke_token` / `fetch_user_by_token` semantics (including replica lag and whether revoked tokens return `None`), process model, callers, token issuance. `authenticate` is assumed to filter revoked tokens at the DB; if it does not, that is a separate P0 outside this file.

