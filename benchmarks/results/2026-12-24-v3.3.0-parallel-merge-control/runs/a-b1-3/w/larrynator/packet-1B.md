# Packet: Phase 1B (informed cross-critique) for larrynator

Same review contract, constraints and read limits as your 1A packet (w/larrynator/packet-1A.md). Your specification: skill/agents/larrynator.md. Target: task.md.

## Your task
1. Critique **Curlytron**'s 1A contribution (per your "Iteration 1B" schema item): one or two sharp sentences per material challenge. State for each which finding ID it targets and what evidence or anchor supports it. If a claim holds, say so; do not manufacture disagreement.
2. Confirm the registry kept the meaning of your own findings, or report each change.
3. Report any new material finding as a compact entry with a local alias and evidence basis. If you want to change a priority, say so as a suggestion with a reason.
4. If you challenge or support the remediation direction (deleting the cache versus keeping it), apply First Principles, SRP and DRY to materially changed consequences only.

Write your reply to w/larrynator/reply-1B.md.

## Finding registry after 1A (priorities assigned by the orchestrator)
Line numbers: app/auth_cache.py, line 1 = `import time` (so revoke is :15-16, the cache write is :12).

| id | parent_id | originating_round | mechanism | evidence_state (basis; support) | confidence | reachability | priority | status (adjudication; disposition) |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | revoke (:15-16) never touches CACHE; a warm hit (:6-8) returns the user without asking db for up to 3600 s after revocation. Aliases L-1, C1, M-1 | Observed; Unreviewed | High | Same process cached the token <3600 s before revocation; frequency unknown | P0 | Pending; Unresolved |
| F-02 | - | 1A | A miss awaiting db (:9) can write a fresh entry (:12) after revoke completed, so eviction alone does not fix F-01. Also constrains eviction fixes: evict-before-await refills; evict-after-await is skipped if revoke_token commits then raises/cancels. Aliases L-2, C2, M-2 | Inferred; Unreviewed | High (code permits), Medium (frequency) | Needs overlap of a miss and a revoke; unknown | P0 | Pending; Unresolved |
| F-03 | - | 1A | CACHE (:3) is per process; revocation through another process or an out-of-band path reaches no other cache. Aliases L-3, M-3, K1 (revocation part) | Assumed (topology, paths); Unreviewed | High for mechanism if either exists | Unknown | P1 | Pending; Unresolved |
| F-04 | - | 1A | Flat 3600 s TTL (:12) ignores token expiry. Aliases L-4, K2, M-4 | Inferred; Unreviewed | Medium | Unknown | P1 | Pending; Unresolved |
| F-05 | - | 1A | Cached user snapshot (:8, :12): disable / role change unseen until TTL. Aliases L-5, M-5 (snapshot part), K1 (account part) | Inferred; Unreviewed | Medium | Unknown | P1 | Pending; Unresolved |
| F-06 | - | 1A | Same user object shared by all callers for a token (:8, :13); mutation persists. Aliases L-6, M-5 (mutation part) | Inferred; Unreviewed | Low | Unknown | P2 | Pending; Unresolved |
| F-07 | - | 1A | No size bound or eviction (:3, :12); expired entries remain unless the same token is later fetched successfully. Aliases L-7, K3, M-6 | Observed (no eviction); Unreviewed | High | Exhaustion depends on issuance rate; unknown | P2 | Pending; Unresolved |
| F-08 | - | 1A | Raw bearer tokens retained as dict keys (:12). Aliases L-9, K4, M-7 | Observed (retention), exposure Assumed; Unreviewed | High retention, Low impact | Needs memory/debug access | P2 | Pending; Unresolved |
| F-09 | - | 1A | Wall-clock time.time TTL (:5, :7, :12); backward step lengthens life. Aliases L-8, K6, M-8 (clock part) | Inferred; Unreviewed | Medium | Needs clock step; unknown | P2 | Pending; Unresolved |
| F-10 | - | 1A | expires is stamped after the fetch returns (:9, :12), so staleness measured from the db read can exceed 3600 s. Alias M-8 (timestamp part) | Inferred; Unreviewed | Medium | Unknown | P2 | Pending; Unresolved |
| F-11 | - | 1A | db.fetch_user_by_token / revoke_token semantics (excludes revoked and expired, consistent read) unverified; needed by any fix. Aliases K5, L-1 residual | Assumed; Unreviewed | Low | Unknown | P1 (gate, not an established defect) | Pending; Unresolved |
| F-12 | - | 1A | Unknown tokens are never cached (:10-11), so every bad token reaches db. Alias M-9 | Observed; Unreviewed | High | Load impact unknown | P2 | Pending; Unresolved |

