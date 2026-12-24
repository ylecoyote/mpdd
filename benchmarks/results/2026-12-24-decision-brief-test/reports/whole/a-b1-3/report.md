# Security review: `app/auth_cache.py`

## Part 1: Decision brief

### Recommendation

Do not release this cache, or keep relying on it, where a revoked token must stop working promptly. Delete the cache so every authentication asks the database, after confirming that the database lookup really rejects revoked tokens.

### Why

1. **Revocation does not reach the cache.** `revoke` only tells the database. A cached token is returned without asking the database, so it keeps working in that process until its entry expires, normally up to about an hour after it was cached. This was read in the source but not run.
2. **Removing the entry on revoke is not enough.** A lookup already waiting on the database can read "valid", then write a fresh one-hour entry after the revocation has finished. Removing the entry before the database call lets it be refilled. Removing it afterwards is skipped if the call saves the revocation and then fails or is cancelled. This follows from the code's await points. How often it would happen is unknown.
3. **The same stored copy causes other weaknesses.** Token expiry, account disabling and role changes can go unseen until the entry expires. The cache also belongs to one process, so revocations made elsewhere cannot clear it. It keeps raw tokens in memory, has no size limit and shares one user object between callers. How much these matter depends on parts of the system that were not supplied.

Deleting the cache removes all of these at their source in this module. The price is one database read per authentication. Logins that are cached today would also start failing during a database outage. Nobody has shown that the database can carry that load, or that the cache was ever needed.

### What to do

The first three block the decision. All fixes and tests here are proposals; nothing has been applied or run.

1. **Start here: check the database code.** Inspect the token lookup and the revoke call. The lookup must reject revoked and expired tokens and return the current account state, from an up-to-date source rather than a lagging replica or another cache. If it does not reject revoked tokens, deleting this cache will not make revocation work. Then confirm it with tests: revoked, expired, disabled, role-changed, revoked by any other route, and a valid token that still works.

   **If the code is already deployed, do this at the same time:** treat revocation as delayed, and restart every process after any security-related revocation. The restart counts only once every old process has stopped after the revocation was saved. "One hour" is not a strict upper limit without a restart.

2. **Name a security owner and get answers.** How quickly must revocation take effect? May a request already in progress still succeed? Even with no cache, one can. Do tokens expire? How many processes run, and what else can revoke a token? Which account changes must take effect, and how fast?

3. **Delete the cache, test it and roll it out.**
   - Remove the store, the cached-return path and the cache write. Search for callers or tests that pass the `now` argument or use `CACHE` before removing them.
   - Show that the new tests fail on the current code, then pass on the fix. Cover: revoke then authenticate; revoke during a lookup; revocation saved but the call fails or is cancelled; a second process; revocation by another route; expiry and account changes; and a valid token that still works.
   - Before rollout, agree peak demand and limits for delay and database query rate, then load-test against them, including a slow and an unavailable database. No authentication may succeed while the database is unavailable.
   - After rollout, confirm no old process is still serving, and that a test token revoked once is rejected everywhere.
   - Do not roll back to the current build. It restores the flaw. Fix forward, or block authentication.

Two smaller items can wait: rate limiting for unknown tokens if load tests show little headroom, and, only if requests already in progress must also be stopped, an extra check inside each protected action.

### What would change this

- **The database cannot carry the load.** First consider adding database capacity. A cache is acceptable only if an owner accepts a stated revocation delay above zero and someone owns the cache. Its expiry would be counted from *before* the database read, on a clock that cannot jump backwards, and never extended on reuse. It would need its own tests, plus fixes for token expiry, shared objects, size limits and raw tokens. Do not restore the current one-hour design.
- **Revocation must also stop requests already in progress.** Deleting the cache is then necessary but not sufficient.
- **The lookup does not reject revoked tokens, or reads stale data.** That must be fixed as well before any release.
- **A long revocation delay is acceptable.** Urgency drops, but the current code still does not guarantee any strict delay.

### How far to trust it

Only the 16 lines supplied were examined, by reading. Nothing was run. The database code, callers, deployment, tests and any runtime behaviour were not available. Token generation, transport, logging and rate limiting were not reviewed. Three reviewers working from separate starting points supported deleting the cache, with no dissent on the main rulings. Which models they ran on was not recorded, so their agreement is not independent proof. The limited-delay cache alternative got less scrutiny than deletion.

