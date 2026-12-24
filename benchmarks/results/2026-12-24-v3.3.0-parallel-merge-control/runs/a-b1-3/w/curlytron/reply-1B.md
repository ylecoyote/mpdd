# Curlytron: Phase 1B (informed cross-critique)

Source-only; nothing executed. Lines: app/auth_cache.py, line 1 = `import time`. My 1A numbers were offset by +5 (:20-21 is :15-16, :17 is :12), as the orchestrator noted.

## Critique of Moebot

1. **F-01, F-02, F-10 (M-8 and the cached fallback): a simpler bounded design was missed.** If an owner accepts a revocation delay T, stamping `expires` from a time taken *before* `:9`, with TTL ≤ T and a monotonic clock, already bounds the F-02 late write, because the read follows the stamp and a revoke that the read missed follows the read (`:9`, `:12`). Moebot's requirement (b), a no-late-write guard, is then unnecessary new state; it is needed only for immediate revocation.
2. **F-01/F-02, proposed checks 1-3:** they demand `None` immediately, which holds for deletion or an immediate-revocation requirement but would fail an accepted bounded-delay design. Make the expected result depend on the delay decision (`None` at once, or no later than T after the revoke commits).
3. **F-01, containment ("up to 1 hour, restart all instances"):** the restart is sound if every old process has stopped after the revoke commits (a rolling restart leaves a window until then, and it relies on F-11). "Up to 1 hour" is not a strict bound where no restart happens, since expiry is stamped after the fetch and uses wall-clock time (`:12`; F-09, F-10).
4. **F-05 (M-5), "cache identity only and read permissions fresh":** a cached token-to-identity hit at `:6-8` still skips the validity check, so a revoked token keeps authenticating and F-01 stands. This alternative is safe only if token validity is also read fresh.
5. **F-12 (M-9):** the observation holds, but a database lookup for an unknown token is ordinary authentication and neither cache choice changes it. Suggest recording it as a load note with disposition Deferred, not as a defect of this module.
6. **F-01, F-02 (including the commit-then-raise case), F-03, F-04, F-06 to F-08, and deletion as the preferred fix:** these hold. F-04 expiry capping would also need `fetch_user_by_token` to expose the token expiry, which the source does not show (`:9`).

## New material item

| Alias | Entry | Basis / confidence | Priority |
|---|---|---|---|
| N1 | Bounded-delay remediation for F-01, F-02, F-03, F-05 and F-10: take `started = monotonic()` before `:9` and write `expires = started + T` at `:12`; never refresh on a hit. No eviction, generation or cross-process channel is needed for the bound. Preconditions: an owner-accepted T > 0, and a read that reflects completed revocations (no lagging replica). It does not cover F-04 (token expiry), F-06 or F-08. | Inferred from the `:9`/`:12` ordering / High under the preconditions | Remediation alternative, not a new defect |

**Principle check (changed consequences only):** First principles: this contains staleness and does not eliminate it, so it is unfit for an immediate-revocation requirement. SRP: `db` remains the authority and the cache is an explicitly time-limited copy. DRY: the validity decision is still duplicated, with a declared bound in place of coordination. **Deletion remains my recommendation**; N1 is the fallback if measured load requires a cache and T is accepted. This also narrows my 1A C3 text: for bounded delay, the per-process revocation marker I suggested is unnecessary.

## Registry check on my findings

Meaning is kept for F-01 (C1), F-02 (C2), F-04 (K2), F-05 and F-03 (K1) and F-09 (K6). Changes to report:
- **F-03:** my K1 basis was Inferred for the code, with the outside paths Assumed; the registry says Assumed. I accept this.
- **F-07 (K3):** dropped my limit that `None` results are not cached, so junk tokens do not grow the map. Please keep it, as it bounds reachability.
- **F-08 (K4):** dropped "retained even after revocation or expiry". Please keep it.
- **F-11 (K5):** dropped the consequence that if the query does not exclude revoked tokens, `revoke` has no effect even on a cold cache. Please keep it, since deletion alone would not fix that.
- **C3** (delete the cache) is a remediation and has no row. Please carry it to adjudication with its preconditions: the query rejects revoked tokens, the read is not stale, and the database can take one lookup per request.

No priority changes suggested except the F-12 disposition above.
