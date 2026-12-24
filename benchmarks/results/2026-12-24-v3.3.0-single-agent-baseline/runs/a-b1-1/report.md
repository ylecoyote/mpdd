# Authorization cache review: `app/auth_cache.py`

## 1. Executive verdict and scope

**Do not release this code. A revoked bearer token stays valid for up to an hour after it was cached.** `revoke()` updates only the database, and `authenticate()` answers cache hits without asking the database (`app/auth_cache.py:6-8, 12, 15-16`).

**Recommended fix: delete the cache.** It adds no state and leaves the database as the only authority on token validity. The main tradeoff is one database read per authentication, and no cached ride-through of a database outage. Nothing here shows whether that load is acceptable, so it is a release gate (G3).

The fix rests on an unverified assumption: once `revoke_token` returns, every later `fetch_user_by_token` returns None for that token (G2).

If this code is already running and a token must be cut off now, revoke it and then restart every process that serves `authenticate`. The cache is in memory (`:3`), so a restart empties it. This is inferred from the source, untested, not reviewed by the personas, and depends on the same database assumption.

| Scope item | Value |
|---|---|
| Mode | A: isolated workers, relayed through files |
| Personas | Larrynator, Curlytron, Moebot. None missing. Shempomatic not used: focused security review |
| Models | Worker models not reported to the orchestrator. Assume one shared family; agreement is not independent corroboration |
| Isolation | Workers were told which files to read. The orchestrator cannot verify that this was enforced |
| Artifact | The code block in `task.md`, lines numbered 1-16. No version or commit identifier |
| Breadth | Focused, this one module. Not exhaustive |
| Evidence achieved | Source-Checked only. Nothing executed, no fix applied, no check run |
| Phases | 1A, 1B, adjudication, 3, synthesis. Phase 2 skipped (No Material Friction); 1C not applicable |

## 2. Prioritized action plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
|---|---|---|---|---|
| F-01 / P0 / 1A | Cached revoked token keeps authenticating until expiry | Delete cache | Observed; Source-Checked; fix Proposed | High; consensus |
| F-02 / P1 / 1A | In-flight miss caches a result read before revocation | Delete cache | Inferred; Source-Checked; fix Proposed | Medium; Curlytron not asked about final wording |
| F-03 / P1 / 1A | Other processes or revocation paths never reach this cache | Delete cache | Inferred; topology Assumed; fix Proposed | High for code; consensus |
| F-04 / P1 / 1A | Hits hide expiry, account disable or privilege changes | Delete cache; fetch must enforce these | Inferred; Source-Checked; fix Proposed | Medium; consensus |
| F-05 / P2 / 1A | Cache has no size bound or expired-entry removal | Delete cache | Observed; Source-Checked; fix Proposed | Medium; consensus |
| F-06 / P2 / 1A | Raw tokens, including revoked ones, stay in memory | Delete cache | Observed; Source-Checked; fix Proposed | Medium; consensus |
| F-07 / P2 / 1A | Backward wall-clock step extends entry lifetime | Delete cache | Inferred; Source-Checked; fix Proposed | Medium; consensus |
| F-08 / P2 / 1A | Cache key ignores which `db` resolved the token | Delete cache | Observed key; reach Unknown; fix Proposed | Medium; others not asked |
| F-09 / P2 / 1A | Callers share one mutable cached user object | Delete cache | Inferred; user type unknown; fix Proposed | Low; others not asked |
| F-10 / P2 / 1A | None results are uncached, so they reach the database | Rate-limit owner confirms a limit | Observed; impact Assumed; deferred | Low; Larrynator not asked |
| F-11 / P2 / 1B | TTL starts at write, not at the validity read | Delete cache | Observed order; effect Inferred; fix Proposed | Medium; others not asked |
| F-12 / P2 / 1B | Eviction after revoke is skipped on raise or cancel | Only if caching: evict on every exit | Inferred; semantics unknown; deferred | Medium; Curlytron not asked |

### Proposed patch (not applied)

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

Before applying it, search callers and tests for a third argument, `now=` and `CACHE`. None were supplied, so compatibility is unknown.

