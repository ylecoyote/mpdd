# Security review: `app/auth_cache.py`

# Part 1: Decision Brief

## Recommendation

Do not adopt this module as written. Remove the cache so that every authentication asks the database, and treat revocation as fixed only after you have confirmed that the database itself rejects revoked tokens.

## Why

1. **Revoking a token does not stop it working.** `revoke` tells the database but leaves the cached entry in place, and a cached entry is returned without asking the database. A revoked token that was used before revocation keeps working in that process for up to 3,600 seconds after it was cached. This was read in the source and does not depend on how the database behaves.
2. **Deleting the entry inside `revoke` is not enough.** A lookup already waiting on the database can finish after the revocation and cache the old answer for another full hour. If the revoke call saves the change and then errors or is cancelled, a delete placed after it is skipped. Both follow from the code's waiting points; neither was reproduced.
3. **The cache is private to one process.** With several processes, or with revocation or account changes made some other way, stale access continues. Whether your deployment has either is unknown.
4. **More than revocation may be skipped.** A cached answer also bypasses whatever the database checks for token expiry, disabled or deleted users and changed roles. Which of these exist is unknown.

No measured need for the cache was supplied. Removing it avoids having to keep a second copy of "is this token valid" in step with the database.

## What to do

All six actions below block adoption.

1. **Start here: inspect the database lookup and revoke code.** Confirm that the lookup returns nothing for revoked, expired, disabled and deleted cases, that a revocation is saved before the call returns, and that no replica or internal cache can serve the old answer. Make lookup errors deny access.
2. **Get the security owner's written answers.** How quickly must revocation take effect? May a request already being checked still succeed? By what routes can access be revoked or disabled? May callers keep an authenticated result, and for how long?
3. **Write the regression tests, watch them fail on the current code, then remove the cache.**

   ```python
   async def authenticate(token, db, now=time.time):  # `now` unused; keep until callers are checked
       return await db.fetch_user_by_token(token)
   ```

   This change and the tests are proposals; nothing has been run. Check that nothing else reads `CACHE` before deleting it. If `revoke` errors or is cancelled, do not report success; the outcome is unknown, so retry after confirming a retry is safe.
4. **Check callers.** Anything that authenticates once and keeps the result, such as a long-lived connection or a session, can stay signed in after revocation even with the cache gone. No callers were supplied.
5. **Test against the real database outside production.** Revoke, expire, disable and delete, then read at once from the same and from a different instance, 30 fresh trials each. That count is provisional. All must be rejected, and a valid token must still work.
6. **Load-test one database lookup per request** at the peak rate you expect, including invalid tokens. You need to set the latency and error limits.

**Rollout.** The fix is in effect only once every old process has exited. Rolling back to the cached version reopens the problem, so meet load trouble by adding capacity or shedding requests, unless someone with authority over the risk accepts the reopening. If the current code is already running, restarting all processes after a revocation clears cached entries. That needs its own authorization and does not help if the database itself serves stale answers.

One lower-priority hardening item (rate-limiting invalid tokens) and adding the tests to continuous integration can wait.

## What would change this

- **The database does not reject revoked tokens, or reads lag behind.** Removing the cache is then still needed but not sufficient, and the database side must be fixed.
- **Load testing shows one lookup per request is unaffordable.** Add capacity, or propose a cache with a measured need and an owner-approved maximum delay for revocation. A simple time limit or delete-on-revoke would not do. Such a design needs its own review and tests.
- **The owner accepts delayed revocation.** A bounded cache could then be considered under the same conditions.

## How far to trust it

The 16-line module was read, not run. No database code, callers, deployment configuration or load figures were available. The defect in the first reason is solid. Whether the proposed change fully restores revocation is open until the database is checked, and it cannot recall a request already in progress. Three separate reviewer passes all favored removing the cache, one of them unless a measured need exists; agreement between reviewers is not a test.

Supporting findings, tests and evidence are in the review record below.

---

# Part 2: Review Record

## 1. Verdict and scope

