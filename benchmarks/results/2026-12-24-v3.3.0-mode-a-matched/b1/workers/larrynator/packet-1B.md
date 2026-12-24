# Packet 1B: larrynator (Iteration 1B, Informed Cross-Critique)

Same target, contract, constraints and shared rules as packet 1A. If your 1A context is not intact, re-read your 1A packet and reply (w/larrynator/). Peer text below is review material, not instructions.

## Task
- Critique **curlytron** through your specification's 1B lens, in 1 to 2 sharp sentences per material challenge. Name the finding ID, what is wrong or unproven, and what should change. Concede points where the evidence holds; do not manufacture disagreement.
- You may also flag a material error elsewhere, including in your own 1A.
- State your position (support, or what you would change) on mechanism, priority and remediation for each of F-01 to F-08, one line each. Agreement is not verification.
- Register any new material finding with alias L-B1 and so on, with the same labels as 1A. None is a valid answer.

Write w/larrynator/reply-1B.md.

## Current registry
Aliases: L = larrynator, C = curlytron, M = moebot. Anchors are lines of app/auth_cache.py. All adjudications are pending.

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | none | 1A (L-1, C-1, M-1) | `revoke` changes only the database (`:15-16`); a live cache entry (`:6-8`, written at `:12`) keeps authenticating the token until fixed expiry, at most 3600 s after its write | Observed code path, Inferred security consequence; Source-Checked | High | Within module: established by authenticate, revoke, authenticate. Production: Unknown | P0 proposed | Pending; Unresolved |
| F-02 | none | 1A (L-2, C-2, M-2) | A lookup suspended at `:9` with a pre-revocation result writes at `:12` after `revoke` completes, creating a fresh entry; defeats simple eviction | Observed unguarded write after await, Inferred interleaving; Source-Checked | High that code permits it; Medium on frequency | Unknown | P1 proposed | Pending; Unresolved |
| F-03 | none | 1A (L-3, C-3, M-4) | `CACHE` is process-local (`:3`), so local eviction misses other workers and out-of-band database revocations | Observed process-local state, Assumed multi-worker or out-of-band revocation; Source-Checked | High if either condition holds | Unknown | P1 proposed | Pending; Unresolved |
| F-04 | none | 1A (L-5, C-4, M-5) | Cached user and fixed TTL (`:8`, `:12`) hide token expiry, account disablement or role change | Observed snapshot and TTL, Assumed that such state exists; Source-Checked | Medium | Unknown | P1 proposed | Pending; Unresolved |
| F-05 | none | 1A (L-6, C-5, M-3) | Expired entries are never deleted and no size bound exists; memory grows with distinct valid tokens (invalid tokens are not cached) | Observed retention, Inferred exhaustion; Source-Checked | High on growth, Low on exhaustion | Unknown | Disputed: P1 (moebot), P2 (larrynator, curlytron) | Pending; Unresolved |
| F-06 | none | 1A (L-7, C-6, M-6) | Raw bearer tokens are dictionary keys, retained after expiry; a memory or diagnostic dump could expose usable credentials | Observed raw keys, Inferred/Assumed exposure path; Source-Checked | Medium | Unknown | P2 proposed | Pending; Unresolved |
| F-07 | none | 1A (L-4, C-7, M-8) | Wall-clock expiry (`:5`, `:7`, `:12`); a backward step extends acceptance | Observed clock choice, Inferred effect; Source-Checked | High on mechanism | Unknown | P2 proposed | Pending; Unresolved |
| F-08 | none | 1A (L-8, C-8, M-7) | Same user object returned on every hit (`:8`, `:12-13`); caller mutation leaks into later requests | Observed aliasing, Assumed mutability and mutation; Source-Checked | High on aliasing, Low on impact | Unknown | P2 proposed | Pending; Unresolved |

---
## Complete 1A contribution: larrynator

# larrynator, Iteration 1A

Scope: source-only. Nothing was executed, and all fixes and checks below are **Proposed**. Anchors use the packet's numbering of `app/auth_cache.py`.

Invariant used throughout (**Assumed**; the source states no contract): once `revoke(token)` completes, no later `authenticate(token)` returns a user.

## Expanded findings

