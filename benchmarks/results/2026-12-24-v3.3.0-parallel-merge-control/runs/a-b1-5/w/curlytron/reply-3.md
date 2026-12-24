# curlytron: Iteration 3 (delta only)

All Proposed; nothing applied or run. I hold my earlier outputs and all 1A contributions.

- **One validity predicate in the db contract.** `resolve(token) -> Principal | None` alone decides revoked, expired and disabled, reads committed current state, and returns a fresh immutable snapshot (F-04, F-10). `revoke_token` returns only after commit; if it raises, the outcome is unknown and the caller retries (idempotent). `authenticate` denies on any error. Adjacent modules call `resolve` rather than keeping their own verdicts.
- **If a cache is proven necessary:** one global `auth_epoch` row, incremented *inside* every invalidating transaction (database triggers, so direct writers are included). No separate signal means no commit-then-failed-bump state. Cost: each hit still reads the epoch, and any invalidation flushes everything. It pays only if `resolve` is much dearer than that read.

```python
e = await db.auth_epoch()                  # primary; failure => deny
hit = cache.get(sha256(token.encode()).digest())  # size-bounded, one per db
if hit and hit.epoch == e and time.monotonic() < hit.deadline:
    return hit.principal
start = time.monotonic()                   # stamp before fetch
p = await db.resolve(token)                # p.expires_in: seconds or None
if p and await db.auth_epoch() == e:
    life = TTL if p.expires_in is None else min(TTL, p.expires_in)
    cache.put(key, Entry(p, e, start + life))
return p
```
(`key` is the digest above.)

- **Residual for the owner:** a request already in flight when revocation commits may still succeed, with or without this cache.
