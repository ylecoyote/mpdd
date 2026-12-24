# Moebot: Iteration 3 (delta only)

All checks are **Proposed**, none executed.

## New detail
- **Mixed fleet:** during a rolling deploy, old processes keep serving cached entries. Do not declare F-01 to F-03 closed until every old process has exited; for an active token compromise, restart all instances rather than wait out the TTL. Rollback reintroduces F-01, so roll forward or add DB capacity instead.
- **Prove the checks can fail:** run M1 to M6 against the current file first, with the token warmed. Each should return the user (fail). A cell that passes there is not testing the cache.
- **Fail closed at the caller:** after removal, DB errors surface from line 9 on every request. Callers (unseen) must not turn an exception or timeout into success or into a reused earlier identity.

## New compact finding
- **M-9** (suggested P2; basis Inferred; confidence High that the signature changes, reachability Unknown): dropping the then-unused `now` parameter (line 5) raises `TypeError` for any caller passing it. Search callers and tests before removal.

## Decision Gates

| Gate | Decision / claim | Method | Acceptance criterion | Status | Value | If it fails |
| --- | --- | --- | --- | --- | --- | --- |
| G-1 (F-04) | Adopt removal: line 9 reads current, committed validity | Inspect real `fetch_user_by_token`, `revoke_token` and read routing (replicas, identity map, internal cache) | Revoked tokens excluded; no path serves a pre-commit copy to a later-starting call | Unverified | Decides whether removal fixes anything | Block adoption; fix in `db` |
| G-2 (F-01, F-02, F-03) | Calls starting after revocation completes get `None` | Matrix A, real `db` functions, deployed read topology | 30 trials per cell (provisional); all 30 meet the expected outcome | Proposed | Tests the P0 | Block adoption |
| G-3 (F-05) | Expired tokens are rejected | Cell E1; first decide whether tokens expire | 30 of 30 trials return `None` after expiry; boundary and clock tolerance: open decision | Open | Closes expiry bypass | Block if expiry is a requirement |
| G-4 (F-06) | Disable and role changes take effect | Cells U1, U2; owner first states required behavior | 30 trials per cell, all match the stated behavior | Open | Closes stale privilege | Block if required and unmet |
| G-5 (F-13) | DB can carry uncached authentication | Matrix B in a production-like environment | Latency, error-rate and headroom limits: **open decisions**, owner to set before running | Open | Avoids auth-wide outage | Hold rollout; add capacity |
| G-6 (F-13) | DB failure never authenticates | Matrix C through the real caller | 30 trials per cell; zero successful authentications | Proposed | Confirms fail-closed | Block rollout |

## Matrix A (6 cells: M1 to M6)
P1 and P2 are separate processes. Each cell starts with a successful authentication in P1.

| Cell | Sequence | Expected |
| --- | --- | --- |
| M1 | `revoke` in P1 returns; call in P1 | `None` |
| M2 | Call A held after its DB read; `revoke` returns; release A; start call B | B is `None`; A not asserted |
| M3 | `revoke` in P2 returns; call in P1 | `None` |
| M4 | Revoke by another supported path (one M4 sub-cell per path once listed); call in P1 | `None` |
| M5 | `revoke_token` commits, then raises; call in P1 | `None` |
| M6 | `revoke` cancelled after commit; call in P1 | `None` |

Separate cells: E1 (token passes its expiry; call) expects `None`. U1 (user disabled; call) and U2 (role changed; call) expect the owner-stated result.

## Matrix B (3 cells; rates and durations open)

| Cell | Load | Expected |
| --- | --- | --- |
| L1 | Forecast peak, valid tokens | Within limits |
| L2 | Burst above peak, repeated same token | Within limits |
| L3 | Peak plus invalid-token flood | Within limits, or upstream rate limit sheds the excess |

## Matrix C (3 cells; one injected fault each at line 9)

| Cell | Fault | Expected |
| --- | --- | --- |
| D1 | Fetch raises | Request denied or errored |
| D2 | Fetch exceeds timeout (value open) | Request denied or errored within the timeout |
| D3 | Request cancelled during fetch | No success result |