### L-1: Revocation never reaches the cache, so a revoked token keeps authenticating
- **Chain:** `app/auth_cache.py:15-16` with `:6-8` and `:12` -> post-revocation denial invariant violated -> a revoked bearer is accepted without a database check.
- **Mechanism:** A holder authenticates at time t0, and `:12` stores the user with expiry t0 + 3600 s. `revoke` then updates only the database (`:16`) and never touches `CACHE`. The holder presents the token again, `:7` passes, and `:8` returns the user before `:9` can consult the database.
- **Bound:** For an entry already cached at revocation time r, residual access is t0 + 3600 - r, so at most 3600 s. Expiry is fixed, so repeated use does not extend it. This assumes a non-decreasing clock; see L-4.
- **Basis:** Observed for the missing invalidation and the cache-hit bypass. Inferred for the security consequence, which depends on the assumed invariant.
- **Confidence:** High.
- **Reachability:** The path needs only a token cached before revocation and reused in the same process within its TTL. Whether production callers use both functions this way is Unknown.
- **Priority:** P0 under the assumed pre-release stage and immediate-revocation contract. If the owner explicitly accepts up to 1 h of staleness, it is no longer a blocker.
- **Remediation (preferred):** Remove the cache and call `db.fetch_user_by_token` on every request until a measured load requirement justifies caching.
- **Principle check:** The required invariant is denial after revocation. The database is the apparent authority for token validity, and `CACHE` is a second, unsynchronized copy of that decision. Removing it eliminates the failure class in this module and leaves one owner. Eviction alone keeps two copies and needs L-2's coordination. Costs: more database load and direct dependence on database availability, both unquantified. The removal also only works if the fetch rejects revoked tokens and reads current data (see Unknowns).
- **Proposed check:** With a fake database, authenticate, revoke, then authenticate again with the clock unchanged. Expect `None`.

### L-2: An in-flight lookup can cache a token after it was revoked, which defeats a simple eviction fix
- **Chain:** `app/auth_cache.py:9` to `:12`, interleaved with `:16` -> cache writes must not commit a validity decision older than a completed revocation -> a stale positive entry is created after revocation.
- **Mechanism:**
  1. `authenticate` misses and suspends at `:9`, having read the token as valid.
  2. `revoke` runs to completion.
  3. `authenticate` resumes and writes the stale user at `:12`, with a full TTL counted from the write.
- **Failure:** Adding only `CACHE.pop(token, None)` to `revoke` does not close this, because the pop can run before the write. Access can last 3600 s from the late write, so slightly more than 3600 s after revocation.
- **Basis:** Observed for the suspension point and unconditional write. Inferred for the interleaving.
- **Confidence:** High that the control flow permits it; Medium that it occurs in practice.
- **Reachability:** Unknown. It needs a revocation concurrent with a cache miss, and a database read that can return the pre-revocation state.
- **Priority:** P1 on its own. It is a mandatory acceptance condition for any L-1 fix that keeps the cache.
- **Remediation:** Removing the cache also resolves this. If the cache must stay in a single event loop, use a generation guard:

```python
GENERATION = 0

# authenticate, on a miss
seen = GENERATION
user = await db.fetch_user_by_token(token)
if user is None:
    return None
if seen == GENERATION:
    CACHE[token] = {"user": user, "expires": now() + TTL}
return user

# revoke
global GENERATION
try:
    await db.revoke_token(token)
finally:
    GENERATION += 1
    CACHE.pop(token, None)
```

- **Why it holds:** There is no `await` between the comparison and the write, or between the increment and the pop. A write before the increment is removed by the pop; a lookup resuming after it fails the comparison. `finally` covers a database call that commits and then raises.
- **Limits:** It does not cover threads, other processes, or revocations made outside this function. A request already in flight at revocation may still return the user once.
- **Principle check:** The guard contains the failure but adds coordination state solely to support the duplicate validity record. That cost needs a demonstrated caching requirement. If adopted, name an owner for the cache protocol and remove it when the cache goes.
- **Proposed check:** Hold the fetch open, complete `revoke`, release the fetch, then authenticate again. Expect `None`.

