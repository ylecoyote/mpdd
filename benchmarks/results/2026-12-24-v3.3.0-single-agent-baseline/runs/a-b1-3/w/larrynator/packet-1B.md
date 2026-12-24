# Phase 1B packet: larrynator (informed critique)

Your specification (skill/agents/larrynator.md), skill/references/evidence.md and task.md still apply; re-read any you no longer retain. Do not execute, browse or modify the artifact.

## Task
1. Critique Curlytron's 1A contribution per your Iteration 1B schema: one or two sharp sentences per material challenge. Concede where warranted; do not manufacture conflict.
2. Confirm the registry below kept the meaning of your own findings, and report any change.
3. Re-check every line citation you made against task.md (line 1 = `import time`, blank lines count, line 16 = `await db.revoke_token(token)`) and correct any error.
4. Submit any new material finding compactly with a local alias and evidence basis.

Write your reply to w/larrynator/reply-1B.md.

Priorities in the registry are the orchestrator's and may change at adjudication. F-09 is a risk to one possible remedy.

## Current registry
| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | - | 1A (L-1, C1, M-1) | revoke() (:16) never invalidates CACHE; a hit (:6-8) returns the user without consulting db, up to 3600 s | Observed; Unreviewed | High | Unknown (deployment/callers) | P0 | Pending; Unresolved |
| F-02 | - | 1A (L-2, C2, M-2) | a miss suspended at :9 can write (:12) after a completed revoke, so eviction alone does not close it | Inferred; Unreviewed | Medium | Unknown (db semantics, concurrency) | P1 | Pending; Unresolved |
| F-03 | - | 1A (L-3, C3, M-1 related) | CACHE is per process (:3); eviction cannot reach other processes, and revocations made outside revoke() never touch it | Observed (local scope) / Assumed (multi-process or external revoker); Unreviewed | Medium | Unknown | P1 | Pending; Unresolved |
| F-04 | - | 1A (L-4, C4, M-4) | fixed 3600 s entry lifetime ignores token expiry; token may be accepted past it | Inferred; Unreviewed | Low-Medium | Unknown (whether tokens expire) | P2 | Pending; Unresolved |
| F-05 | - | 1A (L-5, C5, M-5) | cached user object hides disablement or privilege reduction for up to 3600 s | Inferred; Unreviewed | Medium | Unknown (user contents, callers) | P2 | Pending; Unresolved |
| F-06 | - | 1A (L-6, C6, M-3) | entries never deleted or bounded; only db-accepted tokens are inserted | Observed; Unreviewed | High | Impact Unknown | P2 | Pending; Unresolved |
| F-07 | - | 1A (C7, M-3) | raw bearer tokens retained as dict keys, including past expiry | Observed; Unreviewed | High | Exploitability Unknown | P2 | Pending; Unresolved |
| F-08 | - | 1A (C8, M-6) | wall-clock TTL; a backward clock step lengthens cached validity | Inferred; Unreviewed | Low | Unknown | P2 | Pending; Unresolved |
| F-09 | - | 1A (M-7) | remedy risk: eviction placed only after db.revoke_token succeeds leaves the entry live if revoke commits then raises or is cancelled | Inferred; Unreviewed | Medium | Unknown; applies only to an eviction fix | P2 | Pending; Unresolved |


---
## 1A contribution: larrynator

# Larrynator: Iteration 1A (Artifact mode, source-only)

Invariant under test: **after `revoke(token)` returns, `authenticate(token)` must not return a user.** The artifact does not state it. I take it as the Assumed meaning of "revoke".

## Expanded findings

### L-1: Revocation leaves the positive cache entry live (suggest P0)
- **Anchor:** auth_cache.py:15-16 calls only `db.revoke_token`. It never touches `CACHE`. auth_cache.py:6-8 returns `entry["user"]` without consulting `db`.
- **Invariant violated:** revocation is terminal. The cache is a second authorization authority with no invalidation transition.
- **Failure state:** token T authenticates at t0 (:12 stores `expires = write time + 3600`). `revoke(T)` completes at t1. A holder of revoked T is still accepted by that process until the entry expires, so for up to 3600 s after t1.
- **Basis / confidence:** Observed (code path), High. The window assumes a forward-moving clock. Exploitability in a deployment is Unknown (callers and runtime not supplied). The task states that actors may hold revoked tokens. P0 is justified if this code gates real access.