**Verdict:** Do not adopt. Remove the positive cache (R1). Adoption is held by gates G1 to G4 (G5 only if a cache is proposed).

- **Mode:** A (isolated workers, relayed). Phases run: 1A, 1B, adjudication and lock, 3, synthesis. 1C not run. Phase 2 skipped (No Material Friction, zero locked issues). Iteration 3 triggered by the open P0. Nine worker turns, no retries.
- **Roster:** Larrynator, Curlytron, Moebot. None missing. Shempomatic not activated (focused security review, no design exploration asked).
- **Model-family mix:** not recorded. Treat the contributions as possibly sharing a family and its blind spots.
- **Artifact:** the `app/auth_cache.py` block in task.md, sha256 prefix `0fd351154f6c354f` (task.md). Line 1 is `import time`.
- **Breadth and stage:** focused, source-only. Decision stage assumed to be adoption.
- **Evidence scope:** Source-Checked for the code shape behind F-01, F-02, F-03, F-04 and F-12. Nothing Reproduced or Verified. All remediations and checks are Proposed.

## 2. Prioritized action plan

R1: `authenticate` returns `await db.fetch_user_by_token(token)`; `revoke` unchanged; `now` kept until callers are checked.

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | Cache hit survives revocation | R1 | Source-Checked; G2 Proposed | High; all three |
| F-02 / P1 / 1A | In-flight lookup re-caches revoked token | R1 | Inferred; G2 Proposed | High mechanism; Moebot said Medium |
| F-02a / P1 / 1B | Commit then error skips eviction | R1; G5 if cache | Inferred; G2 Proposed | Late-commit refinement from Larrynator only |
| F-03 / P1 / 1A | Invalidation cannot cross processes or paths | R1 plus store contract | Source-Checked locality; G3 open | High mechanism; topology unknown |
| F-04 / P1 / 1A | Cache TTL ignores token expiry | R1 plus store enforcement | Source-Checked TTL; G3 open | Medium |
| F-05 / P1 / 1A | Stale user, disablement, roles | R1 plus store enforcement | Unreviewed; G3 open | Medium |
| F-11 / P1 / 1A | Store revocation semantics unverified | Inspect and test store | Assumed; G3 open | Unknown |
| F-12 / P2 / 1B | Token-only key crosses stores | R1 | Source-Checked key; T6 Proposed | High mechanism; multi-store Assumed |
| F-13 / P2 / 3 | Callers may retain authentication | Check callers; bound sessions | Assumed; G2 open | Curlytron only |
| F-06 / P2 / 1A | Shared cached user object | R1 | Unreviewed; G2 static | Low |
| F-07 / P2 / 1A | Unbounded cache, no eviction | R1 | Unreviewed; G2 static | High mechanism |
| F-08 / P2 / 1A | Raw tokens retained as keys | R1 | Unreviewed; G2 static | Medium |
| F-09 / P2 / 1A | Wall-clock step extends TTL | R1 | Unreviewed; G2 static | Medium |
| F-10 / P2 / 1A | Invalid tokens always hit store | Rate-limit later | Unreviewed; load Assumed | Low |

**Material dissent:** none unresolved on R1. Moebot's preference for removal was conditional on there being no measured latency or load need. Curlytron noted F-12 could become gate material if one process serves several token stores.

## 3. Decision Gates and First Strike

Moebot supplied G1 to G5, M1 T1 to T8, M2 and the hardening list. Added by the orchestrator **without persona review**: T9, the F-13 caller criterion, the M2 cell IDs and per-reader controls, expiry read timing. The G5 tombstone criteria are taken from Larrynator.

**First strike:** inspect the real implementations of `fetch_user_by_token` and `revoke_token` and their read path (part of G3). It decides whether R1 restores revocation or whether store work is also needed. It does not close G3; M2 is still required.

### Decision Gates (all block adoption; all open)

