# Reply 3: larrynator

**Proposed patch, not applied or executed** (app/auth_cache.py:1-16):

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

- **Invariant:** if `revoke(T)` returns normally, any `authenticate(T, db)` that *begins* afterwards, against the same token authority, returns None. Preconditions, both unverified: `revoke_token` resolves only once the revocation is committed, and every later `fetch_user_by_token` observes it (no lagging replica or DB-layer cache) and returns None for it.
- **Boundaries:** calls already in flight may still return the user. If `revoke` raises or is cancelled, revocation state is unknown. Fetch errors propagate; callers must deny on them. Expiry, disable and privilege freshness (F-04) hold only if the fetch enforces them.
- **Signature:** `authenticate(token, db, now=time.time)` becomes `authenticate(token, db)`. Before applying, search callers and tests for a third argument, `now=`, or `CACHE`; none are supplied, so compatibility is Unknown.
