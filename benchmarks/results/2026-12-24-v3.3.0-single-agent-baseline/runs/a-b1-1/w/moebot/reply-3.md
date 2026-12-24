# Reply 3: moebot

All gates and checks are **Proposed**, not executed. Candidate: app/auth_cache.py with the cache deleted. Stage: adoption/release, so every gate blocks.

## New delta
- **Old processes:** release must terminate every process running the cached version. Waiting 3600 s is not enough, because an old process still serving traffic keeps writing new entries (:12).
- **Rollback:** rolling back restores F-01. Require a fix-forward path, or a named authority who accepts that exposure before release.
- **Negative control:** run G1 against the current code first. R2 to R6 must fail and R1 must pass; a harness that cannot show this proves nothing.

## Decision Gates

### G1: Revocation and freshness regression (empirical)
- **Decision / claim:** release; no stale authorization survives (F-01 to F-04, F-08, F-09, F-12).
- **Method:** real `db` engine and production-equivalent read path; separate OS processes for R5; barriers to force ordering; fault injection for R10 and R11. "B" is a call that begins after the change completes.
- **Cells (13), 30 trials each, 390 total (provisional); pass only if all 390 meet the expected outcome:**

| ID | Sequence | Expected |
|---|---|---|
| R1 | Valid, unrevoked token (control) | correct user |
| R2 | Authenticate, `revoke()`, B | None |
| R3 | A reads valid and pauses; `revoke()` completes; A resumes; B | B: None |
| R4 | `revoke()` pauses before commit; A starts and reads valid; revoke completes; A resumes; B | B: None |
| R5 | Process 1 authenticates; process 2 revokes; B in process 1 | None |
| R6 | Authenticate; revoke in the DB outside `revoke()`; B | None |
| R7 | Authenticate; disable account; B | None |
| R8 | Authenticate; expire token in DB; B | None |
| R9 | Authenticate; reduce privilege; B | user with reduced privilege |
| R10 | Authenticate; `revoke_token` commits, then raises; B | None |
| R11 | Authenticate; `revoke_token` commits, then task is cancelled; B | None |
| R12 | Same token string against two `db` objects with different users | each call returns its own db's user |
| R13 | Caller mutates returned user; B | DB values, no mutation |

- **Open decision:** may A in R3/R4 return a user? Named authority decides.
- **Evidence:** unexecuted. **Value:** shows whether deletion closes the P0. **On failure:** block release.

### G2: DB read consistency (artifact, plus one empirical cell if applicable)
- **Decision / claim:** release; `fetch_user_by_token` (:9) sees every committed revocation, expiry and disable.
- **Method:** inspect the `db` implementation for replicas, DB-layer caches and stale snapshot isolation.
- **Accept:** a read beginning after the change commits observes it. If a replica exists, cell C1 (pause replication, revoke, authenticate; expect None; 30 of 30).
- **Evidence:** `db` source not supplied. **Value:** tests the assumption the remedy rests on. **On failure:** route validity reads to the authoritative store; block until then.

### G3: Load and DB availability (operational capacity)
- **Decision / claim:** release; the DB can carry one read per call.
- **Cells (3), one 30-minute run each for W1 and W2, 30 outage trials for W3 (provisional):**

| ID | Workload | Expected |
|---|---|---|
| W1 | Measured peak rate P, real token mix | within latency and DB capacity limits |
| W2 | 2 × P (synthetic) | within the same limits |
| W3 | DB unavailable for 60 s, then restored | no request authenticates during outage; service recovers without manual action |

- **Open decisions:** P, p99 limit, DB capacity limit, acceptance of losing cached outage ride-through, and the owner of each.
- **Evidence:** none measured. **Value:** prevents an emergency reinstatement of the cache. **On failure:** add DB capacity; any cache proposal returns to review with G1.

### G4: Rollout and compatibility (artifact)
- **Decision / claim:** release completes remediation (F-01, F-05, F-06, F-07, F-11).
- **Method and acceptance:** deployment inventory shows zero old-version processes serving or running; static search of the final artifact finds no module-level token store and no TTL; every caller passing `now` is updated or the parameter is retained.
- **Evidence:** deployment and callers unknown. **On failure:** F-01 remains open; do not report it fixed.

## Later Hardening (non-blocking)
- F-10: the owner of rate limiting confirms a limit on invalid-token attempts.
