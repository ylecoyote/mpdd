# Moebot: Iteration 3 (Decision Gates and Later Hardening)

Stage: adoption/release, so every gate blocks. All gates and checks are **Proposed**; none has been run. No dissent from the adjudications. No new material finding.

## Decision Gates

| Gate | Decision / claim (findings) | Method | Acceptance criterion | Evidence now | Decision value | If it fails |
| --- | --- | --- | --- | --- | --- | --- |
| G-1 Store contract | Cache removal is sufficient (F-02, F-03, F-04, F-05) | Database owner states the contract of `fetch_user_by_token` and `revoke_token`, with implementation or query as evidence | Fetch returns `None` for revoked, expired and disabled; returns current role; a read starting after a revoke returns sees it, including replicas and database-layer caches. "Tokens never expire" needs owner confirmation | Unknown | Decides whether removal alone works | Release blocked; fix the store read path |
| G-2 Static | No positive auth state remains (F-01, F-03, F-06, F-07, F-08, F-10, F-11) | Inspect the final `auth_cache.py` and any wrapper of the fetch | No container or memoization holds tokens or users across calls; every `authenticate` call reaches the store | Current source fails (:3, :6-8, :12) | Cheapest proof the mechanism is gone | Release blocked |
| G-3 Behavior | Revocation and state changes take effect (F-01 to F-05, F-08 to F-11) | Matrix M below, against the final module and a store honoring G-1 | All 13 cells meet their outcome in 20 of 20 trials each (provisional). A cell is N/A only with G-1 evidence | Not run | Catches what inspection misses | Release blocked |
| G-4 Load | One store read per request is affordable | Service owner names peak authentications/s and a latency limit (both open), then load test | Both met with no cache | Unknown | Settles whether a cache is needed at all | Go to G-5; do not restore the old cache |
| G-5 Keep a cache (only if required) | A bounded revocation delay is acceptable | Requirement decision by a named security authority, then a reviewed design | Written maximum delay D (open) with the load evidence for it; D covers all processes and external revokers; token expiry still enforced; size cap; raw-token retention decided | No authority, D or design | Makes the accepted exposure explicit | No cache; release stays blocked if G-4 also fails |

### Matrix M (13 cells)

Every cell except M1 first authenticates the token successfully.

| Cell | Action, then a new `authenticate` | Expected | Finding |
| --- | --- | --- | --- |
| M1 | Valid token, no change (control) | user | rejects a deny-all fix |
| M2 | `revoke` in the same instance | `None` | F-01 |
| M3 | A second fetch reads "valid", is held; `revoke` returns; fetch is released | `None` (the held call may return the user) | F-02, F-10 |
| M4 | `revoke` in another process | `None` | F-03 |
| M5 | Revocation directly in the store | `None` | F-03 |
| M6 | Token expires | `None` | F-04 |
| M7 | Account disabled | `None` | F-05 |
| M8 | Role reduced | user with reduced role | F-05 |
| M9 | Caller mutates the returned user | unmodified user | F-11 |
| M10 | `revoke_token` commits, then raises | `None` | F-09 |
| M11 | `revoke` cancelled after commit | `None` | F-09 |
| M12 | Wall clock steps back 2 h, then `revoke` | `None` | F-08 |
| M13 | `revoke`, then immediate fetch through the production read path (replica/database cache) | `None` | G-1 consistency |

F-06 and F-07 are covered by G-2 only.

### If G-5 approves a cache

G-2 is replaced by review of the approved design, and G-3 must be rerun with these changes:

- M2 to M5 and M10 to M13 expect `None` for calls starting D or more after revocation commits.
- K1: hold the fetch longer than D across `revoke`; a call D after revocation must return `None` (F-10).
- K2: insert cap + 1 valid tokens; size stays at or below cap (F-06).
- K3: inspect retained keys against the G-5 decision (F-07).

## Later Hardening

- Record the revocation semantics ("calls starting after `revoke` returns fail") beside `revoke`.
