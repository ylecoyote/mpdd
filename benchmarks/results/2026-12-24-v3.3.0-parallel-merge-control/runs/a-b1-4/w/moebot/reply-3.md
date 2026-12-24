# Moebot: Iteration 3 (delta remediation and checks)

All checks are **Proposed**; none executed; remediation unverified. Snippet numbering.

## Delta
- **Rollout:** during a rolling deploy, old processes keep accepting cached revoked tokens. Do not report F-01 closed until every pre-fix process has exited (gate G4).
- **Prove the checks can fail:** R1-R3 must fail on the current source. R2, R6 and R7 must fail against a scratch variant that only pops after `await db.revoke_token`; R3 against one that only pops before it. A cell never seen failing does not count.
- **Cache retention is a new decision:** if G3 fails on capacity, the release stays held until an owner states a maximum revocation delay; G1-G3 are then re-run on the new design.

## Decision Gates (release blockers)

### G1: Revocation ordering (F-01, F-02, F-11, F-12)
- **Decision:** may the fix close F-01?
- **Claim:** `authenticate` calls started after revocation commits are rejected.
- **Method:** fake `db` with barriers. 5 cells, 1 trial each (order is forced).

| Cell | Start state | Sequence | Expected |
| --- | --- | --- | --- |
| R1 | T cached | `revoke` returns; authenticate | `None` |
| R2 | cache empty | C1's fetch reads valid and is held; `revoke` returns; C2 starts while C1 is held; release C1; then C3 | C2 and C3 `None`; C1 not asserted |
| R3 | cache empty | `revoke` held before commit; C1 authenticates fully; release `revoke`; C2 | C2 `None` |
| R6 | T cached | `revoke_token` commits, then raises; authenticate | error reaches `revoke` caller; `None` |
| R7 | T cached | `revoke_token` commits, then `revoke` is cancelled; authenticate | `None` |

R2's C2 catches single-flight (F-12).
- **Accept:** 5 of 5 cells meet expected.
- **Status:** Proposed. **Value:** rejects eviction-only patches. **If it fails:** hold release.

### G2: Real read path (F-01, F-03, F-04, F-05, F-10)
- **Decision:** is cache deletion sufficient?
- **Claim:** the production `fetch_user_by_token` path, including replicas and any `db`-side cache, reflects committed changes.
- **Method:** prime T through `authenticate` in process A, commit the change from process B, then call `authenticate` in A immediately. 6 cells x 30 trials (provisional), fresh token and user per trial.

| Cell | Change | Expected |
| --- | --- | --- |
| E1 | `revoke()` | `None` |
| E2 | revocation written directly to `db` | `None` |
| E3 | token expires | `None` |
| E4 | user disabled | `None` |
| E5 | user deleted | `None` |
| E6 | role downgraded | new role returned |

- **Accept:** all 30 in every applicable cell. A cell is N/A only by a recorded owner decision (for example, tokens never expire). E4-E6 outcomes need owner confirmation as requirements.
- **Status:** Proposed; `db` not supplied. **Value:** answers F-10. **If it fails:** deletion alone does not fix it; fix the read path and hold release.

### G3: Load and failure behaviour of deletion (MC-1)
- **Decision:** can every request go to `db`?
- **Claim:** `db` carries peak authentication load, and lookup failures never authenticate.
- **Method and cells (5):**

| Cell | Condition | Trials | Expected |
| --- | --- | --- | --- |
| L1 | stated peak request rate | 3 runs | within latency, error and `db` headroom limits |
| L2 | 2x peak (provisional) | 3 runs | same limits, or bounded rejection |
| D1 | lookup raises | 1 | no user returned |
| D2 | lookup hangs | 1 | no user returned; fails within the stated deadline |
| D3 | `revoke_token` raises before commit | 1 | caller receives the error, never success |

- **Accept:** every run of every cell meets expected. **Open decisions:** peak rate, run duration, latency, error and headroom limits, and lookup deadline (the source sets none).
- **Status:** Proposed. **Value:** decides whether a cache is needed at all. **If it fails:** hold deployment of deletion; take the retention decision above.

### G4: Artifact and rollout (F-01, F-03)
- **Decision:** may revocation be declared effective in production?
- **Claim:** no running instance or layer in this module retains a validity answer.
- **Method:** (a) review the diff: no `CACHE`, memoisation or request coalescing; (b) inventory running instances by version, then probe each with a test token revoked after rollout. One probe per instance; cell count equals instance count, cell ID = instance ID.
- **Accept:** zero pre-fix instances and every probe rejected.
- **Status:** Proposed; deployment unknown. **Value:** catches stragglers. **If it fails:** terminate the stale instances; F-01 stays open.

## Later Hardening (non-blocking)
- F-09: check for an upstream throttle and load-test an invalid-token flood; no negative cache.
- F-06, F-07, F-08: closed for this module by G4(a). If a cache is retained, add size bound, hashed keys and monotonic clock.

## New material findings
None.