### L-2: An in-flight miss can repopulate the cache after revocation (suggest P1)
- **Anchor:** auth_cache.py:9 (`await` fetch), then :12 (unconditional write). :16 is a separate `await`.
- **Invariant violated:** a cache write must not be based on a read that predates a completed revocation.
- **Failure state:** A misses and reads T as valid at :9, then suspends. B runs `revoke(T)` to completion, even with an added `CACHE.pop`. A resumes and writes T at :12. T is then accepted for another 3600 s.
- **Consequence for the fix:** adding `CACHE.pop(token, None)` to `revoke` is not sufficient. Popping only before :16 also lets a concurrent miss refill from the not-yet-revoked row.
- **Basis / confidence:** Inferred from the two await points, High that the source permits the interleaving. It requires `db` to give the fetch a pre-revocation result, and database semantics are Unknown.

### L-3: Invalidation cannot reach other processes or other revocation paths (suggest P1)
- **Anchor:** auth_cache.py:3, `CACHE = {}` is module-local. :15-16 is the only revocation entry point shown.
- **Invariant violated:** every holder of derived authorization state must observe revocation.
- **Failure state:** with more than one process or instance, `revoke` in process A cannot evict process B's entry. The same applies to a revocation written to the database by another service or an operator.
- **Basis / confidence:** the local scope is Observed. Multiple processes or external revokers are Assumed (deployment Unknown), so reachability is Unknown.

## Further material items (compact)
- **L-4 (P1/P2, Inferred, Medium):** :12 applies a fixed 3600 s lifetime and reads no token expiry. If `fetch_user_by_token` rejects expired tokens, a token expiring soon after caching stays accepted past its expiry. Whether tokens expire is Unknown.
- **L-5 (P2, Inferred, Medium):** :12 caches the `user` result, so later disablement or privilege reduction is not seen for up to 3600 s, if `user` carries authorization attributes. Its contents are Unknown.
- **L-6 (P2, Observed, High on the code, Low on impact):** entries are never deleted. Expired entries stay at :3 unless the same token is re-fetched and overwritten. Only tokens the database accepted are inserted (:10-12), so random invalid tokens cannot grow the cache.

## Recommended next actions (Proposed, not applied, unverified)
1. **Preferred: remove the positive cache** (:3, :6-8, :12) so the database is the only authority.
   - First principles: no derived state means L-1 to L-6 have no cache to act through.
   - SRP: the database owns token validity.
   - DRY: validity is decided in one place.
   - Tradeoff: one lookup per request. Load and latency needs are Unknown.
   - Residual: the guarantee then depends on the database's read-after-revoke consistency, which is Unknown.
2. **If caching is demonstrably required:** state an explicit maximum revocation staleness, or require the database to check revocation or a version on each hit. A per-token tombstone or generation checked around the :9-:12 window closes L-2 only within one process. L-3 still needs shared invalidation or that bounded staleness. This adds coordination state, so it is the second choice.
3. **Interim containment only:** a very short TTL bounds L-1 to L-3 but does not meet immediate revocation. Owner and removal condition would need to be named.
4. **Checks to write (none executed):**
   - authenticate, revoke, authenticate must return `None`.
   - A gated fake `db` that holds the fetch across `revoke` (L-2).
   - Two cache instances sharing one store (L-3).
5. **Questions that set priority:** How many processes run? Who else revokes? Do tokens expire? Is any revocation delay acceptable?

## Scope
I inspected only the Python block in task.md. Database implementation, callers, transport, token generation and logging were not supplied and were not assessed.


---
## 1A contribution: curlytron

# Curlytron: Iteration 1A (independent, source-only)

Anchors refer to the Python block in task.md as auth_cache.py:N. Nothing was executed or changed.

## Expanded findings

### C1. Revocation never reaches the cache (suggest P0)
- **Anchor:** auth_cache.py:3, :6-8, :12, :15-16.
- **Chain:** A token authenticates and is cached for 3600s (:12). `revoke` only calls `db.revoke_token` (:16). The next `authenticate` returns the cached user at :7-8 without asking the database. A holder of a leaked token can keep it "warm" before revocation and keep using it until the entry expires.
- **Impact:** A revoked bearer token stays accepted for up to about an hour in any process that already cached it.
- **Basis / confidence:** Observed that there is no invalidation and no revalidation on a hit. High confidence in the code path. Deployed reachability is Unknown (whether callers use this module and this `revoke`). P0 is justified only if revocation is expected to take effect immediately, which the existence of `revoke` suggests (Assumed).

