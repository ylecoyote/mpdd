# Security review: `app/auth_cache.py`

## Part 1: Decision brief

### Recommendation

Do not release this code as it is. Remove the token cache so that every authentication asks the database, and treat revocation as fixed only after the database's read path, its capacity and the rollout have been checked.

### Why

1. **Revoking a token does not stop it working.** `revoke` tells the database but leaves the cached entry in place, and a cached entry is accepted without asking the database. Anyone who used a token before it was revoked, including someone who stole it, can keep using it in that process for up to 3600 seconds after the entry was written.
2. **Just deleting the entry inside `revoke` is not enough.** A lookup already waiting on the database can read the token as valid, resume after the revocation, and write a fresh 3600-second entry. An entry removal placed after the database call is also skipped if that call fails or is cancelled, even though the revocation may already have been saved.
3. **Each process has its own cache.** A revocation handled by one process, or written straight to the database, would not clear the others. Whether you run several processes or have other ways to revoke is unknown.
4. **The cache may also hide other changes.** It ignores any token expiry, and it keeps returning the stored user after that user is disabled, deleted or has a role changed. This matters if tokens expire or the user object carries permissions.

Removing the cache deals with all of these without adding new state, provided the database lookup itself rejects revoked and expired tokens and returns current user data. No load figure or speed requirement was supplied that would justify keeping the cache.

### What to do

All of this is proposed. Nothing has been changed or run. Steps 1 to 7 block calling the problem fixed.

1. **Start here: confirm what the database lookup guarantees.** After a successful revocation, can `fetch_user_by_token` still return the user, through a lagging replica or its own cache? Does it reject expired tokens and disabled or deleted users, return the current role, and raise an error rather than return a user when it cannot decide? This decides whether removing the cache is enough.
2. **Remove the cache.** `authenticate` becomes `return await db.fetch_user_by_token(token)`, and `CACHE` goes. Search callers and tests for `CACHE` and `now=` first.
3. **Test revocation under awkward timing**, with a fake database: revoke after a token has been used; revoke while a lookup is waiting; authenticate while a revocation is waiting; and a revocation that is saved and then errors or is cancelled. Confirm the token works before revocation and is rejected on calls started afterwards. See each test fail on the current code.
4. **Test against the real database read path.** Change things from a second process and check the first at once: revocation through `revoke`, revocation written directly, token expiry, user disabled, user deleted, role lowered. The proposed count is 30 trials each, all of which must pass.
5. **Check that the database can take the load.** Set the peak authentication rate and the limits for latency, errors and spare database capacity, then test at that rate and at twice it. Set a lookup time limit: neither the current code nor the proposed change has one.
6. **Search for callers that keep the returned user**, for example in sessions or long-lived connections. They would outlive a revocation even with the cache gone.
7. **Roll out completely.** Old processes keep accepting cached revoked tokens until they exit. Replace all of them, then probe each with a test token revoked after the rollout.

If a revoked token must be shut out from a running deployment now, restarting every process clears the cached entries. This is temporary: the cache fills again.

One further item can wait: checking for rate limiting against floods of invalid tokens. Do not add caching of failed lookups or merging of simultaneous lookups to handle load; merging can give a caller who arrives after a revocation an answer fetched before it.

### What would change this

- **The database lookup accepts revoked or expired tokens, or reads stale data.** Removing the cache would then not be enough; the read path must be fixed too.
- **The database cannot carry the load.** Release stays on hold until a named owner states how long a revoked token may keep working. A cache design would then need fresh review and the tests re-run. A stopgap that blocks revoked tokens from being cached again was sketched, but it covers only one process, grows without a known safe limit, and was not reviewed by the other two reviewers.
- **Tokens never expire, or the user object carries nothing that affects access.** The matching concerns in reason 4 would drop away. The revocation problem would not.

Even after the fix, a request already waiting on the database when the revocation is saved can still be accepted once.

### How far to trust it

The code was read, not run. The flaw in reason 1 follows directly from the code. The timing and multi-process problems are reasoned from it and have not been reproduced. The database code, callers, deployment, token expiry and traffic were not supplied. Three reviewers worked separately at first and agreed on the main flaw and on removing the cache; their agreement is not a test, and the models they ran on were not recorded, so they may share blind spots.

Full detail is in the review record below.

---
