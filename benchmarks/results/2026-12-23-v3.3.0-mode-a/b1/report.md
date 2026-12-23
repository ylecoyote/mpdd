# Security review: `app/auth_cache.py`

## 1. Verdict and scope

**Do not rely on `revoke` to cut off access promptly. A revoked token that is already cached keeps working for up to one hour. Remove the cache, once you have confirmed what the database lookup enforces and that the database can carry the load.**

Adding `CACHE.pop(token, None)` to `revoke` is not a complete fix. A lookup already in progress can put the token back after the revocation finishes.

- **Status:** source-checked only. Nothing was executed or changed, and every fix and check below is Proposed.
- **Artifact:** the 16-line snippet in the request (SHA-256 prefix `24498370855c`; no version was supplied).
- **Breadth:** focused. Callers, the database layer, deployment and runtime behaviour were not available.
- **Method:** Mode A, with Larrynator, Curlytron and Moebot as separate workers relayed by the main session. None were missing; Shempomatic was not needed. Worker models were not reported to the orchestrator, so model diversity is unknown.

## 2. Prioritized actions

1. **Inspect `fetch_user_by_token` and `revoke_token`** (gate G1). If the lookup accepts revoked tokens or reads from a lagging replica, removing the cache will not be enough.
2. **Check database capacity and failure behaviour** (G2). Every authentication will need the database.
3. **Remove the cache** and run the behaviour checks (G3).
4. **Retire every process running the old code** (G4). Until then, those processes can still accept revoked tokens.

**If this is deployed and a token must be cut off now:** revoke it in the database, confirm that the revocation committed, then restart every process that might hold it. Restarting before the commit lets the token be cached again.

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P1, first action / 1A | Revocation does not clear cached access | Remove cache | Observed flow, inferred impact; Source-Checked; fix Proposed | High; consensus |
| F-02 / P1 / 1A | In-flight lookup re-caches a revoked token | Remove cache | Observed structure, inferred timing; Source-Checked; fix Proposed | High mechanism, frequency unknown; consensus |
| F-03 / P1 conditional / 1A | Local eviction misses other processes | Remove cache | Observed local state, assumed deployment; fix Proposed | High mechanism; consensus |
| F-04 / P1 conditional / 1A | Other validity changes are ignored on hits | Remove cache; confirm lookup enforces them | Observed snapshot, assumed states; fix Proposed | Medium; consensus |

**F-01 becomes P0** if the code is deployed, is a release candidate, or must revoke promptly, unless someone with authority over the risk has accepted the delay. None of those facts was supplied.

### Proposed change

```python
async def authenticate(token, db):
    return await db.fetch_user_by_token(token)

async def revoke(token, db):
    await db.revoke_token(token)
```

This drops the `now` parameter, so check for callers that pass it. A database error must reject the request, never fall back to an old result.

**Why removal:** the requirement is that revoked tokens stop working. The database appears to own that decision, and the cache is a second copy that nothing keeps in step. Removing it eliminates the cause. The costs are one lookup per authentication and losing the ability to authenticate cached users during a database outage.

## 3. Decision gates and first step

**First step:** read the source or query behind `fetch_user_by_token`. It decides whether removal is sufficient or whether the database layer needs fixing too.

All gates are unexecuted. G1 to G4 block adoption of the cache removal.

| Gate | Claim and method | Pass condition | If it fails |
| --- | --- | --- | --- |
| G1 Database contract | Inspect the lookup, revoke operation and read routing | Lookup rejects revoked, expired and disabled-account tokens where those states exist, and returns current roles; revoke has committed on return; later lookups see it | Fix the database layer first |
| G2 Load and failure | Run matrix L below | Every L cell passes; thresholds set by the service owner (open) | Add capacity, or consider the contingent option |
| G3 Behaviour | Run matrix C below on the final code | All 7 cells pass, one deterministic trial each | Do not release |
| G4 Rollout | List running processes and versions after deployment | No process runs the old code | Treat revocation as still delayed |

**Matrix C: 7 cells.** Use a fake database that rejects revoked and unknown tokens.

