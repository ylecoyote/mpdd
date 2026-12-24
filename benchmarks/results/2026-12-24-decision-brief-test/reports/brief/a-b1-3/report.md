# Security review: `app/auth_cache.py`

## Part 1: Decision brief

### Recommendation

Do not release this cache, or keep relying on it, where a revoked token must stop working promptly. Delete the cache so every authentication asks the database, after confirming that the database lookup really rejects revoked tokens.

### Why

1. **Revocation does not reach the cache.** `revoke` only tells the database. A cached token is returned without asking the database, so it keeps working in that process until its entry expires, normally up to about an hour after it was cached. This was read in the source but not run.
2. **Removing the entry on revoke is not enough.** A lookup already waiting on the database can read "valid", then write a fresh one-hour entry after the revocation has finished. Removing the entry before the database call lets it be refilled. Removing it afterwards is skipped if the call saves the revocation and then fails or is cancelled. This follows from the code's await points. How often it would happen is unknown.
3. **The same stored copy causes other weaknesses.** Token expiry, account disabling and role changes can go unseen until the entry expires. The cache also belongs to one process, so revocations made elsewhere cannot clear it. It keeps raw tokens in memory, has no size limit and shares one user object between callers. How much these matter depends on parts of the system that were not supplied.

Deleting the cache removes all of these at their source in this module. The price is one database read per authentication. Logins that are cached today would also start failing during a database outage. Nobody has shown that the database can carry that load, or that the cache was ever needed.

### What to do

The first three block the decision. All fixes and tests here are proposals; nothing has been applied or run.

1. **Start here: check the database code.** Inspect the token lookup and the revoke call. The lookup must reject revoked and expired tokens and return the current account state, from an up-to-date source rather than a lagging replica or another cache. If it does not reject revoked tokens, deleting this cache will not make revocation work. Then confirm it with tests: revoked, expired, disabled, role-changed, revoked by any other route, and a valid token that still works.

   **If the code is already deployed, do this at the same time:** treat revocation as delayed, and restart every process after any security-related revocation. The restart counts only once every old process has stopped after the revocation was saved. "One hour" is not a strict upper limit without a restart.

2. **Name a security owner and get answers.** How quickly must revocation take effect? May a request already in progress still succeed? Even with no cache, one can. Do tokens expire? How many processes run, and what else can revoke a token? Which account changes must take effect, and how fast?

3. **Delete the cache, test it and roll it out.**
   - Remove the store, the cached-return path and the cache write. Search for callers or tests that pass the `now` argument or use `CACHE` before removing them.
   - Show that the new tests fail on the current code, then pass on the fix. Cover: revoke then authenticate; revoke during a lookup; revocation saved but the call fails or is cancelled; a second process; revocation by another route; expiry and account changes; and a valid token that still works.
   - Before rollout, agree peak demand and limits for delay and database query rate, then load-test against them, including a slow and an unavailable database. No authentication may succeed while the database is unavailable.
   - After rollout, confirm no old process is still serving, and that a test token revoked once is rejected everywhere.
   - Do not roll back to the current build. It restores the flaw. Fix forward, or block authentication.

Two smaller items can wait: rate limiting for unknown tokens if load tests show little headroom, and, only if requests already in progress must also be stopped, an extra check inside each protected action.

### What would change this

- **The database cannot carry the load.** First consider adding database capacity. A cache is acceptable only if an owner accepts a stated revocation delay above zero and someone owns the cache. Its expiry would be counted from *before* the database read, on a clock that cannot jump backwards, and never extended on reuse. It would need its own tests, plus fixes for token expiry, shared objects, size limits and raw tokens. Do not restore the current one-hour design.
- **Revocation must also stop requests already in progress.** Deleting the cache is then necessary but not sufficient.
- **The lookup does not reject revoked tokens, or reads stale data.** That must be fixed as well before any release.
- **A long revocation delay is acceptable.** Urgency drops, but the current code still does not guarantee any strict delay.

### How far to trust it

Only the 16 lines supplied were examined, by reading. Nothing was run. The database code, callers, deployment, tests and any runtime behaviour were not available. Token generation, transport, logging and rate limiting were not reviewed. Three reviewers working from separate starting points supported deleting the cache, with no dissent on the main rulings. Which models they ran on was not recorded, so their agreement is not independent proof. The limited-delay cache alternative got less scrutiny than deletion.

*The review record below holds the findings, test cases and reasoning.*

---
