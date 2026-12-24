# Moebot: Iteration 3 (delta only)

All checks are **Proposed**; nothing was executed and the implementation is unverified. Context retained; nothing missing.

- **Rollout:** `CACHE` lives in process memory, so the old behaviour persists until every old process has exited. Count the fix as live only after that, not at first deploy; mixed-version traffic still honours revoked tokens.
- **Rollback:** A rollback to the cached version reopens F-01. Handle a load regression by adding capacity or shedding requests, not by reverting, unless a risk owner accepts the reopening.
- **Interim:** If this code is already running (Unknown), restarting all processes after a revocation clears cached entries. Requests in flight and non-enforcement inside `db` remain. This is an operator action needing its own authorization.

## Decision Gates (all block adoption)

| Gate | Decision and claim | Type, method | Acceptance | Evidence; value; if failed |
|---|---|---|---|---|
| G1 | Which revocation guarantee is required (F-01 residual, F-03) | Requirement; security owner | Written answer: maximum revocation delay; whether a lookup already in flight may succeed; every revocation and disable path listed | Open. Sets G2/G3 oracles. No adoption |
| G2 | This module holds no authority state (F-01, F-02, F-02a, F-03, F-06 to F-09, F-12) | Static plus matrix M1 on the final file; search for `CACHE` or any other stored result; check callers of `now` | No stored auth result; all M1 cells pass; `now` callers unbroken | Proposed. Shows module fix only. Reject patch |
| G3 | The store enforces validity (F-11, F-04, F-05, F-03) | Matrix M2 on the real store in non-production, plus inspection of its read path for replicas and caches | All M2 trials pass; no unaccounted stale read path | Not run. Decides whether R1 actually restores revocation. No adoption |
| G4 | Store can carry one lookup per request (R1 cost) | Capacity; load test at owner-supplied peak, including invalid tokens | Owner-set latency and error limits met (open) | Unmeasured. Prevents a forced revert. Add capacity or open G5 |
| G5 | Only if a cache is proposed | Requirement plus matrix | Measured need; owner-approved staleness bound; then M1 T1 to T6 (T7 call count waived), the same cases across two instances, token expiry, disable and backward clock step, all within that bound | Open. Default: no cache |

### M1: module tests, deterministic fake `db`, event-controlled, 8 cells, 1 run each
The fake captures the lookup result **when the fetch is called**, before any later revoke, and returns it on release.

| ID | Sequence | Expected | Current code |
|---|---|---|---|
| T1 | authenticate, revoke, authenticate | last call `None` | fails |
| T2 | fetch captured; revoke returns; release; authenticate again | subsequent call `None` | fails |
| T3 | `revoke_token` pending; fetch starts; revoke commits and returns; release fetch; authenticate again | subsequent call `None` | fails |
| T4 | authenticate; `revoke_token` commits then raises; authenticate | error reaches caller; then `None` | fails |
| T5 | authenticate; `revoke_token` commits, then `revoke` is cancelled; authenticate | `None` | fails |
| T6 | authenticate via store A; same token via store B, which lacks it | `None` (F-12) | fails |
| T7 | control: valid token twice | user both times, 2 fetches | fails (1 fetch) |
| T8 | control: fetch raises on uncached token | error propagates, no user | passes |

"Current code" is predicted from source. Run M1 against it first to confirm T1 to T7 fail. A pop-after-revoke patch should still fail T2 to T5.

### M2: real store, 4 states x 2 readers = 8 cells, plus control
States: token revoked, token expired, user disabled, user deleted. Readers: same instance, different instance. Trials: 30 per cell (provisional), each a fresh token, first read issued as soon as the change returns. Pass only if all 30 return `None`. Control: a valid token returns its user in all 30. Role or permission change: add the same two reader cells if `user` carries them; expected new values. States the product does not have are recorded as not applicable by the G1 owner. Passing means zero stale reads observed, not that replica lag is impossible.

## Later Hardening (non-blocking)
- F-10: rate-limit invalid-token attempts.
- F-06 to F-09: removed by R1; reopen only under G5.
- Add T1 to T8 to CI.

No new material findings.
