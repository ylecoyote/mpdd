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
