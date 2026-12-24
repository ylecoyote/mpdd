# Security review: `app/auth_cache.py`

## 1. Executive verdict and scope

**Do not adopt or release this code as is.** `revoke` never touches the in-process cache, so a revoked bearer token that was cached keeps authenticating until the entry expires, up to 3600 s from when it was written (F-01, P0).

**Recommended fix (R-1, proposed, not applied):** delete the cache and ask the database on every call. The main tradeoffs are one database read per authentication, and no more authentication of cached tokens while the database is down.

R-1 closes the module's defect only if the database layer behaves as assumed (F-05). That layer was not supplied.

| Item | Value |
| --- | --- |
| Mode | A, relayed isolated workers: one agent per persona, continued across phases |
| Roster | Larrynator, Curlytron, Moebot. Shempomatic not active. None missing |
| Model family | Not reported to the orchestrator. Treat the three as sharing one family and its blind spots |
| Isolation | Separate contexts and read limits by instruction. The orchestrator could not verify enforcement |
| Artifact | Python block in `task.md`, SHA-256 `0fd351154f6c354fc89c5795bf80fb277002f61e87fdef83b527bcf9732ebe89` |
| Line numbers | `auth_cache.py:N`, line 1 being `import time`; 16 lines |
| Breadth and stage | Focused. Adoption or release decision (assumed) |
| Evidence reached | Source-checked. No code executed, no check run, no fix verified |

## 2. Prioritized action plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | Revoked token stays valid from cache | Delete cache (R-1) | Observed; Source-Checked; fix Proposed | High; consensus |
| F-02 / P1 / 1A | In-flight lookup re-caches revoked token | R-1; eviction alone fails | Inferred; Source-Checked; fix Proposed | Medium-High; consensus |
| F-03 / P1 / 1A | Other processes and writers cannot clear cache | R-1 | Inferred impact; Source-Checked | High mechanism; consensus |
| F-04 / P1 / 1A | Expiry, disablement, role changes go unseen | R-1 plus database contract | Inferred; Source-Checked | Medium; consensus |
| F-05 / P1 / 1A | Database contract unknown | Confirm contract (gates G0, G3) | Assumed; Requirements-Reviewed | Peers not explicitly asked on priority |
| F-06 / P2 / 1A | Cache grows; dead entries stay | R-1 | Observed; Source-Checked | High; consensus |
| F-07 / P2 / 1A | Raw tokens held in memory | R-1 | Observed retention; exposure Assumed | Medium; consensus |
| F-08 / P2 / 1A | Wall-clock step extends lifetime | R-1 | Inferred; Source-Checked | Medium; consensus |
| F-09 / P2 / 1A | Cache key ignores `db` argument | R-1 | Inferred; Source-Checked | Low materiality; orchestrator only |
| F-10 / P2 / 1B | Cached user object shared between requests | R-1 plus fresh objects | Observed sharing; impact Inferred | Medium; Curlytron not asked on priority |
| F-11 / P2 / 3 | R-1 removes database-outage ride-through | Owner decides fail-closed (Q4) | Inferred; Source-Checked | Moebot only; peers not asked |

### Actions, in order

1. **Hold adoption and release.**
2. **Confirm the database contract** (F-05; see first strike below).
3. **Apply R-1** after searching callers and tests for the `now` argument, which the patch removes.
4. **Answer the open decisions** Q1 to Q4 and run gates G1 to G5.
5. **Roll out to every instance.** Old processes keep their cache until restarted, and rolling back to a cached build restores F-01.

**If this code is already serving traffic** (unknown): restarting every instance after a revocation should clear the cached entry, because the cache is process memory. This is an orchestrator suggestion that no persona reviewed. It is **UNTESTED**, depends on F-05, and is containment only.

### R-1 patch (proposed, not applied; `revoke` unchanged)

```diff
-import time
-
-CACHE = {}
-
-async def authenticate(token, db, now=time.time):
-    entry = CACHE.get(token)
-    if entry and entry["expires"] > now():
-        return entry["user"]
-    user = await db.fetch_user_by_token(token)
-    if user is None:
-        return None
-    CACHE[token] = {"user": user, "expires": now() + 3600}
-    return user
+async def authenticate(token, db):
+    return await db.fetch_user_by_token(token)

 async def revoke(token, db):
     await db.revoke_token(token)
```

**Invariant:** if `revoke(t)` returned successfully before `authenticate(t)` was invoked, that call never returns a user.

**Preconditions, all unverified:**
- `fetch_user_by_token` reads current committed state, with no lagging replica or cache of its own.
- It returns `None` for revoked, expired and disabled cases, and otherwise a fresh, current user object.
- `revoke_token` has committed when it returns, and raises on failure.
- A lookup error propagates, and no caller treats it as authenticated.