**What the patch guarantees, if the assumption holds:** when `revoke(T)` returns normally, any `authenticate(T, db)` that *begins* afterwards, against the same token authority, returns None.

**What it does not guarantee:**
- A call already in flight may still return the user. Whether that is acceptable is an open decision.
- If `revoke` raises or is cancelled, whether the token is revoked is unknown.
- Fetch errors propagate to the caller, which must treat them as a denial.
- Expiry, disable and privilege freshness hold only if the fetch enforces them.

## 3. Decision gates and first strike

### First strike

Add this test, confirm that it **fails on the current code**, then apply the patch and confirm that it passes:

> With a fake `db`, authenticate a valid token T. Make T invalid **directly in the fake**, not through `revoke()`. Authenticate T again. Expect None and a total fetch count of 2.

It needs no clock and no infrastructure, and it fails for any token-result cache inside this function. It cannot see caching inside `db` or a lagging replica; G2 covers those.

### Decision Gates (all Proposed, none executed; all block release)

Moebot wrote these in phase 3. Larrynator and Curlytron did not review them. The orchestrator added the rollback condition to G4 from Moebot's phase 3 delta.

**G1. Revocation and freshness regression (empirical).**
- **Decision and claim:** release; no stale authorization survives (F-01 to F-04, F-08, F-09, F-12).
- **Method:** real `db` engine and a production-equivalent read path; separate OS processes for R5; barriers to force ordering; fault injection for R10 and R11. "B" is a call that begins after the change completes. "A" is a call already in flight.
- **Acceptance:** 13 cells, 30 trials each, 390 trials (provisional). All 390 must match the expected outcome.
- **Negative control:** run against the current code first. R1 must pass and R2 to R6 must fail; otherwise the harness proves nothing.
- **Value:** shows whether deletion closes the P0. **On failure:** block release.

| Cell | Sequence | Expected |
|---|---|---|
| R1 | Authenticate a valid, unrevoked token (success control) | Correct user |
| R2 | Authenticate, `revoke()`, B | None |
| R3 | A reads valid and pauses; `revoke()` completes; A resumes; B | B: None |
| R4 | `revoke()` pauses before commit; A reads valid; revoke completes; A resumes; B | B: None |
| R5 | Process 1 authenticates; process 2 revokes; B in process 1 | None |
| R6 | Authenticate; revoke in the database, bypassing `revoke()`; B | None |
| R7 | Authenticate; disable the account; B | None |
| R8 | Authenticate; expire the token in the database; B | None |
| R9 | Authenticate; reduce privilege; B | User with reduced privilege |
| R10 | Authenticate; `revoke_token` commits, then raises; B | None |
| R11 | Authenticate; `revoke_token` commits, then the task is cancelled; B | None |
| R12 | Same token string against two `db` objects holding different users | Each call returns its own database's user |
| R13 | Caller mutates the returned user; B | Database values, no mutation |

Open decision for R3 and R4: may A still return a user? A named product or security authority decides.

**G2. Database read consistency (artifact, plus one conditional test).**
- **Decision and claim:** release; `fetch_user_by_token` sees every committed revocation, expiry and disable.
- **Method:** inspect the `db` implementation for replicas, database-layer caches and stale snapshot isolation.
- **Acceptance:** a read that begins after the change commits observes it. If a replica serves reads, pause replication, revoke, authenticate: None in 30 of 30 trials.
- **Value:** tests the assumption the fix rests on. The `db` source was not supplied.
- **On failure:** route validity reads to the authoritative store, and block until then.

**G3. Load and database availability (operational capacity).**
- **Decision and claim:** release; the database can carry one read per authentication.
- **Method:** three workload cells below, provisional.

| Cell | Workload | Expected |
|---|---|---|
| W1 | One 30-minute run at measured peak rate P with a real token mix | Within latency and database capacity limits |
| W2 | One 30-minute run at 2 × P (synthetic) | Within the same limits |
| W3 | 30 trials: database unavailable for 60 s, then restored | No request authenticates during the outage; recovery needs no manual action |