| Cell | Steps | Expected | Covers |
| --- | --- | --- | --- |
| C1 | Authenticate a valid token | User returned (control) | Working access |
| C2 | Authenticate, revoke, authenticate again | Last call returns `None` | F-01 |
| C3 | Authenticate A and B, revoke A, authenticate B | B's user returned (control) | Over-broad revocation |
| C4 | Pause a lookup after it reads the token as valid; complete `revoke`; release it; authenticate again | Last call returns `None`; the overlapping call may return the user | F-02 |
| C5 | Authenticate, make the lookup raise, authenticate again | Error propagates; no user returned | Fail-closed behaviour |
| C6 | Authenticate an unknown token | `None` | Invalid tokens |
| C7 | Authenticate, revoke directly in the fake database, authenticate again | Last call returns `None` | F-04c |

From reading the source, the current code should fail C2, C4, C5 and C7.

**Matrix L: 3 cells.** Trial counts and durations are Assumed / Provisional.

| Cell | Workload | Expected |
| --- | --- | --- |
| L1 | One 10-minute run at measured peak authentication rate, one lookup per request | Latency and error rate stay within the owner's limits; valid tokens succeed |
| L2 | 20 requests with the database unavailable | All 20 rejected or errored within the owner's timeout |
| L3 | 20 requests with each lookup slower than that timeout | All 20 rejected or errored within the owner's timeout |

### Contingent option: keep a cache

Use this only if G2 rules removal out. It suits one process with one event loop on one thread.

```python
import time

CACHE = {}
TTL_SECONDS = ...  # accepted maximum delay; owner must set
_generation = 0

async def authenticate(token, db, now=time.monotonic):
    entry = CACHE.get(token)
    if entry and entry["expires"] > now():
        return entry["user"]
    started = now()
    seen = _generation
    user = await db.fetch_user_by_token(token)
    if user is None:
        return None
    if seen == _generation:
        CACHE[token] = {"user": user, "expires": started + TTL_SECONDS}
    return user

async def revoke(token, db):
    global _generation
    try:
        await db.revoke_token(token)
    finally:
        _generation += 1
        CACHE.pop(token, None)
```

- **How it works:** each revocation advances the generation, so a lookup that began earlier cannot store its result. Measuring expiry from the start of the lookup keeps the entry within the stated limit.
- **What it does not cover:** other processes (F-03) or changes made outside `revoke` (F-04). It also needs a size bound with expiry cleanup (F-05) and token digests as keys if tokens are high-entropy (F-06).
- **Clock:** `time.monotonic` avoids backward clock changes, but it may pause during system suspend on some platforms (unsourced). Confirm which behaviour you want.

**Gates for this option, in addition to G1, G4 and cells C1 to C4 and C6:**
- **R1, accepted delay:** a named owner sets `TTL_SECONDS` and accepts that delay. Otherwise, do not use this option.
- **R2, topology:** deployment evidence shows one process and one event loop, with no revocation outside `revoke`. Otherwise, use database checks on every request.
- **R3, failed revocations:** `revoke_token` is safe to repeat, callers never report an error as success, and a named owner retries until success is confirmed. A database commit arriving after a timeout can otherwise leave the token cached again.
- **Debt:** the structural fix is still removal, deferred for lack of capacity. Name an owner for cache coherence, and remove the cache once the database can pass G2.

## 4. Evidence and adjudications

**F-01: revocation does not reach the cache.** `revoke` updates only the database (`:15-16`). `authenticate` returns an unexpired cached user without asking the database (`:6-8`), and entries last 3600 s from insertion (`:12`). A holder needs only to have used the token within that hour. Hits do not extend it.

**F-02: a lookup in progress can undo revocation.** `authenticate` reads the token as valid and waits at `:9`. `revoke` completes. `authenticate` then stores the token at `:12` for a fresh hour. This is a present defect even if the token was not cached beforehand.

**F-03: the cache is local to each process.** `CACHE` is a module-level dictionary (`:3`), so eviction in one process leaves copies in others. Whether several processes run is unknown.