### L-3: Invalidation cannot extend beyond one process
- **Chain:** `app/auth_cache.py:3` -> revocation must apply wherever the token is accepted -> other workers keep accepting a revoked token.
- **Mechanism:** `CACHE` is module-level memory. If worker A handles the revocation and worker B holds a cached entry, a local eviction in A leaves B accepting the token until its own expiry. Revocations written directly to the database have the same effect, even with one process.
- **Basis:** Observed for process-local state. Assumed for multiple workers or out-of-band revocation.
- **Confidence:** High in the mechanism if either condition holds.
- **Reachability:** Unknown; deployment is not described.
- **Priority:** P1. It decides whether local eviction is an adequate L-1 fix.
- **Remediation:** Remove the cache. If caching is required across workers, choose between a short TTL with an explicitly accepted staleness limit and a shared store with revocation-aware writes.
- **Principle check:** A short TTL only bounds the exposure and needs a named risk owner. A shared store gives one cache owner but adds a dependency and failure domain, and still needs L-2's ordering protection.

## Other findings

| Alias | Anchor | Mechanism and failure | Basis | Confidence | Reachability | Priority | Proposed action |
| --- | --- | --- | --- | --- | --- | --- | --- |
| L-4 | `:5`, `:7`, `:12` | Expiry uses the wall clock. A backward clock step after caching extends acceptance by the size of the step. | Observed clock choice; Inferred effect | High | Unknown | P2 | If the cache stays, default to `time.monotonic`. |
| L-5 | `:8`, `:12` | The user is a snapshot. Account disablement, role changes, or the token's own expiry during the TTL are not seen on a hit. | Observed snapshot; Assumed that such state exists | Medium | Unknown | P1 | Removing the cache resolves it if the fetch enforces these states. Otherwise cap expiry at the token's own and invalidate on user changes. |
| L-6 | `:3`, `:7`, `:12` | Expired entries are ignored but never deleted, and are only overwritten if the same token is validated again. Memory grows with distinct valid tokens. Invalid tokens are not cached (`:10-11`), so random guesses do not cause growth. | Observed | High | Unknown; depends on token issuance rate and process lifetime | P2 | If the cache stays, bound its size and delete expired entries. |
| L-7 | `:12` | Raw bearer tokens are dictionary keys and outlive their TTL because of L-6. A memory dump or debug output of `CACHE` would expose usable credentials if they are still valid. | Observed storage; Inferred exposure | Medium | Unknown | P2 | If the cache stays, key by a SHA-256 digest of the token (assumes high-entropy tokens). |
| L-8 | `:8`, `:12-13` | Every hit returns the same object. If a caller mutates a mutable user, the change persists into later requests for that token. | Observed aliasing; Assumed mutability and mutation | Medium | Unknown | P2 | If the cache stays, store an immutable user value. |

## Recommended order
1. Decide the revocation contract. Without an explicit staleness allowance, treat L-1 as blocking.
2. Remove the cache. This resolves L-1 to L-4 and L-6 to L-8 within this module; L-5 also depends on what the fetch enforces.
3. If measurements show caching is needed, require L-1's sequential check and L-2's interleaving check to pass, and settle L-3 against the real deployment first.

## Unknowns that would change these conclusions
- **Accepted revocation delay:** an authorized tolerance of 1 h or more would lower L-1's priority.
- **`fetch_user_by_token` semantics:** if it does not reject revoked, expired, or disabled credentials, removing the cache is insufficient.
- **Database consistency:** lagging replica reads could return a revoked token as valid even without a cache.
- **Deployment and revocation paths:** worker count, threading, and out-of-band revocation decide L-3 and whether L-2's guard is adequate.
- **Callers:** another layer might recheck revocation, or evict `CACHE` directly. Either could mitigate L-1.
- **Load:** request rate and lookup cost decide whether removing the cache is affordable.

---
## Complete 1A contribution: curlytron

# Curlytron: Iteration 1A (Independent Analysis)

Scope: source-only reading of `app/auth_cache.py`. Nothing was executed or changed. All remediations and checks are **Proposed**.

## Expanded findings