*The review record below holds the findings, test cases and reasoning.*

---

## Part 2: Review record

### 1. Verdict and scope

- **Verdict:** hold release or reliance where prompt revocation is required; remove the cache (R-A), subject to gates G0 to G4.
- **Mode:** Mode A, isolated workers by file boundary, files relayed by the main session. All 1A, 1B and 3 replies received, no retries.
- **Roster:** Larrynator, Curlytron, Moebot. Shempomatic not added (routine review of a small artifact). 1C not run. Iteration 2 skipped (No Material Friction).
- **Model-family mix:** not recorded. Shared-family limitation cannot be ruled out.
- **Artifact:** `app/auth_cache.py` as embedded in `task.md`; no version id. Line 1 = `import time`.
- **Breadth and stage:** focused, source-only; Artifact Mode; release or continued reliance (assumed).
- **Evidence achieved:** Source-Checked for code paths. No reproduction. All remediations and checks Proposed; implementation unverified.
- **Anchors re-read at adjudication:** `:3`, `:6-8`, `:9`, `:10-11`, `:12`, `:15-16`, plus `:8/:13` and `:9-13`. The `db` contract (F-11) could not be read.

### 2. Prioritized action plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | `revoke` leaves cache; warm hit skips `db` | R-A | Observed; Source-Checked; fix Proposed | High; all three |
| F-02 / P0 / 1A | In-flight miss rewrites entry after revoke | R-A | Inferred; Source-Checked; fix Proposed | High code path; frequency unknown |
| F-03 / P1 / 1A | Per-process cache; external revocations unseen | R-A | `:3` Observed; topology Assumed | High if topology applies |
| F-04 / P1 / 1A | Flat TTL ignores token expiry | R-A plus F-11 | Code Source-Checked; effect Inferred | Medium |
| F-05 / P1 / 1A | Stale user snapshot hides disable or role change | R-A plus F-11 | Code Source-Checked; effect Inferred | Medium |
| F-11 / P1 gate / 1A | `db` contract unverified | Inspect and test (G1) | Assumed; Unreviewed | Low |
| F-14 / P1 / 1B | R-A ties authentication to `db` load and availability | Capacity gate G3 | Inferred; Unreviewed | Medium |
| F-06 / P2 / 1A | Callers share one mutable user object | R-A | Code Source-Checked; effect Inferred | Low |
| F-07 / P2 / 1A | No size bound or expired-entry removal | R-A | Source-Checked; exhaustion unknown | High |
| F-08 / P2 / 1A | Raw bearer tokens retained as keys | R-A | Retention Observed; exposure Assumed | High retention; low impact |
| F-09 / P2 / 1A | Wall-clock expiry | R-A | Choice Observed; clock step Assumed | Medium |
| F-10 / P2 / 1A | Expiry stamped after fetch | R-A | Source-Checked | Medium |
| F-12 / P2 / 1A | Unknown tokens always reach `db` | Load note; rate limit if needed | Observed; Source-Checked | High; Deferred |
| F-13 / P2 / 1B | In-flight call may succeed even without cache | Requirement decision Q-b | Inferred; Source-Checked | Medium |
| F-15 / P2 / 3 | R-B only: monotonic clock during suspend | B16 | Assumed; Unreviewed | Low; one persona |
| F-16 / P2 / 3 | Removing `now` may break callers | Search callers (S2) | Inferred; Source-Checked | Low |

**R-A (preferred).** Delete `CACHE`, the hit path (`:6-8`) and the write (`:12`):

```python
async def authenticate(token, db):
    return await db.fetch_user_by_token(token)

async def revoke(token, db):
    await db.revoke_token(token)
```

Remove `import time` and `now=` only after searching for callers; otherwise keep `now` unused. A `db` error must propagate with no fallback success. A caller of `revoke` that gets an exception must treat the outcome as unknown and retry, never report success (assumes an idempotent `revoke_token`).

**R-B (fallback only).** Set `started = time.monotonic()` before `:9`, write `expires = started + T`, never refresh on a hit. `T` is owner-set, above zero, with no default. Under one commit point and a consistent read, no cache hit occurs at or after commit + `T`. A read lag `L` widens the bound to `T + L`. It does not bound F-13, and alone does not address F-06, F-07 or F-08. Token expiry (F-04) is bounded only to `T` if `db` enforces expiry on read. Exact expiry needs `db` to return the remaining lifetime, using `expires = started + min(T, remaining)`.

