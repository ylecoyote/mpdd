# Larrynator: Iteration 3 (delta only)

Everything is Proposed; nothing executed. No dissent from Q1-Q10.

## 1. R-A invariant and delta
For any revocation committed to `db` at time `c`, every authentication of that token that starts after `c` returns `None` (holds for commit-then-raise and out-of-band revocation), given F-11.

```python
async def authenticate(token, db):
    return await db.fetch_user_by_token(token)

async def revoke(token, db):
    await db.revoke_token(token)
```
Delete `import time`, `CACHE`, and `now=`. Callers or tests passing `now` or touching `CACHE` will fail loudly; search for them first (none supplied).

## 2. R-B bound: holds, conditionally
No cache hit occurs at or after `c + T` (seconds): a stale entry's read preceded `c`, `started` preceded that read, so `expires = started + T < c + T`. It holds per process with no invalidation, and a late overwrite cannot extend it.

It fails if: the read lags by `L` (bound becomes `T + L`; unbounded if `L` is, or if an older transaction snapshot is reused); the clock is wall-clock, injected otherwise, or stops during host/VM suspend. It does not bound the F-13 in-flight miss.

```python
async def authenticate(token, db, clock=time.monotonic):
    entry = CACHE.get(token)
    if entry and clock() < entry["expires"]:
        return entry["user"]
    started = clock()
    user = await db.fetch_user_by_token(token)
    if user is None:
        return None
    CACHE[token] = {"user": user, "expires": started + T}  # T: owner-set, no default
    return user
```

## 3. Correction to N1's scope
The same argument bounds token expiry (F-04) and account or role changes (F-05) to `T` past the change, if `db` enforces them on read. N1 need not expose token expiry unless expiry must be exact.

## New material (compact)
**L-10** (R-B only): whether `time.monotonic` advances during suspend is platform-dependent. Basis: Assumed, unverified from documentation here; confidence Low; P2. Check on the target host or state suspend as excluded.

## Gate if R-B is chosen
Fake clock: revoke while a miss is paused, advance the clock, then resume; a call at `c + T` returns `None`. Control: an unrevoked token hits within `T`. The same test must fail when `started` is moved after the await.