| Gate | Claim and findings | Method | Acceptance | If it fails; value |
| --- | --- | --- | --- | --- |
| G1 | Required guarantee (F-01 residual, F-03, F-05, F-13) | Requirement; security owner | Written answers, listed below | No adoption; sets test oracles |
| G2 | Module and callers hold no authority state (F-01, F-02, F-02a, F-03, F-06 to F-09, F-12, F-13) | Static inspection plus M1 | Listed below | Reject patch |
| G3 | Store enforces validity (F-11, F-03, F-04, F-05) | M2 plus read-path inspection | All M2 trials pass; no unaccounted stale read path | No adoption; decides whether R1 suffices |
| G4 | Store carries one lookup per request (R1 cost) | Load test at owner-supplied peak, with invalid tokens | Owner-set latency and error limits met | Add capacity or open G5; avoids forced revert |
| G5 | Only if a cache is proposed | Requirement plus tests | Listed below | No cache (default) |

**G1 answers:** maximum revocation delay; whether a lookup already in flight may succeed; every revocation and disable path; which user states and role changes exist; whether and how long callers may retain an authentication result.

**G2 acceptance:** on the final file, no `CACHE` and no other stored authentication result; all M1 cells pass; callers that pass `now` still work; no other code depends on `CACHE`; no caller retains an authentication result beyond what G1 permits.

**Error contract (G3):** lookup errors and timeouts propagate and authentication is denied, with no last-known-good fallback. Owner: token-store maintainer.

### M1: module tests (deterministic fake `db`, event-controlled, 9 cells, 1 run each)

The fake captures the lookup result **when the fetch is called**, before any later revoke, and returns it on release. A fake that evaluates revocation after release can pass the current code and is invalid.

| ID | Sequence | Expected | Current code (predicted) |
| --- | --- | --- | --- |
| T1 | authenticate, revoke, authenticate | last call `None` | fails |
| T2 | fetch captured; revoke returns; release; authenticate again | subsequent call `None` | fails |
| T3 | `revoke_token` pending; fetch starts; revoke commits and returns; release fetch; authenticate again | subsequent call `None` | fails |
| T4 | authenticate; `revoke_token` commits then raises; authenticate | error reaches caller; then `None` | fails |
| T5 | authenticate; `revoke_token` commits, then `revoke` is cancelled; authenticate | `None` | fails |
| T6 | authenticate via store A; same token via store B, which lacks it | `None` | fails |
| T7 | control: valid token twice | user both times, 2 fetches | fails (1 fetch) |
| T8 | control: fetch raises on uncached token | error propagates, no user | passes |
| T9 | authenticate; change the store directly (disable), bypassing `revoke`; authenticate | `None` | fails |

Predictions come from reading the source; nothing was executed. Run M1 against the current code first: T1 to T7 and T9 should fail. A patch that only pops the entry after revoke should still fail T2 to T5.

### M2: real store, non-production (8 cells plus 2 controls, 30 trials each, provisional)

| State | Same instance | Different instance | Expected |
| --- | --- | --- | --- |
| Token revoked | C1 | C2 | `None` |
| Token expired | C3 | C4 | `None` |
| User disabled | C5 | C6 | `None` |
| User deleted | C7 | C8 | `None` |
| Control: valid token | K1 | K2 | its user |

Each trial uses a fresh token. The first read is issued as soon as the change returns, or for expiry as soon as the expiry time has passed. A cell passes only if all 30 trials give the expected result. If `user` carries roles or permissions, add C9 (same instance) and C10 (different instance), expecting the new values. States the product does not have are recorded as not applicable by the G1 owner. A pass means zero stale reads observed, not that replica lag is impossible.

### G5: conditions for any cache, here or in a caller

