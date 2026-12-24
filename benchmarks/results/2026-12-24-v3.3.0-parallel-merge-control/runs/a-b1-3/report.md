# MPDD review: `app/auth_cache.py`

## 1. Executive verdict and scope

**Do not release this module, or keep relying on it, where revocation has to take effect promptly. Fix it by deleting the cache.**

`revoke` never touches `CACHE`, and a cache hit never asks the database. A token that was used and then revoked keeps authenticating from the same process until its entry expires, normally up to about an hour (F-01). Adding `CACHE.pop` to `revoke` is not enough, because a lookup already in flight can write the revoked token back (F-02).

The fix is proposed, not applied or tested. Its release is held by gates G0 to G4, mainly because the database code was not supplied.

**If this is already deployed (containment, not a fix):**

- Treat a revocation as possibly not effective for about an hour. This is not a hard bound (F-09, F-10).
- After a security-driven revoke, stop every old process. Only processes started after the revoke commits are clear, and a rolling restart leaves a window until the last old one stops.
- This helps only if the database itself rejects the revoked token (F-11).

| Scope item | Value |
|---|---|
| Mode | A, isolated workers; files relayed by the main session |
| Active personas | Larrynator, Curlytron, Moebot. None missing, no retries |
| Not used | Shempomatic (routine review of a small artifact) |
| Model families | Not reported to the orchestrator; treat agreement as not independent corroboration |
| Isolation | Read limits set by instruction; enforcement not verified by the orchestrator |
| Artifact | The 16-line code block in `task.md`; no version identifier |
| Line numbers | `:1` is `import time` |
| Breadth | Focused, source-only security review |
| Decision stage | Assumed: release or continued reliance |
| Evidence reached | Source-Checked for the module's control flow. Nothing executed; no fix verified |

## 2. Prioritized action plan

**Recommended order**

1. Apply containment if the module is live.
2. Inspect `db.fetch_user_by_token` and `db.revoke_token` (G1).
3. Get the revocation-delay requirement and the other G0 answers from a security owner.
4. Write the G2 tests and watch C1 to C4 fail on the current code.
5. Delete the cache (R-A), run G2 and G3, then roll out under G4.
6. Do not roll back to the current build. That restores F-01 and F-02. Fix forward or block authentication instead.

**R-A, the recommended change.** Its main tradeoff is one database read on every authentication, so latency and availability follow the database (F-14).

```python
async def authenticate(token, db):
    return await db.fetch_user_by_token(token)

async def revoke(token, db):
    await db.revoke_token(token)
```

Remove `import time`, `CACHE` and the `now=` parameter. First search callers and tests for `now` and `CACHE`; if callers cannot be checked, keep the parameter, unused (F-16).

**Invariant R-A must meet:** once a revocation has committed, every authentication of that token that *starts* afterwards returns `None`. This depends on F-11. A call that read the database before the commit can still return the user (F-13).

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
|---|---|---|---|---|
| F-01 / P0 / 1A | Warm cache accepts revoked tokens | R-A: delete cache | Observed; Source-Checked; fix Proposed | High; consensus |
| F-02 / P0 / 1A | In-flight miss re-caches a revoked token | R-A; never rely on `pop` alone | Inferred; Source-Checked; fix Proposed | High for code path; consensus |
| F-03 / P1 / 1A | Per-process cache misses revocations made elsewhere | R-A | Observed scope, Assumed topology; Proposed | High if such paths exist |
| F-04 / P1 / 1A | TTL ignores token expiry | R-A; database enforces expiry | Inferred; Source-Checked; Proposed | Medium |
| F-05 / P1 / 1A | Disable or role change stays unseen | R-A; database returns current principal | Inferred; Source-Checked; Proposed | Medium |
| F-11 / P1 / 1A | Database may not reject revoked or expired tokens | Inspect queries; gate G1 | Assumed; Unreviewed | Low; unknown, not a defect yet |
| F-14 / P1 / 1B | R-A moves all authentication onto the database | Capacity gate G3 | Inferred; Unreviewed | Medium; Moebot raised it |
| F-06 / P2 / 1A | Callers share one mutable user object | R-A | Inferred; Source-Checked; Proposed | Low |
| F-07 / P2 / 1A | No size bound or eviction | R-A | Observed; Source-Checked; Proposed | High; exhaustion unknown |
| F-08 / P2 / 1A | Raw bearer tokens retained in memory | R-A | Observed; Source-Checked; Proposed | High retention; low impact |
| F-09 / P2 / 1A | Wall-clock TTL | R-A | Observed choice, Assumed step; Proposed | Medium |
| F-10 / P2 / 1A | Expiry stamped after the read | R-A | Inferred; Source-Checked; Proposed | Medium |
| F-13 / P2 / 1B | In-flight call may succeed after revoke | Owner decides; G0 Q-b | Inferred; Source-Checked | Medium |
| F-16 / P2 / 3 | Removing `now=` may break callers | Search callers first | Inferred; Source-Checked signature | Low |
| F-15 / P2 / 3 | R-B only: monotonic clock may pause on suspend | Check target host | Assumed; Unreviewed | Low; others not asked |
| F-12 / P2 / 1A | Unknown tokens always reach the database | Load note; rate limit if needed | Observed; Deferred | High; not a module defect |

