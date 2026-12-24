# Security review: `app/auth_cache.py`

## 1. Executive verdict and scope

**Do not release this module as written.** A revoked token that is already cached keeps authenticating, without a database check, until its cache entry expires. That can be up to an hour after it was cached (F-01). If this code is already running, treat F-01 as an active exposure and use the containment steps in section 3.

**Recommended fix:** remove the cache, so every authentication asks the database. This is the smallest change that takes out the mechanism behind every finding here. It makes revocation work only if the real `fetch_user_by_token` rejects revoked tokens and reads current data, so confirm that before release.

The blocker rating assumes this is a pre-release review and that revocation should take effect promptly. It would drop only if someone with authority over the risk explicitly accepts a delay of up to an hour.

| Scope item | Detail |
| --- | --- |
| Artifact | The 16-line `app/auth_cache.py` block in the request; no commit or version was supplied |
| Breadth | Focused, source-only |
| Mode and reviewers | Mode A, isolated workers: Larrynator, Curlytron, Moebot. None missing; Shempomatic was not used |
| Models | Worker models were not reported to the orchestrator; assume a shared family, so agreement is not independent confirmation |
| Evidence reached | Findings are Source-Checked. Nothing was executed; every fix and check is **Proposed**, and the fix is unverified |
| Not covered | Database functions, callers, deployment, token issuance, tests, and runtime behavior |

## 2. Prioritized action plan

1. **Hold release.** If the code is already live, start the containment steps in section 3.
2. **Check the real database functions** (gate G2). They must reject revoked tokens and read current data.
3. **Remove the cache** using the patch below, then pass gates G3 and G4.
4. **Plan the rollout.** Measure database capacity (G5), stop every old process, and block rollback to the cached version (G6). A capacity problem does not make the current code acceptable to release.
5. **Do not patch only `revoke`.** Adding `CACHE.pop(token, None)` leaves F-02, F-03, F-04 and F-09 open, along with the P2 findings.

### Proposed patch (not applied)

```diff
--- a/app/auth_cache.py
+++ b/app/auth_cache.py
@@ -1,16 +1,6 @@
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
+async def authenticate(token, db, now=None):
+    # `now` is unused; kept until callers that pass it are migrated.
+    return await db.fetch_user_by_token(token)
 
 async def revoke(token, db):
     await db.revoke_token(token)
```

- **Before merging:** search the repository for `CACHE` and `auth_cache.time`; those references will break. `now` stays as an ignored argument so existing callers keep working. The module owner removes it once no caller passes it.
- **What it needs from the database:** `revoke_token` returns normally only once the revocation is committed and visible to later lookups, and is safe to repeat. `fetch_user_by_token` returns `None` for revoked tokens, reads current state, and raises on failure rather than returning a user.
- **What it then guarantees:** an `authenticate` call that begins after `revoke` returns normally yields `None`. A call already in flight may still succeed once.
- **If `revoke` fails or is cancelled:** the outcome is unknown. The caller must not report success; it should retry until a call returns normally, or escalate it as an incomplete revocation. Retry limits are an open decision.

### Findings

"Consensus" means all three reviewers supported the final mechanism, priority and remediation.

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | Revoked tokens keep authenticating from cache, up to one hour after caching | Remove cache; confirm lookup semantics; stop old processes | Path Observed, impact Inferred; Source-Checked; fix Proposed | High; consensus |
| F-02 / P1 / 1A | In-flight lookup can cache a token after revocation completes | Remove cache; eviction alone is insufficient | Write Observed, interleaving Inferred; Source-Checked; fix Proposed | High possible, Medium frequency; consensus |
| F-03 / P1 / 1A | Eviction in one process misses other workers and direct database revocations | Remove cache | State Observed, deployment Assumed; Source-Checked; fix Proposed | High if applicable; consensus |
| F-04 / P1 / 1A | Token expiry, account disablement and role changes are hidden while cached | Remove cache; lookup must enforce these states | Snapshot Observed, states Assumed; Source-Checked; fix Proposed | Medium; consensus |
| F-09 / P1 / 1B | Brief database read lag can become an hour of access | Remove cache; use current reads for validity | Write Observed, lag Assumed; Source-Checked; fix Proposed | High if lag exists, Low that it does; consensus |
| F-05 / P2 / 1A | Expired entries are never deleted; no size limit | Remove cache | Growth Observed, exhaustion Inferred; Source-Checked; fix Proposed | High growth, Low exhaustion; consensus after revision |
| F-06 / P2 / 1A | Raw bearer tokens stay in memory after expiry | Remove cache | Keys Observed, exposure path not established; Source-Checked; fix Proposed | Medium; consensus |
| F-07 / P2 / 1A | A backward clock step extends cached acceptance | Remove cache | Clock Observed, effect Inferred; Source-Checked; fix Proposed | High mechanism; consensus |
| F-08 / P2 / 1A | Requests share one user object, so mutations can leak between them | Remove cache | Aliasing Observed, mutation Assumed; Source-Checked; fix Proposed | High aliasing, Low impact; consensus |

