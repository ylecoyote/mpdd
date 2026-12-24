# Curlytron: Iteration 3 (delta only; Proposed, not applied or run)

- **Delete the whole derived-state seam.** With `CACHE` gone, `import time` and `now` have no use:

```python
async def authenticate(token, db):
    return await db.fetch_user_by_token(token)

async def revoke(token, db):
    await db.revoke_token(token)
```
  Gate: a caller passing `now=` would break (callers Unknown), so check before changing the signature.

- **One validity predicate, owned by the store.** `fetch_user_by_token` returns a fresh user only if the token is unrevoked and unexpired and the account is active. Future conditions (logout-all, disablement) go into that operation, never into callers. Adjacent authenticators reuse it and do not store its result. No adjacent modules were supplied.

- **Cache-agnostic contract test.** Authenticate once, then change the store directly, bypassing `revoke()`: separately revoke, expire and disable. The next `authenticate` must return `None`. Run it against every authenticator. It catches a reintroduced positive cache however eviction is wired, provided the test reuses the same process and token. Watch it fail on the current code first. Keep the gated-fetch test for calls that start after `revoke` returns.

No new material finding. No dissent from the adjudication.