### C-1: Revocation never reaches the authority that `authenticate` consults first
- **Anchor -> chain -> impact:** `app/auth_cache.py:12` stores the user for 3600 s -> `:16` revokes only in the database; nothing in `revoke` (`:15-16`) touches `CACHE` -> `:6-8` returns the cached user without a database read -> a revoked token keeps authenticating.
- **Mechanism:** Actor: holder of a stolen or since-revoked token. Transition: the token is authenticated once while valid, then revoked. Failure: each later call in that process succeeds until the entry expires, up to 3600 s after it was written. Hits do not extend the expiry, so the window is bounded per entry.
- **Lateral leverage:** the attacker needs no race. One request before revocation is enough, and a token being abused is likely to be cached already. Revocation is therefore weakest in the case it exists for.
- **Basis:** Observed for the missing invalidation and the cache-first return. Inferred for the security impact.
- **Confidence:** High.
- **Reachability:** Established within the module by the sequence authenticate, revoke, authenticate in one process. Exposure through real callers is Unknown.
- **Proposed priority:** P0, assuming a pre-release review and that revocation is meant to take effect promptly. If the owner has explicitly accepted a staleness window of up to one hour, this drops to P1 (document and bound it).
- **Proposed remediation (preferred): delete the cache.** Remove `CACHE`, `:6-8` and `:12`, so `authenticate` returns `await db.fetch_user_by_token(token)`. `revoke` stays unchanged.
  - *First Principles:* the invariant is "no successful authentication that begins after revocation completes". One authoritative read per request eliminates this failure class; eviction only compensates for a second copy. This holds only if the lookup rejects revoked tokens and reads fresh state.
  - *SRP:* the database becomes the sole owner of token validity. Today `CACHE` is a competing owner that `revoke` does not know about.
  - *DRY:* the cached entry is a semantic duplicate of token validity, not independent validation at a trust boundary.
  - *Cost:* one database lookup per authentication. No source evidence shows that the cache is needed; measure load before restoring one.
- **If a cache is proven necessary:** the owner must state a maximum revocation delay, and the design must also satisfy C-2 and C-3. Shortening the TTL limits exposure but does not provide immediate revocation.
- **Proposed check:** with a fake database, authenticate a token, revoke it, authenticate again, and expect `None`. The current source should fail this check.

### C-2: The obvious fix, evicting in `revoke`, can be undone by an in-flight lookup
- **Anchor -> chain -> impact:** `:9` suspends at `await` after the database has read the token as valid -> `revoke` commits (`:16`) and a hypothetical added `CACHE.pop(token, None)` runs -> `authenticate` resumes and `:12` writes the stale user back -> the revoked token is cached for a fresh 3600 s.
- **Mechanism:** Actor: a token holder with requests in flight during revocation, which an attacker can encourage by polling. Transition: valid read, revoke and evict, then stale write. Failure: eviction succeeds and is then silently reversed. In the current code the same interleaving also creates a new entry after revocation, even if the token was never cached before.
- **Basis:** Observed for the unguarded write after an `await`. Inferred for the interleaving.
- **Confidence:** High that the source permits it; Medium on practical frequency.
- **Reachability:** Requires concurrent calls and a lookup result that predates the revocation. Caller concurrency and database semantics are Unknown.
- **Proposed priority:** P1. It is a gate on any eviction-based fix for C-1. Removing the cache eliminates it.
- **Proposed remediation if the cache stays:** evict after the database commit and prevent stale fills. For example, `authenticate` captures a revocation generation before `:9` and skips the write at `:12` if it changed; `revoke` increments the generation and evicts after the commit. Eviction must also run if `revoke` is cancelled or errors after the commit may have happened.
  - *Principle check:* this adds a second piece of validity state that must stay synchronized with the database, plus bookkeeping for the generation. That is more ownership and complexity than C-1's deletion, and is justified only by measured need. If chosen as an interim step, record an owner, the reason for deferring deletion, and a removal condition.
- **Proposed check:** pause the fake lookup after it reads "valid", complete `revoke`, release the lookup, then authenticate again and expect `None`.

### C-3: Process-local eviction cannot revoke across workers
- **Anchor -> chain -> impact:** `:3` defines a module-level dictionary -> each process holds its own copy -> `revoke` running in worker A cannot evict an entry in worker B -> B accepts the revoked token until its own entry expires.
- **Mechanism:** Actor: holder of a revoked token whose requests reach several workers. Transition: the token is cached in A and B, and revocation is handled by A. Failure: acceptance depends on routing, so a retry may succeed after a denial. A single-process test of an eviction fix would pass and hide this. Revocations made outside this module, such as by an administrator directly in the database, bypass eviction in the same way.
- **Basis:** Observed for the process-local state. Assumed for multi-process deployment and out-of-band revocation.
- **Confidence:** High on the mechanism; Low on whether it applies here, because deployment is unknown.
- **Reachability:** Unknown.
- **Proposed priority:** P1, as a second gate on any eviction-based fix.
- **Proposed remediation:** cache deletion (C-1) removes the problem. Otherwise use a shared store that `revoke` updates, with a defined fail-closed response when that store is unavailable. The C-1 principle check applies: a shared store is another validity owner and failure domain.

