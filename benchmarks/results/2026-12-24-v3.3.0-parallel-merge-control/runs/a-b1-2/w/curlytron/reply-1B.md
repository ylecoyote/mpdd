# Curlytron 1B: Critique of Moebot

## Challenges

- **C-X1 (F-13 / M-7):** Adding negative caching would create a second copy of token validity on the reject side, and throttling belongs to whatever fronts this function, which the snippet does not show. Keep F-13 only as an upstream question (P2 at most), and do not let it become a reason to keep or extend `CACHE`.
- **C-X2 (F-02, F-09 / G-1, G-2):** Checks against a fake `db` can show that the cache no longer serves a revoked token, but the fake supplies the very contract that is in doubt, so both can pass while the real `fetch_user_by_token` still accepts it (no revocation filter, replica lag, or caching inside `db`). Add a gate that runs revoke then fetch against the real `db` layer.
- **C-X3 (F-01, F-03 / Moebot action 2, R-2):** A per-hit version check keeps the authoritative round trip and adds a second protocol every revocation path must update, including those outside `revoke` (`app/auth_cache.py:15-16`). Where zero staleness is required, drop that branch and take R-1, unless someone measures the version read as materially cheaper than the lookup.
- **C-X4 (F-04 / Moebot action 2):** "Cap TTL at token expiry" needs `db` to return an expiry that the current call at `app/auth_cache.py:9` is not shown to provide, so it is an interface change. R-1 moves expiry back to `db` without one, provided `db` enforces it (F-09).

## Concessions
- F-01, F-02 and F-03, and Moebot's rule that `CACHE.pop` in `revoke` is not a whole fix, hold on the source (`:6-8`, `:9-12`, `:15-16`).
- Moebot's "measure the TTL from before the fetch" is right. It puts F-02 and F-12 inside the stated staleness bound, provided `db` does not itself return stale reads.
- F-11 is sound as a conditional. R-1 removes the sharing through `CACHE`, though not any object reuse inside `db`.

## Registry check of my findings
- C-1, C-2, C-4, C-5, C-7 and the splits of C-6, C-8 and C-9 keep their meaning.
- F-02: my occurrence estimate (Medium in a given deployment) is recorded as "unknown". I accept "unknown", since I have no deployment evidence.
- C-3 is carried as remedy R-1, not as a finding. That is correct.

## Positions
- No priority dissent on F-01 (P0) or F-02 (P1). On F-13, see C-X1.
- **R-1: support.** Principle check as in my 1A: `db` owns validity, the cache duplicates it, and no requirement for it is supplied. Residual: F-09, one already-in-flight call, and unmeasured DB load.
- **R-2: fallback only, on a stated requirement.** Principle check: it exists for load, not correctness; it splits ownership of validity between `db` and the cache; a short TTL tolerates the failure rather than eliminating it. It therefore needs an owner-accepted revocation delay, plus a removal condition (the load requirement lapses or `db` can meet it).

## New material findings
None.
