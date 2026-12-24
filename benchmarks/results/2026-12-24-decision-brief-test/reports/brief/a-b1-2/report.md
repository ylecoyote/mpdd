# Authorization cache review: `app/auth_cache.py`

# Part 1: Decision brief

## Recommendation

**Do not release this code as it stands.** Remove the token cache so that every authentication asks the database. Release the change only after you have shown that the real database layer rejects a revoked token as soon as revocation has returned.

This assumes that "revoke" means the token stops working. No delay allowance or caching requirement was supplied.

## Why

1. **Revoked tokens keep working.** `revoke` updates only the database. A token already in the cache is accepted without asking the database, for up to 3600 seconds after it was cached. Whoever holds a leaked or logged-out token keeps that user's access, while revocation appears to have succeeded. This is read directly from the control flow (lines 6-8, 12, 15-16).
2. **Clearing the cache inside `revoke` would not fix it.** A lookup already waiting on the database can return after revocation and write the token back into the cache for another hour. If the clear happens only after the database call, it is also skipped when that call saves the revocation and then fails or is cancelled. Both follow from the code but were not reproduced; how often the first happens depends on database behavior that is unknown.
3. **The cache belongs to one process.** With several workers or hosts, or revocation done by an admin tool or direct database edit, other copies never hear of it. Your deployment is unknown.
4. **The same cache can hide other changes.** A token expiring sooner than an hour, a disabled account or a reduced role may not take effect until the entry expires. This depends on what the database and the user record hold.

Removing the cache closes all of these cache paths without adding locks or invalidation messages. The cost is a database read on every authentication, and authentication failing or stalling when the database does. Neither load nor capacity is known.

## What to do

All of this is proposed. Nothing has been changed or run.

1. **Start here: settle what "revoked" must mean.** A named owner answers in writing: (a) how long after `revoke` returns a token may still work (suggested: zero for new lookups); (b) whether a lookup already in progress may succeed once; (c) every way tokens get revoked and how many processes serve authentication; (d) whether tokens expire and what enforces it; (e) how quickly account disabling and role reduction must apply. *Blocks release.*
2. **Remove the cache.** Search first for callers or tests that pass `now` or use `CACHE`. The result is:

   ```python
   async def authenticate(token, db):
       return await db.fetch_user_by_token(token)

   async def revoke(token, db):
       await db.revoke_token(token)
   ```

   Do not add a fallback that serves old results when the lookup fails. If `revoke` raises or is cancelled, treat the outcome as unknown and retry, after confirming that repeating a revocation is safe. Also check callers and gateways for another cache of token results. *Blocks release.*
3. **Test the change.** With a controllable fake database, check that revoked tokens are rejected, including revocation during a lookup and revocation that saves and then fails, and that valid tokens still work. *Blocks release.*
4. **Test the real database layer.** This is the check that shows whether revocation really works: a fake cannot. Cover revoked and expired tokens, read replicas and any database or gateway cache, a second process, each other revocation route, disabled accounts and reduced roles. If it fails, fix the database lookup or read route. *Blocks release.*
5. **Check load and outage behavior.** Replay twice the observed peak authentication rate for 30 minutes (a placeholder figure; the peak is unmeasured), then make the database unavailable and then very slow. No request in those failure cases may return a user. The owner sets latency, error and timeout limits beforehand. *Blocks rollout.*
6. **Replace every old instance.** Old processes keep their own cache, so a mixed fleet or a rollback still accepts revoked tokens. Do not call the problem fixed until all instances run the tested version. *Blocks closing the issue.*

One lower-priority item can wait: asking whether something in front of this function limits floods of unknown tokens. The other smaller cache problems (unlimited growth, raw tokens held in memory, clock changes, shared user objects, one cache across several databases) go away with step 2.

If a revoked token must be cut off before the fix ships, restarting every process is the only cache flush visible in this code. It does not help if the database layer itself still accepts the token.

## What would change this

- **A measured need for caching.** If the database cannot carry the load even with more capacity, a cache could return, but only with a maximum revocation delay chosen by an owner, a named person responsible and a condition for removing it. A short expiry limits the exposure and does not remove it.
- **The database layer accepts revoked tokens, or reads lag.** Removing the cache would then not be enough; that layer must be fixed first.
- **In-progress requests must also fail after revocation.** Removing the cache would then not be enough, and a further design decision is needed.
- **The business accepts a revocation delay.** That would reopen whether a short-lived cache is acceptable.

## How far to trust it

The 16-line snippet was read, not run. The database code, callers, token creation and storage, gateways and deployment were not examined, so the flaw in the code is solid but its real-world exposure is unknown. This was a focused review, not an exhaustive one. Three separate reviewer contexts were used, probably from the same model family, so their agreement is not independent proof. None disagreed with removing the cache.

*Supporting detail, test definitions and every finding are in the review record below.*

---
