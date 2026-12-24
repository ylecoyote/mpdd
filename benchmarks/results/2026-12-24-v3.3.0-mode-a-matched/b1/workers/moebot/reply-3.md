# moebot: Iteration 3, Validation Plan

I support the final mechanism, priority and remediation for F-01 to F-09, and rulings A1 to A10. No new findings.

Every gate and cell below is **Proposed and not executed**. The implementation is unverified. Trial counts and synthetic values are provisional.

## Decision Gates: release path (cache removed)

| Gate | Decision affected | Claim | Method | Pass criterion | Status | If it fails |
| --- | --- | --- | --- | --- | --- | --- |
| G1 Contract (requirement) | What the lookup must enforce | The owner has stated the revocation rule | Owner records: maximum revocation delay; whether tokens expire, accounts can be disabled, and roles can change | All answers recorded by someone with authority over the risk. Until then, assume zero delay and that all three states exist | Open decision | Keep the zero-delay assumption; no weaker result may pass |
| G2 Lookup (static + empirical) | Whether removal actually fixes revocation | The real `fetch_user_by_token` and `revoke_token` enforce G1 using current reads | Inspect both functions and every read path, then run matrix S on an isolated non-production database with production's read routing | All S cells pass; no read path is left uninspected | Unknown; source not supplied | Block release; fix the database layer |
| G3 Module (static) | Whether to accept the patch | No token, user or validity decision is retained between calls | Inspect the final patched version of `app/auth_cache.py`, its decorators and wrappers; search the repository for uses of `CACHE` and callers passing `now` | No retained state, no time-based acceptance, and no broken caller | Patch not yet supplied | Block release |
| G4 Module (empirical) | Whether to accept the patch | F-01 to F-09 do not occur in the patched module | Run matrix R on the current and patched versions | Patched: all 11 cells pass. Current: R1 passes and R2 to R11 fail, which shows the cells detect the defects | Not executed | Patched failure: block release. Unexpected result on the current code: repair the test first |
| G5 Capacity (operational) | How to roll out, not whether the current code may ship (A3) | The database can carry one lookup per authentication | Measure peak authentication rate and lookup latency; load test at the owner's target | Owner-set load, latency and error limits are met | Limits are an open decision | Add capacity, or meet every K gate; do not release the current code |
| G6 Rollout (artifact + empirical) | Whether F-01 can be closed | No process still runs the cached version | Compare the full process inventory with the patched version; then run matrix D | Zero old processes, no unknown processes, and D1 and D2 pass | Deployment unknown | F-01 stays open; treat revocations as incomplete until the last old process exits |

### Matrix S: real database functions (12 cells, 30 trials each; pass only if all 30 match)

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

### Matrix R: module with a controllable fake database (11 cells, 1 deterministic trial each)

The fake returns a new user object per lookup and keeps no reference to it. Start each cell in a fresh process. "Auth" means `authenticate`.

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

### Matrix D: after rollout, using a synthetic account (2 cells, 1 trial per running process)

| Cell | Sequence | Expected |
| --- | --- | --- |
| D1 control | Auth a valid token in every process | Correct user from every process |
| D2 | Auth a token in every process, revoke it once, auth in every process | `None` from every process |

## Decision Gates: conditional path (cache kept or reintroduced)

This path is **blocked** until G1, G2 and every gate below pass. G6 also applies when it replaces a vulnerable version.

| Gate | Decision affected | Claim | Method | Pass criterion | Status | If it fails |
| --- | --- | --- | --- | --- | --- | --- |
| K-A Need (requirement) | Whether to have a cache at all | Removal cannot meet the G5 limits, and the cache still saves work after F-04 is handled | Compare measured lookups and latency with and without the proposed cache | Measured benefit meets an owner-set target | No evidence supplied; target open | Use the removal path |
| K-B Ownership (requirement) | Whether to accept the design | One component owns fills and invalidation, and every revocation path reaches it | Review the design against a list of revocation paths, processes and threads | Named owner; no unlisted path; behavior on store failure chosen as database fallback or denial | Open decision | Path stays blocked |
| K-C Behavior (empirical) | Whether to release the cache | F-01 to F-09 are contained | Run matrix K on the final design with real processes and its real store | All 22 cells pass | Not executed | Path stays blocked |

### Matrix K: retained cache (22 cells, 30 trials each; pass only if all 30 match)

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

## Traceability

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

## Later Hardening (non-blocking)

- Keep matrix R in continuous integration to catch a reintroduced cache.
- Alert on failed or unconfirmed revocations and on authentication lookup latency.
- Remove the unused `now` parameter once G3 shows no caller passes it.

## Operational notes

- **Rollback reopens F-01.** The rollback target must not be the cached version. If the database cannot carry the load, add capacity or limit traffic.
- **Passing R does not replace S.** R's fake database assumes correct semantics; only G2 tests the real lookup.
- **Finite results only.** Report a clean run as zero observed failures across the named cells, not proof that the failures cannot occur.
