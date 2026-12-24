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
