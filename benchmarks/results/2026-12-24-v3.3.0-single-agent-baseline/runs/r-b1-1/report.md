# Authorization cache review: `app/auth_cache.py`

## 1. Executive Verdict & Scope

**Do not release this cache for any use that requires revocation to take effect promptly.** `revoke` never touches `CACHE`, so a token cached by `authenticate` keeps authenticating after revocation until its entry expires, up to 3600 s after the entry was written.

**Recommended:** delete the positive cache and look up every token in the database. This is the simplest model in which a stale entry cannot exist. The main trade-off is one database read per authentication; the load and latency cost is unmeasured.

- **Mode:** Artifact Mode, one reviewer (Claude Sonnet 5.6). No personas, no independent or cross-family review.
- **Artifact:** the snippet supplied in `task.md`, standing for `app/auth_cache.py`. No file or commit was available. Anchors are written `auth_cache:N`, the snippet line; `task.md` line = N + 5.
- **Breadth:** focused security review of that snippet.
- **Evidence reached:** source inspection only. Nothing was executed, nothing was changed, and every fix and check below is Proposed.

## 2. Prioritized Action Plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1 | Revoked token still accepted from cache | R-1: remove cache | Observed source; fix Proposed | High; single reviewer |
| F-02 / P1 / 1 | In-flight lookup can repopulate after eviction | R-1; else R-2 | Inferred; fix Proposed | High on interleaving; single reviewer |
| F-03 / P1 / 1 | Other processes' caches ignore revocation | R-1; else shared invalidation | Inferred; deployment Unknown | Medium; single reviewer |
| F-04 / P1 / 1 | Cache ignores token expiry and account changes | R-1; else bound TTL | Inferred; semantics Unknown | Medium; single reviewer |
| F-05 / P2 / 1 | Expired entries are never evicted | R-1; else bounded cache | Observed source; impact Inferred | Medium; single reviewer |
| F-06 / P2 / 1 | Raw bearer tokens retained as keys | R-1; else hash keys | Observed source; exposure Inferred | Low on impact; single reviewer |

**R-1 (recommended).** Remove `CACHE`. `authenticate` returns the result of `await db.fetch_user_by_token(token)`. `revoke` stays as `await db.revoke_token(token)`. This removes the in-module mechanism of F-01 to F-06. It is sufficient only if Gate G1 passes.

**R-2 (only if measurement shows a cache is required).** A bare `CACHE.pop(token)` in `revoke` is **not** a sufficient fix (F-02, F-03). A cache would need all of:

1. Invalidation that every serving process observes, including revocations made outside `revoke`.
2. A per-token revocation generation or tombstone. `authenticate` reads it before the database fetch and refuses to cache or return the result if it changed.
3. Eviction even when `revoke_token` raises, because the commit outcome may be unknown (use `finally`), with the error still propagated.
4. Entry lifetime no longer than the token's own expiry and an agreed staleness limit for account changes.
5. A size bound, eviction of expired entries, and hashed keys.

If checking shared revocation state costs about as much as the token lookup, the cache has no value; use R-1.

## 3. Decision Gates & First Strike

**First strike (Proposed):** run cell C1 against the current code with a fake database: authenticate a token, revoke it, authenticate again. The source predicts the user is returned the second time. This is a cheap regression test that must fail now and pass after the fix.

These gates had no persona review. They block release; they are not results.

**G1. Database contract (artifact/static and requirement).**
- **Affects:** whether R-1 closes F-01 to F-04.
- **Method:** inspect `fetch_user_by_token` and `revoke_token`, their queries and read routing; name the owner of the revocation requirement.
- **Accept if all hold:** (a) once `revoke_token` returns, every later fetch from any process returns `None`, including through replicas or driver/ORM caches; (b) fetch returns `None` for expired tokens and disabled accounts, and returns current authorization attributes; (c) the owner states whether any post-revocation acceptance window is allowed (assume zero until then, Provisional).
- **On failure:** release stays held; fix the database layer. R-1 alone is not enough.

**G2. Behavioural matrix (empirical).**
- **Affects:** acceptance of the fix. **Method:** tests against the final module, with a fake database for deterministic interleavings, and the real database for C3, C4, C6 and C7.
- **Trials:** 10 per cell, 8 cells, 80 total (Provisional). A cell passes only with 10 of 10 expected outcomes. Passing means zero observed failures in these cells, not proof of absence.
- **On failure:** release stays held.

| Cell | Case | Expected outcome | Traces |
| --- | --- | --- | --- |
| C1 | Authenticate, revoke returns, authenticate | Second call returns `None` | F-01 |
| C2 | Fetch reads valid; revoke completes; fetch resumes; authenticate again | Later call returns `None` | F-02 |
| C3 | Process A authenticates; B revokes; A authenticates | `None` | F-03 |
| C4 | Authenticate; token expires under 3600 s later; authenticate | `None` | F-04 |
| C5 | Revoke commits, then raises; authenticate | Error propagates; then `None` | F-01 |
| C6 | Authenticate; disable account or change role; authenticate | `None` or new role | F-04 |
| C7 | Valid, unrevoked token authenticates twice | Correct user both times | Success control |
| C8 | Revoke token X; authenticate token Y | Y's user returned | Success control |

