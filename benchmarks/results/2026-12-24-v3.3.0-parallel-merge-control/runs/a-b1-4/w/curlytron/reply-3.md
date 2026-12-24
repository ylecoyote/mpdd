# Curlytron, Iteration 3 (delta only)

All items are Proposed. Nothing applied or run.

- **One validity operation in the db contract.** `db.fetch_user_by_token(token)` returns current user data only when an authoritative read shows the token unrevoked, unexpired and the user enabled. Otherwise it returns `None`, and if it cannot decide it raises. Owner: the `db` layer; no layer above re-implements or memoizes these rules. Failure response: callers deny on `None` or exception, with no stale fallback. This is the single thing to establish for F-10, F-04 and F-05.
- **No reuse of the result outside the request.** Owner of each caller: do not store the returned `user` as proof of authentication (middleware memo, session, long-lived connection). A long-lived connection calls `authenticate` again before each protected operation and closes on `None` or exception. Whether such callers exist is Unknown.
- **Delete the whole cache surface, then pin it.** Remove `import time`, `CACHE` and the `now` parameter. Search callers and tests for `now=` or `CACHE` first, since they would break. Keep a regression test that fails if a second call skips `db`.

```python
async def authenticate(token, db):
    return await db.fetch_user_by_token(token)
```

## New material finding
| Alias | Mechanism | Basis | Confidence | Suggested priority |
| --- | --- | --- | --- | --- |
| CUR-10 | Callers may keep the returned `user` beyond the request, which would outlive revocation even after `CACHE` is deleted. No caller is supplied. | Assumed | Low | P2, check with a caller search |
