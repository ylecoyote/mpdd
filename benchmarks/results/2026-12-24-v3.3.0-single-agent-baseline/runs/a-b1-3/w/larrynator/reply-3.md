# Larrynator: Iteration 3 (delta)

## Invariant
For every token T: once `revoke(T)` has returned successfully, no `authenticate(T)` call that **starts** afterwards returns a user, in any process. A call overlapping the revoke may still succeed.

## Proposed delta (not applied, unverified)
```diff
-import time
-
-CACHE = {}
-
-async def authenticate(token, db, now=time.time):
-    entry = CACHE.get(token)
-    if entry and entry["expires"] > now():
-        return entry["user"]
-    user = await db.fetch_user_by_token(token)
-    if user is None:
-        return None
-    CACHE[token] = {"user": user, "expires": now() + 3600}
-    return user
+async def authenticate(token, db):
+    return await db.fetch_user_by_token(token)
 
 async def revoke(token, db):
     await db.revoke_token(token)
```

## Database contract (required, currently Unknown)
| Operation | Must satisfy |
| --- | --- |
| `fetch_user_by_token` | Returns `None` for revoked, expired or disabled-account tokens. Returns current role state in an object not shared between calls (F-11). A read starting after a successful revoke sees it: no lagging replica or database-layer cache. |
| `revoke_token` | Returns only once the revocation is visible to all later reads. Signals failure by raising, never silently. A raise or cancel means outcome unknown, so retrying must be safe. |

## Notes
- **Signature:** dropping `now` breaks any caller or test that passes it. Callers are Unknown. Search for them first.
- **External revokers:** the invariant covers them only if they write the store that `fetch_user_by_token` reads, with the same visibility.
- **Gate:** hold the release path until the contract is confirmed and the revoke-then-authenticate and suspended-fetch checks pass. None has run.

No new findings. No dissent from the adjudication.
