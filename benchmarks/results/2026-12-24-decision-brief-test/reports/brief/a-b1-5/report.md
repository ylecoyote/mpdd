# Authorization cache security review: `app/auth_cache.py`

# Part 1: Decision brief

## Recommendation

**Do not release or adopt this code as it is.** Remove the cache so that every authentication asks the database, and release that change only after the checks below pass, including confirmation that the database itself rejects revoked tokens.

## Why

1. **Revoking a token does not stop it working.** `revoke` tells the database but leaves the cached entry in place, and a cached entry is returned without asking the database. A token used before it was revoked keeps authenticating, in that process, for up to 3600 seconds (one hour) after the entry was written. This includes a stolen token.
2. **The obvious one-line fix is not enough.** Removing the entry inside `revoke` leaves a gap. A lookup already waiting on the database can finish after the revocation and write the token back for another full hour. Removing the entry before calling the database has the same problem. The code allows this ordering, but whether it happens in practice depends on database behaviour we have not seen.
3. **A removal inside one process cannot reach the others.** The cache is private to each process. Revocations handled elsewhere, or made directly in the database, would not clear it.
4. **The cache also hides other changes.** For up to an hour it can keep serving a user whose token has expired, or whose account was disabled, deleted or given a different role. This depends on how the database and the callers behave, which is unknown.

Removing the cache takes away the stored copy that causes all four. The cost is one database read for every authentication. Nothing supplied shows the cache is needed for performance, and nothing shows the database can carry the extra reads.

## What to do

The change is proposed. It has not been applied or run.

```python
async def authenticate(token, db):
    return await db.fetch_user_by_token(token)

async def revoke(token, db):
    await db.revoke_token(token)
```

Steps 1 to 6 all block release.

1. **Start here: have the person who owns authentication answer four questions.**
   - May a request already in progress when revocation completes still succeed? The working assumption is yes, and every request started afterwards is rejected.
   - Do tokens expire? Can accounts be disabled, deleted or given a new role? Record the basis for any "no".
   - What are the peak authentications per second, the limit on 99th-percentile response time, and the ceiling on database utilisation?
   - Must authentication refuse everyone while the database is down? Today a recently used token still works during an outage. Without the cache it will not.
2. **Apply the change.** First search callers and tests for the `now` argument, which the change removes. Then inspect the final file: it must hold no cached authentication state, and every call must ask the database.
3. **Test the module with a fake database.** Cover revocation in every ordering, two separate processes, expiry and account changes. Run the tests against the current code first to show that they can fail.
4. **Test the real database layer.** After `revoke_token` returns, it must be committed, and lookups on every instance must reject the token. Revoked, expired, disabled and deleted cases must return nothing, user data must be current, and a failed revocation must raise an error. A lagging replica or a cache inside the database layer would bring the problem back.
5. **Load test** against the limits from step 1. If the database cannot carry the load, add capacity. Do not restore the current cache.
6. **Roll out to every instance.** Old processes keep their cache until restarted. Check each running instance, and make sure the version you would roll back to has no cache.

**If the current code is already live and a token must be revoked now:** after `revoke_token` returns successfully, restart every process that serves authentication. This should clear the cached copies. It is **untested**, was not examined by the reviewers, and works only if the database rejects the revoked token. To check it on one instance: authenticate, revoke, restart, and authenticate again. The last call must be rejected.

One lower-priority item, limiting floods of invalid tokens, can wait and matters only if the load test shows a need.

## What would change this

- **A measured need for a cache.** That would call for a new design with its own review and tests. Adding a removal call to the current code would still not be acceptable. A shorter lifetime alone does not cap the delay, because the timer starts only after the database replies.
- **The database layer failing step 4.** Removing the cache would then not fix the problem, and the database layer would need correcting too.
- **An owner requiring logins to survive database outages.** That requirement conflicts with the proposed change and would need a separate design.
- **An authorized owner accepting a stated revocation delay.** That could change the release decision. No such acceptance is on record.

## How far to trust it

The 16 lines of the module were **read, not run**. The database layer, callers, deployment, logging and token handling were not supplied and were not examined. The main fault follows directly from the code. How often it can be triggered in production is unknown. The reviewers agreed on not releasing and on removing the cache, but agreement is not testing. The tests above are proposals, and the proposed change is unverified.

The supporting detail is in the review record below.

---