## 3. Decision gates and first strike

**Do this first:** inspect the real `fetch_user_by_token`, `revoke_token` and their read paths. This is cheap, and it decides whether the patch is enough or whether the database layer has its own blocker.

### Containment if the vulnerable version is running

1. Confirm that the real lookup denies revoked tokens and reads current data. If it does not, fix that first.
2. Until the fix is deployed, restart every old process after each confirmed revocation. This clears its cached entries. Take any process that cannot be restarted out of service.
3. Deploy the cache removal, then drain and stop all old processes by a deadline the owner sets. Force-stop any that remain.
4. Block rollback to the cached version. If the new version fails, fix forward or stop serving authenticated traffic.
5. Confirm from the process inventory that no old version remains, then run matrix D below.

F-01 can close only when steps 1, 3, 4 and 5 have recorded passing results. Afterwards, review access by revoked tokens during the exposure period, and invalidate any session or credential issued from that access.

### Gates for the release path (cache removed)

| Gate | Decision affected | Claim | Method | Pass criterion | Status | If it fails |
| --- | --- | --- | --- | --- | --- | --- |
| G1 Contract (requirement) | What the lookup must enforce | The owner has stated the revocation rule | Owner records: maximum revocation delay; whether tokens expire, accounts can be disabled, and roles can change | All answers recorded by someone with authority over the risk. Until then, assume zero delay and that all three states exist | Open decision | Keep the zero-delay assumption; no weaker result may pass |
| G2 Lookup (static + empirical) | Whether removal actually fixes revocation | The real `fetch_user_by_token` and `revoke_token` enforce G1 using current reads | Inspect both functions and every read path, then run matrix S on an isolated non-production database with production's read routing | All S cells pass; no read path is left uninspected | Unknown; source not supplied | Block release; fix the database layer |
| G3 Module (static) | Whether to accept the patch | No token, user or validity decision is retained between calls | Inspect the final patched version of `app/auth_cache.py`, its decorators and wrappers; search the repository for uses of `CACHE` and callers passing `now` | No retained state, no time-based acceptance, and no broken caller | Patch proposed in section 2, not applied | Block release |
| G4 Module (empirical) | Whether to accept the patch | F-01 to F-09 do not occur in the patched module | Run matrix R on the current and patched versions | Patched: all 11 cells pass. Current: R1 passes and R2 to R11 fail, which shows the cells detect the defects | Not executed | Patched failure: block release. Unexpected result on the current code: repair the test first |
| G5 Capacity (operational) | How to roll out, not whether the current code may ship | The database can carry one lookup per authentication | Measure peak authentication rate and lookup latency; load test at the owner's target | Owner-set load, latency and error limits are met | Limits are an open decision | Add capacity, or meet every K gate; do not release the current code |
| G6 Rollout (artifact + empirical) | Whether F-01 can be closed | No process still runs the cached version | Compare the full process inventory with the patched version; then run matrix D | Zero old processes, no unknown processes, and D1 and D2 pass | Deployment unknown | F-01 stays open; treat revocations as incomplete until the last old process exits |

Trial counts and synthetic values below are provisional. G1 can change an expected result only where the owner records it, for example by accepting a delay or stating that accounts cannot be disabled. In G2, G4 and G6, passing means zero observed failures in the named cells, not proof that failure is impossible.

#### Matrix S: real database functions (12 cells, 30 trials each; pass only if all 30 match)