### Fallback R-B: a bounded-delay cache

Use R-B only if G3 shows the database cannot carry R-A **and** an owner accepts a maximum delay `T > 0`. It is unfit if revocation must be immediate.

Stamp the time **before** the database read, expire at `started + T`, and never refresh on a hit:

```python
    started = clock()                      # monotonic
    user = await db.fetch_user_by_token(token)
    if user is None:
        return None
    CACHE[token] = {"user": user, "expires": started + T}   # T in seconds, no default
    return user
```

A hit is served only while `clock() < expires`. If `c` is the revocation commit time, no cache hit happens at or after `c + T`: a stale entry's read came before `c`, and `started` came before that read. This needs no eviction, generation counter or cross-process channel.

- **Conditions:** one commit point, a read that reflects completed revocations, and a monotonic clock that keeps advancing. A read lagging by `L` widens the bound to `T + L`; a reused old transaction snapshot can remove the bound.
- **Expiry and account changes:** they are bounded to `T` too, if the database enforces them on read. For exact expiry, the query must also return the token's remaining lifetime, and `expires = started + min(T, remaining)`.
- **The sketch is incomplete.** It does not address shared objects, size bounds or raw-token keys (F-06 to F-08), so it would fail B12 to B14.
- **It does not stop an in-flight call** (F-13).
- **Debt:** validity is still decided in two places. Removal condition: delete the cache when database capacity allows. No owner is assigned.

A per-process revocation marker or generation counter was considered and not selected (section 4).

### Optional hardening from Curlytron (not cross-reviewed; schema and database assumed)

- **One validity rule in the database:** revoked, expired (by the database clock) and disabled are tested in one query on the primary. A database error propagates as "unavailable", with no fallback.
- **Revocation:** make it idempotent. If it raises, treat the outcome as unknown and retry; never report success.
- **Only if in-flight actions must also stop (F-13):** re-run the check with a row lock inside the protected action's own transaction. This assumes PostgreSQL-style locks and needs bounded transaction time, or revocation stalls.

## 3. Decision gates and first strike

**First strike:** inspect `db.fetch_user_by_token` and `db.revoke_token` against cells D1 to D6. It is cheap, and it decides whether deleting the cache really makes revocation work, or whether a second defect sits below it.

All gates are **Proposed or Open**; none was run. All block release. G5 applies only to R-B. Gates come from Moebot; cells marked † were added by the orchestrator and had no persona review.

