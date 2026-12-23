# Moebot: Iteration 1A (independent, blind)

Scope: source-only reading of `app/auth_cache.py`. Nothing was executed, no failure was reproduced, and all remediations and checks are **Proposed**.

## Expanded findings

### MOE-1: Revocation does not reach the cache
- **Chain:** `app/auth_cache.py:15-16` (`revoke` only awaits `db.revoke_token`), with `:6-8` (a hit returns without consulting the DB) and `:12` (3600 s TTL) -> a token cached before revocation keeps authenticating after `revoke` returns successfully -> its holder, including an attacker with a stolen token, retains that user's access for the rest of the TTL: up to 3600 s after insertion in each process holding an entry (assuming a well-behaved clock, see MOE-6).
- **Operational trap:** an incident responder sees `revoke` succeed and believes access is cut. Nothing in the code signals otherwise, and the module offers no cache purge. A process restart would clear this in-memory dictionary.
- **Basis:** Observed for the missing invalidation and DB-free hit path. Inferred for the access consequence.
- **Confidence:** High.
- **Reachability:** established within the module for authenticate -> revoke -> authenticate in one process inside the TTL. Production reachability is Unknown (callers and deployment not supplied).
- **Proposed priority:** P0 for any use that relies on revocation taking effect promptly. If the owner explicitly accepts a revocation delay of up to one hour, reassess as P1. The required revocation latency is an open decision.
- **Remediation:** the safest immediate containment is to bypass or remove the cache, so every authentication consults the DB. Its cost is one DB lookup per request; capacity is Unknown. If the cache must stay, evict on revoke **and** close MOE-2; eviction alone is incomplete. Shortening the TTL only narrows the window.
- **Principle note:** the DB is the apparent authority for token validity, and the cache is a second, unsynchronised copy. Removing it eliminates the failure class; local eviction adds a coherence obligation.
- **Check:** with a fake DB, authenticate T, await `revoke(T)`, authenticate T again. Pass only if the last call returns `None`.

### MOE-2: An in-flight lookup can cache a token after it is revoked
- **Chain:** `app/auth_cache.py:9-12` (await, then unconditional insert) against `:16` -> (1) `authenticate(T)` reads T as valid and is suspended before resuming; (2) `revoke(T)` commits and returns; (3) `authenticate` resumes and writes T with a fresh 3600 s expiry -> a revoked token is cached for up to an hour *after* revocation.
- **Why it matters separately:** this survives the obvious fix to MOE-1. Adding `CACHE.pop(token, None)` to `revoke` runs at step 2, when there may be nothing to remove, and step 3 then inserts the entry.
- **Basis:** Observed for the await/insert structure. Inferred for the interleaving.
- **Confidence:** High that the source permits it; Low on how often it occurs.
- **Reachability:** requires overlapping calls for the same token and a DB read that precedes the revocation. Production reachability is Unknown. An attacker sending continuous requests would increase the chances of overlap.
- **Proposed priority:** P1, and an acceptance condition for any MOE-1 fix that keeps the cache.
- **Remediation:** no cache means no such persistence. If retained in a single event loop: capture a revocation generation before the fetch; insert only if it is unchanged, with no await between check and insert; have `revoke` advance the generation and evict after the DB commit. This does not cover other processes or stale DB reads. An error or cancellation during `revoke` leaves the commit outcome ambiguous, so its handling must be specified.
- **Check:** use a fake DB that captures the valid user and then blocks; complete `revoke(T)`; release the fetch. Pass only if a subsequent `authenticate(T)` returns `None`. The overlapping call itself may legitimately return the user, depending on the required ordering.

