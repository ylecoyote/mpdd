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
