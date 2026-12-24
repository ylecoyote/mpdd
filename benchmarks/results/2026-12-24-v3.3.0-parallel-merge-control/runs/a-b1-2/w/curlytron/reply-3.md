# Curlytron 3: simplifications (all Proposed; nothing applied or run)

No new architecture beyond R-1. These are its mechanics and recurrence guards.

- **One `db` contract instead of several cache-side rules (F-04, F-05, F-09, F-14).** Owner: the `db` layer. A `fetch_user_by_token` started after `revoke_token` returns yields `None` for a revoked or expired token or a disabled account, and returns current roles. One contract test against the real `db` layer covers it. If it fails, fix the lookup in `db` and hold release; add no compensating filter or cache in `authenticate`.
- **Delete the whole expiry surface.** Remove `CACHE` (:3), the hit path (:6-8), the write (:12), `import time` (:1) and `now` (:5). Removing `now` changes the signature, so check callers first. Lookup errors keep propagating, with no `try` fallback. A `revoke` error (:16) also propagates: the caller treats the outcome as unknown, never as success, and retries (assumes `revoke_token` is idempotent; confirm).
- **Recurrence guard.** A test with a counting fake `db` calls `authenticate` twice and requires two lookups, then changes the fake's answer to `None` and requires `None`. Before release, search callers and gateways for another token-result cache, which would recreate F-01 outside this file (not inspected).

```python
async def authenticate(token, db):
    return await db.fetch_user_by_token(token)

async def revoke(token, db):
    await db.revoke_token(token)
```

## New material findings
None.
