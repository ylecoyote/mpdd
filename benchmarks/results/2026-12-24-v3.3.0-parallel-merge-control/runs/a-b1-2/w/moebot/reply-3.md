# Moebot 3: validation delta (all Proposed; nothing executed; implementation unverified)

- **Regression:** Run G-B's forced interleavings on the changed artifact. First run M2, M3 and M4 on the current source: each must fail there, or the harness is not observing the defect.
- **Rollout:** Old processes keep their own `CACHE` (`app/auth_cache.py:3`), so a mixed fleet still accepts revoked tokens. Do not call F-01 closed until no old instance serves traffic, and do not allow rollback to the cached version.
- **Chaos:** Treat lookup errors and hangs as authentication failure, never as a reason for a stale fallback. `:9` shows no timeout, so name who owns it.

## Decision Gates (adoption and release; each blocks)

### D-1 Requirement decisions (needed by G-B, G-C, G-D)
- **Affects / claim:** what "revoked" means for F-01, F-02, F-03, F-04, F-05, F-14.
- **Method:** named owner answers: (a) maximum delay after `revoke` returns (proposed 0 for lookups started afterwards); (b) whether a lookup already in flight may return the user once; (c) every revocation path and the worker topology; (d) whether tokens expire and who enforces it; (e) required effect and delay for account disable and role reduction.
- **Accept:** all five answered in writing. **Evidence:** open. **Value:** fixes the oracles below. **Failure:** release held.

### G-A Cache removal (static)
- **Affects / claim:** R-1 removes the paths of F-01, F-02, F-03 (cache part).
- **Method:** inspect the final artifact and its `db` wrapper for any stored lookup result.
- **Accept:** no `CACHE` or equivalent; every `authenticate` call awaits `fetch_user_by_token`; lookup errors return no user.
- **Evidence:** not run (current source fails at `:6-8`, `:12`). **Value:** cheapest check. **Failure:** release held.

### G-B Behavior with a controllable fake `db`
- **Affects / claim:** F-01, F-02. **Method:** cells M1-M7 (7 cells), 30 trials each, forced ordering with await barriers.

| cell | sequence | expected |
|---|---|---|
| M1 | authenticate valid T (success control) | user |
| M2 | authenticate, revoke, authenticate | None |
| M3 | hold lookup after it read "valid"; revoke completes; release; authenticate again | new call None; held call per D-1(b) |
| M4 | authenticate; revoke commits then raises; authenticate | revoke raises; None |
| M5 | authenticate; revoke commits then is cancelled; authenticate | cancellation propagates; None |
| M6 | revoke T, authenticate valid U (success control) | U's user |
| M7 | lookup raises | error or None; never a user |

- **Accept:** all 30 trials in all 7 cells meet the expectation. **Evidence:** not run. **Value:** catches a partial fix such as `CACHE.pop`. **Failure:** release held.

### G-C Real `db` layer contract
- **Affects / claim:** F-09, F-14, F-03, F-04, F-05. A fake cannot prove these.
- **Method:** cross-product of state {valid, revoked, expired} x read route {primary, replica, DB-layer or gateway cache} = 9 cells C[state, route]. A route may be marked absent only with configuration evidence. 30 trials per present cell, lookup started after the state change returns; replica and cache cells run with injected lag (5 s, Assumed/Provisional).
- **Added cells:** P1 revoke in process A, authenticate in process B; one cell P2.n per revocation path listed in D-1(c) other than `revoke`; U1 account disabled; U2 role reduced (30 trials each).
- **Accept:** valid gives the user; revoked, expired and disabled give None; P cells give None; U2 returns the reduced role; all within D-1's delay.
- **Evidence:** not run. **Value:** decides whether R-1 actually revokes. **Failure:** release held; fix the `db` layer or read route.

### G-D Load and outage
- **Affects / claim:** F-15, R-1 adoption.
- **Method:** replay authentication load at 2x observed peak for 30 minutes (Assumed/Provisional; peak unmeasured), then fault cells O1 `db` unavailable and O2 lookup hanging past the deadline, 30 requests each.
- **Accept:** latency and error ceilings set by the owner beforehand (open); 0 of 30 requests in each fault cell returns a user; each O2 request ends by the owner's deadline (open).
- **Evidence:** not run. **Value:** shows whether removal is operable. **Failure:** rollout held; add DB capacity, not a stale cache.

### G-E Fleet cut-over
- **Affects / claim:** closure of F-01 in deployment.
- **Method:** list running instances with artifact version; repeat P1 against production-equivalent routing.
- **Accept:** 100% of instances serving authentication run the gated version. **Evidence:** not run; topology unknown. **Failure:** F-01 stays open.

## Coverage notes
- F-03: covered only for the paths listed in D-1(c); an unlisted path is untested.
- F-04, F-05: untested until D-1(d), (e) are answered; these gates hold the path meanwhile.
- If R-2 is chosen instead of R-1, G-A does not apply and F-02 to F-08 and F-10 to F-12 need new cells (clock step, expiry stamping, bounds, mutation, multiple `db`); this plan does not cover them.

## New material findings
None.