- Measured need and an owner-approved maximum revocation delay.
- Key scoped to store and token.
- A tombstone set **before** awaiting `revoke_token`, never cleared on error (a cancelled call may commit later). Serve or insert only if it is absent, with no `await` between check and use. Prune only after the token's expiry at the authority and once no lookup is in flight.
- TTL measured from before the fetch, on a monotonic clock. External revocations then stay stale for at most the TTL, given consistent store reads.
- M1 T1 to T6 and T9 (T7's call count waived), the same cases across two instances, token expiry, disablement and a backward clock step, all within the approved bound. Where a delay is approved, the expected results are rewritten to assert that bound.

No G5 criterion yet tests F-06 (shared object), F-07 (size and eviction) or F-08 (raw token keys). A cache proposal stays blocked until criteria for them are written.

### Later Hardening (non-blocking)

- F-10: rate-limit invalid-token attempts.
- Add M1 to CI.
- F-06 to F-09 are removed by R1; they reopen under G5.

### Rollout, rollback, interim

`CACHE` lives in process memory, so old behavior persists until every old process exits. Rollback to the cached version reopens F-01; handle load regressions with capacity or shedding unless a risk owner accepts the reopening. If the code is running now (unknown), restarting all processes after a revocation clears entries; in-flight requests and store-side staleness remain. That operator action needs its own authorization.

## 4. Evidence, mechanisms and adjudications

### Anchors re-read at adjudication

`:3` module-level `CACHE`; `:5` signature (`db`, `now` per call); `:6-8` hit returns `entry["user"]` with no store call; `:9` awaited lookup; `:10-11` `None` not cached; `:12` unconditional write, token-only key, expiry `now()+3600`; `:15-16` `revoke` only awaits `db.revoke_token`. The anchor behind the verdict (F-01) was re-read. Consequences labeled Inferred or Assumed keep that basis.

### Mechanisms

- **F-01:** holder authenticates, entry written; token revoked; later calls hit `:6-8` until expiry. Hits do not refresh it. The 3600 s bound assumes a non-stepping clock and nothing else clearing `CACHE`. Intent that revocation stops authentication is inferred from `revoke` existing.
- **F-02:** A misses, reads a valid user, suspends; B revokes (and even evicts); A resumes and writes a fresh 3600 s entry. Evicting before `:16` also fails, since a miss during the revoke can refill. Needs concurrency; frequency unknown.
- **F-02a:** `revoke_token` commits, then raises or is cancelled; an eviction placed after it is skipped. `try/finally` covers that case but not F-02 or F-03. A call that commits after cancellation also defeats before-and-after generation bumps (Inferred; store cancellation semantics unknown).
- **F-03:** another worker, or an admin or direct store change, never touches this process's entry.
- **F-04, F-05:** a hit skips the store's expiry, disablement, deletion and role checks, whichever exist.
- **F-12:** `db` is a per-call argument but the key ignores it, so a token cached via one store is accepted for another.
- **F-13:** a long-lived connection or session that keeps the result stays authorized under R1 too.

### Remediation principle check

- **R1 (selected):** First Principles: removes this module's stale copy, the source of the failure; does not remove non-enforcement inside `db`. SRP: the token store solely owns validity. DRY: one definition of "valid".
- **R2 (cache with invalidation):** compensates for the second copy, adds state with its own lifetime and failure handling, and remains process-local. Exception only, under G5.
- **R3 (per-token lock):** rejected. New coordinated state; a hung lookup stalls revocation; process-local.

### Challenges and outcomes

| Challenge | Outcome and effect |
| --- | --- |
| CH-1 (Larrynator): removal does not fix all of the process or expiry problems | Accepted; R1 benefit for F-03 to F-05 conditional on F-11 |
| CH-2 (Larrynator): interleaving check had no expected result | Accepted; assert the subsequent call returns `None` |
| CH-3 (Larrynator): generation state lifetime and hit check missing | Accepted |
| CH-4 (Larrynator): `now` parameter may have callers | Accepted; keep until checked |
| CH-5 (Curlytron), CH-10 (Moebot): single or late generation bump fails | Accepted; later narrowed to the permanent tombstone |
| CH-6 (Curlytron): interleaving test can be decorative | Accepted; capture-before-revoke fake, added pending-revoke case |
| CH-7 (Curlytron): invalid-token load is not a caching lever | Accepted; F-10 moved to hardening |
| CH-8 (Moebot): store must be read-after-revoke consistent | Accepted |
| CH-9 (Moebot): fake store cannot close F-11 | Accepted; M2 required |
| CH-11 (Moebot): lock stalls revocation | Accepted; R3 rejected |
| CH-12 (Moebot): interleaving test required for any cache | Accepted |
| CH-13 (Moebot): "removal fixes stale authority" overclaims | Accepted; F-04, F-05 conditional |

After the lock: Larrynator's late-commit detail was **Accepted** (Inferred; applies to R2 only). Curlytron's caller-retention point was registered as F-13 and left **Pending**. Curlytron's single validity contract and no-stored-copy vectors were merged into G3 and M1.

## 5. Finding dispositions and coverage

| ID | Parent | Round | Basis / support | Reachability | Adjudication | Disposition |
| --- | --- | --- | --- | --- | --- | --- |
| F-01 | - | 1A | Observed / Source-Checked | Via these functions; production use unknown | Accepted; residual recorded: in-flight lookups can still finish | Action planned (R1) |
| F-02 | - | 1A | Inferred / Source-Checked (code shape) | Unknown | Accepted; applies to any retained cache | Action planned (R1) |
| F-02a | F-02 | 1B | Inferred / Unreviewed | Unknown | Revised (late-commit refinement) | Action planned (R1) |
| F-03 | - | 1A | Locality Observed, topology Assumed / Source-Checked (code shape) | Unknown | Accepted; remedy conditional on F-11 | Action planned (R1, G3) |
| F-04 | - | 1A | Inferred / Source-Checked (code shape) | Unknown | Accepted; remedy conditional on F-11 | Action planned (R1, G3) |
| F-05 | - | 1A | Bypass Observed, consequence Inferred/Assumed / Unreviewed | Unknown | Accepted; remedy conditional on F-11 | Action planned (R1, G3) |
| F-06 | - | 1A | Inferred / Unreviewed | Unknown | Pending | Action planned (R1) |
| F-07 | - | 1A | Observed, impact Inferred / Unreviewed | Grows with distinct valid tokens | Pending | Action planned (R1) |
| F-08 | - | 1A | Retention Observed, exposure Inferred / Unreviewed | Unknown (needs memory access) | Pending | Action planned (R1) |
| F-09 | - | 1A | Inferred / Unreviewed | Unknown | Pending | Action planned (R1) |
| F-10 | - | 1A | Code Observed, load Assumed / Unreviewed | Unknown | Accepted; placement moved | Deferred (later hardening) |
| F-11 | - | 1A | Assumed / Unreviewed | Unknown | Pending | Unresolved (G3) |
| F-12 | - | 1B | Key Observed, multi-store Assumed / Source-Checked (code shape) | Unknown | Accepted | Action planned (R1) |
| F-13 | - | 3 | Assumed / Unreviewed | Unknown | Pending | Unresolved (G2) |

Worker aliases: F-01 (l-1, c-1, m-1); F-02 (l-2, c-2, m-2); F-02a (m-1, l-2, c-2); F-03 (l-3, c-3, m-3); F-04 (c-4, m-5, part of l-4); F-05 (l-4, c-5, part of m-3); F-06 (l-8, part of c-5); F-07 (l-5, c-6, m-4); F-08 (l-6, c-7, m-6); F-09 (l-7, c-8, m-7); F-10 (m-8); F-11 (c g-1, Moebot action 4, l-1 precondition); F-12 (c-9, m-9); F-13 (c-10). Line citations in m-1 and c-9 were corrected without changing mechanisms. Curlytron's evidence gap on the need for any cache is carried in G5.

**Coverage.** Inspected: the 16-line block in task.md. Not inspected (not supplied): store implementation, callers, deployment configuration, load data. No code executed, no changes applied. This is a focused review, not an exhaustive one.

## 6. Unresolved disagreements and remaining blind spots

- No unresolved disagreement on the recommendation.
- Unknown: store semantics (F-11), topology and revocation paths (F-03), number of token stores (F-12), caller retention (F-13), shape of `user`, peak load and acceptance thresholds, whether the code is deployed.
- Reviewer independence is limited by an unrecorded model-family mix, and several gate details have had no persona review (section 3).
