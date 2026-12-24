# Moebot: Iteration 3 (Decision Gates)

Everything here is Proposed. Nothing was executed. Context for 1A and 1B is retained; nothing is missing. No dissent from Q1-Q10. I re-checked the Q5 ordering argument and it holds under its stated assumptions (one commit point, consistent read).

## New detail

- **Rollback is a hazard.** Returning to the current build restores F-01 and F-02. Mark it unsafe for release, and fix forward or block authentication instead.
- **M-N2 (new, compact):** removing the unused `now` parameter (:5) would break any caller that passes it. Inferred, Low confidence (callers not supplied), P2. Keep the signature or search callers first.
- **R-B is not a smaller R-A.** Its `T` bound does not handle token expiry (F-04), shared mutable objects (F-06), map growth (F-07) or raw-token keys (F-08). Each needs its own cell below or R-B stays blocked.

## Decision Gates

All are release-blocking. G5 applies only if R-B is pursued.

| Gate | Decision affected | Claim tested | Method | Acceptance criterion | Evidence status | Decision value | If it fails |
|---|---|---|---|---|---|---|---|
| G0 Requirements | R-A or R-B | The required behavior is defined | Named security owner (unassigned) answers Q-a to Q-e | All five answered in writing | Open | Fixes the expected results of G2 and G5 | Release held |
| G1 `db` contract (F-11) | Either design | The read at :9 is authoritative and current | Inspect the query and `revoke_token`; run D1-D6 through the production read path | All cells pass, 30 of 30 trials each (provisional) | Unreviewed | Shows whether deletion really revokes | Both designs blocked |
| G2 R-A regression and race | Ship R-A | No authentication starting after revocation succeeds | Fake `db` with controllable commit, pause and raise points, plus two instances | C1-C11 and S1 pass | Proposed | Proves the fix for F-01 and F-02 | Do not ship |
| G3 Capacity (F-14) | R-A rollout, or reopen for R-B | `db` can carry every authentication | Load and fault run W1-W5 on a staging copy | Within ceilings set before the run; no success while `db` is unavailable | Open (ceilings and demand unknown) | The only evidence that could justify R-B | Hold rollout; add `db` capacity or open G5. Never restore the 3600 s cache |
| G4 Rollout | Declaring F-01 and F-02 closed | No old process still serves | P1-P3 in the target environment | All pass | Proposed | Closes the mixed-fleet window | Revocation stays unreliable; keep containment |
| G5 R-B | Fallback only | Staleness is at most `T` after the revoke commits | Fake monotonic clock and fake `db`; load evidence | Preconditions plus B1-B15 pass | Proposed | Decides whether a cache is acceptable | R-B rejected |

**G0 questions:** Q-a maximum revocation delay `T` (`T = 0` rules out R-B). Q-b may an in-flight call succeed (F-13)? Q-c do tokens expire, and is expiry enforced and exposed by `db`? Q-d how many processes, and which other revocation paths exist? Q-e what principal changes must take effect, and how fast?

**G1 cells (6).** Each reads immediately after the change commits.

| ID | Case | Expected |
|---|---|---|
| D1 | Token revoked by `revoke_token` | None |
| D2 | Token expired | None |
| D3 | Account disabled | None, or a principal marked disabled that callers reject |
| D4 | Role downgraded | Principal with the new role |
| D5 | Token revoked out of band, on each path from Q-d | None |
| D6 | Valid token (control) | Current principal |

**G2 cells (11 plus one static check).** Each runs once on a deterministic schedule. First run C1-C4 against the current code and confirm they fail; also confirm C2 fails against a `pop`-only patch.

