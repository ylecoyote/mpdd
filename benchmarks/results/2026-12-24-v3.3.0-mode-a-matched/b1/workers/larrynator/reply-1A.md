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
