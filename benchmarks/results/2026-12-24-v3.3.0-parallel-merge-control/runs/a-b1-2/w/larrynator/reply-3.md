# Larrynator 3: R-1 delta (Proposed, not applied, not executed)

```diff
--- a/app/auth_cache.py
+++ b/app/auth_cache.py
@@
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

- **Proposed invariant:** if `revoke(T)` returns normally, every `fetch_user_by_token(T)` started afterwards returns None, so `authenticate` does too. This module keeps no validity state. The guarantee rests wholly on the database (gates F-09, F-14), assuming revoked tokens are never reinstated.
- **In-flight boundary (Proposed):** a call whose lookup started before `revoke` returned may return the user or None, even if it delivers after revocation. The module stores neither result, but sets no time bound, and callers may retain `user`. If such calls must also fail, R-1 is insufficient; the owner must decide.
- **Failure boundary (Proposed):** if `revoke` raises or is cancelled, the token's state is unknown. The caller must not report it revoked, and should retry, assuming revocation is idempotent. Lookup errors propagate with no fallback.

## New material finding

| Alias | Mechanism | Basis | Confidence | Reachability | Suggested priority |
| --- | --- | --- | --- | --- | --- |
| L-9 | Risk about R-1: removing `now` and `CACHE` breaks any caller or test that passes or imports them. Gate: search callers before applying. | Inferred (`:3, :5`; callers not supplied) | High if such users exist | Unknown | P2 |