| ID | Case | Expected | Trace |
|---|---|---|---|
| C1 | Authenticate, revoke, authenticate | None | F-01 |
| C2 | Pause after the fetch has read "valid", complete `revoke`, resume, authenticate again | In-flight result as Q-b decides (principal or None; if Q-b says None, R-A alone is insufficient). New call: None | F-02, F-13 |
| C3 | `revoke_token` commits, then raises | Error reaches the revoker; next call None | F-02 |
| C4 | `revoke_token` commits, then is cancelled | Next call None | F-02 |
| C5 | Both instances warmed, revoke through A, call B | None | F-03 |
| C6 | Both instances warmed, revoke out of band | None on both | F-03 |
| C7 | Warm, token expires | None | F-04 |
| C8 | Warm, account disabled or role changed | Next call shows it | F-05 |
| C9 | Caller mutates the returned user, authenticates again | Mutation absent | F-06 |
| C10 | Valid unrevoked token, twice (control) | Principal both times; two `db` reads | Rejects vacuous fixes |
| C11 | Unknown token | None | Control |
| S1 | Static: inspect the module | No module-level token or user store, no TTL, no clock logic | F-07 to F-10 |

**G3 cells (5).** Before the run, set the peak rate, p99 latency ceiling and `db` query-rate ceiling; all are open decisions. Each load cell runs 3 times for 15 minutes (provisional).

| ID | Workload or fault | Expected |
|---|---|---|
| W1 | Expected peak, valid tokens | Within both ceilings |
| W2 | Twice expected peak, valid tokens | Within ceilings, or bounded errors and recovery |
| W3 | Peak plus unknown-token flood at the same rate | Within ceilings (F-12 load note) |
| W4 | `db` latency raised to the request timeout | Bounded failures, no unbounded queue |
| W5 | `db` unavailable, then restored | No success during the outage; recovers without manual restart |

**G4 cases (3).**

| ID | Case | Expected |
|---|---|---|
| P1 | Inventory every running instance after deploy | None runs the old build |
| P2 | Canary token: authenticate on each instance, revoke, call each instance | None everywhere |
| P3 | Revocations issued before the last old process stopped | Already rejected on every instance after it stopped |

**G5 preconditions:** G3 shows measured load that R-A cannot carry; owner-accepted `T > 0`; G1 passed; an assigned owner; removal condition recorded (delete the cache when `db` capacity allows).

**G5 cells (15).** `c` is the revoke commit time. Each runs once on a deterministic schedule.

| ID | Case | Expected | Trace |
|---|---|---|---|
| B1 | Warm, revoke, call at `c+T` | None | F-01 |
| B2 | Warm, revoke, call before entry expiry | Principal allowed (accepted delay) | F-01 |
| B3 | Stamp, read, commit, delayed write, call at `c+T` | None | F-02, F-10 |
| B4 | Fetch takes longer than `T`, then a second call | Second call reads `db` | F-10 |
| B5 | Repeated hits up to expiry | Expiry unchanged; `db` read at expiry | F-01 |
| B6 | Wall clock stepped back | Lifetime unchanged | F-09 |
| B7 | Commit then raise, and commit then cancel, call at `c+T` | None | F-02 |
| B8 | Revoke through another instance, call at `c+T` | None | F-03 |
| B9 | Revoke out of band, call at `c+T` | None | F-03 |
| B10 | Token expires before the entry would | None at token expiry, or an owner-recorded overrun of at most `T` | F-04 |
| B11 | Disable or role change, call at `c+T` | Change visible | F-05 |
| B12 | Caller mutates the returned user | Mutation absent on next hit | F-06 |
| B13 | Insert twice the declared size cap of distinct valid tokens | Size never exceeds the cap | F-07 |
| B14 | Inspect stored keys and values, including after expiry | No raw token; expired entries removed within a declared interval | F-08 |
| B15 | Valid token twice within `T` (control) | One `db` read | Rejects vacuous cache |

F-13 is decided by G0 Q-b and observed in C2. F-14 is tested by G3.

## Later Hardening (non-blocking)

Rate-limit unknown-token traffic upstream if W3 shows headroom is thin (F-12).