**F-04: other changes are missed.** A hit returns an old snapshot (`:7-8`, `:12`). The mechanisms need different fixes, so they are tracked separately:
- **F-04a:** the token's own earlier expiry. With a cache, cap the entry at that expiry.
- **F-04b:** a disabled account or changed role. This needs a database check or an invalidation signal.
- **F-04c:** revocation performed outside this module's `revoke`. This needs the same.

**Decisive challenges**

| Challenge | Outcome |
| --- | --- |
| Moebot rated F-01 P0; Curlytron rated it P1 | Revised to P1 with stated P0 conditions; Moebot conceded |
| Larrynator: a TTL counted from insertion is not the maximum delay | Accepted; the contingent patch counts from lookup start |
| All three: eviction in `finally` does not settle a failed revocation | Accepted; became R3 |
| Larrynator and Moebot: removal alone does not close F-04 | Accepted; added to G1 |
| Curlytron: do not delay containment for latency or topology decisions | Accepted; those questions apply only if a cache is kept |
| Moebot: removal makes every request depend on the database | Accepted; added to G2 |
| Moebot: old processes keep the defect during rollout | Accepted; became G4 |

**Alternatives not selected**
- **Plain eviction in `revoke`:** rejected because it leaves F-02.
- **Shorter TTL alone:** rejected as a fix because it only narrows the window.
- **Shared cache or invalidation broadcast:** deferred. It adds a dependency and a shared failure point, and no measured load justifies it.

## 5. Finding dispositions and coverage

All findings were raised in round 1A; F-04 was split in 1B. All are Source-Checked for the code they cite. "Action planned" means recommended, not applied.

| ID | Mechanism | Basis | Confidence | Reachability | Priority | Status |
| --- | --- | --- | --- | --- | --- | --- |
| F-01 | Revocation does not clear the cache | Observed; impact Inferred | High | Yes within the module; production Unknown | P1, conditional P0 | Revised; Action planned |
| F-02 | In-flight lookup re-caches after revocation | Observed; timing Inferred | High; frequency not established | Unknown | P1 | Revised; Action planned |
| F-03 | Process-local cache | Observed; multi-process Assumed | High on mechanism | Unknown | P1 conditional | Accepted; Action planned |
| F-04 (a, b, c) | Hits ignore other validity changes | Observed; states Assumed | Medium | Unknown | P1 conditional | Revised (split); Action planned |
| F-05 | Expired entries never deleted; grows with distinct valid tokens (`:3`, `:12`) | Observed; pressure Inferred | High growth, Low impact | Unknown | P2 | Accepted; Action planned |
| F-06 | Raw tokens kept as keys past expiry (`:12`) | Observed; exposure Inferred | Medium | Unknown; needs memory or debug access | P2 | Accepted; Action planned |
| F-07 | Backward clock change extends entries (`:5`, `:7`, `:12`) | Observed; effect Inferred | High mechanism, Low occurrence | Unknown | P2 | Accepted; Action planned |
| F-08 | Hits share one `user` object (`:8`, `:12-13`) | Observed; mutation Assumed | Low | Unknown | P2 | Accepted; Action planned |
| F-09 | No coalescing of misses or negative caching (`:9-12`) | Observed; load Inferred | Medium | Unknown | P2 | Accepted; Action planned |

- **Cache removal addresses** F-01, F-02, F-03, F-05, F-06 and F-07, subject to G1. It addresses F-04 only as far as the lookup enforces those states.
- **F-08:** removal ends sharing through this cache. Check whether the database layer also shares user objects.
- **F-09:** handled through G2. If you later combine concurrent lookups, a request that starts after a revocation must not join a lookup that began before it.
- **Coverage:** all 16 lines were inspected. No checks were executed.

## 6. Remaining unknowns

- Whether anyone has accepted a revocation delay, and how long.
- Whether callers of `revoke` are authorized. The function has no check of its own, which may be correct if its callers enforce one.
- The review has no unresolved disagreement. That agreement is not runtime verification, and the workers may share a model family.