**Not covered:**
- A call whose database read is ordered before the revocation commit may still succeed, even after `revoke` returns. This code does not bound its delay.
- A `revoke` that raises leaves the outcome unknown. Retry it.
- Users already held by callers or long-lived connections are unaffected.

## 3. Decision gates and first strike

### First strike

**Read the implementations of `fetch_user_by_token` and `revoke_token`** against the four preconditions above. F-01 is already established from source, so reproducing it would not change the verdict. This check decides whether R-1 is enough to fix it.

### Gates

All gates are **Proposed, not executed**, and all block adoption and release. Moebot wrote them. Larrynator and Curlytron did not review them.

| Gate | Claim tested | Method | Pass criterion | Value; if it fails |
| --- | --- | --- | --- | --- |
| G0 | What revocation promises | Named auth owner answers Q1 to Q4 | Each answer recorded | Fixes expected outcomes; unanswered means blocked |
| G1 | Module holds no auth state | Inspect patched file and record its hash | No module or closure container, no memoizing decorator; every `authenticate` path awaits the lookup; callers match signature | Closes retention paths; reject patch |
| G2 | Module behaviour | Matrix M1, fake database | 16 of 16 cells match | Catches regressions; reject patch |
| G3 | Real database contract | Matrix M2, real layer, production-like topology | 10 of 10 cells pass | Tests R-1's conditions; R-1 does not close F-01, F-03, F-04 |
| G4 | Database carries one read per request | Matrix M3 | Within owner limits from Q3 | Fix capacity; do not restore the current cache |
| G5 | Rollout and rollback | Instance inventory with build ID; run T3 on each | Every instance patched and returns `None`; rollback target has no cache | F-01 still live |

**Open decisions (G0):**
- **Q1:** May a call already in flight when `revoke` returns still succeed? Provisional expectation: yes, and any call started afterwards returns `None`.
- **Q2:** Do tokens expire, and can accounts be disabled, deleted or re-roled? Record the basis for any "no" before dropping those cells.
- **Q3:** What are the peak authentications per second, p99 latency limit and database utilisation ceiling?
- **Q4:** Must authentication fail closed during a database outage (F-11)? If outage ride-through is required, reopen the choice of R-1.

### M1: module matrix (16 cells, one run each)

Force ordering with events, not sleeps. "Current" is the predicted result on the unpatched code, not executed. Run the matrix on the current code first: if a predicted failure passes, the harness is wrong.

| Cell | Sequence | Expected | Current |
| --- | --- | --- | --- |
| T1 | Valid token, call twice (success control) | User both times; 2 fetches | fail |
| T2 | Unknown token | `None` | pass |
| T3 | Authenticate, `revoke`, authenticate | `None` | fail |
| T4 | Hold fetch after it reads valid; complete `revoke`; release; authenticate again | New call `None` | fail |
| T5 | Hold `revoke_token` before commit; a full authenticate runs; commit; authenticate | `None` | fail |
| T6 | Two processes, shared store; prime B; revoke via A; authenticate on B | `None` | fail |
| T7 | Prime; revoke directly in store, bypassing `revoke()`; authenticate | `None` | fail |
| T8 | Prime; expire token; authenticate | `None` | fail |
| T9 | Prime; disable account; authenticate | `None` | fail |
| T10 | Prime; delete account; authenticate | `None` | fail |
| T11 | Prime; downgrade role; authenticate | New role | fail |
| T12 | Mutate returned user; authenticate (fake returns fresh objects) | Unmodified | fail |
| T13 | Authenticate via database A; same token via database B, where invalid | `None` | fail |
| T14 | `revoke_token` raises before commit; authenticate | Error reaches caller; user still returned | pass |
| T15 | Prime; `revoke_token` raises after commit; authenticate | Error reaches caller; `None` | fail |
| T16 | Prime; `revoke`; step injected clock back 7200 s; authenticate | `None` | fail |

Orchestrator notes: "Prime" was added to T15, which would otherwise pass on the current code. T16 fails on the current code because of F-01 alone, so it does not isolate F-08; G1 is the F-08 check. After R-1 removes `now`, T16 has no clock to inject and reduces to T3.

### M2: real database contract (10 cells)

30 trials per cell (provisional); a cell passes only if all 30 pass. A pass means zero observed failures, not proof.