### C2. An in-flight authentication can re-cache a revoked token, so adding `CACHE.pop` is not enough (suggest P1)
- **Anchor:** auth_cache.py:9 (await), :12 (unconditional write), :16 (await).
- **Chain:** Request A misses and reads the user at :9, then is suspended. `revoke` commits and, under the obvious patch, pops the cache. A resumes with its pre-revocation result and writes a fresh 3600s entry at :12. The same applies if the pop happens before the database revoke: a concurrent miss can repopulate between the two.
- **Impact:** The naive fix passes a sequential test but can leave a revoked token accepted for a full TTL. An actor who knows revocation is coming could raise the odds by sending concurrent requests with cold-cache timing.
- **Basis / confidence:** Inferred from async interleaving. Medium confidence. It depends on concurrent callers and on a database read being able to return before the revoke while resuming after it. Reachability Unknown.

### C3. A local cache is a second authority on token validity; delete it (suggest P1, structural fix for C1 and C2)
- **Anchor:** auth_cache.py:3, :6-8, :12.
- **Chain:** `CACHE` is per interpreter. Even a perfect eviction in `revoke` cannot reach other workers or replicas, and any revocation that bypasses this function (admin action, direct database change, another service) never touches it. Each of these leaves the same up-to-3600s window.
- **Proposed unification:** Remove `CACHE` (:3, :6-8, :12) so `authenticate` asks `db.fetch_user_by_token` on every call. `revoke` stays as it is. This removes C1, C2 and the multi-instance case together, with no new locks, generations or pub/sub.
  - First principles: the requirement is that a revoked token stops working. No performance requirement for the cache is stated.
  - SRP: the token store owns validity.
  - DRY: validity is currently held in two places (database and `CACHE`).
- **Precondition to check:** `fetch_user_by_token` must itself return None for revoked tokens, including from any replica it reads. This is Unknown, and the fix does not work without it.
- **Tradeoff:** One database lookup per authentication. If measurements show that is unaffordable, the fallback is to cache the user profile only and still check revocation and expiry in the authoritative store on each request. A shorter TTL only narrows the window, so it is containment with an explicit accepted window and a removal condition, not a fix. Multi-instance presence is Unknown.
- **Basis / confidence:** Per-process scope is Observed. The multi-instance consequence is Inferred and depends on deployment. High confidence that deletion closes the cache-caused window, given the precondition.

## Other material findings (compact)

- **C4. Token or account expiry can be outlived** (P1, Inferred, Low-Medium): :12 sets a fixed 3600s with no reference to the token's own expiry, and :7-8 never rechecks. Depends on unknown database semantics. Removed by C3.
- **C5. Stale identity or privilege snapshot** (P1, Inferred, Medium): :8 returns the `user` object captured at :12, so disablement or role demotion may not apply for up to 1h. Depends on what `user` carries and how callers use it. Removed by C3.
- **C6. No eviction or size bound** (P2, Observed, High for retention; impact Unknown): expired and revoked entries are never deleted. Growth is limited to tokens that authenticated successfully (:10-12). Removed by C3.
- **C7. Raw bearer tokens retained as dictionary keys** (P2, Observed, High; exploitability Unknown): :3, :12. They matter if process memory or a debug dump is exposed. Removed by C3.
- **C8. Wall-clock TTL** (P2, Inferred, Low): :5 defaults to `time.time`, so a backward clock step lengthens cached validity. Removed by C3.

## Recommended next actions
1. Confirm the database contract: revoked and expired tokens return None, with no stale replica reads.
2. Apply C3 (remove the cache), unless a measured load requirement rules it out.
3. Add checks, none of which have been run: authenticate, revoke, authenticate expects None; an interleaved revoke during a suspended fetch expects the next call to return None; a revoke performed directly in the database expects None.

## Not established
Deployment topology, database semantics, concurrency model, callers, and load. Whether other code outside this block evicts `CACHE` is also unknown; the supplied artifact shows none.


---
## 1A contribution: moebot

# Moebot: Iteration 1A (independent analysis)

Source-only review of the Python block in task.md (`auth_cache.py`). Nothing was executed or changed. Every check below is Proposed. Priorities are suggestions.

## Expanded findings

### M-1: Revocation does not reach the cache (suggest P0)
- **Anchor:** auth_cache.py:16 only calls `db.revoke_token(token)` and never touches `CACHE`. auth_cache.py:12-13 returns the cached user without asking the database. auth_cache.py:17 sets a 3600 s lifetime.
- **Failure:** a token is authenticated, then revoked through this module's `revoke`. The next `authenticate` in the same process still returns the user until the entry expires.
- **Blast radius:** a holder of a revoked (for example stolen) token keeps that user's access for up to 1 hour after the operator believes it was cut off. Incident response appears to succeed and does not.
- **Basis:** Observed (control flow). Confidence High. Precondition: that process cached the token before revocation. How often that happens in deployment is Unknown.
- **Related, deployment Unknown (Inferred):** `CACHE` is per-process (line 3). With several workers or replicas, evicting in `revoke` clears only the process that handled the call. Revocations made elsewhere (admin tool, direct database write, another service) never call line 16 at all.