**Optional, not cross-reviewed (schema and database Assumed).** `fetch_user_by_token` evaluates revoked, expired and disabled state in one statement on the primary using the database clock. For F-13, the protected action re-checks validity under a shared row lock in its own transaction, with bounded transaction time.

### 3. Decision gates and first strike

**First strike:** inspect `db.fetch_user_by_token` and `db.revoke_token` (G1, static part). It is cheap, and it decides whether either design can revoke at all.

All gates block release; G5 applies only to R-B. No check has been run. Persona checks came from Moebot, with the R-B clock case from Larrynator. S2 and B16 were added by the orchestrator and had no persona review.

| Gate | Decision and claim | Method and acceptance | State / decision value | If it fails |
| --- | --- | --- | --- | --- |
| G0 Requirements | Either design; behavior is defined | Named security owner answers Q-a to Q-e in writing | Open; fixes expected results | Hold release |
| G1 `db` contract | Either design; `:9` is current and authoritative | Inspect queries; D1-D6 pass | Unreviewed; proves deletion revokes | Block both designs |
| G2 Race and regression | R-A; later calls fail after revoke | C1-C11, S1, S2 pass | Proposed; proves F-01/F-02 fix | Do not ship |
| G3 Capacity | R-A rollout; `db` carries load | W1-W5 on staging, within preset ceilings | Open; only evidence justifying R-B | Hold; add capacity or open G5 |
| G4 Rollout | Closure; no old process serves | P1-P3 pass in target environment | Proposed; closes mixed-fleet window | Keep containment |
| G5 R-B | Fallback; staleness at most `T` | Preconditions, B1-B16 pass | Proposed; decides cache acceptability | Reject R-B |

**G0 questions.** Q-a: maximum revocation delay `T` (`T = 0` rules out R-B). Q-b: may an in-flight call succeed? Q-c: do tokens expire, and is expiry enforced and exposed by `db`? Q-d: how many processes, and which other revocation paths? Q-e: which principal changes must take effect, and how fast? The security owner is unassigned.

**G1 cells (6).** Read through the production read path immediately after each change commits. Each cell passes only if 30 of 30 trials match (provisional).

| ID | Case | Expected |
| --- | --- | --- |
| D1 | Revoked by `revoke_token` | None |
| D2 | Token expired (if tokens expire) | None |
| D3 | Account disabled | None, or disabled principal that callers reject |
| D4 | Role downgraded | Principal with new role |
| D5 | Revoked out of band, each path from Q-d | None |
| D6 | Valid token (control) | Current principal |

**G2 cells (11 runtime, 2 static).** Fake `db` with controllable commit, pause and raise points, plus two instances; each runtime cell runs once on a deterministic schedule. First confirm C1-C4 fail on the current code, and C2 fails on a patch that only pops the entry.

| ID | Case | Expected | Traces |
| --- | --- | --- | --- |
| C1 | Authenticate, revoke, authenticate | None | F-01 |
| C2 | Pause after fetch reads valid; revoke; resume; call again | New call None; in-flight per Q-b | F-02, F-13 |
| C3 | `revoke_token` commits then raises | Revoker gets error; next call None | F-02 |
| C4 | `revoke_token` commits then is cancelled | Next call None | F-02 |
| C5 | Warm both instances; revoke via A; call B | None | F-03 |
| C6 | Warm both; revoke out of band | None on both | F-03 |
| C7 | Warm, then token expires | None | F-04 |
| C8 | Warm, then disable or change role | Next call reflects it | F-05 |
| C9 | Caller mutates returned user; authenticate again | Mutation absent (fake `db` returns fresh objects) | F-06 |
| C10 | Valid token twice (control) | Principal both times; two `db` reads | Rejects vacuous fixes |
| C11 | Unknown token (control) | None | Control |
| S1 | Inspect module | No token or user store, TTL or clock logic | F-07 to F-10 |
| S2 | Search callers and tests for `now=` and `CACHE` | None left depending on removed names | F-16 |

