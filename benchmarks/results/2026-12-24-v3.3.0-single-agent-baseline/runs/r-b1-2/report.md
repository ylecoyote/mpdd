# Authorization cache review: `app/auth_cache.py`

## 1. Executive Verdict & Scope

**Do not ship this cache as written.** `revoke()` revokes the token in the database but leaves the cache entry, so `authenticate()` keeps accepting a cached revoked token until the entry expires, up to 3600 s after it was written. **Recommended:** remove the cache and let the database decide on every request. The tradeoff is one database lookup per authentication, and that load is not measured.

- **Mode:** one reviewer in one context, applying the evidence, validation and reporting definitions. No personas, no second model family, no independent corroboration, no "consensus" labels.
- **Artifact:** the 16-line listing of `app/auth_cache.py` in `task.md`. No version or commit was given. Line numbers below count from `import time` as line 1.
- **Breadth:** focused, source-only security review.
- **Achieved evidence:** source reading only. Nothing was executed, browsed or changed. Every fix and test is **Proposed**.
- **Not seen:** callers, the `db` implementation, the token format, deployment topology, runtime behaviour.

## 2. Prioritized Action Plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1 | Revoked cached token still authenticates | Remove cache; see R-1 | Observed; Source-Checked; fix Proposed | High; single reviewer |
| F-02 / P1 / 1 | In-flight lookup can re-cache a revoked token | R-1, or R-2 generation guard | Inferred; Source-Checked; fix Proposed | Medium; single reviewer |
| F-03 / P1 / 1 | Other processes and revocation paths miss eviction | R-1, or shared revocation authority | Inferred; Source-Checked; gate G-2 | Medium; single reviewer |
| F-04 / P1 / 1 | Cache may outlive token's own expiry | R-1, or cap entry at expiry | Inferred; Source-Checked; gate G-3 | Low; single reviewer |
| F-05 / P1 / 1 | Cached user may keep stale account state | R-1, or invalidate on account changes | Inferred; Source-Checked; gate G-3 | Low; single reviewer |
| F-06 / P2 / 1 | No size bound or expired-entry eviction | R-1, or bounded TTL cache | Observed; Source-Checked; fix Proposed | High; single reviewer |

**R-1 (recommended): delete the cache.**
- Remove `CACHE` and lines 6-8 and 12.
- `authenticate()` returns the result of `await db.fetch_user_by_token(token)`.
- `revoke()` stays as it is.
- This removes the state behind F-01, F-02, F-03 and F-06, and the cache's part in F-04 and F-05.
- It relies on the lookup rejecting revoked and expired tokens and reading current data (G-3).

**R-2 (only if measured load requires caching and there is exactly one process and one revocation path):**
- Keep a process-wide revocation generation counter.
- In `revoke()`, before the database await, increment the counter and `CACHE.pop(token, None)`.
- In a `finally` block after the await, increment and pop again. This also covers a revoke that raises after it has committed.
- In `authenticate()`, read the counter before the lookup. Store the result only if the counter is unchanged afterwards.
- Cap each entry at the smaller of a short accepted TTL and the token's own expiry, and bound the cache size.

Limits of R-2:
- A request whose lookup started before the revocation can still be accepted once.
- A cache hit is never checked against revocations made elsewhere.
- Any revocation lowers the cache fill rate for lookups in flight at that moment.

**An eviction-only patch is not enough.** Adding `CACHE.pop(token, None)` to `revoke()` narrows F-01 but leaves F-02 and F-03.

## 3. Decision Gates & First Strike

The gates had no independent review. All trial counts and thresholds are Assumed / Provisional. The decision stage is release, so G-1 to G-4 block.

**First strike:** write case T1 as a failing test against the current code, using a fake `db` and an injected `now`. It takes little effort, should turn the source reading of F-01 into a reproduced defect, and becomes the regression test for the fix.

**G-1: revocation correctness (F-01, F-02).**
- **Method:** deterministic async tests, with a fake `db` that can pause each operation.
- **Acceptance:** all 6 cells pass in 1 of 1 deterministic run each, against the final code.

| Cell | Case | Expected |
| --- | --- | --- |
| T1 | authenticate, revoke completes, authenticate again | second call returns `None` |
| T2 | lookup reads valid and pauses; revoke completes; lookup resumes; authenticate again | the later call returns `None` |
| T3 | authenticate runs while revoke is paused before commit; revoke completes; authenticate again | the later call returns `None` |
| T4 | revoke commits then raises; authenticate again | returns `None` |
| T5 | control: valid, unrevoked token, two calls | both return the user |
| T6 | control: revoke token A, authenticate token B | B returns its user |

In T2 the paused call itself may return the user. Whether that is acceptable is an open decision.

**G-2: topology and revocation paths (F-03).**
- **Decision affected:** whether any process-local cache is permissible.
- **Method:** inventory worker and replica counts, and every writer that can revoke a token (admin tools, direct SQL, other services, account deletion).
- **Acceptance:** R-1 is applied. Alternatively, the inventory shows one process and one revocation path, and the owner accepts that as an enforced constraint.
- **If a cache is kept with several processes:** require test T7. Authenticate on process A, revoke on process B, authenticate on A; A must return `None`. R-2 would fail it.
- **If a cache is kept with outside writers:** require T8, the same sequence with a direct database revocation.

