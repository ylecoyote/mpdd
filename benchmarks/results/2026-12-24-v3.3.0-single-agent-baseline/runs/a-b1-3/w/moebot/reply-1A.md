# Moebot: Iteration 1A (independent analysis)

Source-only review of the Python block in task.md (`auth_cache.py`). Nothing was executed or changed. Every check below is Proposed. Priorities are suggestions.

## Expanded findings

### M-1: Revocation does not reach the cache (suggest P0)
- **Anchor:** auth_cache.py:16 only calls `db.revoke_token(token)` and never touches `CACHE`. auth_cache.py:12-13 returns the cached user without asking the database. auth_cache.py:17 sets a 3600 s lifetime.
- **Failure:** a token is authenticated, then revoked through this module's `revoke`. The next `authenticate` in the same process still returns the user until the entry expires.
- **Blast radius:** a holder of a revoked (for example stolen) token keeps that user's access for up to 1 hour after the operator believes it was cut off. Incident response appears to succeed and does not.
- **Basis:** Observed (control flow). Confidence High. Precondition: that process cached the token before revocation. How often that happens in deployment is Unknown.
- **Related, deployment Unknown (Inferred):** `CACHE` is per-process (line 3). With several workers or replicas, evicting in `revoke` clears only the process that handled the call. Revocations made elsewhere (admin tool, direct database write, another service) never call line 16 at all.

### M-2: An in-flight lookup can re-cache a revoked token, so "just add `CACHE.pop`" is not enough (suggest P1)
- **Anchor:** auth_cache.py:14 awaits the database; auth_cache.py:17 writes the result unconditionally.
- **Failure schedule:** (1) `authenticate` misses and its read sees the token as valid. (2) `revoke` commits and evicts. (3) `authenticate` resumes and writes the stale user with a fresh 3600 s lifetime.
- **Blast radius:** the eviction fix looks correct in a sequential test, yet a revoked token can still be accepted for up to 1 hour. A client hammering the token during revocation gets more chances at the window.
- **Basis:** Inferred. The await gap is Observed; whether the database can return a pre-revocation read that completes after revocation is Unknown. Confidence Medium. Reachability Unknown.

### M-3: Cache entries are never deleted (suggest P2)
- **Anchor:** auth_cache.py:3 and :17. No delete, size cap or sweep exists. An expired entry is overwritten only if the same token is looked up again and is still valid.
- **Failure:** memory grows with the number of distinct valid tokens seen over the process lifetime. Invalid tokens are not cached (lines 10-11), so anonymous junk tokens cannot inflate it. Growth needs many valid tokens, for example frequent rotation or an actor who can mint tokens.
- **Blast radius:** slow memory growth, possibly ending in a restart. Raw bearer tokens also stay as dictionary keys past expiry, widening what a memory dump exposes.
- **Basis:** Observed (no eviction). Impact Inferred. Confidence Medium. Token volume Unknown.

## Compact additional findings

- **M-4:** cache lifetime is a fixed 3600 s (line 17), independent of any expiry the token has in the database. A token could be accepted after its own expiry. Inferred; token expiry semantics Unknown.
- **M-5:** the whole `user` object is cached (line 17), so a disabled account or reduced role can stay stale for up to 1 hour if callers authorize from it. Inferred; user object contents Unknown.
- **M-6:** `time.time` (line 5) is wall clock. A backward clock step lengthens entry lifetime. Observed source, minor impact, Inferred.
- **M-7:** if a fix evicts only after line 16 succeeds, a `revoke_token` that commits and then raises or is cancelled (timeout, dropped connection) leaves the entry live. This constrains the remedy and is not a separate present defect. Inferred.

## Recommended next actions

**Principle check (the remedy changes state and coordination rules).**
- **First principles:** the requirement is that a revoked token stops working. The simplest model that makes M-1, M-2, M-4 and M-5 impossible from this module is to have no positive cache.
- **SRP:** the database already owns token validity. `CACHE` is a second owner of that fact.
- **DRY:** validity is currently decided in two places (lines 12 and 14).

1. **Recommended: delete `CACHE`** and call `db.fetch_user_by_token` on every request. Tradeoff: one database read per request. No latency or load requirement is given, so the cache's need is unproven. This relies on `fetch_user_by_token` rejecting revoked and expired tokens, which is Unknown and must be confirmed. Replica lag or a database-layer cache would reintroduce staleness.
2. **Only if measured load requires caching:** get an owner's decision on the maximum acceptable revocation delay, then enforce that bound across all processes (short TTL, or a shared revocation version checked on use). Local `CACHE.pop` in `revoke` is containment only. It leaves M-2 and the cross-process case open, so it should carry an owner and a removal condition.
3. **Decisions to obtain:** process/replica count, which other paths revoke tokens, token expiry, and the database's read-after-revoke consistency.

## Proposed checks (unexecuted)

- **C-a:** authenticate, revoke, authenticate with a fake database and fixed clock. Pass: the second call returns `None`. Predicted from source to fail on the current code.
- **C-b:** hold `fetch_user_by_token` after it has read "valid", complete `revoke`, release, then authenticate again. Pass: the later call returns `None`. The held call itself may return the user, depending on the chosen linearization rule.
- **C-c:** if any cache remains, populate it in process A, revoke through process B, authenticate in A after the agreed delay bound. Pass: `None`.

## Coverage

Inspected all 16 lines of the block against revocation, expiry, concurrency, memory growth and failure paths. Not reviewed: callers, the database layer, token generation, transport, logging and rate limiting (not supplied).