| Gate | Decision | Claim tested | Method | Pass criterion | Status | Value | If it fails |
|---|---|---|---|---|---|---|---|
| G0 | R-A or R-B | Required behavior is defined | Security owner answers Q-a to Q-e | Five written answers | Open | Fixes expected results | Hold release |
| G1 | Either design | Read is authoritative and current | Inspect queries; run D1-D6 | All cells, every trial | Unreviewed | Shows revocation really works | Block both |
| G2 | Ship R-A | No later-starting authentication succeeds | Controllable fake `db`, two instances | C1-C11, S1, S2 pass | Proposed | Proves F-01, F-02 fix | Do not ship |
| G3 | Roll out R-A | Database can carry every authentication | Load and faults W1-W5, staging | Within preset ceilings | Open | Only evidence justifying R-B | Hold rollout |
| G4 | Close F-01, F-02 | No old process serves | P1-P3, target environment | All pass | Proposed | Closes mixed-fleet window | Keep containment |
| G5 | R-B only | Staleness at most `T` | Fake clock, fake `db` | Preconditions, B1-B16 | Proposed | Decides cache acceptability | Reject R-B |

If G3 fails, add database capacity or open G5. **Never restore the 3600 s cache.**

**G0 questions**

- **Q-a:** What is the maximum revocation delay `T`? `T = 0` rules out R-B.
- **Q-b:** May a call already in flight still succeed (F-13)?
- **Q-c:** Do tokens expire, and does the database enforce and expose it?
- **Q-d:** How many processes run, and what other revocation paths exist?
- **Q-e:** Which account changes must take effect, and how fast?

**G1 cells (6).** Read immediately after the change commits, through the production read path. 30 trials per cell, all 30 must pass (provisional).

| ID | Case | Expected |
|---|---|---|
| D1 | Token revoked by `revoke_token` | `None` |
| D2 | Token expired | `None` |
| D3 | Account disabled | `None`, or a disabled principal that callers reject |
| D4 | Role downgraded | Principal with the new role |
| D5 | Token revoked out of band, every path from Q-d | `None` |
| D6 | Valid token (control) | Current principal |

**G2 cells (11, plus static S1 and S2).** One deterministic run each. First run C1-C4 on the current code and confirm they fail; also confirm C2 fails against a `pop`-only patch.

| ID | Case | Expected | Trace |
|---|---|---|---|
| C1 | Authenticate, revoke, authenticate | `None` | F-01 |
| C2 | Pause after fetch read "valid", revoke, resume, authenticate again | In-flight result per Q-b; new call `None` | F-02, F-13 |
| C3 | `revoke_token` commits, then raises | Revoker sees error; next call `None` | F-02 |
| C4 | `revoke_token` commits, then is cancelled | Next call `None` | F-02 |
| C5 | Two warm instances; revoke via A, call B | `None` | F-03 |
| C6 | Two warm instances; revoke out of band | `None` on both | F-03 |
| C7 | Warm, then token expires | `None` | F-04 |
| C8 | Warm, then account disabled or role changed (both run) | Next call shows the change | F-05 |
| C9 | Caller mutates returned user, authenticates again | Mutation absent | F-06 |
| C10 | Valid token twice (control) | Principal both times; two database reads | Rejects vacuous fixes |
| C11 | Unknown token | `None` | Control |
| S1 | Inspect the module | No module-level token or user store, TTL or clock logic | F-07 to F-10 |
| S2 † | Search callers and tests for `now` and `CACHE` | None remain, or signature kept | F-16 |

If Q-b says an in-flight call must also fail, R-A alone does not meet it, and release stays held until an added mechanism passes a test for it.

**G3 cells (5).** Before the run, set the peak rate, p99 latency ceiling and database query-rate ceiling (all open). Each load cell runs 3 times for 15 minutes (provisional).

| ID | Workload or fault | Expected |
|---|---|---|
| W1 | Expected peak, valid tokens | Within both ceilings |
| W2 | Twice expected peak | Within ceilings, or bounded errors and recovery |
| W3 | Peak plus unknown-token flood at the same rate | Within ceilings (F-12) |
| W4 | Database latency raised to the request timeout | Bounded failures, no unbounded queue |
| W5 | Database unavailable, then restored | No success during outage; recovers without restart |

**G4 cases (3)**

| ID | Case | Expected |
|---|---|---|
| P1 | Inventory every running instance after deploy | None runs the old build |
| P2 | Canary: authenticate on each instance, revoke, call each | `None` everywhere |
| P3 | Revocations issued before the last old process stopped | Rejected on every instance afterwards |

