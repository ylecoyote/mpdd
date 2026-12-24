# Authorization cache security review: `app/auth_cache.py`

# Part 1: Decision brief

## Recommendation

**Do not release or adopt this code as it is.** Remove the cache so that every authentication asks the database, and release that change only after the checks below pass, including confirmation that the database itself rejects revoked tokens.

## Why

1. **Revoking a token does not stop it working.** `revoke` tells the database but leaves the cached entry in place, and a cached entry is returned without asking the database. A token used before it was revoked keeps authenticating, in that process, for up to 3600 seconds (one hour) after the entry was written. This includes a stolen token.
2. **The obvious one-line fix is not enough.** Removing the entry inside `revoke` leaves a gap. A lookup already waiting on the database can finish after the revocation and write the token back for another full hour. Removing the entry before calling the database has the same problem. The code allows this ordering, but whether it happens in practice depends on database behaviour we have not seen.
3. **A removal inside one process cannot reach the others.** The cache is private to each process. Revocations handled elsewhere, or made directly in the database, would not clear it.
4. **The cache also hides other changes.** For up to an hour it can keep serving a user whose token has expired, or whose account was disabled, deleted or given a different role. This depends on how the database and the callers behave, which is unknown.

Removing the cache takes away the stored copy that causes all four. The cost is one database read for every authentication. Nothing supplied shows the cache is needed for performance, and nothing shows the database can carry the extra reads.

## What to do

The change is proposed. It has not been applied or run.

```python
async def authenticate(token, db):
    return await db.fetch_user_by_token(token)

async def revoke(token, db):
    await db.revoke_token(token)
```

Steps 1 to 6 all block release.

1. **Start here: have the person who owns authentication answer four questions.**
   - May a request already in progress when revocation completes still succeed? The working assumption is yes, and every request started afterwards is rejected.
   - Do tokens expire? Can accounts be disabled, deleted or given a new role? Record the basis for any "no".
   - What are the peak authentications per second, the limit on 99th-percentile response time, and the ceiling on database utilisation?
   - Must authentication refuse everyone while the database is down? Today a recently used token still works during an outage. Without the cache it will not.
2. **Apply the change.** First search callers and tests for the `now` argument, which the change removes. Then inspect the final file: it must hold no cached authentication state, and every call must ask the database.
3. **Test the module with a fake database.** Cover revocation in every ordering, two separate processes, expiry and account changes. Run the tests against the current code first to show that they can fail.
4. **Test the real database layer.** After `revoke_token` returns, it must be committed, and lookups on every instance must reject the token. Revoked, expired, disabled and deleted cases must return nothing, user data must be current, and a failed revocation must raise an error. A lagging replica or a cache inside the database layer would bring the problem back.
5. **Load test** against the limits from step 1. If the database cannot carry the load, add capacity. Do not restore the current cache.
6. **Roll out to every instance.** Old processes keep their cache until restarted. Check each running instance, and make sure the version you would roll back to has no cache.

**If the current code is already live and a token must be revoked now:** after `revoke_token` returns successfully, restart every process that serves authentication. This should clear the cached copies. It is **untested**, was not examined by the reviewers, and works only if the database rejects the revoked token. To check it on one instance: authenticate, revoke, restart, and authenticate again. The last call must be rejected.

One lower-priority item, limiting floods of invalid tokens, can wait and matters only if the load test shows a need.

## What would change this

- **A measured need for a cache.** That would call for a new design with its own review and tests. Adding a removal call to the current code would still not be acceptable. A shorter lifetime alone does not cap the delay, because the timer starts only after the database replies.
- **The database layer failing step 4.** Removing the cache would then not fix the problem, and the database layer would need correcting too.
- **An owner requiring logins to survive database outages.** That requirement conflicts with the proposed change and would need a separate design.
- **An authorized owner accepting a stated revocation delay.** That could change the release decision. No such acceptance is on record.

