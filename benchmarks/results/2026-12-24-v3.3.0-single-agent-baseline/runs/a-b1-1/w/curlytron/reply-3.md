# Reply 3: curlytron

Phase 3, delta only. Proposed; nothing applied or executed.

- **Signature and wrappers:** reduce app/auth_cache.py:1-13 to the code below, with no `time` import, `CACHE` or `now`. Check callers and tests for `now=` or direct `CACHE` access first; both would break. Leave `revoke` (:15-16) unchanged: it holds no state, so removing it is only caller churn.

```python
async def authenticate(token, db):
    return await db.fetch_user_by_token(token)
```

- **Recurrence guard (one oracle):** with a fake `db`, authenticate T, then flip T to invalid *directly in the fake*, not through `revoke()`, and authenticate again: expect None and a fetch count of 2. This fails for any token-result cache in this function, whatever its key or TTL, without a clock. It cannot see caching inside `db` or a lagging replica; the real-read-path gate covers those. A later approved cache must change this test visibly, with its stated window.

- **Single-flight trap:** if load later prompts coalescing concurrent lookups, a call begun after `revoke` returns could join a pre-revocation fetch, which recreates F-02. Guard: suspend call A's fetch after it reads valid, complete `revoke`, start call B, release both; B must return None. Control: a valid T still returns its user.