"Lookup" means a direct call to `fetch_user_by_token`. Use fresh synthetic tokens and accounts for each trial.

| Cell | Sequence | Expected |
| --- | --- | --- |
| S1 control | Look up a valid token | Correct user |
| S2 control | Revoke token A; look up valid token B | Correct user for B |
| S3 | Look up an unknown token | `None` |
| S4 | `revoke_token` completes; look up immediately | `None` |
| S5 | Revoke through each other supported path, such as direct administration; look up | `None` for every path |
| S6 | Delay replication on each non-primary read path, revoke, look up during the delay | `None`. Not applicable only if inspection shows no such path |
| S7 | Token passes its own expiry; look up | `None` |
| S8 | Disable the account; look up | `None` |
| S9 | Change the role; look up | User with the new role |
| S10 | `revoke_token` times out at the client and the commit lands later | The call raises. After a confirmed retry, lookup returns `None` |
| S11 | Cancel `revoke_token` and let the commit land later | Cancellation propagates. After a confirmed retry, lookup returns `None` |
| S12 | Look up, mutate the returned user, look up again | Second result does not contain the mutation |

#### Matrix R: module with a controllable fake database (11 cells, 1 deterministic trial each)

R4 needs fake state shared between its two processes. The fake returns a new user object per lookup and keeps no reference to it. Start each cell in a fresh process. "Auth" means `authenticate`.

| Cell | Sequence | Expected in the patched version | Finding |
| --- | --- | --- | --- |
| R1 control | Auth a valid token twice | Correct user both times | none |
| R2 | Auth, complete `revoke`, auth | Final call `None` | F-01 |
| R3 | Pause a lookup after it reads "valid", complete `revoke`, resume, auth again | Final call `None`; the paused call may return the user | F-02 |
| R4 | Auth in processes A and B, revoke in A, auth in B | Final call `None` | F-03 |
| R5 | Auth, expire the token in the fake, auth | Final call `None` | F-04 expiry |
| R6 | Auth, disable the account in the fake, auth | Final call `None` | F-04 disablement |
| R7 | Auth, change the role in the fake, auth | Final call has the new role | F-04 role |
| R8 | Without prior auth, complete `revoke`; the fake returns the old user once, then `None`; auth twice | Second call `None` | F-09 |
| R9 | Auth 1,000 distinct valid tokens (synthetic count), drop test references, run garbage collection, check weak references to token and user objects | Zero remain reachable; use a weak-referenceable string subclass for tokens | F-05, F-06 |
| R10 | Auth at t = 0; set the clock to 3601 s; revoke; set the clock back to 1800 s; auth | Final call `None` | F-07 |
| R11 | Auth, mutate the returned user, auth | Second result does not contain the mutation | F-08 |

#### Matrix D: after rollout, using a synthetic account (2 cells, 1 trial per running process)

| Cell | Sequence | Expected |
| --- | --- | --- |
| D1 control | Auth a valid token in every process | Correct user from every process |
| D2 | Auth a token in every process, revoke it once, auth in every process | `None` from every process |

### If the owner decides to keep or restore a cache

This path is **blocked** until G1, G2 and every gate below pass. G6 also applies when it replaces a vulnerable version.

| Gate | Decision affected | Claim | Method | Pass criterion | Status | If it fails |
| --- | --- | --- | --- | --- | --- | --- |
| K-A Need (requirement) | Whether to have a cache at all | Removal cannot meet the G5 limits, and the cache still saves work after F-04 is handled | Compare measured lookups and latency with and without the proposed cache | Measured benefit meets an owner-set target | No evidence supplied; target open | Use the removal path |
| K-B Ownership (requirement) | Whether to accept the design | One component owns fills and invalidation, and every revocation path reaches it | Review the design against a list of revocation paths, processes and threads | Named owner; no unlisted path; behavior on store failure chosen as database fallback or denial | Open decision | Path stays blocked |
| K-C Behavior (empirical) | Whether to release the cache | F-01 to F-09 are contained | Run matrix K on the final design with real processes and its real store | All 22 cells pass | Not executed | Path stays blocked |

#### Matrix K: retained cache (22 cells, 30 trials each; pass only if all 30 match)

Before the final auth in K3, K5 to K7, and K12 to K14, confirm the entry is cached in the process or store under test. Otherwise the trial is invalid and must be rerun. An accepted nonzero delay from G1 may change when denial is required, but only as recorded there.

