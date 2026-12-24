# Moebot: Iteration 1B (critique of Larrynator)

Source-only; nothing executed or changed.

## Critique
- **l-1, conceded with one gap:** The mechanism, the 3600 s bound and cache removal all hold. The stated precondition (the lookup returns `None` for revoked and expired tokens) is too weak: it must also be read-after-revoke consistent, because a lagging replica or a cache inside `db` keeps the token live after `CACHE` is deleted (F-11).
- **l-1 check:** Authenticate, revoke, authenticate against a fake `db` proves only that this module holds no stale copy. It says nothing about real `db` revocation semantics, so it cannot close F-11.
- **l-2 remediation, underspecified:** "Generation or tombstone checked between :9 and :12" does not say when it is bumped. Bumped only after :16 succeeds, it misses a commit followed by a raise or cancel, and hits or fills can occur between commit and bump, so it has to be set before the await and cleared or kept safely on failure.
- **l-2 alternative, operational cost:** Serializing fill and revoke means a per-token lock held across `db` awaits. A hung lookup then stalls revocation of that token, the lock map needs its own bound, and it still covers one process.
- **l-2 check missing:** Larrynator's next actions propose no interleaving test, so a pop-only patch would pass the only proposed regression check. The blocked-fetch interleaving (m-2) should be required wherever any cache is kept.
- **l-4, overclaim:** "Removing the cache fixes it" holds only if `fetch_user_by_token` itself enforces disablement, deletion and token expiry, which is unknown.
- **l-3, l-5 to l-8:** No material challenge.

## Registry check (m-*)
- F-01, F-02, F-03, F-04, F-05, F-07 to F-11 keep the meaning of my findings. Splitting m-3 across F-03 and F-05 is accurate.
- The anchor correction is right and the error was mine: `:11-13` and `:12 and 17` in m-1 should read `:6-8`, `:12` and `:3`. The mechanism is unchanged.
- One omission: m-1's point that a post-revoke eviction is skipped if `db.revoke_token` commits and then raises or is cancelled (also in l-2 and c-2) is not in the F-01 or F-02 mechanism text. Please record it under F-02, or as a submechanism, so a pop-after-await fix is not accepted as complete.

## New finding (compact)
- **m-9:** `CACHE` is keyed by `token` alone, ignoring `db` (app/auth_cache.py:3, :6-8, :12). A token cached through one `db` handle is accepted on a call passing a different one (another tenant or environment) without consulting it. Basis: keying Observed; more than one `db` per process Assumed. Confidence: High on the mechanism. Reachability: Unknown. P2; higher if the service is multi-tenant. Cache removal eliminates it.