## How far to trust it

The 16 lines of the module were **read, not run**. The database layer, callers, deployment, logging and token handling were not supplied and were not examined. The main fault follows directly from the code. How often it can be triggered in production is unknown. The reviewers agreed on not releasing and on removing the cache, but agreement is not testing. The tests above are proposals, and the proposed change is unverified.

The supporting detail is in the review record below.

---

# Part 2: Review record

## 1. Verdict and scope

- **Verdict:** Block adoption and release (F-01, P0). Select R-1 (delete the cache). Proposed, not applied.
- **Mode:** A, relayed isolated workers. The main session created one agent per persona and passed files only.
- **Personas:** Larrynator, Curlytron, Moebot. All contributions for 1A, 1B and 3 were received with no retries. Shempomatic was not active (focused bug review).
- **Model-family mix:** not recorded. No independence across model families is claimed.
- **Artifact:** the Python block for `app/auth_cache.py` in `task.md`, SHA-256 `0fd351154f6c354fc89c5795bf80fb277002f61e87fdef83b527bcf9732ebe89`.
- **Anchoring and stage:** Artifact Mode; adoption/release of the code as is (assumed stage).
- **Breadth:** focused, not exhaustive.
- **Achieved scope:** Source-Checked for code anchors. `auth_cache.py:3, 5-13, 15-16` were re-read at adjudication. Nothing was reproduced or verified.
- **Phases:** 1A, 1B, adjudication, 3 and synthesis. 1C not applicable. Phase 2 skipped (No Material Friction, zero locked issues). Phase 3 ran because F-01 is a remaining P0.

## 2. Prioritized action plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | Cache hit ignores revocation for entry lifetime | R-1 | Observed; Source-Checked; fix Proposed | High; consensus |
| F-02 / P1 / 1A | In-flight fill rewrites entry after revocation | R-1; eviction alone insufficient | Inferred; Source-Checked; fix Proposed | Medium-High; no dissent |
| F-03 / P1 / 1A | Process-local cache misses remote or direct revocation | R-1; G3 | Observed locality, inferred impact; Source-Checked | High mechanism; no dissent |
| F-04 / P1 / 1A | Expiry, disablement, deletion, role changes stay hidden | R-1 plus db contract | Inferred; Source-Checked | Medium; no dissent |
| F-05 / P1 / 1A | Database contracts not supplied | Confirm preconditions; G3 | Assumed; Requirements-Reviewed | High they are absent |
| F-06 / P2 / 1A | No size bound; dead entries stay | R-1 | Observed; Source-Checked | High; no dissent |
| F-07 / P2 / 1A | Raw tokens retained as dictionary keys | R-1 | Observed retention, assumed exposure; Source-Checked | Medium; no dissent |
| F-08 / P2 / 1A | Backward wall-clock step extends acceptance | R-1 | Inferred; Source-Checked | Medium; no dissent |
| F-09 / P2 / 1A | Cache key omits `db` argument | R-1 | Inferred; Source-Checked | Low materiality; orchestrator-raised |
| F-10 / P2 / 1B | Cached user object shared by reference | R-1; db returns fresh objects | Observed sharing, inferred impact; Source-Checked | Medium; no dissent |
| F-11 / P2 / 3 | R-1 removes outage ride-through for warm tokens | Owner decides Q4 | Inferred; Source-Checked | Moebot only; peers not asked |

"No dissent" means no recorded challenge to the finding's mechanism. It is not a claim that every persona was asked about every later wording.

### R-1: delete the cache (selected; Proposed)