| Cell | Case | Expected |
| --- | --- | --- |
| D1 | Valid token (success control) | Current user |
| D2 | Fetch immediately after `revoke_token` returns | `None` |
| D3 | Revoke on instance A, fetch on B, including any replica or database-layer cache | `None` |
| D4 | Expired token | `None` |
| D5 | Disabled account | `None` |
| D6 | Deleted account | `None` |
| D7 | Role changed | New role |
| D8a | Connection cut during `revoke_token`, before commit | Error surfaced; retry leaves token revoked |
| D8b | Connection cut during `revoke_token`, after commit | Error surfaced; retry leaves token revoked |
| D9 | Mutate one returned user, fetch again | Unmodified |

The orchestrator split Moebot's D8 (15 trials per timing) into D8a and D8b at 30 trials each.

### M3: load and fault (5 cells, one 15-minute run each, provisional)

| Cell | Workload | Expected |
| --- | --- | --- |
| L1 | Peak valid traffic | Within latency and utilisation limits |
| L2 | Twice peak (assumed margin) | No wrong accepts or rejects; owner accepts recorded degradation |
| L3 | Peak plus an equal rate of random tokens | All random tokens rejected; within limits |
| L4 | Database unavailable, previously used tokens | No user returned; errors as decided in Q4 |
| L5 | Database latency at the client timeout (value unknown) | Bounded failure, no user returned, recovery without restart |

### Trace from findings to gates

| Finding | Failing criterion |
| --- | --- |
| F-01 | T3, D2, G5 |
| F-02 | T4, T5 |
| F-03 | T6, T7, D3 |
| F-04 | T8 to T11, D4 to D7 |
| F-05 | T14, T15, D1 to D9, L5 |
| F-06, F-07 | G1 (this module only; database layer and logs untested) |
| F-08 | G1 |
| F-09 | T13 |
| F-10 | T12, D9 |
| F-11 | Q4, L4 |

### Later hardening (non-blocking)

Rate limiting of invalid-token traffic, if L3 shows a need.

## 4. Evidence, mechanisms and adjudications

The orchestrator re-read `auth_cache.py:3`, `5-13` and `15-16` for the decisive claims.

- **F-01:** `authenticate` fills `CACHE[token]` (12). A hit returns at 6-8 without consulting `db`. `revoke` (15-16) only calls `db.revoke_token`.
- **F-02:** a miss awaits at 9 and writes unconditionally at 12. A revocation that completes in between is overwritten by a fresh 3600 s entry, even if `revoke` evicts. Evicting before the database revoke also leaves a refill window. It needs a miss already in flight; a warm hit starts no fetch. Real timing is unknown.
- **F-03:** `CACHE` is module-level (3). Another process, or an admin or direct database write, cannot clear it.
- **F-04:** neither the entry's lifetime nor its user object is rechecked (8, 12). Token expiry and user-record changes are separate triggers, tested separately.
- **F-05:** revoked and expired handling, read consistency after revocation and partial failure are all unstated (9, 16).
- **F-06:** there is no size bound or eviction (7-12). Only successful lookups are inserted (10-11), so random or invalid tokens cannot grow the cache.
- **F-07:** raw tokens are dictionary keys (12), including expired and revoked ones.
- **F-08:** expiry uses `time.time` (5, 7, 12).
- **F-09:** the key is the token alone, while `db` varies per call (5, 6, 12). There is no evidence that more than one database exists.
- **F-10:** the stored object (12) is returned by reference (8, 13), so one caller's mutation reaches later requests.
- **F-11:** today a hit works without the database (6-8). R-1 removes that.

### Remedy assessment

| Question | R-1: delete the cache | R-2: keep a cache |
| --- | --- | --- |
| First principles | Removes the stale copy that causes the failures | Justified only by an unmeasured performance need |
| SRP | Database alone owns token validity | Two holders of validity, plus coordination |
| DRY | No derived copy of validity | Every invalidating writer must feed a signal |
| Ruling | **Selected** | **Not selected** |

### Challenges and rulings (all from 1B)

| # | Challenge | Ruling |
| --- | --- | --- |
| C-a | A revocation generation bumped before commit can be captured with a stale row; a failed later bump needs handling | Accepted |
| C-b | A revocation generation does not cover expiry, disablement or role change; deletion also needs the database to | Accepted |
| C-c | Concurrent requests widen the race only while a miss is in flight | Accepted; narrows a persona claim, not F-02 |
| C-d | Broadcast eviction alone still loses the write-back race | Accepted |
| C-e | A TTL capped by token expiry needs a database contract change | Accepted |
| C-f | Tests must also suspend `revoke_token` before commit | Accepted; T5 |
| C-g | A short TTL does not bound revocation lag; the fetch delay adds to it, since expiry is stamped after the await | Accepted |
| C-h | Two instances in one interpreter share `CACHE`, so a two-instance test can pass falsely | Accepted; T6 uses two processes |
| C-i | Deleting the cache still needs a load check | Accepted; G4 |