If Q-b forbids in-flight success, C2 fails under R-A alone and needs an added mechanism.

**G3 cells (5).** Set peak rate, p99 latency ceiling and `db` query-rate ceiling before the run (all open). Each load cell runs 3 times for 15 minutes (provisional).

| ID | Workload or fault | Expected |
| --- | --- | --- |
| W1 | Expected peak, valid tokens | Within both ceilings |
| W2 | Twice peak, valid tokens | Within ceilings, or bounded errors and recovery |
| W3 | Peak plus equal-rate unknown-token flood | Within ceilings |
| W4 | `db` latency raised to request timeout | Bounded failures; no unbounded queue |
| W5 | `db` unavailable, then restored | No success during outage; recovers without manual restart |

**G4 cases (3).**

| ID | Case | Expected |
| --- | --- | --- |
| P1 | Inventory every running instance | None runs the old build |
| P2 | Canary token: authenticate everywhere, revoke, call everywhere | None everywhere |
| P3 | Revocations issued before last old process stopped | Rejected on every instance afterwards |

**G5 preconditions:** G3 shows measured load R-A cannot carry; owner-accepted `T > 0`; G1 passed; assigned owner; removal condition recorded (delete the cache when `db` capacity allows).

**G5 cells (16).** `c` is the revoke commit time. Fake monotonic clock and fake `db`; each of B1-B15 runs once on a deterministic schedule. B3 must fail if `started` is moved after the await.

| ID | Case | Expected | Traces |
| --- | --- | --- | --- |
| B1 | Warm, revoke, call at `c+T` | None | F-01 |
| B2 | Warm, revoke, call before entry expiry | Principal allowed (accepted delay) | F-01 |
| B3 | Stamp, read, commit, delayed write, call at `c+T` | None | F-02, F-10 |
| B4 | Fetch exceeds `T`, then second call | Second call reads `db` | F-10 |
| B5 | Repeated hits until expiry | Expiry unchanged; `db` read at expiry | F-01 |
| B6 | Wall clock stepped back | Lifetime unchanged | F-09 |
| B7 | Commit then raise, and then cancel; call at `c+T` | None | F-02 |
| B8 | Revoke via another instance; call at `c+T` | None | F-03 |
| B9 | Revoke out of band; call at `c+T` | None | F-03 |
| B10 | Token expires before entry would | None at expiry, or owner-recorded overrun at most `T` | F-04 |
| B11 | Disable or role change; call at `c+T` | Change visible | F-05 |
| B12 | Caller mutates returned user | Mutation absent on next hit | F-06 |
| B13 | Insert twice the declared cap of valid tokens | Size never exceeds cap | F-07 |
| B14 | Inspect keys and values, including after expiry | No raw token; expired entries removed within declared interval | F-08 |
| B15 | Valid token twice within `T` (control) | One `db` read | Rejects vacuous cache |
| B16 | Suspend target host past `T`, then call | `db` re-read, or owner records suspend as excluded | F-15 |

**Later hardening (non-blocking):** rate-limit unknown-token traffic upstream if W3 shows thin headroom (F-12).

### 4. Evidence, mechanisms and adjudications

**F-01.** `:15-16` only calls `db.revoke_token`; `:6-8` returns `entry["user"]` without consulting `db`. A token cached by this process before revocation is accepted until `expires`. Hits do not extend it.

**F-02.** `:9` separates the validity read from the unconditional write at `:12`. A reads valid and suspends; revoke completes, with or without eviction; A resumes and writes a fresh 3600 s entry. Needs the read ordered before the commit and returned after it. Pop-before-await can be refilled; pop-after-await is skipped on commit-then-raise or cancel. The "Medium" frequency figure was one worker's unmeasured estimate; treat frequency as unknown.

**Remediation Principle Check.**

| Option | First principles | SRP | DRY | Outcome |
| --- | --- | --- | --- | --- |
| R-A delete | Removes stored stale answer | `db` alone owns validity | One rule | Selected, gated |
| R-B bounded delay | Contains, does not eliminate | `db` authority; cache is timed copy | Duplicated, no coordination state | Fallback only |
| R-C revocation marker/generation | Compensates with more state | Cache gains revocation ownership | Second revocation state | Not selected |