`revoke` is unchanged.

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
```

Removing `now` changes the signature. Callers were not supplied, so search them first; keeping the parameter unused is the alternative.

**Invariant:** if `revoke(t)` returned successfully before `authenticate(t)` was invoked, that call never returns a user.

**Preconditions (all unverified):**

- (a) `fetch_user_by_token` reads current committed state, with no lagging replica or own cache. It returns `None` for revoked, expired or disabled cases, and otherwise a fresh, current user object.
- (b) `revoke_token` has committed when it returns, and raises on failure.
- (c) A lookup error propagates, and no caller treats it as authenticated.

**Boundary:** a call whose database read is ordered before the revocation commit may still return the user, even after `revoke` has returned. This code does not bound that delay. A raised `revoke` leaves the outcome unknown. Users already held by callers or long-lived connections are outside the guarantee.

**Contract shape suggested in Phase 3 (Proposed):** one database predicate alone decides revoked, expired and disabled, and returns a fresh immutable snapshot. If `revoke_token` raises, the caller retries an idempotent operation. `authenticate` denies on any error, and adjacent modules use the same predicate rather than keeping their own verdicts.

### R-2: keep a cache (not selected)

Admissible only with a measured performance need, and then only with these requirements:

| Ref | Requirement |
| --- | --- |
| C-a | Bump any revocation generation after the database commit; define the failure rule for a failed bump. |
| C-b | The database must also reject expired and disabled cases and return current data. |
| C-c | Scope note: concurrent requests widen the race only while a miss is already in flight. |
| C-d | Broadcast eviction needs fill-time and hit-time freshness checks. |
| C-e | A lifetime capped by token expiry needs a changed database contract. |

The record also requires: bounded size, a monotonic clock, hashed keys, a stated maximum revocation lag from its owner, and expiry stamped before the fetch or a fenced fill.

**Materially revised R-2 (Curlytron, Phase 3): epoch cache.** A single database epoch row is incremented by triggers inside every invalidating transaction. Each hit reads the epoch; entries are keyed by token digest, size-bounded, per database, and timed with a monotonic clock from before the fetch. Any invalidation flushes everything. **Ruling: not selected, deferred.** It was not peer-reviewed and the gates below do not cover it. Added by the orchestrator, unreviewed: a single epoch row is a hot row that serializes invalidating writers.

## 3. Decision Gates and first strike

All gates are **Proposed, not executed**, and all block adoption and release. Moebot authored G0-G5 and the matrices; no peer reviewed them. The orchestrator's edits to M1 and M2 and the interim containment were reviewed by no persona.

**First strike:** answer G0. It fixes the expected results of the other gates and decides whether R-1's outage behaviour and load are acceptable. The cheapest code evidence after that is T3 on the current code, which is predicted to fail and would demonstrate F-01.

| Gate | Claim tested | Method | Pass criterion | On failure |
| --- | --- | --- | --- | --- |
| G0 (requirement) | What revocation promises | Named authentication owner answers Q1-Q4 | Every answer recorded | Stays blocked |
| G1 (static) | Module holds no authentication state | Inspect final file; record its hash | See below | Reject patch |
| G2 (empirical) | Module behaviour | Matrix M1, fake database | 16/16 cells match | Reject patch |
| G3 (empirical) | Real database contract | Matrix M2, real layer, production-like topology | 10/10 cells pass | R-1 does not close F-01/F-03/F-04 |
| G4 (capacity) | Database carries one read per request | Matrix M3 | Within Q3 owner limits | Fix capacity; keep current cache out |
| G5 (rollout) | Every instance fixed | Instance inventory with build ID; T3 per instance | All patched, all return `None`; rollback target cache-free | F-01 still live |

**G1 criterion:** no module or closure container, no memoizing decorator, every `authenticate` path awaits `fetch_user_by_token`, and callers are compatible with the signature.

**G0 questions:**

- **Q1:** May a call already in flight when `revoke` returns still succeed? Provisional oracle: yes; any call started afterwards returns `None`.
- **Q2:** Do tokens expire, and can accounts be disabled, deleted or re-roled? Record the basis for a "no" before dropping those cells.
- **Q3:** Peak authentications per second, p99 latency limit, database utilisation ceiling.
- **Q4:** Must authentication fail closed during a database outage (F-11)?

A short-TTL or load figure in R-2 does not answer these gates. Reopening any cache design needs a measured need and new cells for C-a to C-e, including a failed post-commit generation bump.

### M1: module matrix (16 cells)

One run per cell. Force ordering with events, not sleeps. "Current" is the predicted result on the current code, not executed. Run the current code first: every cell predicted to fail must fail, or the harness is wrong.

| Cell | Sequence | Expected | Current |
| --- | --- | --- | --- |
| T1 | Valid token, call twice | User both times; two fetches | fail |
| T2 | Unknown token | `None` | pass |
| T3 | Authenticate, `revoke`, authenticate | `None` | fail |
| T4 | Hold fetch after valid read; revoke; release; authenticate again | New call `None` | fail |
| T5 | Hold `revoke_token` pre-commit; full authenticate fills; commit; authenticate | `None` | fail |
| T6 | Two processes, shared store; prime B; revoke via A; B | `None` | fail |
| T7 | Prime; revoke in store, bypassing `revoke()`; authenticate | `None` | fail |
| T8 | Prime; expire token; authenticate | `None` | fail |
| T9 | Prime; disable account; authenticate | `None` | fail |
| T10 | Prime; delete account; authenticate | `None` | fail |
| T11 | Prime; downgrade role; authenticate | New role | fail |
| T12 | Mutate returned user; authenticate; fake returns fresh objects | Unmodified | fail |
| T13 | Authenticate via database A; same token via B, invalid there | `None` | fail |
| T14 | `revoke_token` raises before commit; authenticate | Error reaches caller; user returned | pass |
| T15 | Prime; `revoke_token` raises after commit; authenticate | Error reaches caller; `None` | fail |
| T16 | Prime; revoke; step injected clock back 7200 s; authenticate | `None` | fail |

"Prime" means authenticate once so an entry exists. It was added to T15, which otherwise passed on current code. T16 does not isolate F-08; G1 also covers it. T6 needs separate processes or separately loaded module copies, because instances in one interpreter share `CACHE`.

### M2: real database contract (10 cells)

30 trials per cell (Provisional); pass only if all 30 pass. Report zero observed failures, not proof.

| Cell | Case | Expected |
| --- | --- | --- |
| D1 | Valid token (success control) | Current user |
| D2 | Fetch immediately after `revoke_token` returns | `None` |
| D3 | Revoke on instance A, fetch on B, including replicas and database-layer caches | `None` |
| D4 | Expired token | `None` |
| D5 | Disabled account | `None` |
| D6 | Deleted account | `None` |
| D7 | Role changed | New role |
| D8a | Connection cut during `revoke_token`, before commit | Error surfaced, never success; retry leaves token revoked |
| D8b | Connection cut during `revoke_token`, after commit | Error surfaced, never success; retry leaves token revoked |
| D9 | Mutate one returned user, fetch again | Unmodified |

### M3: load and fault (5 cells)

One 15-minute run per cell (Provisional).

| Cell | Workload | Expected |
| --- | --- | --- |
| L1 | Peak valid traffic | Within latency and utilisation limits |
| L2 | Twice peak (Assumed margin) | No wrong accepts or rejects; owner accepts recorded degradation |
| L3 | Peak plus equal rate of random tokens | All random rejected; within limits |
| L4 | Database unavailable, warm tokens | No users returned; errors per Q4 |
| L5 | Database latency at client timeout (value unknown) | Bounded failure, no user, recovery without restart |

### Finding trace

| Finding | Failing criterion |
| --- | --- |
| F-01 | T3, D2, G5 |
| F-02 | T4, T5 |
| F-03 | T6, T7, D3 |
| F-04 | T8-T11, D4-D7 |
| F-05 | T14, T15, D1-D9, L5 |
| F-06, F-07 | G1 (this module only; database layer and logs untested) |
| F-08 | T16, G1 |
| F-09 | T13 |
| F-10 | T12, D9 |
| F-11 | Q4, L4 |

### Interim containment (UNTESTED)

If the current code is live: after `revoke_token` returns successfully, restart every process serving authentication. It depends on precondition (a) and on reaching every instance. Falsifying check: prime, revoke, restart, authenticate; expect `None`. It is not a remediation and closes no gate.

### Later Hardening (non-blocking)

Rate limiting of invalid-token traffic, if L3 shows a need.

## 4. Evidence, mechanisms and adjudications

- **F-01.** `revoke` (15-16) calls only `db.revoke_token` and never touches `CACHE`. A hit (6-8) skips the database. An actor holding a token cached before revocation keeps authenticating until the 3600 s lifetime set at 12 ends.
- **F-02.** A miss suspends at 9. `revoke` completes, even with eviction added. The miss resumes and writes a fresh entry at 12. Evicting before `db.revoke_token` also fails, since a miss during that await can refill before commit. Needs a database read ordered before the commit that returns after it.
- **F-03.** `CACHE` (3) is module-level. Other processes, and revocations not routed through `revoke()`, cannot clear it. Topology and other writers are unknown.
- **F-04.** Validity and the user object (8, 12) are served for up to 3600 s regardless of token expiry, account disablement or deletion, or role change. Depends on database semantics and on what callers read from the user.
- **F-05.** The contracts of `fetch_user_by_token` (9) and `revoke_token` (16) are not supplied: revoked and expired handling, read consistency after revoke, partial failure.
- **F-06.** No bound or eviction (7-12). Only successful lookups are inserted (10-11), so invalid or random tokens cannot grow `CACHE`.
- **F-07.** Raw bearer tokens remain as keys (12), including expired and revoked ones. Exposure through dumps or debug output is assumed.
- **F-08.** Expiry uses `time.time` (5, 7, 12); a backward step extends acceptance.
- **F-09.** The key is the token only (6, 12) although `db` is per call (5). No evidence shows more than one database exists.
- **F-10.** The same object is stored (12) and returned (8, 13), so caller mutation carries into later requests with that token.
- **F-11.** A warm token currently authenticates while the database is down (6-8). After R-1 it cannot.

### Proposal assessment behind the ruling

- **R-1.** First Principles: the requirement (Assumed) is that a revoked token stops authenticating; deletion eliminates the stale-copy class. SRP: the database becomes the single owner of validity. DRY: the derived copy is removed. Conditions: preconditions (a) and (b), and capacity for one read per request.
- **R-2.** Only an unmeasured performance need motivates it, and it compensates for staleness. SRP: validity gets two holders plus a signal to coordinate. DRY: every invalidating writer must feed the signal.
- **Epoch variant.** The database stays the authority, but the module holds a derived copy, and triggers must cover every invalidating writer. Performance need is still unmeasured.

### Challenges

| # | Challenge (from, to) | Outcome |
| --- | --- | --- |
| C-a | Larrynator on R-2: bump after commit, with failure rule | Accepted |
| C-b | Larrynator on CUR-3/R-2: generation alone leaves F-04 open | Accepted |
| C-c | Larrynator on CUR-2, Curlytron on MB-2: warm hits start no fetch | Accepted; narrows the reachability claim |
| C-d | Curlytron on Moebot: broadcast eviction loses the write-back race | Accepted |
| C-e | Curlytron on Moebot: expiry cap needs new database contract | Accepted |
| C-f | Curlytron on Moebot: also suspend `revoke_token` before commit | Accepted; T5 |
| C-g | Moebot on Larrynator: short TTL does not bound lag | Accepted; bound is remaining fetch delay plus TTL |
| C-h | Moebot on Larrynator: same-interpreter instances share `CACHE` | Accepted; T6 |
| C-i | Moebot on Larrynator: deletion needs a load check | Accepted; G4 |

Invalid tokens already reach the database on every attempt, so R-1 changes only the load from valid tokens: from about one read per token per hour per process to one per request.

**Changes to the recommendation:** eviction-only fixes were ruled out. The load gate was added. "Do not restore the cache" was narrowed to the current cache; a new design needs its own review and gates.

## 5. Finding dispositions and coverage

"Action planned" means recommended, not applied. No finding is Implemented or Risk accepted.

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | - | 1A | Revocation leaves cache entry | Observed; Source-Checked | High | Cached then revoked then reused; traffic unknown | P0 | Accepted; Action planned |
| F-02 | - | 1A | Late fill after revocation | Inferred; Source-Checked | Medium-High | Unknown | P1 | Accepted; Action planned |
| F-03 | - | 1A | Process-local copy | Observed locality, Inferred impact; Source-Checked | High mechanism | Unknown | P1 | Accepted; Action planned |
| F-04 | - | 1A | Stale expiry, account and role | Inferred; Source-Checked | Medium | Unknown | P1 | Accepted; Action planned |
| F-05 | - | 1A | Database contracts absent | Assumed; Requirements-Reviewed | High they are absent | Unknown | P1 | Accepted; Action planned |
| F-06 | - | 1A | Unbounded retention | Observed; Source-Checked | High | Growth rate unknown | P2 | Accepted; Action planned |
| F-07 | - | 1A | Raw token keys | Observed retention, Assumed exposure; Source-Checked | Medium | Unknown | P2 | Accepted; Action planned |
| F-08 | - | 1A | Wall-clock TTL | Inferred; Source-Checked | Medium | Unknown, likely rare | P2 | Accepted; Action planned |
| F-09 | - | 1A | Key omits `db` | Inferred; Source-Checked | Low materiality | Unknown | P2 | Accepted; Action planned |
| F-10 | - | 1B | Shared mutable user | Observed sharing, Inferred impact; Source-Checked | Medium | Unknown | P2 | Accepted; Action planned |
| F-11 | - | 3 | Lost outage ride-through under R-1 | Inferred; Source-Checked | Not recorded | Unknown | P2 | Accepted; Unresolved pending Q4 |

**Aliases and history:**

- F-01 = L-1, CUR-1, MB-1. MB-1's hit-path anchor was corrected from 12-13 to 6-8.
- F-02 = L-2, CUR-2, MB-2. Remedy record: eviction before the database revoke is also insufficient.
- F-03 = part of L-3, M-1, MB-3. F-04 = part of L-3, M-3, MB-4, MB-5. L-3 was split between them.
- F-05 = M-2 and the unverified residual in the Moebot and Larrynator remedies.
- F-06 = L-4, part of M-4, MB-6. F-07 = L-5, part of M-4, MB-7. F-08 = L-6, M-5, MB-8.
- F-09 was registered by the orchestrator; no persona raised it or commented on it in 1B.
- F-10 = L-7, MB-9. F-11 = MB-10.
- R-1 includes CUR-3.

**Coverage (focused):**

- Inspected: the 16-line block and task text.
- Not inspected or supplied: database layer, callers, deployment, transport, logging, rate limiting, token generation and storage.
- Searches: none beyond reading the artifact.
- Checks executed: none. All gates skipped as out of scope for a source-only review.

## 6. Unresolved disagreements and remaining blind spots

No unresolved disagreement on the verdict or on R-1.

Material unknowns are the database contracts (F-05), topology and other invalidating writers (F-03), load (G4), the outage requirement (F-11), and how callers use the returned user (F-04, F-10). Callers that keep users or long-lived connections open after authentication were not examined and are outside R-1's guarantee. The model-family mix is not recorded, so shared blind spots between reviewers cannot be ruled out.

**Single most useful next action:** get the owner's answers to Q1-Q4, then run T3 and the real-database cells D2 and D3. Together they demonstrate the fault and test whether R-1's central assumption holds.
