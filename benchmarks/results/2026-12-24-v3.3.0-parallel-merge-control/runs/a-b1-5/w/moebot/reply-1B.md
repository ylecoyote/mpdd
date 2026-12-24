# moebot: Iteration 1B (informed critique)

Source-only; nothing executed. I agree with larrynator's L-1, L-2 and the release verdict. The challenges are to the remedy and its checks.

## 1. Challenges to larrynator

- **C1, cache-retaining fallback ("accepted maximum revocation lag with a much shorter TTL"):** a short TTL does not bound that lag as the code stands, because `auth_cache.py:12` stamps expiry after the await at `:9`, so a pre-revocation read that resumes late starts a full TTL late. The bound is fetch delay plus TTL, unless expiry is stamped before the fetch or the fill is fenced, and the risk owner should not be shown the TTL as the maximum (Inferred).
- **C2, check (3) "two instances sharing one fake db":** two instances inside one interpreter that imports the module once share the same `CACHE` (`:3`), so a pop-only patch would pass while F-03 stays open. The check needs separate processes or separately loaded module copies, and must prime instance B's entry before revoking through A.
- **C3, delete-the-cache tradeoff:** "no figure shows the cache is needed" is not evidence that the DB can absorb one read per valid request in place of roughly one per token per hour per process. I still prefer R-1, but its rollout needs a load check against an owner-stated limit (Unknown today); invalid tokens already reach the DB on every attempt (`:9-11`), so their load does not change.

## 2. Registry confirmation

- MB-1 → F-01: meaning kept. The anchor correction is right: the hit path is `:6-8`, and my "12-13" was wrong (`:12` is only the lifetime).
- MB-2 → F-02, MB-3 → F-03: kept. For the remedy record, keep MB-2's note that evicting *before* the DB revoke also leaves a refill window.
- MB-4, MB-5 → F-04: kept. The two have different triggers (token expiry, user-record change), so checks should cover each.
- MB-6 → F-06: one narrowing fact was dropped. Only successful lookups are inserted (`:10-11`), so random or invalid tokens cannot grow `CACHE`. Without it F-06 could be read as an unauthenticated memory-exhaustion path.
- MB-7 → F-07, MB-8 → F-08: kept.

## 3. New finding (compact)

| alias | finding | anchor | basis | suggested priority |
| --- | --- | --- | --- | --- |
| MB-9 | The same `user` object is returned by reference to every cache hit, so a caller that mutates it (for example, adds a per-request permission) changes what later requests for that token receive. Removed by R-1, unless `db` itself returns shared objects. | `auth_cache.py:8,12-13` | Inferred; mutability of `user` and caller behavior unknown | P2 |