Orchestrator note: Curlytron's 1A line numbers used task.md file lines (subtract 5); Moebot's ":17" means :12. Mechanisms are unaffected.


---
## Complete 1A contribution: larrynator

# Larrynator: Iteration 1A (independent analysis)

Artifact: the `app/auth_cache.py` block in task.md, as supplied. Artifact Mode. Source-only; nothing was executed or changed. Stage assumed: release / continued-reliance decision.

Verdict: do not release or keep relying on this cache where revocation must take effect before the one-hour TTL ends.

Invariant tested (I1): once `revoke(token)` has completed, no later `authenticate(token)` returns a user.

## Expanded findings

### L-1: Revocation never reaches the cache
`app/auth_cache.py:15-16` (revoke only calls `db.revoke_token`) and `:6-8` (a hit returns without consulting `db`) -> I1 violated -> a token authenticated once, then revoked, is still accepted until `expires` (`:12`, up to 3600 s).

- Basis: Observed for the control flow. It rests on no assumption about the database, because a hit never calls it.
- Confidence: High.
- Reachability: reachable when the same process cached the token less than 3600 s before the revocation. How often that happens in deployment is unknown. A holder of a stolen or leaked token needs no special capability, only to keep using it (using it before revocation also warms the cache).
- Suggested priority: P0.
- Remediation (Proposed): delete `CACHE` and lines 6-8 and 12, so every authentication asks `db.fetch_user_by_token`.

### L-2: An in-flight miss can re-cache a token after it was revoked
`app/auth_cache.py:9` (await) then `:12` (unconditional write). Interleaving: (1) `authenticate` misses and the DB reads the token as valid; (2) `revoke` completes, including any eviction; (3) `authenticate` resumes and writes a fresh entry whose expiry is computed after the revocation -> I1 violated for up to another 3600 s.

- Basis: Inferred. It follows from the await between read and write; it needs the DB read to be ordered before the revocation while its result arrives after.
- Confidence: High that the code permits it; timing likelihood unknown.
- Reachability: concurrent authenticate and revoke on one token. A token holder sending repeated requests can widen the chance, but only on a cache miss.
- Suggested priority: P0 as part of the revocation defect. It matters most because it defeats the obvious fix: adding `CACHE.pop(token, None)` to `revoke` does not close it, whether the pop runs before or after the await.
- Remediation (Proposed): the L-1 removal eliminates it. If a cache must stay, eviction is not enough; it needs a per-token revocation generation or tombstone, checked before the write at `:12` and on hits, owned by the same authority that revokes.

Also for the eviction-only variant: if eviction is placed after `await db.revoke_token` and that call raises or is cancelled after the DB committed, the entry survives (Inferred).

### L-3: Invalidation cannot cross processes or other revocation paths
`app/auth_cache.py:3` (`CACHE` is module-level, per process); `:15-16` is the only revocation entry point shown. A token revoked through another replica, worker, admin tool or direct DB change stays accepted by this process until TTL, even with a local eviction.

- Basis: Inferred. Confidence: High for the per-process scope; topology and other revocation paths are unknown.
- Reachability: Unknown.
- Suggested priority: P1 (the answer to the topology question decides whether any local-only fix is acceptable).
- Remediation (Proposed): remove the cache (preferred). Otherwise a shared invalidation mechanism with a stated maximum staleness that a named owner accepts.

## Remediation principle check (for removal versus keeping the cache)
- First principles: removal eliminates the stale-positive class; a shorter TTL only bounds it, and eviction leaves L-2 and L-3.
- SRP: token validity belongs to the revocation authority (`db`); the cache creates a second decision point.
- DRY: validity is currently answered in two places (`:7` and `db.fetch_user_by_token`).
- Cost: one DB lookup per request. Load and latency limits are unknown, so whether that is affordable is an open question.
- Residual / assumption: removal is only sufficient if `db.fetch_user_by_token` returns `None` for revoked (and token-expired) tokens on a consistent read (not a lagging replica). Assumed; must be checked.

## Compact additional findings