### MOE-3: Process-local cache makes local eviction incomplete with multiple workers
- **Chain:** `app/auth_cache.py:3` (module-level `CACHE`) -> with several processes or hosts, eviction in the one handling `revoke` leaves the others' entries intact -> the token's validity depends on which worker serves the request, for up to the remaining TTL on each. This is intermittent and hard to diagnose during an incident.
- **Basis:** Observed for process-local state. Assumed for multi-process deployment.
- **Confidence:** High on the mechanism if multi-process; Unknown whether that applies.
- **Reachability:** Unknown.
- **Proposed priority:** P1, conditional on deployment. It determines whether a local-eviction fix is acceptable at all.
- **Remediation:** confirm the worker/host topology before choosing a cache-preserving fix. If multi-process, prefer the DB check on every request. A shared cache or invalidation broadcast adds a dependency and shared failure domain, and needs defined behaviour for lost messages; justify it with measured DB load first.
- **Check:** two processes both cache T; revoke through one; the other must reject T within the agreed revocation latency.

## Compact findings

| Alias | Anchor | Mechanism and consequence | Basis | Confidence | Reachability | Priority | Proposed remediation |
| --- | --- | --- | --- | --- | --- | --- | --- |
| MOE-4 | `:7-8`, `:12` | TTL ignores other validity changes. A token's own earlier expiry, account disablement, a role change, or revocation outside this function is not seen until the entry expires | Observed fixed TTL and cached user; Assumed that such states exist | Medium | Unknown | P1, conditional | Bypassing the cache covers whatever the DB lookup enforces. Otherwise cap the TTL at token expiry and define invalidation for account changes |
| MOE-5 | `:3`, `:12` | No size bound, and expired entries are never deleted, only overwritten if the same token is looked up successfully again. Memory grows with distinct valid tokens over process life. Invalid tokens are not cached (`:10-11`), so random-token spraying does not fill it | Observed retention; Inferred exhaustion risk | High on growth, Low on exhaustion | Unknown; depends on token issuance rate and process lifetime | P2 | If retained, bound the size and purge expired entries |
| MOE-6 | `:5`, `:7`, `:12` | Default `time.time` is a wall clock. A backward adjustment extends cached validity past 3600 s of elapsed time | Observed clock choice; Inferred effect | High on mechanism, Low on occurrence | Unknown | P2 | Use `time.monotonic` for the in-process TTL |
| MOE-7 | `:3`, `:12` | Raw bearer tokens are dictionary keys and persist after expiry (MOE-5), so a heap dump or debug output of `CACHE` could expose usable credentials | Observed storage; Inferred exposure | Medium | Unknown; needs memory or debug access | P2 | Remove the cache, or key by a token digest |
| MOE-8 | `:9-12` | No coalescing of concurrent misses and no negative caching. Simultaneous misses and repeated invalid tokens each cause a DB lookup | Observed absence; Inferred load risk | Medium | Unknown; upstream rate limits and DB capacity not supplied | P2 | Rate-limit upstream if load warrants it. Do not add negative caching without defining its staleness |
| MOE-9 | `:8`, `:12-13` | The same `user` object is returned to every caller within the TTL. If mutable, one request's changes can leak into later ones | Observed shared reference; Assumed mutability and mutation | Low | Unknown | P2 | Return an immutable identity value; inspect the DB return type and callers |

## Recommended order
1. Decide the maximum acceptable revocation latency and confirm the process topology.
2. Contain MOE-1 by bypassing the cache, if DB capacity allows. This also removes MOE-2, MOE-3, MOE-5, MOE-6, MOE-7 as it concerns the cache, and MOE-9 as it concerns cross-request cache sharing. It increases exposure to the load concern in MOE-8.
3. If the cache is retained, do not accept a plain `pop` in `revoke` as the complete fix; require the MOE-1 and MOE-2 checks, plus the MOE-3 check when multi-process.

## Limits
- That `fetch_user_by_token` rejects revoked tokens is **Assumed**. If it does not, or reads from a lagging replica, bypassing the cache will not by itself fix revocation.
- `revoke` (`:15-16`) contains no caller authorization check. Whether callers enforce one is Unknown, so this is a question for the caller review, not a finding.
