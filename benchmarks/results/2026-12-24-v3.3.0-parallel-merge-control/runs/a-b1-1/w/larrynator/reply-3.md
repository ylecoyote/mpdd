# Larrynator: Iteration 3 (R1 delta and invariants)

Context recovered in full. **Proposed**, not applied or executed.

## R1 patch delta (F-01), `app/auth_cache.py`

```python
import time  # still needed by the retained default


async def authenticate(token, db, now=time.time):  # `now` unused; keep until callers are checked
    return await db.fetch_user_by_token(token)


async def revoke(token, db):
    await db.revoke_token(token)
```

- **Transition and guarantee:** `ACTIVE -> REVOKED` is assumed to be one-way. If `revoke` returns successfully, every lookup *started afterwards* returns `None`, but only if `db` commits before returning, is read-after-revoke consistent across all processes, and rejects revoked tokens (F-11). Expiry, disablement and deletion (F-04, F-05) need the same enforcement in `db`.
- **Not guaranteed:** lookups already in flight, or users already returned to callers, are not recalled. If `revoke` raises or is cancelled, revocation is unknown: do not report success; retry, after confirming retry is safe. Also check for external uses of `CACHE` before deleting it.
- **R2 only (F-02, F-02a, F-12):** key by `(store, token)`. Add a tombstone *before* awaiting `revoke_token`; serve or insert only if absent, with no `await` between check and use. Never clear it on error: a cancelled call may commit later, so bumping before and after (CH-5's second option) is insufficient. Prune only after the authority's token expiry and once no lookup is in flight. Start TTL before the fetch, on a monotonic clock. External revocations then remain stale for at most TTL, given consistent `db` reads.

## New material detail
The late-commit case above narrows CH-5 and applies only to R2 (refines F-02a). Basis: Inferred; `db` cancellation semantics are unknown.