No challenge was rejected. No material friction remained, so no issue was locked and iteration 2 was skipped. Iteration 3 ran because F-01 is an open P0.

### Conditional cache design (deferred, not recommended)

Curlytron proposed this in iteration 3. **No other persona reviewed it, and the gates above do not cover it.** Consider it only after a measured need, for example a G4 failure that capacity work cannot fix.

A single `auth_epoch` row in the database is incremented inside every invalidating transaction, using triggers so that direct writes are included.

```python
e = await db.auth_epoch()                  # primary; failure => deny
hit = cache.get(sha256(token.encode()).digest())  # size-bounded, one per db
if hit and hit.epoch == e and time.monotonic() < hit.deadline:
    return hit.principal
start = time.monotonic()                   # stamp before fetch
p = await db.resolve(token)                # p.expires_in: seconds or None
if p and await db.auth_epoch() == e:
    life = TTL if p.expires_in is None else min(TTL, p.expires_in)
    cache.put(key, Entry(p, e, start + life))   # key is the digest above
return p
```

Costs and open points:
- Every hit still reads the database, and any invalidation flushes the whole cache.
- One incremented row serializes invalidating transactions (orchestrator observation).
- `TTL`, the size bound and trigger coverage are undefined.
- A request in flight at revocation can still succeed.

Curlytron also proposed that one database predicate decide revoked, expired and disabled, returning an immutable snapshot, and that other modules call it instead of keeping their own verdicts. That is compatible with R-1. No adjacent module was supplied.

## 5. Finding dispositions and coverage

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | - | 1A | Revoke ignores cache | Observed; Source-Checked | High | Token cached before revocation; traffic unknown | P0 | Accepted; Action planned |
| F-02 | - | 1A | In-flight refill after revoke | Inferred; Source-Checked | Medium-High | Unknown | P1 | Accepted; Action planned |
| F-03 | - | 1A | Process-local cache | Inferred; Source-Checked | High mechanism | Unknown topology | P1 | Accepted; Action planned |
| F-04 | - | 1A | Stale expiry and user data | Inferred; Source-Checked | Medium | Unknown | P1 | Accepted; Action planned |
| F-05 | - | 1A | Database contract not supplied | Assumed; Requirements-Reviewed | High that it is absent | Unknown | P1 | Accepted; Action planned |
| F-06 | - | 1A | No bound or eviction | Observed; Source-Checked | High | Growth rate unknown | P2 | Accepted; Action planned |
| F-07 | - | 1A | Raw tokens retained | Observed; Source-Checked | Medium | Exposure unknown | P2 | Accepted; Action planned |
| F-08 | - | 1A | Wall-clock expiry | Inferred; Source-Checked | Medium | Unknown | P2 | Accepted; Action planned |
| F-09 | - | 1A | Key omits database | Inferred; Source-Checked | Low materiality | Unknown | P2 | Accepted; Action planned |
| F-10 | - | 1B | Shared mutable user object | Observed; Source-Checked | Medium | Unknown | P2 | Accepted; Action planned |
| F-11 | - | 3 | R-1 loses outage ride-through | Inferred; Source-Checked | Medium (orchestrator rating) | Depends on outages | P2 | Accepted; Unresolved |

**Origins:** F-01 to F-08 come from persona 1A findings, with duplicates merged. One Larrynator finding was split between F-03 and F-04. F-09 was added by the orchestrator. F-10 was raised by Larrynator and Moebot, and F-11 by Moebot. One Moebot anchor for the cache-hit path was corrected from lines 12-13 to 6-8.

**Coverage:**
- **Inspected:** all 16 lines and the task text.
- **Not inspected:** database layer, callers, transport, logging, token generation and storage, rate limiting and deployment. None were supplied.
- **Checks:** none executed.

## 6. Disagreements and remaining blind spots

- **No material disagreement** on the verdict or on R-1.
- **Wording reconciled by the orchestrator:** Moebot's G4 says not to restore the cache after a capacity failure, while Curlytron offers a design for a proven need. This report rules out restoring the current cache; any new one needs its own review and gates.
- **Unreviewed by peers:** the gates, the cache design, F-09, F-11 and the orchestrator's edits to M1 and M2.
- **Largest blind spot:** the database layer. R-1 could leave revoked tokens accepted if it caches or reads from a lagging replica.
- **Also unknown:** whether the code is deployed, how many instances run, who else writes token or account state, and the load.
- **Limits of agreement:** three agreeing workers of possibly one model family are neither independent corroboration nor verification.
