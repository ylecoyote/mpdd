# Larrynator: Iteration 1A (independent, source-only)

Artifact: `app/auth_cache.py` block in task.md (sha256 prefix 0fd351154f6c354f, as given in the packet; not recomputed). Nothing was executed or changed. All fixes and checks below are Proposed.

## Expanded findings

### l-1: Revocation does not reach the cache that authorizes requests
- **Anchor:** `app/auth_cache.py:6-8` (cache hit returns the user), `:12` (3600 s entry), `:15-16` (`revoke` calls only `db.revoke_token`).
- **Invariant violated:** once `revoke(token)` has returned successfully, `authenticate(token)` must not return a user. (That this is intended is inferred from the existence of `revoke`; task.md states no revocation latency target.)
- **Failure:** the holder authenticates at t=0, which writes the entry. The token is revoked at t=1. Every call in the same process while `now() < t_fill + 3600` hits line 8 and returns the user without consulting `db`.
- **Bound:** the stale window is at most 3600 s of wall-clock time from the fill. Hits do not refresh it. This holds per process, and assumes a non-stepping clock and nothing outside this file clearing `CACHE`.
- **Basis:** Observed (control flow). It does not depend on database semantics. **Confidence:** High. **Reachability:** any token successfully authenticated in that process before revocation. Whether the module is deployed is unknown. **Priority:** P0 for adoption.
- **Remediation (preferred):** delete `CACHE` and the TTL branch, so each `authenticate` asks `db`, the revocation authority. This removes the duplicated authorization state instead of coordinating it.
  - **Precondition (unknown):** `fetch_user_by_token` must return `None` for revoked and expired tokens. This needs checking; nothing in the source shows it.
  - **Cost:** one database read per request. No load figure is available to justify the cache.
  - **Residual:** a request whose lookup completed before the revocation committed can still finish.
- **Check:** authenticate, revoke, authenticate again, and expect `None`. It should fail against the current source.

### l-2: An in-flight lookup can re-install a revoked token, so adding `CACHE.pop` to `revoke` is not enough
- **Anchor:** `app/auth_cache.py:9` (`await` between the authority read and the cache write), `:12` (unconditional write), `:16` (second `await`).
- **Invariant violated:** a result read before a revocation must not be published to the cache after that revocation.
- **Failure (with a pop-after-revoke patch):**
  1. A misses and reads `user` while the token is still valid, then suspends.
  2. B runs `db.revoke_token` and pops the (absent) entry.
  3. A resumes and writes the entry at line 12 with a fresh 3600 s expiry.
  4. The revoked token is accepted for up to an hour.
- **Other orderings:**
  - Popping *before* `db.revoke_token` lets a lookup refill the entry while line 16 is suspended.
  - Popping *after* it is skipped if `revoke_token` commits and then raises or is cancelled, unless the pop is in `finally`.
- **Basis:** Inferred (from the async interleaving, assuming `db` calls can suspend and a lookup can observe pre-revocation state). **Confidence:** High for the interleaving, Unknown for its frequency. **Reachability:** needs concurrent authenticate and revoke on the same token; a token holder can raise the odds by sending requests continuously. **Priority:** P1. It is latent today because l-1 already dominates, and becomes decisive if the fix keeps the cache.
- **Remediation:** as l-1. If a cache must stay, a bare pop is insufficient. It needs a per-token revocation generation or tombstone, checked between line 9 and line 12 and on every hit, or serialization of fill and revoke. That is new state to coordinate, and it still does not solve l-3.

### l-3: Process-local invalidation cannot cover other processes or other revocation paths
- **Anchor:** `app/auth_cache.py:3` (module-level dict), `:15-16`.
- **Invariant violated:** revocation must apply wherever the token is accepted, however it was revoked.
- **Failure:** worker 1 has the token cached. Revocation is handled by worker 2, or by a direct database or admin path that never calls this `revoke`. Worker 1 keeps accepting the token until its entry expires, even if `revoke` is patched to clear the local entry.
- **Basis:** Observed that the cache is process-local and only this file's functions touch it here. Assumed that there are multiple processes or external revocation paths. **Confidence:** High for the mechanism. **Reachability:** Unknown (deployment unknown). **Priority:** P1; an adoption gate should settle the topology.
- **Remediation:** as l-1. A retained cache would need shared invalidation, or an explicitly accepted staleness bound set by a risk owner.

## Compact findings

- **l-4:** A hit skips every authority check, not only revocation (`:6-8`). User disablement, deletion, role or permission changes, and the token's own expiry can be stale for up to 3600 s. The cache TTL is independent of token lifetime. Basis: Observed bypass; the consequences are Inferred, depending on what `db` enforces and what `user` carries. Suggested P1. Removing the cache fixes it.
- **l-5:** Entries are never evicted (`:3`, `:12`). Expired entries stay until the same token is successfully looked up again, which overwrites them. Memory grows with the number of distinct tokens ever accepted. Invalid tokens are not inserted (`:10-11`). Basis: Observed; operational impact Unknown. Suggested P2.
- **l-6:** Raw bearer tokens are retained as dictionary keys for the life of the process (`:12`), which widens exposure through memory dumps or debugging tools. Basis: Observed retention, Inferred exposure. Suggested P2.
- **l-7:** Expiry uses the adjustable wall clock (`:5`, `:7`, `:12`), so a backward clock step extends the stale window beyond 3600 s. Basis: Inferred. Suggested P2.
- **l-8:** Hits return the same `user` object that was cached (`:8`, `:12`). A caller that mutates it, for example to add request-scoped privileges, would affect later requests with that token. Basis: Inferred; the object's type and caller behavior are unknown. Suggested P2.

## Recommended next actions
1. Do not adopt as written (l-1).
2. Remove the cache.
3. Confirm that `fetch_user_by_token` rejects revoked and expired tokens.
4. Add the revoke-then-authenticate regression check.
5. Reintroduce caching only with a measured need and a stated, owner-approved staleness bound. It would have to address l-2 and l-3.
