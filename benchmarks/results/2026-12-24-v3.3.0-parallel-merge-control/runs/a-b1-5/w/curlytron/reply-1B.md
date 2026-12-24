# curlytron: Iteration 1B (informed critique)

Source-only; nothing executed.

## 1. Challenges to moebot

- **MB-2 / F-02, reachability (I revise my own CUR-2 too):** "Driven by sending requests continuously" is overstated for evict-after-revoke, because warm-entry hits (`auth_cache.py:6-8`) start no fetch, so the race needs a miss already in flight (cold, expired or just evicted). My "widen the window with concurrent requests" needs the same qualifier: the source permits the interleaving, but it does not show that a holder can reliably produce it (Inferred).
- **MB option 3, fallback cache:** "A shared revocation signal or an explicitly accepted staleness window" can be met by broadcast eviction, which still loses MB-2's write-back on the receiving instance. The signal branch must also require a fill-time and hit-time freshness check (R-2's write-back protection), or it does not close F-02 or F-03.
- **MB option 3, expiry cap:** "Short TTL capped by token expiry" cannot be built from what is shown, since `:9` returns only a `user` and `:9-12` consult no token expiry. It needs a changed `db` contract (F-05), which adds to the case for R-1.
- **G2, coverage:** It suspends only the fetch. A patch that evicts or bumps a generation only when revocation *starts* also needs a case that suspends `revoke_token` (`:16`) before commit, lets a whole `authenticate` miss run and fill, then commits and re-authenticates (expect `None`).

No other material challenge. R-1 as moebot states it, with its DB-side residual, stands.

## 2. Registry check on my findings

- CUR-1 → F-01, M-1 → F-03, M-2 → F-05, M-3 → F-04, M-4 → F-06 and F-07, M-5 → F-08, CUR-3 → R-1: meaning kept.
- CUR-2 → F-02: meaning kept. The registry omits my remark that a token holder can widen the window with concurrent requests; I now narrow that remark as above, and F-02's mechanism and ratings need no change.

## 3. New material findings

None.
