# Larrynator 1B: critique of Curlytron

Source-only. Nothing executed or changed.

## Challenges

- **L-X1 (F-02, C-2):** "Evicting before line 16 is worse" (`app/auth_cache.py:15-16`) does not follow against the current code, which never evicts. Eviction before the await is insufficient because a concurrent miss can refill the cache, but it is not worse than no eviction.
- **L-X2 (F-02, C-2):** Keeping requests in flight widens the window only if they miss the cache, because a live hit returns at `:6-8` without suspending at `:9`. The race needs a lookup that began while T was absent or expired, so reachability is narrower than "any in-flight request"; the mechanism and P1 stand.
- **L-X3 (F-01, F-09, C-3):** "Removes C-1, C-2 ... by design" closes revocation only if a `fetch_user_by_token` started after `revoke_token` returns sees the revocation. The stated residual covers the None-on-revoked contract but not stale replicas or a lookup layer with its own cache, so that visibility condition belongs in the same decision gate as F-09.
- **L-X4 (R-2, C-3 cache alternative):** A version check on each hit is correct only if the authority changes the version atomically with every revocation path, including ones outside `revoke` (`:15-16`). That is a new cross-component invariant and a round trip per hit, which C-3 does not state.
- **L-X5 (F-10, C-7):** The token-only key (`:3, :6, :12`) is established by the source, but `db` may be a per-request handle for one authority. Keying by the `db` object is therefore not a safe implied fix; cross-authority acceptance stays conditional on multiple authorities existing.

Conceded: C-1, C-4 as a gate, C-5, C-6, C-8 and C-9 hold as stated.

## Registry meaning check

F-01 and F-03 to F-08 keep the meaning of L-1 and L-3 to L-8 (F-08 confidence reads Medium-High where I gave High; no objection).

F-02 lost one part of L-2. A patch that evicts only after `await db.revoke_token(token)` also leaves the entry live if that call commits and then raises or is cancelled (`:16`). Please append this to F-02's history. It is a constraint on a future patch, not a defect in the current code, so it needs no new id. No new material findings.

## Positions

- **Priorities:** no dissent. F-01 is P0; F-02 stays P1.
- **R-1: support.** Principle check as in 1A: it eliminates the duplicate validity state, leaves the DB as sole authority, and adds no coordination. Its closure claim is gated on F-09 and the L-X3 visibility condition. It costs one DB read per request, with capacity Unknown.
- **R-2: not supported without a measured requirement and an owner-defined delay.**
  - Principle check: a TTL tolerates staleness rather than eliminating it. A version check keeps authority in the DB only if the DB owns the version, and it adds synchronized state.
  - A TTL meets its stated bound only if the expiry is stamped from before `:9` (F-12, F-02) on a monotonic clock (F-08). The current `now() + 3600` at `:12` does neither.