| Cell | Sequence | Expected | Finding |
| --- | --- | --- | --- |
| K1 control | Auth a valid token twice | Correct user twice; second call is a cache hit | none |
| K2 control | Revoke token A; auth valid token B | Correct user for B | none |
| K3 | Cache, revoke, auth | `None` | F-01 |
| K4 | Pause a lookup after "valid", revoke in the same process, resume, auth again | Final call `None` | F-02 |
| K5 | Cache in B, revoke in A, auth in B | `None` | F-03 workers |
| K6 | Cache, revoke through each path outside this module, auth | `None` for every path | F-03 out-of-band |
| K7 | Cache, drop the invalidation message or write, revoke, auth | `None` | F-03 lost invalidation |
| K8 | Pause a lookup in B after "valid", revoke in A, resume B, auth in B | Final call `None` | F-02 with F-03 |
| K9 | Complete `revoke`; the next lookup returns the old user once; auth twice | Second call `None` | F-09 |
| K10 | Revocation times out and cleanup runs; a new lookup caches "valid"; the commit lands; retry to confirmation; auth | First revoke reported incomplete; final auth `None` | F-02 late commit |
| K11 | Same as K10, but the revocation is cancelled instead of timing out | First revoke reported incomplete; final auth `None` | F-02 late commit |
| K12 | Cache, pass the token's own expiry, auth | `None` | F-04 expiry |
| K13 | Cache, disable the account, auth | `None` | F-04 disablement |
| K14 | Cache, change the role, auth | User with the new role | F-04 role |
| K15 | Auth one more distinct valid token than the configured limit | Entry count never exceeds the limit; every auth returns its correct user | F-05 bound |
| K16 | Fill the cache, let all entries expire, make no further auth calls | Entry count reaches zero within the owner-set cleanup time | F-05 expiry |
| K17 | Cache synthetic tokens; inspect keys, values and diagnostic output | No raw token present | F-06 |
| K18 | Cache, let more than the TTL elapse while the wall clock is set back, auth | A new lookup occurs | F-07 clock step |
| K19 | Cache, suspend the host for longer than the TTL, resume, auth | A new lookup occurs. Not applicable only if the owner records that hosts cannot suspend | F-07 suspend |
| K20 | Auth, mutate the returned user, auth again on a hit | Second result does not contain the mutation | F-08 |
| K21 | Make the store unreachable; auth a valid token | Correct user or explicit denial, whichever K-B chose | F-03 store failure |
| K22 | Cache, make the store unreachable, revoke, auth | `None`, or explicit denial if K-B chose denial | F-03 store failure |

**Preferred shape if caching is ever justified** (Curlytron): cache profile data, never the validity decision.

- Every authentication reads current token status from the database and denies if the token is revoked, expired or disabled.
- That status returns a user ID and version, and the profile cache is keyed by both. Any role or profile change advances the version in the same transaction.
- A missed profile is fetched at exactly that version, or the request fails. Values are immutable, entry count is bounded, and no tokens are stored.
- If a needed read fails, deny the request.

A late or stale cache fill then cannot grant access. The database would remain the only owner of validity, and the auth module owner would approve any caching. The cost is a status read on every request and new database support for versions, so it may save too little to be worthwhile. Larrynator and Moebot were not asked about this design. It must still pass the gates above.

### Which check catches which finding

| Finding | Release path | Conditional path |
| --- | --- | --- |
| F-01 | S4, R2, D2, G6 inventory | K3 |
| F-02 | R3; late commit S10, S11 | K4, K8, K10, K11 |
| F-03 | S5, R4, D2 | K5, K6, K7, K8, K21, K22 |
| F-04 | S7 to S9, R5 to R7 | K12 to K14 |
| F-05 | G3, R9 | K15, K16 |
| F-06 | G3, R9 for this module. Tokens held by callers or the database client are untested | K17 |
| F-07 | G3, R10 | K18, K19 |
| F-08 | S12, R11 | K20 |
| F-09 | S6 for lag itself, R8 for amplification | K9 |

### Later hardening (non-blocking)

- Keep matrix R in continuous integration to catch a reintroduced cache.
- Alert on failed or unconfirmed revocations and on authentication lookup latency.
- Remove the unused `now` parameter once G3 shows no caller passes it.

