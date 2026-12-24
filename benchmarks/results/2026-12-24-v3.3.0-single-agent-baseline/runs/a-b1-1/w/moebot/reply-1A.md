# Reply 1A: moebot

Anchoring mode: Artifact. Source-only review; nothing executed. Line numbers follow the packet listing of app/auth_cache.py.

## Expanded findings

### MB-1: Revocation does not invalidate cached authorization
- **Anchor:** app/auth_cache.py:36-37 (`revoke` only calls the DB); :6-8 (a hit returns without consulting the DB); :12 (3600 s TTL).
- **Failure:** A token is used, then revoked. Any process holding the entry keeps returning the user until it expires. An operator revoking a leaked token at 2 AM sees success while the holder stays authenticated.
- **Blast radius:** Every token authenticated in the preceding hour, for up to 3600 s after it was cached, with that user's full privileges.
- **Basis:** Observed (control flow). **Confidence:** High. **Reachability:** Reachable within one process given authenticate, then revoke, then authenticate with the same token; production traffic is unknown.
- **Suggested priority:** P0, on the assumption that revocation is meant to take effect promptly. No grace window is stated anywhere in task.md.

### MB-2: An in-flight lookup can repopulate the cache after revocation
- **Anchor:** app/auth_cache.py:9 (await), :12 (unconditional write), :36-37.
- **Failure:** `authenticate` reads the user as valid and suspends; `revoke` completes; `authenticate` resumes and caches the pre-revocation result for a fresh 3600 s. Adding only `CACHE.pop(token)` to `revoke` does not close this, whether the pop runs before or after the DB await.
- **Blast radius:** A token holder who sends requests while being revoked can regain up to an hour of access. This is the likely incident pattern: revoking a token that is actively being abused.
- **Basis:** Inferred (needs concurrent scheduling and a DB read that can be ordered before the revoke commit). **Confidence:** High that the source permits it; DB semantics unknown. **Reachability:** Unknown.
- **Suggested priority:** P1; it must be in the acceptance check for any fix that keeps a cache.

### MB-3: The cache is process-local, so local eviction cannot revoke fleet-wide
- **Anchor:** app/auth_cache.py:3 (module-level dict).
- **Failure:** With several workers or hosts, `revoke` runs in one and the others keep their entries. A single-process test of an eviction fix passes while production still honors the token. Revocations made by any path other than this `revoke` (admin SQL, another service) are also invisible.
- **Blast radius:** Same window as MB-1, on an unpredictable subset of requests, which is hard to diagnose.
- **Basis:** Inferred (deployment unknown). **Confidence:** High for the code property. **Reachability:** Unknown.
- **Suggested priority:** P1; a gate question on deployment topology.

## Compact additional findings
- **MB-4** (app/auth_cache.py:6-8, :12, :17 area): Cached `user` is a snapshot. Account disable, role or permission change, or a DB-side token expiry earlier than 3600 s is not reflected on a hit. Basis: Inferred (depends on what the DB and `user` hold). Confidence: Medium. Reachability: Unknown. P1.
- **MB-5** (app/auth_cache.py:3, :12): No size bound or eviction. Expired entries are removed only by being overwritten on reuse of the same token. Growth is limited to distinct tokens the DB accepted (:10-11 excludes invalid ones), so it depends on token issuance rate. Basis: Observed (no eviction); operational impact Inferred. Confidence: Medium. P2.
- **MB-6** (app/auth_cache.py:3, :12): Raw bearer tokens are dict keys and persist, including revoked and expired ones, for the process lifetime. A heap dump or debug dump of `CACHE` discloses credentials. Basis: Observed (retention); exposure path Assumed. Confidence: Medium. P2.
- **MB-7** (app/auth_cache.py:9-11): Unknown or revoked tokens are never cached, so each attempt is a DB query (once the stale entry, if any, has expired). Any rate limiting is outside this file. Basis: Observed for the code; DoS impact Assumed. Confidence: Low. P2.
- **MB-8** (app/auth_cache.py:5, :7, :12): TTL uses wall-clock `time.time`; a backward clock step extends entry lifetime, including a revoked one. Basis: Inferred. Confidence: Medium. Reachability: Unknown. P2.

## Suggested remediation
**Recommended:** remove the cache (drop :3, :6-8, :12) so every authentication asks the DB. This eliminates MB-1 through MB-6 and MB-8 at the source level, provided the DB read reflects committed revocations (not a lagging replica). Main tradeoff: one DB read per request; no load data exists showing that the cache is needed.

Principle check:
- **First Principles:** the requirement is that a revoked token stops authorizing. The cache is an optimization that keeps a second copy of the authorization decision. Removing it eliminates the failure class; a shorter TTL only contains it.
- **SRP:** the DB owns token validity. The cache creates a competing authority.
- **DRY:** validity is defined in the DB and duplicated in `CACHE` with its own lifetime rule.

If load evidence later requires caching, a local `pop` plus lock is not enough across processes. That design needs a named owner for invalidation, an answer to MB-2 (a revocation version or tombstone checked at write time) and to MB-3 (shared invalidation), and a stated maximum staleness. A short TTL alone is acceptable only if someone with authority states a revocation window.

## Open decisions and proposed checks (unexecuted)
- What is the maximum acceptable delay between revoke and denial? (Assumed here: none.)
- How many processes serve this, and do other paths revoke tokens?
- Check A: authenticate, revoke, authenticate returns None.
- Check B: pause the DB fetch after it reads "valid", complete revoke, resume; the next authenticate returns None. The in-flight call's own result is a separate requirement decision.
- Check C: populate two processes, revoke through one, both deny.
- Success control: a valid unrevoked token still authenticates.