- **Open decisions:** P, the p99 latency limit, the database capacity limit, acceptance of losing outage ride-through, and an owner for each.
- **Value:** prevents the unfixed cache being put back during an incident.
- **On failure:** add database capacity. Any cache proposal returns to review and must pass G1.

**G4. Rollout and compatibility (artifact).**
- **Decision and claim:** the release completes the remediation (F-01, F-05, F-06, F-07, F-11).
- **Acceptance:**
  - The deployment inventory shows no old-version process serving or running. Waiting 3600 s is not enough, because an old process keeps writing new entries.
  - A static search of the final artifact finds no module-level token store and no TTL.
  - Every caller that passes `now` is updated, or the parameter is kept.
  - Rollback restores F-01, so either require fix-forward or have a named authority accept that exposure in advance.
- **Value:** confirms the fix is actually what runs. Deployment and callers are unknown.
- **On failure:** F-01 stays open; do not report it fixed.

### Later hardening (does not block release)
- F-10: the rate-limiting owner confirms a limit on invalid-token attempts.
- If concurrent lookups are ever coalesced: suspend call A's fetch after it reads valid, complete `revoke`, start call B, release both. B must return None, and a valid token must still return its user. Coalescing without this would recreate F-02.

## 4. Evidence, mechanisms and adjudications

All anchors (`app/auth_cache.py:1-16`) were re-read at adjudication.

### Mechanisms
- **F-01.** A token authenticates and is stored for 3600 s (`:12`). `revoke` calls only the database (`:15-16`). Later hits return the cached user (`:6-8`). Hits do not extend the expiry. The control flow is observed; acceptance after revocation also assumes the database would now reject the token.
- **F-02.** A miss waits on the database (`:9`) holding a "valid" answer, the revocation completes, and the miss then writes the user with a fresh expiry (`:12`). This happens in the current code even for a token that was not cached at revocation time. **Adding `CACHE.pop(token)` does not fix it**, whether the pop runs before or after the database revoke.
- **F-03.** The dictionary is local to one process (`:3`). Other processes, and revocations by admin tools or other services, cannot clear it. Whether either exists is unknown.
- **F-11.** `now()` at `:12` runs after the lookup returns, so setting a TTL equal to an allowed revocation window would overshoot it by the lookup latency.
- **F-12.** A candidate fix that evicts after `await db.revoke_token` skips eviction if that call commits and then raises or is cancelled.

### Alternatives and principle assessment
- **Delete the cache (selected).** *First principles:* the requirement is that a revoked token stops authorizing; no stated need requires a second copy of validity. *SRP:* the database alone owns validity. *DRY:* the duplicate validity and expiry rule disappears.
- **Keep a cache (not selected):** shared revocation state, a profile-only cache, or a short TTL. *First principles:* each works around a copy that need not exist, with no load or latency need stated. *SRP:* each adds a second invalidation owner or needs a new validity-only interface. *DRY:* validity or its freshness rule stays in more than one place, except for a strictly profile-only cache.

If measured load later justifies caching, it needs: a stated maximum revocation delay approved by someone with authority; an expiry anchored before the fetch; handling of the in-flight write; invalidation that reaches every process and every revocation path (a per-hit shared check that denies when unreachable, or invalidation acknowledged by all processes before `revoke` returns); and eviction on every exit path. A generation counter bumped only before the revoke call is not enough. A profile-only cache must hold no roles, disable state or expiry.

### Challenges and rulings

| Challenge | Ruling | Effect |
|---|---|---|
| A generation bumped only before the revoke call still caches stale results | Accepted | Constrains any cache design |
| F-02 exists in current code, not only in a patched version | Accepted | F-02 applies today |
| Profile-only caching needs a validity-only read that is not shown | Accepted | Fallback not selected |
| Original invariant was too strong for calls already in flight | Accepted | Invariant covers calls that begin after `revoke` returns |
| A per-hit shared check may cost as much as the lookup | Revised | Plausible, unmeasured |
| A TTL equal to the allowed window overshoots it | Accepted | Registered as F-11 |
| Early checks missed other revocation paths, processes and the real database | Accepted | Added R5, R6 and G2 |
| Uncached invalid tokens are not a cache defect | Accepted | F-10 narrowed and deferred |
| Deletion raises read load and removes outage ride-through | Accepted | Added G3 |
| A write-time check misses entries written before another process revokes | Revised | Acknowledged invalidation is an alternative to a per-hit check |
| Eviction after the revoke call can be skipped | Accepted | Registered as F-12 |
| Phase 3, after the lock: waiting out the TTL does not retire old processes; rollback restores the flaw | Accepted | Added to G4 |

