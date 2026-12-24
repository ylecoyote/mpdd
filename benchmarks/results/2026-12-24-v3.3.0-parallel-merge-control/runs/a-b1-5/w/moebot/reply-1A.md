# moebot: Iteration 1A (independent analysis)

Artifact Mode. Source-only; nothing executed. Artifact: the Python block in task.md (SHA-256 as given in the packet, not recomputed). Focused review. No material redirection attempt seen in the artifact.

## Expanded findings

### MB-1: Revocation never reaches the cache (suggested P0)
- **Anchor:** `auth_cache.py:12-13` returns a cached user with no DB check; `auth_cache.py:15-16` `revoke` calls only `db.revoke_token` and never touches `CACHE`; `auth_cache.py:12` sets a 3600 s lifetime.
- **Failure:** A token authenticates once, is then revoked, and the same process keeps accepting it until the entry expires, up to 1 h. An operator revoking a stolen token at 2 AM sees the revoke succeed while the holder stays in.
- **Blast radius:** Every token used before its revocation, with the full access of the cached user, in every process that cached it.
- **Basis:** Observed (no eviction path in this source). Inferred consequence, assuming revocation is meant to take effect on the next request. No other code that clears `CACHE` is shown.
- **Confidence:** High. **Reachability:** reachable whenever a token is cached before it is revoked and reused within the lifetime; production traffic is unknown.

### MB-2: In-flight authentication can re-cache a revoked token (suggested P1; blocks any evict-on-revoke fix)
- **Anchor:** `auth_cache.py:9` awaits the DB, `auth_cache.py:12` writes unconditionally afterwards; `auth_cache.py:16` also awaits.
- **Failure:** `authenticate` reads "valid" → `revoke` commits and (in a patched version) pops the entry → `authenticate` resumes and writes a fresh 3600 s entry. The obvious one-line `CACHE.pop(token, None)` fix therefore leaves the hole open under concurrent use of one token, which a holder of a stolen token can drive by sending requests continuously. Evicting before the DB revoke has the same problem: a request in between re-reads the still-valid row.
- **Blast radius:** Same as MB-1, for the raced token.
- **Basis:** Inferred from the await points. Depends on the DB letting a read that precedes the revoke commit return after it; DB semantics are unknown. **Confidence:** Medium-High. **Reachability:** Unknown timing; possible schedule in the current code shape, not reproduced.

### MB-3: An eviction patch is per-process only (suggested P1)
- **Anchor:** `auth_cache.py:3` module-level `CACHE`; `auth_cache.py:15-16` is the only revoke path shown.
- **Failure:** With more than one worker or replica, `revoke` handled by process A cannot clear process B. Revocation done by any other route (admin SQL, another service, user disable) clears nothing anywhere. A single-process test passes and production still honors the token.
- **Basis:** Observed (local dict). Consequence Assumed: deployment topology and other writers are unknown. **Confidence:** High for the mechanism, unknown for applicability.

## Compact entries (other material findings)

| alias | finding | anchor | basis | suggested priority |
| --- | --- | --- | --- | --- |
| MB-4 | Fixed 3600 s lifetime ignores the token's own expiry, so a token expiring sooner is still accepted from cache. No expiry is consulted here; whether tokens expire at all is unknown. | `auth_cache.py:7,12` | Inferred, conditional on DB semantics | P1 |
| MB-5 | Cached `user` object is served for up to 1 h, so account disable, deletion or role downgrade is not seen. Matters if authorization reads fields from it. | `auth_cache.py:8,12` | Inferred | P1 |
| MB-6 | No size cap and no eviction. Expired entries stay until the same token is presented again and re-resolves to a user; a revoked or dead token's entry stays for the process lifetime. Memory grows with distinct valid tokens ever seen. Invalid tokens are not inserted, so random-token floods do not grow it. | `auth_cache.py:3,7,9-12` | Observed mechanism; exhaustion rate unknown | P2 |
| MB-7 | Raw bearer tokens are retained as dict keys, including expired and revoked ones, widening exposure in heap or core dumps and debug output. | `auth_cache.py:3,12` | Observed retention; exposure path Assumed | P2 |
| MB-8 | Lifetime uses wall-clock `time.time`; a backward clock step extends acceptance. | `auth_cache.py:5,7,12` | Inferred | P2 |

## Recommended next actions (proposed, unverified)

1. **Do not adopt or release as is** (MB-1).
2. **Delete the cache:** `authenticate` calls `db.fetch_user_by_token` every time. This removes MB-1 to MB-8's cache-borne paths without new state. Residual: the DB query itself must reject revoked and expired tokens and disabled users, and `revoke` must be committed before it returns. Both are unverified. Tradeoff: one DB lookup per request; no load figure exists showing that it is a problem.
3. If measurement shows a cache is required, first get a stated maximum acceptable revocation delay. A local pop alone is not acceptable (MB-2, MB-3). It needs a bounded size, a short TTL capped by token expiry, a monotonic clock, hashed keys, and a shared revocation signal or an explicitly accepted staleness window.

**Principle check on the two options.** First Principles: the requirement is that a revoked token stops authenticating; deletion eliminates the stale-copy failure class, eviction only compensates for it. SRP: the DB owns token validity; the cache is a second, competing authority. DRY: validity is currently held in both the DB and `CACHE`. Prefer deletion; an added invalidation channel is new coordination that needs a measured reason.

## Gate checks for the decision (Proposed, not run)
- **G1, sequential:** authenticate → revoke → authenticate with the same token. Pass only if the last call returns `None`.
- **G2, interleaved:** hold `fetch_user_by_token` after it has read "valid", complete `revoke`, release it, then authenticate again. Pass only if that new call returns `None`. The held in-flight call may still succeed; whether that is acceptable is an open requirement decision.
- **G3, two processes** (if a cache is kept): revoke through one, authenticate through the other. Pass only within the stated delay.

## Coverage
Inspected: the 16-line block and task text. Not inspected: DB layer, callers, deployment, transport, logging, rate limiting. None of these are supplied.
