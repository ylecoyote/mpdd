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
