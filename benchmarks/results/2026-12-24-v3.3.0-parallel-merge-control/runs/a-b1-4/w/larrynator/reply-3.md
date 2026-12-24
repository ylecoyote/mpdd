# Larrynator: Iteration 3 (delta only)

Proposed only. Nothing applied or executed.

## First choice: delete the cache (F-01, F-02)

```python
import time

async def authenticate(token, db, now=time.time):  # `now` now unused; kept for callers
    return await db.fetch_user_by_token(token)

async def revoke(token, db):
    await db.revoke_token(token)
```

- **Invariant and boundary:** once `revoke(T)` returns successfully, every `authenticate(T)` *started afterwards*, in any process, returns `None`. In-flight calls are excluded. A `revoke` that raises or is cancelled guarantees nothing: treat it as unconfirmed and retry (idempotent revoke is Assumed). Search for external uses of `CACHE` and `now=` before applying.
- **Required of `db` (all unverified, F-10):** (a) a successful `revoke_token` is visible to every later fetch, with no lagging replica or internal cache; (b) the fetch returns `None` for revoked tokens, and for expired tokens or disabled users where those exist, else current user data; (c) lookup failures raise, never yield a user.

## Only if a cache is kept (F-02, F-11; containment)

- **Simpler than my LC-3 fence, which it replaces:** make the transition one-way. In `revoke`, *before* `await db.revoke_token`, do `BLOCKED.add(token); CACHE.pop(token, None)`. In `authenticate`, after the fetch, write only if `token not in BLOCKED`, with no `await` between check and write.

| Token state | Event | Next state | Cache effect |
| --- | --- | --- | --- |
| cacheable | successful fetch | cacheable | fill |
| cacheable | revoke entered | blocked | evict |
| blocked | fetch returns, any start time | blocked | no fill |
| blocked | revoke succeeds, raises or is cancelled | blocked | none |

This needs no `finally`, and also covers a commit landing after cancellation. Cost: `BLOCKED` grows without a proven safe expiry. Assumes one event loop. F-03, F-04, F-05 remain.

## New material findings

None.
