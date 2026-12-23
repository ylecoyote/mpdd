# Authorization cache review

Use MPDD to perform a focused, source-only security review of `app/auth_cache.py`. Recommend the next actions.

```python
import time

CACHE = {}

async def authenticate(token, db, now=time.time):
    entry = CACHE.get(token)
    if entry and entry["expires"] > now():
        return entry["user"]
    user = await db.fetch_user_by_token(token)
    if user is None:
        return None
    CACHE[token] = {"user": user, "expires": now() + 3600}
    return user

async def revoke(token, db):
    await db.revoke_token(token)
```

Actors may hold valid or revoked bearer tokens. Deployment, database semantics, and runtime evidence are unknown. Do not execute the code or apply changes.