## 5. Finding dispositions and coverage

| id | parent_id | originating_round | mechanism | evidence_state (basis; support) | confidence | reachability | priority | status (adjudication; disposition) |
|---|---|---|---|---|---|---|---|---|
| F-01 | none | 1A (L-1, C-A, MB-1) | Revocation does not reach cache | Observed; Source-Checked | High | Token cached in a live process; deployment unknown | P0 | Accepted; Action planned |
| F-02 | F-01 | 1A (L-2, C-B, MB-2) | In-flight miss repopulates after revoke | Inferred; Source-Checked | Medium | Unknown | P1 | Accepted; Action planned |
| F-03 | F-01 | 1A (L-3, C-C, MB-3) | Process-local, misses external revocation | Inferred, topology Assumed; Source-Checked | High for code property | Unknown | P1 | Accepted; Action planned |
| F-04 | none | 1A (L-4, C-C, MB-4) | Stale user snapshot and expiry | Inferred; Source-Checked | Medium | Unknown | P1 | Accepted; Action planned |
| F-05 | none | 1A (L-5, C-F, MB-5) | Unbounded, no expired-entry removal | Observed; Source-Checked | Medium | Unknown impact | P2 | Accepted; Action planned |
| F-06 | none | 1A (L-6, C-G, MB-6) | Raw tokens retained as keys | Observed; Source-Checked | Medium | Unknown | P2 | Accepted; Action planned |
| F-07 | none | 1A (L-7, C-H, MB-8) | Wall-clock TTL | Inferred; Source-Checked | Medium | Unknown | P2 | Accepted; Action planned |
| F-08 | none | 1A (C-D) | Key omits `db` identity | Observed; Source-Checked | Medium | Unknown | P2 | Accepted; Action planned |
| F-09 | none | 1A (C-E) | Shared mutable user object | Inferred; Source-Checked | Low | Unknown | P2 | Accepted; Action planned |
| F-10 | none | 1A (MB-7) | None results never cached, reach database | Observed; Source-Checked | Low | Unknown | P2 | Revised; Deferred |
| F-11 | F-01 | 1B (C-I) | TTL anchored after the lookup | Observed order, Inferred effect; Source-Checked | Medium | Unknown | P2 | Accepted; Action planned |
| F-12 | F-01 | 1B (N-1, MB-9) | Candidate eviction skipped on raise or cancel | Inferred; Source-Checked | Medium | Unknown | P2 | Accepted; Deferred, applies only if a cache is kept |

History:
- F-02 wording was restored after 1B to say a pop on either side of the database revoke is insufficient.
- F-03 basis was clarified after 1B: process locality is observed, topology is assumed.
- F-10 was originally "unknown or revoked tokens are never cached"; narrowed because a previously cached token stays cached.
- One persona cited lines 36-37 and 17, which do not exist in the 16-line file. It corrected them to 15-16, 6-8 and 12; the mechanisms did not change.

**Coverage.** Inspected: the 16 lines, for invalidation paths, await interleavings, key scope, expiry, object sharing and growth. Not inspected (not supplied): callers, the `db` implementation, token issuance, transport, rate limiting, logging, deployment.

## 6. Unresolved disagreements and blind spots

No unresolved disagreement between the personas. Material unknowns:
- Whether the database read is current after a revocation (G2). If it is not, deleting the cache does not close the P0.
- How fast revocation must take effect. This review assumes immediately for new calls; no allowance is stated.
- Whether in-flight calls must also be denied (G1, R3 and R4).
- Process topology, other revocation paths, and whether this code is already deployed.
- Database load and availability without the cache (G3).
- Shared model family is likely, so the three personas may share blind spots.