**G-3: database semantics (F-04, F-05).**
- **Method:** read the `db` implementation and schema, then test these cells.
- **T9:** a token past its own expiry returns `None`, including after it was accepted just before expiry.
- **T10:** after a user is disabled or loses privileges, the next call does not return the old state.
- **T11:** after `revoke_token` returns, an immediate lookup returns `None`, with replicas included if lookups read from them.
- **Acceptance:** T9 to T11 each pass 1 of 1 deterministic run. A replica lag case needs the lag forced.
- **Failure:** release stays held. R-1 alone does not fix a failing lookup.

**G-4: load, only if a cache is wanted.**
- **Open decisions:** peak authentication rate, database headroom, and the accepted maximum revocation delay. The request states none of them.
- **Acceptance:** measurement shows uncached lookups miss an agreed latency or capacity target. Otherwise use R-1.
- **If a cache is kept (F-06):** require T12. Insert more distinct valid tokens than the chosen bound; the entry count must stay at or below it.

## 4. Evidence, Mechanisms & Adjudications

Each anchor was re-read against the listing before adjudication.

**F-01: revocation does not invalidate the cache.**
- **Observed:** `revoke()` (lines 15-16) only calls `db.revoke_token`. `authenticate()` (lines 6-8) returns the cached user without consulting the database while `expires > now()`. Line 12 sets the lifetime to 3600 s.
- **Transition:** a holder authenticates, the token is revoked, the holder reuses it on the same process, and it is accepted.
- **Reachability:** follows from the source when the token was cached before revocation. A holder of a stolen token can keep it cached simply by having used it. Hits do not extend the expiry.
- **Challenge:** a caller might clear `CACHE` elsewhere. No caller was supplied, and this module's `revoke()` does not do it. Rejected.
- **Adjudication:** Accepted.

**F-02: race between lookup and revocation.**
- **Mechanism:** `authenticate()` suspends at line 9 holding a pre-revocation read. `revoke()` completes. Line 12 then caches the old user for a fresh 3600 s, because the expiry is computed after the await.
- **Assumes:** concurrent tasks, and a database that can return the earlier result after revocation commits.
- **Challenge:** database serialization might prevent it. It cannot order the later Python cache write against an eviction. It stays Inferred because nothing was reproduced.
- **Adjudication:** Accepted.

**F-03: eviction is local.**
- **Mechanism:** `CACHE` (line 3) is per process. A revocation on another worker, or written straight to the database, leaves entries in place for up to 3600 s.
- **Reachability:** Unknown until G-2.
- **Adjudication:** Accepted as conditional.

**F-04: token expiry ignored.**
- **Mechanism:** line 12 assigns a fixed 3600 s whatever lifetime the token has. A token that expires sooner stays accepted.
- **Reachability:** Unknown; tokens may not expire at all.
- **Adjudication:** Accepted as conditional.

**F-05: stale user object.**
- **Mechanism:** line 8 returns the object fetched earlier. If it carries roles or enabled status, changes are not seen until the entry expires.
- **Reachability:** Unknown; the object's contents and use are not shown.
- **Adjudication:** Accepted as conditional.

**F-06: unbounded growth.**
- **Observed:** nothing deletes entries. Expired entries are overwritten only if the same token is presented again and still resolves to a user.
- **Limit of the claim:** tokens that resolve to `None` are not cached (lines 10-11), so random invalid tokens do not grow the cache. Growth needs many tokens the database once accepted. Exploitability is Unknown.
- **Adjudication:** Accepted.

**Remediation Principle Check:** the simplest model that makes stale authorization by this module impossible is to hold no authorization state in it, leaving the database as the single authority. R-2 adds a counter and ordering rules to coordinate, and still covers only one process. I therefore select R-1, and keep R-2 as a constrained fallback that depends on G-2 and G-4.

## 5. Finding Dispositions & Coverage

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | none | 1 | no eviction on revoke | Observed; Source-Checked | High | cached token, same process | P0 | Accepted; Action planned |
| F-02 | none | 1 | stale write after revoke | Inferred; Source-Checked | Medium | needs concurrency | P1 | Accepted; Action planned |
| F-03 | none | 1 | process-local state | Inferred; Source-Checked | Medium | Unknown | P1 | Accepted; Action planned |
| F-04 | none | 1 | fixed TTL ignores expiry | Inferred; Source-Checked | Low | Unknown | P1 | Accepted; Action planned |
| F-05 | none | 1 | stale user object | Inferred; Source-Checked | Low | Unknown | P1 | Accepted; Action planned |
| F-06 | none | 1 | no eviction or bound | Observed; Source-Checked | High | Unknown | P2 | Accepted; Action planned |

**Covered:** every line of the listing.

**Not covered:** token generation and entropy, transport, logging, rate limiting, authorization of who may call `revoke()`, the `db` layer and all callers.

**Not registered as findings:** raw tokens are held as dictionary keys in memory, and `time.time` is wall-clock time, so a backward clock step would lengthen entry lifetimes. Both disappear with R-1. If a cache is kept, consider hashed keys and a monotonic clock.

## 6. Unresolved Disagreements & Remaining Blind Spots

- No disagreement to record, because there was one reviewer. This also means no independent challenge.
- Topology, database consistency, token expiry, contents of the user object and authentication load are unknown (G-2 to G-4).
- Whether already-running requests may complete after revocation is a product decision.
