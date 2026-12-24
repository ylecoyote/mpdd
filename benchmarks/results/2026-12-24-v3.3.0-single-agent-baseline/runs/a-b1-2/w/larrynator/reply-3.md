# Reply 3: Larrynator (delta only). Status: Proposed, not applied or executed

## Patch: app/auth_cache.py (`revoke` unchanged)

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
```

- **Invariant:** if `revoke_token` committed, and `revoke` returned successfully, before an `authenticate` call started, that call returns `None` or raises. Calls already in flight are excluded. A `revoke` that raises or is cancelled guarantees nothing: its outcome is unknown until confirmed or retried.
- **Read contract (F-04, unverified):** input is the presented token. The result is a current user, or `None` for unknown, revoked or expired tokens (and disabled users, where that state exists). Each call reads state including every commit `revoke_token` has acknowledged: no lagging replica, earlier snapshot or internal cache. Failure raises, with no stale fallback.
- **Caller boundary:** removing `now` and `CACHE` breaks any caller or test that references them (not visible here). A raised database error must result in denied access.

## Gates
- F-04: check the real `fetch_user_by_token` and `revoke_token` against the deployed read topology.
- F-13: peak authentication rate versus database headroom.

## New findings
None.
