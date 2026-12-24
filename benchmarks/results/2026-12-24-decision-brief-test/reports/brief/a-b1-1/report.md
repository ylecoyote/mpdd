# Security review: `app/auth_cache.py`

# Part 1: Decision Brief

## Recommendation

Do not adopt this module as written. Remove the cache so that every authentication asks the database, and treat revocation as fixed only after you have confirmed that the database itself rejects revoked tokens.

## Why

1. **Revoking a token does not stop it working.** `revoke` tells the database but leaves the cached entry in place, and a cached entry is returned without asking the database. A revoked token that was used before revocation keeps working in that process for up to 3,600 seconds after it was cached. This was read in the source and does not depend on how the database behaves.
2. **Deleting the entry inside `revoke` is not enough.** A lookup already waiting on the database can finish after the revocation and cache the old answer for another full hour. If the revoke call saves the change and then errors or is cancelled, a delete placed after it is skipped. Both follow from the code's waiting points; neither was reproduced.
3. **The cache is private to one process.** With several processes, or with revocation or account changes made some other way, stale access continues. Whether your deployment has either is unknown.
4. **More than revocation may be skipped.** A cached answer also bypasses whatever the database checks for token expiry, disabled or deleted users and changed roles. Which of these exist is unknown.

No measured need for the cache was supplied. Removing it avoids having to keep a second copy of "is this token valid" in step with the database.

## What to do

All six actions below block adoption.

1. **Start here: inspect the database lookup and revoke code.** Confirm that the lookup returns nothing for revoked, expired, disabled and deleted cases, that a revocation is saved before the call returns, and that no replica or internal cache can serve the old answer. Make lookup errors deny access.
2. **Get the security owner's written answers.** How quickly must revocation take effect? May a request already being checked still succeed? By what routes can access be revoked or disabled? May callers keep an authenticated result, and for how long?
3. **Write the regression tests, watch them fail on the current code, then remove the cache.**

   ```python
   async def authenticate(token, db, now=time.time):  # `now` unused; keep until callers are checked
       return await db.fetch_user_by_token(token)
   ```

   This change and the tests are proposals; nothing has been run. Check that nothing else reads `CACHE` before deleting it. If `revoke` errors or is cancelled, do not report success; the outcome is unknown, so retry after confirming a retry is safe.
4. **Check callers.** Anything that authenticates once and keeps the result, such as a long-lived connection or a session, can stay signed in after revocation even with the cache gone. No callers were supplied.
5. **Test against the real database outside production.** Revoke, expire, disable and delete, then read at once from the same and from a different instance, 30 fresh trials each. That count is provisional. All must be rejected, and a valid token must still work.
6. **Load-test one database lookup per request** at the peak rate you expect, including invalid tokens. You need to set the latency and error limits.

**Rollout.** The fix is in effect only once every old process has exited. Rolling back to the cached version reopens the problem, so meet load trouble by adding capacity or shedding requests, unless someone with authority over the risk accepts the reopening. If the current code is already running, restarting all processes after a revocation clears cached entries. That needs its own authorization and does not help if the database itself serves stale answers.

One lower-priority hardening item (rate-limiting invalid tokens) and adding the tests to continuous integration can wait.

## What would change this

- **The database does not reject revoked tokens, or reads lag behind.** Removing the cache is then still needed but not sufficient, and the database side must be fixed.
- **Load testing shows one lookup per request is unaffordable.** Add capacity, or propose a cache with a measured need and an owner-approved maximum delay for revocation. A simple time limit or delete-on-revoke would not do. Such a design needs its own review and tests.
- **The owner accepts delayed revocation.** A bounded cache could then be considered under the same conditions.

## How far to trust it

The 16-line module was read, not run. No database code, callers, deployment configuration or load figures were available. The defect in the first reason is solid. Whether the proposed change fully restores revocation is open until the database is checked, and it cannot recall a request already in progress. Three separate reviewer passes all favored removing the cache, one of them unless a measured need exists; agreement between reviewers is not a test.

Supporting findings, tests and evidence are in the review record below.

---