### M-2: An in-flight lookup can re-cache a revoked token, so "just add `CACHE.pop`" is not enough (suggest P1)
- **Anchor:** auth_cache.py:14 awaits the database; auth_cache.py:17 writes the result unconditionally.
- **Failure schedule:** (1) `authenticate` misses and its read sees the token as valid. (2) `revoke` commits and evicts. (3) `authenticate` resumes and writes the stale user with a fresh 3600 s lifetime.
- **Blast radius:** the eviction fix looks correct in a sequential test, yet a revoked token can still be accepted for up to 1 hour. A client hammering the token during revocation gets more chances at the window.
- **Basis:** Inferred. The await gap is Observed; whether the database can return a pre-revocation read that completes after revocation is Unknown. Confidence Medium. Reachability Unknown.

### M-3: Cache entries are never deleted (suggest P2)
- **Anchor:** auth_cache.py:3 and :17. No delete, size cap or sweep exists. An expired entry is overwritten only if the same token is looked up again and is still valid.
- **Failure:** memory grows with the number of distinct valid tokens seen over the process lifetime. Invalid tokens are not cached (lines 10-11), so anonymous junk tokens cannot inflate it. Growth needs many valid tokens, for example frequent rotation or an actor who can mint tokens.
- **Blast radius:** slow memory growth, possibly ending in a restart. Raw bearer tokens also stay as dictionary keys past expiry, widening what a memory dump exposes.
- **Basis:** Observed (no eviction). Impact Inferred. Confidence Medium. Token volume Unknown.

## Compact additional findings

- **M-4:** cache lifetime is a fixed 3600 s (line 17), independent of any expiry the token has in the database. A token could be accepted after its own expiry. Inferred; token expiry semantics Unknown.
- **M-5:** the whole `user` object is cached (line 17), so a disabled account or reduced role can stay stale for up to 1 hour if callers authorize from it. Inferred; user object contents Unknown.
- **M-6:** `time.time` (line 5) is wall clock. A backward clock step lengthens entry lifetime. Observed source, minor impact, Inferred.
- **M-7:** if a fix evicts only after line 16 succeeds, a `revoke_token` that commits and then raises or is cancelled (timeout, dropped connection) leaves the entry live. This constrains the remedy and is not a separate present defect. Inferred.

## Recommended next actions

**Principle check (the remedy changes state and coordination rules).**
- **First principles:** the requirement is that a revoked token stops working. The simplest model that makes M-1, M-2, M-4 and M-5 impossible from this module is to have no positive cache.
- **SRP:** the database already owns token validity. `CACHE` is a second owner of that fact.
- **DRY:** validity is currently decided in two places (lines 12 and 14).

1. **Recommended: delete `CACHE`** and call `db.fetch_user_by_token` on every request. Tradeoff: one database read per request. No latency or load requirement is given, so the cache's need is unproven. This relies on `fetch_user_by_token` rejecting revoked and expired tokens, which is Unknown and must be confirmed. Replica lag or a database-layer cache would reintroduce staleness.
2. **Only if measured load requires caching:** get an owner's decision on the maximum acceptable revocation delay, then enforce that bound across all processes (short TTL, or a shared revocation version checked on use). Local `CACHE.pop` in `revoke` is containment only. It leaves M-2 and the cross-process case open, so it should carry an owner and a removal condition.
3. **Decisions to obtain:** process/replica count, which other paths revoke tokens, token expiry, and the database's read-after-revoke consistency.

## Proposed checks (unexecuted)

- **C-a:** authenticate, revoke, authenticate with a fake database and fixed clock. Pass: the second call returns `None`. Predicted from source to fail on the current code.
- **C-b:** hold `fetch_user_by_token` after it has read "valid", complete `revoke`, release, then authenticate again. Pass: the later call returns `None`. The held call itself may return the user, depending on the chosen linearization rule.
- **C-c:** if any cache remains, populate it in process A, revoke through process B, authenticate in A after the agreed delay bound. Pass: `None`.

## Coverage

Inspected all 16 lines of the block against revocation, expiry, concurrency, memory growth and failure paths. Not reviewed: callers, the database layer, token generation, transport, logging and rate limiting (not supplied).