## 4. Evidence, mechanisms and adjudications

Line numbers refer to `app/auth_cache.py` as supplied.

- **F-01:** `authenticate` stores the user for 3600 s (`:12`). `revoke` changes only the database (`:15-16`). The next `authenticate` finds a live entry and returns the user (`:6-8`) before reaching the lookup at `:9`. Reuse does not extend the entry. The sequence is established from the source within one process; whether production callers follow it is Unknown.
- **F-02:** `authenticate` misses and waits at `:9` with a result read before the revocation. `revoke` finishes, then `authenticate` resumes and writes the user at `:12`. Access can last 3600 s + d after revocation, where d is the delay from the completed revocation to that write. The source does not limit d. Evicting in `revoke` does not help, because the write comes after the eviction.
- **F-03:** `CACHE` (`:3`) belongs to one process. If worker A handles the revocation, worker B still accepts its own cached entry. Direct database revocations bypass any eviction in `revoke`, even with one process.
- **F-04:** `:12` stores a snapshot with a fixed lifetime, and `:8` returns it. If tokens expire, accounts can be disabled or roles can change, those changes go unseen until the entry expires.
- **F-05:** An expired entry is ignored at `:7` but never deleted. It is replaced only if the same token authenticates again. Invalid tokens are not cached (`:10-11`), so guessing random tokens does not cause growth.
- **F-06:** The raw token is the dictionary key (`:12`), and F-05 keeps it after expiry. Someone with a memory or diagnostic dump could recover tokens that still work. No such exposure path was established.
- **F-07:** Expiry uses `time.time` (`:5`, `:7`, `:12`). If the system clock steps back, entries live longer than 3600 s.
- **F-08:** The same object is returned on every hit (`:8`, `:12-13`). If it is mutable and a caller changes it, later requests for that token see the change.
- **F-09:** After `revoke` completes, a new `authenticate` misses and reads a source that has not caught up (`:9`). `:12` then keeps that stale result for 3600 s. This needs no overlap with `revoke`. It applies only if lookups can read stale data.

### Why removal rather than repair

The property needed is that no authentication starting after a completed revocation succeeds. The database appears to own token validity, and the cache is a second copy of that decision which `revoke` does not maintain. Removal eliminates the copy and adds no coordination. The cost is one lookup per authentication and full dependence on database availability; neither has been measured.

A generation guard, which skips a cache write if any revocation occurred during the lookup, can contain F-02 in one event loop. It does not cover F-03, F-04, F-09 or a revocation that commits late. A shared store fixes distribution only, and still needs ordered writes, invalidation from every revocation path, and a response to store failure.

### Decisive challenges

| Challenge | Ruling | Reason |
| --- | --- | --- |
| Remove the cache rather than repair it | Accepted | Removes the shared mechanism; no evidence shows the cache is needed |
| Make lookup behavior an explicit release gate (Moebot) | Accepted | Removal alone does not fix a lookup that accepts revoked tokens |
| Require a capacity check before the fix (Larrynator, Moebot) versus not letting capacity delay it (Curlytron) | Revised | Capacity decides how to roll out; it never makes the current code releasable |
| Rate F-05 as P1 (Moebot, 1A) | Rejected | Exhaustion is unproven; Moebot withdrew it in 1B |
| F-02 lasts "slightly more than" 3600 s (Larrynator) | Revised | Its author corrected the bound to 3600 s + d |
| Cleanup in `finally` covers every failed revocation (Larrynator) | Rejected | The database may commit after cleanup; Larrynator corrected this too |
| The generation guard is a sufficient fallback | Revised | Only in one event loop, with confirmed revocations through this function and current reads |
| A shared store resolves F-03 (Curlytron, 1A) | Revised | Curlytron agreed it also needs ordered writes; every revocation path must invalidate it |
| `time.monotonic` fully resolves F-07 | Revised | Matters only if a cache stays. Callers passing `now` need checking, and Moebot's concern about system suspend is unverified |
| F-01 closes on deployment | Rejected | Old processes keep serving cached entries until they exit |
| Adopt Curlytron's versioned profile cache | Revised | Preferred shape for any future cache, not selected now; no need for caching has been shown |