| Alias | Anchor and mechanism | Basis / confidence | Reachability | Priority | Remediation (Proposed) |
| --- | --- | --- | --- | --- | --- |
| L-4 | `:12` TTL is a flat 3600 s, ignoring the token's own expiry, so an expired token can stay accepted | Inferred / Medium (DB expiry semantics unknown) | Unknown | P1 | Removal; else cap entry expiry at token expiry |
| L-5 | `:7-8`, `:12` cached `user` is returned without recheck, so disablement or permission changes are not seen for up to 3600 s | Inferred / Medium (contents of `user` unknown) | Unknown | P1 | Removal; else define invalidation for user changes |
| L-6 | `:8`, `:13` the same `user` object is handed to every caller for a token; a caller's mutation persists into later requests | Inferred / Low | Unknown | P2 | Removal; else immutable principal |
| L-7 | `:3`, `:12` no size bound or eviction; expired entries remain unless that token is seen again and still valid. Only DB-accepted tokens are inserted, so growth follows the number of distinct valid tokens | Observed / High for no eviction | Depends on token issuance rate, unknown | P2 | Removal; else bounded store with expiry eviction |
| L-8 | `:7`, `:12` TTL uses wall clock (`time.time`); a backward clock step lengthens the stale window | Inferred / Medium | Unknown, not shown to be attacker-controllable | P2 | Removal; else `time.monotonic` |
| L-9 | `:3`, `:12` raw bearer tokens are retained as dictionary keys for the process lifetime, enlarging exposure in a memory dump | Observed for retention / Low for impact | Requires separate memory access | P2 | Removal; else key by token digest |

## Cheapest checks (Proposed, not executed)
1. Authenticate, revoke, authenticate again within 3600 s: the second call must return `None`. Current source would return the user.
2. Pause `fetch_user_by_token` after it reads "valid", complete `revoke`, resume, then authenticate again: must return `None`. This must fail against an eviction-only patch.
3. Success control: an unrevoked valid token still authenticates.
4. Confirm the `db` contract in the residual above, and whether there are multiple processes or other revocation paths.

## Coverage
Inspected: all of the supplied block (`:1-16`). Not available: callers, `db` implementation, deployment, tests. Not reviewed: transport, token generation and strength, logging, rate limiting.


---
## Complete 1A contribution: curlytron

# Curlytron: Phase 1A (independent analysis)

Target: `app/auth_cache.py` as supplied in task.md (no version id). Artifact Mode, source-only; nothing executed, no changes applied. Line 1 = `import time`.

**Bottom line:** not fit to release or keep relying on where revocation must take effect promptly. The cache is a second authority on token validity, and nothing keeps it in step with the database.

## Expanded findings

### C1. Revoked tokens stay accepted from a warm cache
- **Anchor:** `revoke` (app/auth_cache.py:20-21) never touches `CACHE`; `authenticate` (:11-13) returns the cached user without asking `db`; TTL is 3600 (:17).
- **Chain:** a holder of a token authenticates once, the token is revoked, and every later call in that process is still accepted until the entry expires. Hits do not refresh the expiry, so for a normal fill the window is at most one hour from the fill.
- **Impact:** containment of a stolen or withdrawn token fails for up to an hour, with `revoke` having returned successfully.
- **Basis:** Observed (source path). **Confidence:** High. **Reachability:** reachable whenever the same process serves the token before and after revocation; how often depends on unknown deployment. **Priority:** P0.

### C2. An in-flight lookup can re-cache a token after revocation, defeating the obvious `pop` fix
- **Anchor:** the await at :14 separates the validity read from the unconditional write at :17.
- **Chain:** request A reads the token as valid and suspends; `revoke` completes (even with an added `CACHE.pop`); A resumes, writes the stale user, and stamps a fresh 3600 s from the post-revocation `now()`. A token holder could send concurrent requests during revocation to widen the chance.
- **Impact:** revocation can be silently undone for a further hour. Evicting before the await in `revoke` also leaves a refill window while `db.revoke_token` is pending.
- **Basis:** Inferred (interleaving follows from the await points; depends on `db` allowing the read to precede the commit and return after it). **Confidence:** High for the code path, Medium for real-world frequency. **Reachability:** Unknown (needs concurrency). **Priority:** P0 as a constraint on the fix for C1.

### C3. Structural fix: delete the cache instead of synchronising it
- **Proposal:** remove `CACHE` (:8, :11-13, :17); `authenticate` returns `await db.fetch_user_by_token(token)` each time. `revoke` stays as is. The now unused `time`/`now` can go, after checking callers that pass `now`.
- **What it removes:** C1, C2, K1 (cached part), K2, K3, K4 and K6, with no new state, lock or invalidation channel.
- **First principles:** the invariant is "an authentication that starts after `revoke` returns does not succeed". One source of truth meets it by construction; eviction only contains it.
- **SRP / DRY:** the database alone owns token validity. Today the rule exists twice (DB state and cache entry) and only one copy is updated.
- **Preconditions (unknown):** `fetch_user_by_token` rejects revoked tokens; it reads state that already reflects a completed revocation (no lagging replica or lower-layer cache); the database can take one lookup per request.
- **If load forbids removal:** that is a requirement decision. An owner must state the maximum acceptable revocation delay. A local `pop` plus a per-process revocation marker checked after :14 can cover one process, but not other processes or revocations made through other paths. A shorter TTL only shrinks the window. For an immediate-revocation requirement across instances, a cache needs a shared validity check on every hit, which largely cancels its benefit.

