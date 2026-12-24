# moebot: Iteration 3 (validation checks and Decision Gates)

I hold my 1A and 1B outputs and all 1A contributions. All gates are **Proposed, not executed**. The R-1 patch does not exist yet, so the remediation is unverified.

## New delta

- **Rollout carries the defect:** old processes keep their `CACHE` until restarted, and rollback restores F-01. Acceptance must cover every serving instance, not only the new build.
- **MB-10 (new, P2, Inferred):** R-1 removes outage ride-through. Today a warm token authenticates while the DB is down (`auth_cache.py:6-8`); afterwards it cannot. Failing closed needs an owner's explicit acceptance, not a surprise in production.
- **Signature footgun:** the `now` parameter (`auth_cache.py:5`) becomes dead under R-1. Keep it unused or search callers before removing it; callers are not supplied.

## Decision Gates (all block adoption and release)

| gate | type; claim | method | pass criterion | value; consequence of failure |
|---|---|---|---|---|
| G0 | Requirement: what revocation promises | Named auth owner answers Q1-Q4 below | Each answer recorded | Fixes the oracles; unanswered = blocked |
| G1 | Static: module holds no auth state | Inspect final patched file (record its hash) | No module or closure container, no memoizing decorator; every `authenticate` path awaits `fetch_user_by_token`; callers compatible with signature | Closes retention paths; failure = reject patch |
| G2 | Empirical: module behaviour | Matrix M1, fake DB | 16/16 cells match | Catches module regression; failure = reject patch |
| G3 | Empirical: real DB contract | Matrix M2, real DB layer and production-like topology | 9/9 cells pass | Tests R-1's conditions; failure = R-1 does not close F-01/F-03/F-04 |
| G4 | Capacity: DB carries one read per request | Matrix M3 | Within owner limits from Q3 | Failure = fix capacity; do not restore the cache |
| G5 | Rollout and rollback | Instance inventory with build ID; run T3 against each instance | Every serving instance on the patched build and returns `None`; rollback target contains no cache | Failure = F-01 still live |

**Open decisions (G0).** Q1: may a call already in flight when `revoke` returns still succeed? (Provisional oracle: yes; any call started afterwards returns `None`.) Q2: do tokens expire, and can accounts be disabled, deleted or re-roled? A "no" must be recorded with its basis before dropping those cells. Q3: peak authentications/s, p99 latency limit, DB utilisation ceiling. Q4: must authentication fail closed during DB outage (MB-10)?

## M1: module matrix (16 cells)

One run per cell; ordering is forced with events, not sleeps. "B" = predicted result of the cell on the current code (not executed). Run it on the current code first: every cell marked B:fail must fail, or the harness is wrong.

| cell | sequence | expected | B |
|---|---|---|---|
| T1 | valid token, call twice | user both times; 2 fetches | fail |
| T2 | unknown token | `None` | pass |
| T3 | auth, `revoke`, auth | `None` | fail |
| T4 | hold fetch after it reads valid; complete `revoke`; release; auth again | new call `None` | fail |
| T5 | hold `revoke_token` before commit; full auth fills; commit; auth | `None` | fail |
| T6 | two processes, shared backing store; prime B; revoke via A; auth on B | `None` | fail |
| T7 | prime; revoke directly in store, bypassing `revoke()`; auth | `None` | fail |
| T8 | prime; expire token; auth | `None` | fail |
| T9 | prime; disable account; auth | `None` | fail |
| T10 | prime; delete account; auth | `None` | fail |
| T11 | prime; downgrade role; auth | new role | fail |
| T12 | mutate returned user; auth (fake returns fresh objects) | unmodified | fail |
| T13 | auth via db A; same token via db B where invalid | `None` | fail |
| T14 | `revoke_token` raises before commit; auth | error reaches caller; user still returned | pass |
| T15 | `revoke_token` raises after commit; auth | error reaches caller; `None` | fail |
| T16 | prime; `revoke`; step injected clock back 7200 s; auth | `None` | fail |

## M2: real DB contract (9 cells)

30 trials per cell (Provisional); pass only if all 30 pass. Report as zero observed failures, not as proof.

| cell | case | expected |
|---|---|---|
| D1 | valid token (success control) | current user |
| D2 | fetch immediately after `revoke_token` returns | `None` |
| D3 | revoke on instance A, fetch on instance B (including any replica or DB-layer cache) | `None` |
| D4 | expired token | `None` |
| D5 | disabled account | `None` |
| D6 | deleted account | `None` |
| D7 | role changed | new role |
| D8 | connection cut during `revoke_token`, both before and after commit (15 trials each) | error surfaced, never reported as success; retry leaves token revoked |
| D9 | mutate one returned user, fetch again | unmodified |

## M3: load and fault (5 cells)

One 15-minute run per cell (Provisional).

| cell | workload | expected |
|---|---|---|
| L1 | peak valid traffic | within latency and utilisation limits |
| L2 | 2 x peak (Assumed margin) | no wrong accepts or rejects; degradation recorded and accepted by owner |
| L3 | peak plus equal rate of random tokens | all random rejected; within limits |
| L4 | DB unavailable, warm tokens | zero users returned; errors per Q4 |
| L5 | DB latency at the client timeout (timeout value Unknown) | bounded failure, no user returned, recovery without restart |

## Finding trace

| finding | failing criterion |
|---|---|
| F-01 | T3, D2, G5 |
| F-02 | T4, T5 |
| F-03 | T6, T7, D3 |
| F-04 | T8-T11, D4-D7 |
| F-05 | T14, T15, D1-D9, L5 |
| F-06, F-07 | G1 (no retention in this module only; DB layer and logs untested) |
| F-08 | T16, G1 |
| F-09 | T13 |
| F-10 | T12, D9 |
| MB-10 | Q4, L4 |

## Later Hardening (non-blocking)
Negative-traffic rate limiting, if L3 shows a need.

If R-2 is ever reopened, these gates are insufficient: it needs a measured need and new cells for C-a to C-e (including a failed post-commit generation bump).