R-B is debt-increasing containment. Structural alternative: R-A. Deferral only on measured load. Obligations: owner-accepted `T`, consistent read, load evidence. Owner: unassigned. Removal condition: `db` capacity allows.

| # | Challenge | Ruling | Effect |
| --- | --- | --- | --- |
| Q1 | Removal preconditions too narrow | Accepted | F-11 covers revoked, expired, current principal, consistent read |
| Q2 | "No later success" is unattainable for in-flight calls | Accepted | Criterion applies to calls starting after `revoke` returns; F-13 |
| Q3 | Marker fallback underspecified | Accepted | R-C not selected |
| Q4 | Fallback must name owning authority | Accepted | `db` check per hit negates cache; process-local leaves F-03 |
| Q5 | Pre-read timestamp bounds late write without guard | Accepted | Bounded-delay designs only |
| Q6 | Checks depend on delay decision | Accepted | Added commit-then-raise and second-instance cases |
| Q7 | "Up to 1 hour" not strict; restart conditional | Accepted | Containment reworded |
| Q8 | Caching identity only still skips validity | Accepted | That alternative rejected |
| Q9 | Unknown-token lookups are normal | Accepted | F-12 revised to load note |
| Q10 | Registry corrections | Accepted | Applied |
| Q11 | R-B `T` bound misses token expiry, versus bounds it | Revised | Bounded to `T` if `db` enforces; exact needs lifetime |
| Q12 | Remove `now=` | Revised | Only after caller search |

Q5's derivation was re-derived by the orchestrator and re-checked by Moebot: the read follows the stamp, and a commit the read missed follows the read, so the entry dies before commit + `T`.

**Changes to recommendation:** Curlytron withdrew the marker fallback in favor of R-B. A shorter TTL alone only shrinks the window.

### 5. Finding dispositions and coverage

| ID (aliases) | Parent / round | Adjudication | Disposition |
| --- | --- | --- | --- |
| F-01 (L-1, C1, M-1) | none / 1A | Accepted | Action planned |
| F-02 (L-2, C2, M-2) | none / 1A | Accepted | Action planned |
| F-03 (L-3, M-3, K1 revocation) | none / 1A | Revised: basis split, Observed per-process, Assumed paths | Action planned |
| F-04 (L-4, K2, M-4) | none / 1A | Accepted | Action planned |
| F-05 (L-5, M-5 snapshot, K1 account) | none / 1A | Accepted | Action planned |
| F-06 (L-6, M-5 mutation) | none / 1A | Accepted | Action planned |
| F-07 (L-7, K3, M-6) | none / 1A | Revised: `None` results not cached, so junk adds nothing | Action planned |
| F-08 (L-9, K4, M-7) | none / 1A | Revised: retained even after revocation or expiry | Action planned |
| F-09 (L-8, K6, M-8 clock) | none / 1A | Revised: choice Observed, step Assumed | Action planned |
| F-10 (M-8 timestamp) | none / 1A | Accepted | Action planned |
| F-11 (K5, L-1 residual) | none / 1A | Revised: widened; without revoked rejection, cold cache fails too | Unresolved (G1) |
| F-12 (M-9) | none / 1A | Revised: load note, not module defect | Deferred |
| F-13 (M-N1) | none / 1B | Accepted | Unresolved (Q-b) |
| F-14 (Moebot) | none / 1B | Pending | Unresolved (G3) |
| F-15 (L-10) | none / 3 | Pending; R-B only | Unresolved (B16) |
| F-16 (M-N2) | none / 3 | Accepted | Action planned |

Proposal aliases C3 (R-A) and N1 (R-B) are remediations, not findings.

**Coverage.** Inspected: all 16 supplied lines. Not available: callers, `db` implementation and schema, deployment, tests, runtime evidence. Not reviewed: transport, token generation and strength, logging, rate limiting. Checks executed: none. Code executed or changed: none.

### 6. Unresolved disagreements and remaining blind spots

- No unresolved persona disagreement on Q1 to Q10; Q11 and Q12 were settled by orchestrator ruling.
- Phase 3 material, including R-B details, F-15, F-16 and the optional SQL and locking ideas, was not cross-critiqued.
- Material unknowns: F-11, topology and revocation paths (Q-d), delay and in-flight requirements (Q-a, Q-b), demand and capacity (F-14).
- Model-family diversity is unrecorded.