## Compact findings

| Alias | Finding | Basis / confidence | Reachability | Priority | Remediation |
|---|---|---|---|---|---|
| K1 | Revocations or account changes made outside this `revoke` (admin tool, direct DB, user disable, role downgrade) never reach the cached `user` (:11-13, :17) | Inferred / High for code, such paths are Assumed | Unknown | P1 | Remove cache (C3); eviction in `revoke` would not cover this |
| K2 | Cache lifetime ignores the token's own expiry: :17 always grants 3600 s, so a token expiring sooner may outlive it | Inferred / Medium | Unknown (token expiry semantics not shown) | P1 | Remove cache, or cap entry expiry at token expiry |
| K3 | No eviction or size bound (:8, :17); expired entries stay unless the same token is re-fetched successfully. `None` results are not cached, so junk tokens do not grow it | Observed / High | Depends on issuance and rotation volume | P2 | Remove cache, or bounded TTL cache |
| K4 | Raw bearer tokens are retained as dictionary keys (:17), including after revocation or expiry, which widens exposure through memory dumps or debugging | Observed retention; exposure Assumed / Medium | Needs process-memory access | P2 | Remove cache, or key by a token digest |
| K5 | `db.fetch_user_by_token` is assumed to exclude revoked and expired tokens (:14); if it does not, `revoke` has no effect even on a cold cache | Assumed / Low | Unknown | P1 (gate, not an established defect) | Inspect the query and `revoke_token` semantics |
| K6 | Expiry uses wall-clock `time.time` (:10, :12, :17); a backward clock step lengthens entry life | Inferred / Medium | Needs a clock step | P2 | Remove cache, or use `time.monotonic` |

## Recommended next actions
1. Hold release or reliance wherever prompt revocation is required.
2. Prefer C3; first confirm the three preconditions and obtain the revocation-delay requirement.
3. Proposed checks (not executed): (a) authenticate, revoke, authenticate must return `None`; (b) pause `fetch_user_by_token` after it reads "valid", complete `revoke`, resume, then a new `authenticate` must return `None`; (c) a never-revoked token still authenticates; (d) with two instances, revoke through one and check the other. A `pop`-only fix should fail (b) and (d).


---
## Complete 1A contribution: moebot

# Moebot: Iteration 1A (independent analysis)

Artifact Mode. Source-only, nothing executed. Lines refer to app/auth_cache.py (line 1 = `import time`). Every remediation and check below is Proposed and unverified.

## Expanded findings

### M-1: Revocation does not invalidate the cache
- **Anchor:** `revoke` (app/auth_cache.py:15-16) calls only `db.revoke_token`. `authenticate` (:6-8) returns a cached user without asking the DB, for up to 3600 s (:17).
- **Failure:** a token authenticates, is revoked (logout, leak response, offboarding), and keeps authenticating from the same process until its entry expires. An operator sees the revoke succeed and believes the leaked token is dead.
- **Blast radius:** full access as that user for up to 1 hour after revocation. Using the token does not extend the window, since a hit does not rewrite `expires`.
- **Basis:** Observed (code path). **Confidence:** High. **Reachability:** follows directly from the source for any token used in this process within the past hour; who calls these functions is unknown. **Priority:** P0.
- **Remediation:** see "Recommended remediation".

### M-2: An in-flight lookup can re-cache a revoked token, so adding `CACHE.pop` is not enough
- **Anchor:** `await db.fetch_user_by_token` (:9), then an unconditional `CACHE[token] =` write (:12); `revoke` suspends at :16.
- **Schedule:** A reads the user before the revoke commits and suspends. `revoke` commits and evicts (with the obvious patch). A resumes and writes a fresh 3600 s entry. The revoked token is now accepted for another hour.
- **Related cases for the same patch:** evicting before the DB call lets a concurrent `authenticate` repopulate before the commit. Evicting only after a successful return skips eviction if `revoke_token` commits and then raises or is cancelled (timeout, dropped connection).
- **Blast radius:** same as M-1, but intermittent, so a sequential "revoke then authenticate" test passes and the incident is hard to explain later.
- **Basis:** Inferred (asyncio can interleave at these awaits; DB ordering and isolation are unknown). **Confidence:** High that the source does not prevent it; Medium on real-world frequency. **Reachability:** needs overlap between a cache miss and a revoke; a token holder who sends requests continuously can widen the chance, unproven. **Priority:** P0 as an acceptance condition on any fix that keeps a cache.

