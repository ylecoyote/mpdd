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