**G5 preconditions:** G3 shows load R-A cannot carry, `T > 0` is accepted, G1 passed, an owner is assigned, and the removal condition is recorded.

**G5 cells (16).** `c` is the revoke commit time. One deterministic run each.

| ID | Case | Expected | Trace |
|---|---|---|---|
| B1 | Warm, revoke, call at `c+T` | `None` | F-01 |
| B2 | Warm, revoke, call before entry expiry | Principal allowed (accepted delay) | F-01 |
| B3 | Stamp, read, commit, delayed write, call at `c+T` | `None` | F-02, F-10 |
| B4 | Fetch takes longer than `T`, then second call | Second call reads database | F-10 |
| B5 | Repeated hits up to expiry | Expiry unchanged; database read at expiry | F-01 |
| B6 | Wall clock stepped back | Lifetime unchanged | F-09 |
| B7 | Commit-then-raise, and commit-then-cancel; call at `c+T` | `None` | F-02 |
| B8 | Revoke through another instance; call at `c+T` | `None` | F-03 |
| B9 | Revoke out of band; call at `c+T` | `None` | F-03 |
| B10 | Token expires before entry would | `None` at expiry, or owner-recorded overrun of at most `T` | F-04 |
| B11 | Disable or role change; call at `c+T` | Change visible | F-05 |
| B12 | Caller mutates returned user | Mutation absent on next hit | F-06 |
| B13 | Insert twice the declared size cap of valid tokens | Size never exceeds cap | F-07 |
| B14 | Inspect keys and values, including after expiry | No raw token; expired entries removed within declared interval | F-08 |
| B15 | Valid token twice within `T` (control) | One database read | Rejects vacuous cache |
| B16 † | Suspend target host longer than `T`, then call | Database read, or owner excludes suspend in writing | F-15 |

**Later hardening (non-blocking):** rate-limit unknown tokens upstream if W3 shows thin headroom (F-12).

## 4. Evidence, mechanisms and adjudications

The orchestrator re-read the code behind the verdict: `:3`, `:6-8`, `:9`, `:10-11`, `:12` and `:15-16`. No decisive anchor was left unread. `db` is not in the artifact, so nothing about it was checked.

- **F-01:** `authenticate` reads `CACHE` at `:6` and returns at `:8` without calling the database. `revoke` (`:15-16`) only calls `db.revoke_token`. All three personas found this independently in phase 1A.
- **F-02:** request A reads "valid" at `:9` and suspends; `revoke` completes; A resumes and writes a fresh entry at `:12`. Evicting before the database call allows a refill. Evicting after it is skipped if the call commits and then raises or is cancelled. How often the timing occurs is unmeasured. It is P0 mainly because it limits which fixes are acceptable.

**Why removal (principle check).** First principles: it removes the stored stale answer rather than bounding it. SRP: the database becomes the only owner of token validity. DRY: one validity rule instead of `:7` plus the database query. It does not fix a stale source: a lagging replica or a cache inside `db` would reproduce F-01.

| # | Challenge | Ruling | Effect |
|---|---|---|---|
| Q1 | Removal preconditions must include expired tokens and current principal | Accepted | F-11 widened |
| Q2 | "No later call succeeds" is unachievable for in-flight calls | Accepted | Invariant reworded; F-13 added |
| Q3 | Revocation marker or generation fallback is underspecified | Accepted | That design not selected; it adds state and ignores other processes |
| Q4 | A fallback must name its validity authority | Accepted | Per-hit database check defeats the cache; local state leaves F-03 |
| Q5 | With accepted delay, stamping before the read needs no write guard | Accepted | R-B adopted as the only fallback |
| Q6 | Tests must follow the delay decision and cover partial failures | Accepted | G0, G2, G5 |
| Q7 | "Up to 1 hour" is not strict; restarts must be complete | Accepted | Containment reworded |
| Q8 | Caching identity only still skips the validity check | Accepted | Alternative rejected |
| Q9 | Unknown-token lookups are normal behavior | Accepted | F-12 is a load note |
| Q10 | Registry wording lost limits and split bases | Accepted | F-03, F-07 to F-09, F-11 revised |
| Q11 | Moebot: R-B's bound misses expiry. Larrynator: it bounds expiry to `T` | Revised | Bounded if the database enforces expiry; not exact |
| Q12 | Larrynator removes `now=`; Moebot warns callers may break | Revised | Remove only after a caller search |

