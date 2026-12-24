# larrynator, Iteration 3

**Proposed** patch for A1; not applied or executed.

```diff
--- a/app/auth_cache.py
+++ b/app/auth_cache.py
@@ -1,16 +1,6 @@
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
+async def authenticate(token, db, now=None):
+    # `now` is unused; kept until callers that pass it are migrated.
+    return await db.fetch_user_by_token(token)
 
 async def revoke(token, db):
     await db.revoke_token(token)
```

| Contract | Condition |
| --- | --- |
| `revoke_token` precondition | Normal return means the revocation is committed and visible to later lookups. Repeating the call is safe. |
| `fetch_user_by_token` precondition | It reads current state, returns `None` for revoked tokens, and raises on failure rather than returning a user. F-04 also requires it to enforce token expiry and account status and return current roles. |
| Postcondition | An `authenticate` call that begins after `revoke` returns normally yields `None`, unless the token is explicitly made valid again. A call already in flight may still return the user once. |

- **Compatibility:** Keep `now` as an ignored argument so existing calls still work, and drop the `time` import. The module owner should remove `now` once a caller search finds no use. Search for `CACHE` and `auth_cache.time` before merging, since those references will break.
- **Failed or cancelled `revoke`:** The caller must treat the outcome as unknown, not report success, and retry until a call returns normally. If retries stop, escalate it as an incomplete revocation. Retry limits are an open decision.

I support the final mechanism, priority and remediation for F-01 to F-09, with no exceptions. No new findings.