After the 1B critique no issue needed further debate, so the second-order round was skipped. The remediation round ran because F-01 is an unfixed P0 flaw.

## 5. Finding dispositions and coverage

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | none | 1A (L-1, C-1, M-1) | `revoke` changes only the database (`:15-16`); a live cache entry (`:6-8`, written at `:12`) keeps authenticating the token until fixed expiry, at most 3600 s after its write | Observed code path, Inferred security consequence; Source-Checked | High | Within module: established by authenticate, revoke, authenticate. Production: Unknown | P0 | Accepted; Action planned |
| F-02 | none | 1A (L-2, C-2, M-2) | A lookup suspended at `:9` with a pre-revocation result writes at `:12` after `revoke` completes, creating a fresh entry; defeats simple eviction | Observed unguarded write after await, Inferred interleaving; Source-Checked | High that code permits it; Medium on frequency | Unknown | P1 | Accepted, bound revised; Action planned |
| F-03 | none | 1A (L-3, C-3, M-4) | `CACHE` is process-local (`:3`), so local eviction misses other workers and out-of-band database revocations | Observed process-local state, Assumed multi-worker or out-of-band revocation; Source-Checked | High if either condition holds | Unknown | P1 | Accepted; Action planned |
| F-04 | none | 1A (L-5, C-4, M-5) | Cached user and fixed TTL (`:8`, `:12`) hide token expiry, account disablement or role change | Observed snapshot and TTL, Assumed that such state exists; Source-Checked | Medium | Unknown | P1 | Accepted; Action planned |
| F-05 | none | 1A (L-6, C-5, M-3) | Expired entries are never deleted and no size bound exists; memory grows with distinct valid tokens (invalid tokens are not cached) | Observed retention, Inferred exhaustion; Source-Checked | High on growth, Low on exhaustion | Unknown | P2 (moebot P1 in 1A, withdrawn in 1B) | Accepted, priority revised; Action planned |
| F-06 | none | 1A (L-7, C-6, M-6) | Raw bearer tokens are dictionary keys, retained after expiry; a memory or diagnostic dump could expose usable credentials | Observed raw keys, Inferred/Assumed exposure path; Source-Checked | Medium | Unknown | P2 | Accepted; Action planned |
| F-07 | none | 1A (L-4, C-7, M-8) | Wall-clock expiry (`:5`, `:7`, `:12`); a backward step extends acceptance | Observed clock choice, Inferred effect; Source-Checked | High on mechanism | Unknown | P2 | Accepted; Action planned |
| F-08 | none | 1A (L-8, C-8, M-7) | Same user object returned on every hit (`:8`, `:12-13`); caller mutation leaks into later requests | Observed aliasing, Assumed mutability and mutation; Source-Checked | High on aliasing, Low on impact | Unknown | P2 | Accepted; Action planned |
| F-09 | F-02 | 1B (C-B1; same mechanism raised by moebot as a limit on the F-02 guard) | After `revoke` completes, a miss reads a lagging source at `:9` and `:12` stores the stale user for 3600 s; brief lag becomes up to an hour, and a generation guard does not stop it | Observed unconditional write, Assumed non-current reads; Source-Checked | High if reads can lag; Low that it applies | Unknown | P1 | Accepted; Action planned |

"Accepted" refers to the finding, not to a verified fix. "Action planned" means recommended, not applied. No one has accepted any risk.

In the ID aliases, L is Larrynator, C is Curlytron and M is Moebot. No findings were merged after registration, rejected or dropped.

**Inspected:** all 16 supplied lines. **Skipped:** every runtime check, because execution was not permitted. **Unavailable:** everything listed as not covered in section 1.

## 6. Unresolved disagreements and remaining blind spots

No reviewer disagreement remains on the findings. These unknowns could change the outcome:

- **Database behavior:** if lookups accept revoked tokens or read stale data, removing the cache is not enough.
- **Accepted revocation delay:** none is documented. An explicit acceptance could lower F-01's priority.
- **Other layers:** a caller that rechecks revocation or clears `CACHE` could reduce exposure. A caller that keeps the result of `authenticate` could extend it.
- **Deployment:** the number of workers, and whether this code is already live, are unknown.
- **Load:** the database cost of one lookup per authentication is unmeasured.