Phase 2 was skipped: no decisive challenge was open and all three support removal. R-B appeared in 1B; in phase 3 Larrynator checked its bound and Moebot re-checked the ordering argument.

## 5. Finding dispositions and coverage

| ID | Mechanism (original) | Basis; support | Conf. | Reachability | Pri. | Adjudication; disposition | Aliases; history |
|---|---|---|---|---|---|---|---|
| F-01 | Revoke never reaches cache | Observed; Source-Checked | High | Cached before revoke | P0 | Accepted; Action planned | L-1, C1, M-1 |
| F-02 | In-flight miss re-caches | Inferred; Source-Checked | High | Needs overlap; unknown | P0 | Accepted; Action planned | L-2, C2, M-2 |
| F-03 | Per-process, other paths missed | Observed/Assumed; Source-Checked | High | Unknown | P1 | Revised; Action planned | L-3, M-3, K1; basis split |
| F-04 | Flat TTL ignores expiry | Inferred; Source-Checked | Medium | Unknown | P1 | Accepted; Action planned | L-4, K2, M-4 |
| F-05 | Stale user snapshot | Inferred; Source-Checked | Medium | Unknown | P1 | Accepted; Action planned | L-5, M-5, K1 |
| F-06 | Shared mutable object | Inferred; Source-Checked | Low | Unknown | P2 | Accepted; Action planned | L-6, M-5 |
| F-07 | No bound or eviction | Observed; Source-Checked | High | Valid-token volume unknown | P2 | Revised; Action planned | L-7, K3, M-6; junk tokens not cached |
| F-08 | Raw token keys | Observed; Source-Checked | High | Needs memory access | P2 | Revised; Action planned | L-9, K4, M-7; kept after revoke or expiry |
| F-09 | Wall-clock TTL | Observed/Assumed; Source-Checked | Medium | Needs clock step | P2 | Revised; Action planned | L-8, K6, M-8 |
| F-10 | Expiry stamped after read | Inferred; Source-Checked | Medium | Unknown | P2 | Accepted; Action planned | M-8 |
| F-11 | Database semantics unverified | Assumed; Unreviewed | Low | Unknown | P1 | Revised; Unresolved | K5; without revocation filter, `revoke` fails even uncached |
| F-12 | Unknown tokens always hit database | Observed; Source-Checked | High | Load unknown | P2 | Revised; Deferred | M-9 |
| F-13 | In-flight call succeeds without cache | Inferred; Source-Checked | Medium | Needs overlap | P2 | Accepted; Unresolved | M-N1 |
| F-14 | R-A depends on database capacity | Inferred; Unreviewed | Medium | Unknown | P1 | Pending; Unresolved | Raised by Moebot 1B |
| F-15 | Monotonic clock during suspend | Assumed; Unreviewed | Low | R-B only; unknown | P2 | Pending; Unresolved | L-10 |
| F-16 | Removing `now=` breaks callers | Inferred; Source-Checked | Low | Callers unknown | P2 | Accepted; Action planned | M-N2 |

**Coverage.** Inspected: all 16 lines. Not available: callers, the `db` implementation, deployment, tests, runtime evidence. Not reviewed: transport, token generation and strength, logging, rate limiting, authorization of who may call `revoke`. This focused review is not exhaustive.

## 6. Unresolved items and remaining blind spots

- **Database behavior (F-11)** is the largest unknown. Every fix depends on it.
- **Requirements:** the acceptable delay, in-flight behavior, topology and expiry rules are all unanswered (G0).
- **Capacity (F-14):** no demand or latency figures exist. No load evidence shows the cache was needed, or that it can be dropped safely.
- **No owner** is named for the requirement decisions or for any R-B debt.
- **Shared limitations:** model families are unreported, and all personas saw only the same 16 lines.
- **Disagreements:** none open. Q11 and Q12 were settled by the orchestrator after phase 3, so the personas did not see those rulings.