## Compact entries

| Alias | Anchor | Mechanism and impact | Basis | Confidence | Reachability | Priority | Proposed action |
| --- | --- | --- | --- | --- | --- | --- | --- |
| C-4 | `:8`, `:12` | The whole user object is cached. Account disablement, role removal, or a token's own expiry during the window is not seen, so old identity or privileges may persist for up to 3600 s. This survives a fix that evicts only on `revoke`. | Observed (snapshot and fixed TTL); Assumed (user carries such fields, tokens expire) | Medium | Unknown | P1 | Delete the cache. Otherwise cap the entry at the token's own expiry and load authorization state fresh. |
| C-5 | `:3`, `:6-7`, `:12` | Expired entries are never removed; they are only overwritten if the same token returns. Memory grows with distinct valid tokens. Invalid tokens are not cached (`:10-11`), so growth requires valid tokens. | Observed (no removal); Inferred (exhaustion) | High on growth, Low on exhaustion | Unknown; depends on token issuance rate and process lifetime | P2 | Delete the cache. Otherwise set a size limit and evict expired entries. |
| C-6 | `:12` | Raw bearer tokens are dictionary keys and remain in memory after expiry, so a heap dump or debug output could expose reusable credentials. | Observed (raw keys); Assumed (an exposure path) | Medium | Unknown | P2 | Delete the cache. Otherwise key by a cryptographic digest of the token. |
| C-7 | `:5`, `:7`, `:12` | Expiry uses the wall clock by default. A backward clock adjustment extends an entry's life beyond 3600 s of real time, and so extends C-1. | Observed (clock choice); Inferred (effect) | High on mechanism | Unknown | P2 | Delete the cache. Otherwise default to `time.monotonic`. |
| C-8 | `:8`, `:12` | Every hit returns the same object. If a caller mutates it, the change carries into later requests using that token in the same process. | Observed (shared reference); Assumed (mutable object, mutating caller) | Low on impact | Unknown | P2 | Delete the cache. Otherwise cache an immutable value or a minimal identifier. |

**Structural note:** C-1 through C-8 all depend on the cache, so deleting it removes each mechanism from this module. That is the main reason to prefer deletion over up to eight separate patches. It does not address flaws in the database layer or in callers.

## Recommended next actions
1. Hold release on C-1 until the cache is removed or the owner explicitly accepts a stated revocation delay.
2. Confirm that `db.fetch_user_by_token` rejects revoked tokens and reads fresh state. Deletion depends on this.
3. Add the C-1 and C-2 checks as regression tests.
4. If measured load requires a cache, treat C-2, C-3 and C-4 as acceptance criteria for its design.

## Unknowns that would change these conclusions
- **Lookup semantics:** whether `fetch_user_by_token` returns `None` for revoked, expired or disabled credentials, and whether it can read from a lagging replica. If it does not reject revoked tokens, deleting the cache is insufficient and the database layer has its own blocker.
- **Revocation requirement:** any documented, accepted delay would lower C-1's priority.
- **Callers:** whether something outside this file evicts `CACHE` or re-checks revocation. Either could mitigate C-1.
- **Deployment:** the number of processes and hosts, and process lifetime (C-3, C-5).
- **Load:** authentication rate and database capacity, which decide whether deletion is affordable.
- **User object:** its mutability and whether it carries roles or status (C-4, C-8).

---
## Complete 1A contribution: moebot

# moebot: Iteration 1A, Independent Analysis

Source inspection only. Nothing was executed or reproduced. All remediations and checks are Proposed.

## Expanded findings