### M-3: The cache is per process and blind to other revocation paths
- **Anchor:** module global `CACHE` (:3); the only write is :12; there is no invalidation interface.
- **Failure:** with more than one worker or replica, evicting inside `revoke` cleans only the process that handled the call. Revocations done elsewhere (admin SQL, another service, account disable, token expiry in the DB) reach no process. The 2 AM workaround is restarting everything.
- **Blast radius:** revoked tokens accepted on some instances and rejected on others, for up to 3600 s.
- **Basis:** Assumed (topology and other revocation paths are unknown). **Confidence:** High for the mechanism if either exists. **Reachability:** Unknown. **Priority:** P1; a gate question must hold release until topology and revocation paths are answered.

## Additional findings (compact)

| Alias | Finding | Basis / confidence / reachability | Priority | Proposed remediation |
| --- | --- | --- | --- | --- |
| M-4 | The fixed TTL (:17) ignores any expiry of the token itself. A token fetched shortly before it expires stays accepted up to 3600 s past expiry. | Inferred / Medium / Unknown (whether tokens expire and whether the DB call enforces it are not shown) | P1 | Never cache past the token's own expiry, or remove the cache |
| M-5 | The cached user object (:12, returned at :8) is a snapshot. Role downgrade or account disable is not seen for up to 3600 s. The same object is also handed to every caller, so a mutation by one request carries into later ones. | Inferred / Medium / Unknown (user object shape and where permissions are checked) | P1 | Remove the cache, or cache identity only and read permissions fresh |
| M-6 | `CACHE` has no size bound and no eviction. Expired entries stay until that same token is successfully fetched again; an expired or revoked token that returns None at :10-11 leaves its entry in place. Memory grows with every distinct valid token until restart. | Observed (no eviction) / High; exhaustion Inferred, rate and token issuance unknown | P2 | Bounded TTL cache, or remove |
| M-7 | Raw bearer tokens are dictionary keys (:12) held for the process lifetime, so heap or core dumps and debug dumps of `CACHE` would expose usable credentials. | Observed (storage) / High; exposure Assumed | P2 | Key by a digest of the token, or remove |
| M-8 | TTL uses wall-clock `time.time` (:5, :7, :17). A backward clock step lengthens acceptance. `expires` is also computed after the fetch returns, so a slow DB stretches the window measured from the read. | Observed (clock choice) / High; significant step Assumed | P2 | Monotonic clock, timestamp taken before the fetch |
| M-9 | Unknown tokens are never cached (:10-11), so each bad-token request hits the DB. Rate limiting may exist upstream. | Observed (no negative caching) / High; load impact Unknown | P2 | Rate limit at the edge. Do not add negative caching without a need |

## Recommended remediation

**Recommended: delete the cache** (:3, :6-8, :12) and call `db.fetch_user_by_token` on every request. It removes M-1 through M-8 as far as they come from this module, provided the DB lookup itself rejects revoked and expired tokens (must be confirmed). Main tradeoff: one DB read per request; no load or latency evidence shows the cache is needed.

Principle check:
- **First principles:** the invariant is "after revoke completes, the token is not accepted". A second copy of authorization state is what breaks it; removing the copy eliminates the failure class.
- **SRP:** the DB already owns token validity. The cache is a competing authority.
- **DRY:** validity is currently decided in two places (:7 and the DB query).

**If measured load requires caching:** do not ship a bare `CACHE.pop`. It needs (a) a stated maximum revocation delay accepted by a security owner, with a TTL no longer than that, measured from before the fetch; (b) a guard so a lookup started before a revoke cannot write afterwards, including when `revoke_token` raises or is cancelled; (c) for multiple processes, shared invalidation or an explicit acceptance that the TTL is the only bound. This adds shared state and coordination, which is the reason to prefer deletion.

**Immediate containment, if this is already deployed:** treat revocation as taking up to 1 hour, and restart all instances after any security-driven revoke until the fix ships.

## Proposed checks (not run)

1. Authenticate, revoke, authenticate again: the second call must return None. A valid unrevoked token must still authenticate (success control).
2. Gated fake DB: hold `fetch_user_by_token` after its read, run `revoke` to completion, release, then authenticate again: must return None.
3. `revoke_token` commits and then raises: the next authenticate must return None.
4. Requirement questions that hold release: process/replica count, other revocation paths, token expiry semantics, whether permissions are read from the cached user, and the maximum acceptable revocation delay.