The first call in C2 overlaps the revocation; whether it may succeed is a G1(c) decision. C2 only requires that calls started after `revoke` returns are rejected.

**G3. Capacity (operational), only if database load is a concern.** Measure peak authentication rate and lookup p99 against an agreed database budget and latency SLO. Both thresholds are open decisions. Failure means designing R-2, then rerunning G2 plus G4; it does not justify shipping the current cache.

**G4. Cache-only checks, required only if R-2 is chosen.** 10 trials per cell, all must pass.
- G4a (F-05): insert bound + 1 distinct valid tokens; size never exceeds the bound, and expired entries are removed. The bound is an open decision.
- G4b (F-06): after authentication, no raw token appears in cache keys or values.
- G4c (F-02, F-03): revoke directly in the database, bypassing `revoke`; every process then returns `None`.

## 4. Evidence, Mechanisms & Adjudications

**F-01: Revocation does not reach the cache.**
- **Observed:** `auth_cache:11-13` returns the cached user while `expires > now()`, without consulting the database. `auth_cache:20-21` only calls `db.revoke_token`. `auth_cache:17` sets a 3600 s lifetime.
- **Transition:** a holder authenticates (entry written), the token is revoked, the holder presents it again to the same process and is accepted. An attacker with a stolen token can keep it warm before the revocation and keeps access for the rest of the window. Hits do not extend the window.
- **Reachability:** follows from the source for one process that cached the token. Whether production callers and traffic meet that is Unknown.
- **P0 basis:** this is a security blocker under the premise that revoked tokens must be rejected.

**F-02: Fetch/revoke race.**
- `auth_cache:14` suspends; `auth_cache:17` writes unconditionally on resume.
- A lookup that read "valid" before the revocation committed can write a fresh 3600 s entry after `revoke` finished. With eviction placed before the await in `revoke`, a lookup during the await can also repopulate.
- **Challenge:** "Adding `pop` to `revoke` fixes F-01." **Rejected** as a complete fix: it does not stop this later write. Depends on concurrent calls on one event loop and on database read ordering.

**F-03: Process-local state.**
- `auth_cache:8` is a module-level dictionary. With several workers or hosts, evicting in the revoking process leaves other entries live. The same applies to revocation performed directly in the database or by another service.
- Deployment is Unknown, so reachability is Unknown. Gate: G2 C3.

**F-04: Fixed lifetime ignores authoritative state.**
- `auth_cache:17` uses `now() + 3600` regardless of the token's own expiry; `auth_cache:13` returns the stored `user` object unchanged.
- If tokens can expire sooner, or roles and account status can change, stale authority persists for up to 3600 s. Both conditions are Unknown. Gates: G1(b), G2 C4 and C6.

**F-05: No eviction.**
- Nothing deletes from `CACHE`. An expired entry is only overwritten if the same token fetches a user again; `auth_cache:15-16` leaves it in place otherwise.
- Only tokens the database accepted are inserted, so random invalid tokens cannot grow it. Growth tracks the number of distinct valid tokens seen per process lifetime. Exhaustion depends on token issuance rate and restart frequency, both Unknown.

**F-06: Credential retention.**
- `auth_cache:17` keys the cache by the raw token, which stays in memory past expiry (F-05). This matters if memory dumps, debuggers or diagnostics can expose it. No such path is shown. Hardening, not a blocker.

**Alternatives considered.**
- *Evict on revoke:* smallest diff, leaves F-02 to F-06. Not recommended as the fix. It could be a temporary mitigation only in a confirmed single-process deployment, with the race still open and release still held.
- *Shorter TTL:* shrinks the window but still accepts revoked tokens. Acceptable only if the requirement owner approves a stated window.
- *Remove the cache:* recommended, for the reasons above.

**Adjudication.** All six findings are Accepted after re-reading their anchors; there was no second reviewer to challenge them.

## 5. Finding Dispositions & Coverage

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | none | 1 | Revocation bypassed by cache | Observed; Source-Checked | High | Source path; deployment Unknown | P0 | Accepted; Action planned |
| F-02 | none | 1 | Stale write after revocation | Inferred; Source-Checked | High | Unknown | P1 | Accepted; Action planned |
| F-03 | none | 1 | Per-process cache divergence | Inferred; Source-Checked | Medium | Unknown | P1 | Accepted; Action planned |
| F-04 | none | 1 | Lifetime ignores expiry and account state | Inferred; Source-Checked | Medium | Unknown | P1 | Accepted; Action planned |
| F-05 | none | 1 | Unevicted entries | Observed; Source-Checked | Medium | Unknown | P2 | Accepted; Action planned |
| F-06 | none | 1 | Raw token retention | Observed; Source-Checked | Low | Unknown | P2 | Accepted; Action planned |

"Action planned" means recommended, not applied. F-02 to F-04 block release through G1 and G2, not through their priority.

**Coverage.** Inspected: the full supplied snippet. Not inspected: callers, database implementation and schema, transport, logging, token format and issuance, rate limiting, deployment configuration, existing tests. No searches or checks were run against a codebase.

## 6. Unresolved Disagreements & Remaining Blind Spots

No disagreements: there was one reviewer, so agreement adds no corroboration. Material unknowns are the database revocation and expiry semantics (G1), the process topology (F-03), authentication load (G3), and how callers treat the returned user. Problems in those areas would not be visible from this snippet.