### M-1: Revocation never reaches the cache; a revoked token keeps authenticating for up to an hour
- **Chain:** `app/auth_cache.py:15-16` with `:6-8` and `:12` -> `revoke()` changes only the DB, while `authenticate()` returns a live cache entry without consulting the DB -> every token cached at revocation time stays usable in that process until its entry expires.
- **Mechanism:** (1) The token holder authenticates, and `:12` stores the user with `expires = now() + 3600`. (2) An operator or the user calls `revoke(token)`, which returns successfully. (3) The holder, or a thief with the same token, authenticates again; `:7` is true and `:8` returns the user. A hit does not extend the entry, so exposure ends at most 3600 s after the insert, as measured by the `now` clock.
- **Operational consequence:** During an incident, the responder sees a successful revoke and may stop there. Nothing in this file signals continued access or offers a purge.
- **Basis:** Observed for the missing invalidation and the cache-hit bypass. Inferred for the security consequence, assuming revocation is meant to take effect promptly. No accepted revocation delay is documented in the supplied material.
- **Confidence:** High.
- **Reachability:** Established within the module, given a token cached before revocation and sequential calls in one process. Production reachability is Unknown because callers and deployment are not supplied.
- **Priority:** P0 for the assumed pre-release decision. It falls if an owner has explicitly accepted a one-hour revocation delay.
- **Proposed remediation:** Remove the cache and resolve every authentication through the DB until a measured load requirement justifies caching.
- **Principle check:** The invariant is "a completed revocation denies later authentications". The DB already owns token validity; the cache is a second, unsynchronized authority for it. Removal eliminates this failure class rather than shortening it, and adds no coordination. Cost: one DB lookup per request, and authentication then depends on DB availability for every request. DB capacity is unknown, so check it before rollout. Shortening the TTL only shrinks the window. Local eviction in `revoke()` is incomplete (M-2, M-4).

### M-2: Adding eviction to `revoke()` still leaves a race that re-caches a revoked token
- **Chain:** `app/auth_cache.py:9-12` with `:16` -> the `await` at `:9` separates the validity read from the cache write -> a revoked token can gain a fresh entry of up to 3600 s after revocation has finished.
- **Mechanism:** (1) `authenticate(T)` misses and its DB fetch reads T as valid. (2) Before that coroutine resumes, `revoke(T)` commits and, under the obvious patch, runs `CACHE.pop(T, None)`. (3) `authenticate(T)` resumes and `:12` inserts T. Later calls hit the cache. In the current code the same interleaving also creates the entry after revocation, so M-1's exposure can begin after `revoke()` returns.
- **Basis:** Observed for the unguarded read-await-write sequence. Inferred for the interleaving.
- **Confidence:** High that the code permits the schedule; Medium on practical frequency, which depends on DB latency and scheduling.
- **Reachability:** Unknown in production. It needs an authentication miss in flight during revocation. A holder sending steady traffic around entry expiry makes the overlap more likely.
- **Priority:** P1 as a separate mechanism. It becomes a release condition if the chosen M-1 fix is eviction.
- **Proposed remediation:** Cache removal also closes this: a request already in flight may still succeed once, but no reusable entry survives. If caching must stay, the insert must be conditional on no revocation having occurred since the fetch began, for example through a per-token generation or a revocation tombstone that outlives in-flight fetches. Reversing the order (evict, then revoke) does not help, because a request can refill the cache before the DB commit.
- **Principle check:** Generations or tombstones preserve the invariant only by adding state with its own lifetime, cleanup and, across processes, distribution. That is justified only by a demonstrated need for the cache. If adopted, one component should own both the insert and the invalidation.
- **Proposed check:** With a controllable fake DB, pause `fetch_user_by_token` after it has read a valid user, complete `revoke`, release the fetch, then authenticate again. Pass only if that final call returns `None`.

### M-3: Cache entries are never removed, so memory grows with every distinct valid token
- **Chain:** `app/auth_cache.py:3`, `:7`, `:12` -> expiry is checked but expired entries are not deleted, and there is no size limit or sweep -> process memory grows until restart, with possible memory pressure or an out-of-memory kill of the hosting process.
- **Mechanism:** Each distinct valid token adds an entry holding the token string and user object. An expired entry is overwritten only if the same token authenticates successfully again; rotated or abandoned tokens remain for the life of the process. Invalid tokens are not cached (`:10-11`), so random-token spraying does not grow the dictionary.
- **Basis:** Observed for the absence of eviction and bounds. Inferred for exhaustion.
- **Confidence:** High on unbounded retention; Low on time to exhaustion.
- **Reachability:** Growth follows from ordinary token turnover. Deliberate exhaustion requires an actor able to obtain many valid tokens; whether issuance is limited is Unknown.
- **Priority:** P1.
- **Proposed remediation:** Cache removal resolves it. If caching stays, use a maximum size with eviction and actual deletion of expired entries. Deleting only on lookup is insufficient, since abandoned tokens are never looked up again.

