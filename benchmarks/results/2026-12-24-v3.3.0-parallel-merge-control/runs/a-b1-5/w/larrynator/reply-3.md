# Larrynator: Iteration 3 (R-1 delta, Proposed, not applied or executed)

I hold my own outputs and the 1A contributions.

- **Patch delta** for app/auth_cache.py (`revoke` unchanged). Dropping `now` changes the signature, so search callers and tests for it first (callers not supplied).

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

- **Invariant and preconditions:** if `revoke(t)` returned successfully before `authenticate(t)` was invoked, that call never returns a user. This holds only if: (a) `fetch_user_by_token` reads current committed state (no lagging replica or own cache), returns `None` for revoked, expired or disabled cases, and returns a fresh, current user object; (b) `revoke_token` has committed when it returns, and raises on failure; (c) a lookup error propagates and no caller treats it as authenticated. All are unverified (F-05).

- **In-flight boundary:** a call whose db read is ordered before the revocation commit may still return the user, even after `revoke` has returned. That affects only that call, with nothing retained here; its delay is not bounded by this code. A raised `revoke` leaves the outcome unknown. Users already held by callers or long-lived connections are outside this guarantee.