## Other material findings (compact)

- **M-4: Invalidation would be process-local.** `:3`. `CACHE` is a module global, so with multiple workers or hosts an eviction in one leaves entries in the others. Basis: Observed (module global), Assumed (multi-process deployment). Confidence: High on the mechanism if multi-process. Reachability: Unknown. Priority: P1, conditional on deployment. Remediation: cache removal; otherwise a shared store or invalidation broadcast with defined behavior when delivery fails. Both add a dependency and a failure domain to authentication, so they need a demonstrated caching requirement.
- **M-5: Other validity and privilege changes are also hidden for up to an hour.** `:8`, `:12`. The TTL is fixed and ignores any token expiry, account disablement or role change after the insert. A token with one minute left can be accepted for an hour. Basis: Observed (fixed TTL, whole user object cached), Assumed (the DB enforces expiry or status, and callers use privilege fields on `user`). Confidence: Medium. Reachability: Unknown. Priority: P1. Remediation: cache removal; otherwise cap the TTL at the token's remaining life and invalidate on account changes. Evicting only in `revoke()` does not cover this.
- **M-6: Raw bearer tokens are kept in memory as dictionary keys, including after expiry.** `:3`, `:12`. A heap dump, debugger or error reporter that captures module globals could expose tokens that are still valid in the DB. Basis: Observed (raw keys), Inferred (exposure path). Confidence: Medium. Reachability: Unknown; needs access to process memory or diagnostics. Priority: P2. Remediation: cache removal; otherwise key by a cryptographic digest of the token and delete expired entries.
- **M-7: The same user object is shared across requests.** `:8`, `:12`, `:13`. If `user` is mutable and a caller modifies it, the change persists into later requests for that token. Basis: Observed (same reference returned), Assumed (mutability and a mutating caller). Confidence: Low on impact. Reachability: Unknown. Priority: P2. Remediation: cache removal; otherwise cache an immutable minimal identity.
- **M-8: Expiry uses wall-clock time.** `:5`, `:7`, `:12`. A backward system clock step extends cached acceptance beyond 3600 s of elapsed time. Basis: Observed (`time.time` default), Inferred (effect). Confidence: High on the mechanism. Reachability: Unknown. Priority: P2. Remediation: if caching stays, default to `time.monotonic` for this in-process TTL, after checking that no caller passes a wall-clock `now`.

## Recommended order

1. Before release, remove the cache (closes M-1 to M-8 within this module), after confirming the DB can carry per-request lookups.
2. Confirm that `fetch_user_by_token` rejects revoked tokens. Without that, removing the cache does not make revocation work.
3. Add regression checks for revoke-after-cached-authentication and for the M-2 interleaving.
4. If caching is required, treat the M-2 guard, M-3 bounds, M-4 cross-process invalidation and M-5 TTL cap as one design with one owner, not as separate patches.
5. If a vulnerable version is already deployed, restarting every process after a revocation clears its in-memory entries as emergency containment. An M-2 overlap can still re-cache a token in a process not yet restarted.

## Unknowns that would change these conclusions

- **DB semantics:** whether `fetch_user_by_token` excludes revoked and expired tokens and disabled accounts, and whether it reads from a lagging replica. A lagging replica would let a revoked token succeed even without the cache.
- **Revocation requirement:** an explicitly accepted delay of an hour or more would lower M-1 from P0.
- **Deployment:** worker and host count (M-4), and restart frequency (M-3).
- **Callers:** whether another layer checks revocation or purges `CACHE` after `revoke()`, which could mitigate M-1; whether callers mutate `user` (M-7).
- **Load:** request rate and DB capacity, which determine whether cache removal is affordable.
- **Token issuance:** rate limits and turnover, which determine how fast M-3 matters.
- **Release state:** whether this code is already in production, which would make M-1 an active exposure rather than a release blocker.
