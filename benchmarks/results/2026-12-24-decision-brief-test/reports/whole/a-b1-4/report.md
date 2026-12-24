# Security review: `app/auth_cache.py`

## Part 1: Decision brief

### Recommendation

Do not release this code as it is. Remove the token cache so that every authentication asks the database, and treat revocation as fixed only after the database's read path, its capacity and the rollout have been checked.

### Why

1. **Revoking a token does not stop it working.** `revoke` tells the database but leaves the cached entry in place, and a cached entry is accepted without asking the database. Anyone who used a token before it was revoked, including someone who stole it, can keep using it in that process for up to 3600 seconds after the entry was written.
2. **Just deleting the entry inside `revoke` is not enough.** A lookup already waiting on the database can read the token as valid, resume after the revocation, and write a fresh 3600-second entry. An entry removal placed after the database call is also skipped if that call fails or is cancelled, even though the revocation may already have been saved.
3. **Each process has its own cache.** A revocation handled by one process, or written straight to the database, would not clear the others. Whether you run several processes or have other ways to revoke is unknown.
4. **The cache may also hide other changes.** It ignores any token expiry, and it keeps returning the stored user after that user is disabled, deleted or has a role changed. This matters if tokens expire or the user object carries permissions.

Removing the cache deals with all of these without adding new state, provided the database lookup itself rejects revoked and expired tokens and returns current user data. No load figure or speed requirement was supplied that would justify keeping the cache.

### What to do

All of this is proposed. Nothing has been changed or run. Steps 1 to 7 block calling the problem fixed.

1. **Start here: confirm what the database lookup guarantees.** After a successful revocation, can `fetch_user_by_token` still return the user, through a lagging replica or its own cache? Does it reject expired tokens and disabled or deleted users, return the current role, and raise an error rather than return a user when it cannot decide? This decides whether removing the cache is enough.
2. **Remove the cache.** `authenticate` becomes `return await db.fetch_user_by_token(token)`, and `CACHE` goes. Search callers and tests for `CACHE` and `now=` first.
3. **Test revocation under awkward timing**, with a fake database: revoke after a token has been used; revoke while a lookup is waiting; authenticate while a revocation is waiting; and a revocation that is saved and then errors or is cancelled. Confirm the token works before revocation and is rejected on calls started afterwards. See each test fail on the current code.
4. **Test against the real database read path.** Change things from a second process and check the first at once: revocation through `revoke`, revocation written directly, token expiry, user disabled, user deleted, role lowered. The proposed count is 30 trials each, all of which must pass.
5. **Check that the database can take the load.** Set the peak authentication rate and the limits for latency, errors and spare database capacity, then test at that rate and at twice it. Set a lookup time limit: neither the current code nor the proposed change has one.
6. **Search for callers that keep the returned user**, for example in sessions or long-lived connections. They would outlive a revocation even with the cache gone.
7. **Roll out completely.** Old processes keep accepting cached revoked tokens until they exit. Replace all of them, then probe each with a test token revoked after the rollout.

If a revoked token must be shut out from a running deployment now, restarting every process clears the cached entries. This is temporary: the cache fills again.

One further item can wait: checking for rate limiting against floods of invalid tokens. Do not add caching of failed lookups or merging of simultaneous lookups to handle load; merging can give a caller who arrives after a revocation an answer fetched before it.

### What would change this

- **The database lookup accepts revoked or expired tokens, or reads stale data.** Removing the cache would then not be enough; the read path must be fixed too.
- **The database cannot carry the load.** Release stays on hold until a named owner states how long a revoked token may keep working. A cache design would then need fresh review and the tests re-run. A stopgap that blocks revoked tokens from being cached again was sketched, but it covers only one process, grows without a known safe limit, and was not reviewed by the other two reviewers.
- **Tokens never expire, or the user object carries nothing that affects access.** The matching concerns in reason 4 would drop away. The revocation problem would not.

Even after the fix, a request already waiting on the database when the revocation is saved can still be accepted once.

### How far to trust it

The code was read, not run. The flaw in reason 1 follows directly from the code. The timing and multi-process problems are reasoned from it and have not been reproduced. The database code, callers, deployment, token expiry and traffic were not supplied. Three reviewers worked separately at first and agreed on the main flaw and on removing the cache; their agreement is not a test, and the models they ran on were not recorded, so they may share blind spots.

Full detail is in the review record below.

---

## Part 2: Review record

### 1. Verdict & Scope

**Verdict:** hold release on F-01; delete the cache, conditional on gates G1 to G5.

| Item | Value |
| --- | --- |
| Execution mode | Mode A, relayed isolated workers |
| Active personas | Larrynator, Curlytron, Moebot |
| Missing personas | None. Shempomatic not active, so no concepts and no 1C |
| Contributions | 1A, 1B, 3 received from all three |
| Iteration 2 | Skipped: No Material Friction |
| Model-family mix | Not recorded; no family diversity is claimed |
| Artifact | Python snippet in `task.md`, as supplied; no other version id |
| Line numbering | `app/auth_cache.py:N`, `import time` = 1, blank lines counted |
| Breadth / stage | Focused; adoption/release (assumed) |
| Mode of analysis | Artifact Mode, source only |
| Achieved evidence | Code-path claims Source-Checked. Runtime consequences Inferred. All fixes and checks Proposed; implementation unverified |

Anchors re-read by the orchestrator at adjudication: `:3` (module dict), `:6-8` (hit returns without `db`), `:9` and `:12` (await, then unconditional 3600 s write), `:9-11` (invalid tokens query `db`, not cached), `:15-16` (revoke only calls `db`). Nothing about `db`, callers or deployment could be re-read.

### 2. Prioritized Action Plan

"All" means all three personas supported the mechanism, priority and first-choice remedy. Check status is Proposed throughout.

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | Revocation leaves cached entry accepted | Delete cache | Source-Checked path; G1, G2, G4 | High; All |
| F-02 / P1 / 1A | In-flight fill re-caches revoked token | Delete cache | Inferred; G1 R2, R3 | High possible, Medium practical; All |
| F-03 / P1 / 1A | Other processes and writers never invalidate | Delete cache | Deployment Assumed; G2 E2, G4 | High mechanism; All |
| F-04 / P1 / 1A | Fixed lifetime ignores token expiry | Delete; `db` enforces expiry | Expiry Assumed; G2 E3 | Low-Medium; All |
| F-05 / P1 / 1A | Cached user hides account changes | Delete; `db` returns current user | Inferred; G2 E4-E6 | Medium; All |
| F-10 / P1 / 1A | `db` read path may accept stale tokens | Establish one validity contract | Assumed; G2 | Low; All |
| F-11 / P1 / 1B | Raise or cancel skips post-await eviction | Delete; constraint on retained cache | Inferred; G1 R6, R7 | Medium; Curlytron not asked |
| F-06 / P2 / 1A | Cache unbounded, expired entries retained | Delete cache | Source-Checked, impact Inferred; G4 | High mechanism, Low impact; All |
| F-07 / P2 / 1A | Raw tokens retained in memory | Delete cache | Exposure Assumed; G4 | Low-Medium; All |
| F-08 / P2 / 1A | Wall clock can extend entries | Delete cache | Inferred; G4 | Medium; All |
| F-09 / P2 / 1A | No throttle visible for lookups | Check upstream limit; no negative cache | Inferred; G3, Later Hardening | Medium-Low; All |
| F-12 / P2 / 1B | Single-flight would share pre-revocation result | Do not coalesce lookups | Inferred; G1 R2, G4 | High if naive; Larrynator not asked |
| F-13 / P2 / 3 | Callers may retain user past revocation | Caller search; re-authenticate | Assumed; G5 | Low; only Curlytron raised it |

**Deletion patch (Proposed, not applied).** `CACHE` is removed. The `now` parameter is kept until a caller search shows it can go.

```python
import time

async def authenticate(token, db, now=time.time):  # `now` unused; kept for callers
    return await db.fetch_user_by_token(token)

async def revoke(token, db):
    await db.revoke_token(token)
```

**Invariant and boundary:** once `revoke(T)` returns successfully, every `authenticate(T)` started afterwards, in any process, returns `None`. This depends on the `db` contract below. In-flight calls are excluded. A `revoke` that raises or is cancelled guarantees nothing: treat it as unconfirmed and retry (idempotent revoke is Assumed).

**Required `db` contract (unverified, F-10):**
- A successful `revoke_token` is visible to every later fetch, with no lagging replica or internal cache.
- `fetch_user_by_token` returns current user data only for an unrevoked and, where those concepts exist, unexpired token of an enabled user; otherwise `None`.
- If it cannot decide, it raises and never yields a user. Callers deny on `None` or exception, with no stale fallback. The `db` layer alone owns these rules.

**Callers (F-13):** do not store the returned `user` as proof of authentication. A long-lived connection calls `authenticate` again before each protected operation and closes on `None` or exception.

**Containment, only if a cache is retained (not the recommendation).** Before `await db.revoke_token`, do `BLOCKED.add(token); CACHE.pop(token, None)`. After the fetch, write only if `token not in BLOCKED`, with no `await` between check and write. This covers raise and cancellation without `finally`.

| Token state | Event | Next state | Cache effect |
| --- | --- | --- | --- |
| cacheable | successful fetch | cacheable | fill |
| cacheable | revoke entered | blocked | evict |
| blocked | fetch returns, any start time | blocked | no fill |
| blocked | revoke succeeds, raises or is cancelled | blocked | none |

Limits: assumes one event loop; F-03, F-04 and F-05 remain; unreviewed by Curlytron and Moebot.
- **Debt:** `BLOCKED` adds revocation state to this module and grows without a proven safe expiry.
- **Structural alternative:** delete the cache.
- **Deferral rationale:** only a failed G3 would justify deferring it.
- **Accountable owner:** none named; one is required before this is adopted.
- **Removal condition:** remove `BLOCKED` with the cache once `db` can carry every lookup.

### 3. Decision Gates & First Strike

**First strike:** inspect the production `db.fetch_user_by_token` and `db.revoke_token` implementations against the contract above, including replica routing and caching. Expected value: it decides whether deletion is sufficient (F-10, F-04, F-05) and is cheaper than the full G2 run. It does not replace G2.

All gates block release. All are **Proposed**, none executed. G1 to G4 come from Moebot's phase 3 reply and were not reviewed by the other personas. G5 and the positive controls marked † were added at synthesis without persona review. Counts and thresholds marked provisional are Assumed.

#### G1: Revocation ordering (F-01, F-02, F-11, F-12)

- **Decision:** may the fix close F-01?
- **Claim:** `authenticate` calls started after revocation commits are rejected.
- **Method:** fake `db` with barriers; 5 cells, 1 trial each (order is forced).

| Cell | Start state | Sequence | Expected |
| --- | --- | --- | --- |
| R1 | T cached (primed) | `revoke` returns; authenticate | `None` |
| R2 | cache empty | C1 fetch reads valid, held; `revoke` returns; C2 starts; release C1; C3 | C2, C3 `None`; C1 not asserted |
| R3 | cache empty | `revoke` held before commit; C1 completes; release `revoke`; C2 | C2 `None` |
| R6 | T cached (primed) | `revoke_token` commits then raises; authenticate | error reaches `revoke` caller; `None` |
| R7 | T cached (primed) | `revoke_token` commits, `revoke` then cancelled; authenticate | `None` |

- **Controls:** † every priming call, and R3's C1, must return the user, so a fix that rejects everything fails. R1-R3 must fail on the current source. R2, R6 and R7 must fail against a scratch variant that only pops after the await; R3 against one that only pops before it. A cell never seen failing does not count.
- **Accept:** 5 of 5 cells as expected.
- **Value / on failure:** rejects eviction-only patches; hold release.

#### G2: Real read path (F-01, F-03, F-04, F-05, F-10)

- **Decision:** is cache deletion sufficient?
- **Claim:** the production read path, including replicas and any `db`-side cache, reflects committed changes.
- **Method:** prime T through `authenticate` in process A (†must return the user), commit the change from process B, call `authenticate` in A immediately. 6 cells x 30 trials = 180 trials (provisional), fresh token and user per trial.

| Cell | Change | Expected |
| --- | --- | --- |
| E1 | `revoke()` | `None` |
| E2 | revocation written directly to `db` | `None` |
| E3 | token expires | `None` |
| E4 | user disabled | `None` |
| E5 | user deleted | `None` |
| E6 | role downgraded | user with the new role |

- **Accept:** 30 of 30 in every applicable cell. A cell is N/A only by recorded owner decision (for example, tokens never expire).
- **Open decisions:** owner confirmation of E4-E6 outcomes as requirements.
- **Value / on failure:** answers F-10; deletion alone is not a fix, so fix the read path and hold release.

#### G3: Load and failure behaviour of deletion

- **Decision:** can every request go to `db`?
- **Claim:** `db` carries peak authentication load, and lookup failures never authenticate.
- **Method:** 5 cells.

| Cell | Condition | Trials | Expected |
| --- | --- | --- | --- |
| L1 | stated peak request rate | 3 runs | within latency, error, headroom limits; †valid tokens authenticate |
| L2 | 2x peak (provisional) | 3 runs | same limits, or bounded rejection |
| D1 | lookup raises | 1 | no user returned |
| D2 | lookup hangs | 1 | no user; fails within stated deadline |
| D3 | `revoke_token` raises before commit | 1 | caller receives the error, never success |

- **Accept:** every run of every cell as expected.
- **Open decisions:** peak rate, run duration, latency, error and headroom limits, lookup deadline. The source sets none, and the deletion patch adds no deadline, so D2 needs one from the `db` client or a further change.
- **Value / on failure:** decides whether a cache is needed; hold deployment of deletion and require an owner-stated maximum revocation delay. G1-G3 are then re-run on the new design, and G4(a) must be rewritten for it.

#### G4: Artifact and rollout (F-01, F-03; also closes F-06, F-07, F-08, F-12 for this module)

- **Decision:** may revocation be declared effective in production?
- **Claim:** no running instance, and nothing in this module, retains a validity answer.
- **Method:** (a) review the diff: no `CACHE`, memoisation or request coalescing; (b) inventory instances by version, then probe each with a test token revoked after rollout (†accepted before revocation). One cell per instance, cell ID = instance ID, one probe each.
- **Accept:** (a) holds, zero pre-fix instances, every probe rejected.
- **Value / on failure:** catches stragglers; terminate stale instances, F-01 stays open.

#### G5: Callers retaining the user (F-13)

- **Decision:** can any caller keep access after revocation despite the fix?
- **Claim:** no caller reuses a returned `user` as proof of authentication beyond the request or protected operation.
- **Method:** static search of all callers of `authenticate` in the deployed code; inspect session, middleware memo and long-lived connection handling.
- **Accept:** every caller listed, none reuses the result; any long-lived connection re-authenticates before each protected operation.
- **Value / on failure:** finds revocation gaps outside this file; fix the caller and hold release.

#### Later Hardening (non-blocking)

- F-09: check for an upstream throttle and load-test an invalid-token flood; no negative cache.
- If a cache is ever retained: size bound, hashed keys and a monotonic clock (F-06, F-07, F-08).

### 4. Evidence, Mechanisms & Adjudications

**Mechanisms**
- **F-01:** `authenticate(T)` fills `CACHE[T]` at `:12`; `revoke(T)` (`:15-16`) only calls `db.revoke_token`; later calls return at `:7-8` while `expires > now()`.
- **F-02:** A misses and awaits at `:9` after `db` has read T as valid; B's revoke completes, including any eviction; A resumes and writes at `:12` with a new 3600 s lifetime. Evicting before the await at `:16` is also refillable. Not live apart from F-01 today; it defeats the obvious patch.
- **F-03:** `CACHE` (`:3`) is per process. Multiple processes and out-of-band revocation are Assumed.
- **F-11:** a commit followed by raise, timeout or cancellation at `:16` skips anything placed after the await.
- **F-12:** a risk of a proposed load fix, not present in the source.

**Principle assessment, then ruling**
- **Delete vs. keep.** First Principles: revoked tokens must stop working, and the second copy of validity creates F-01 to F-03; no latency requirement was supplied. SRP: `db` becomes the only owner of validity. DRY: one validity rule. Cost: a lookup on every request, capacity unknown. **Selected: delete.**
- **Generation fence, eviction, shared invalidation.** They compensate for the copy, add state and coordination, and leave validity split. **Containment only.**
- **Profile cache with per-request validity check.** Needs a `db` operation not in the source, keeps user state in two places, no evidence of savings. **Not selected.**
- **Negative cache, single-flight.** Add validity-adjacent state with no load requirement. **Rejected.**
- **`BLOCKED` set (phase 3).** Still compensates for a second copy; adds revocation state here; process-local. Simpler than the generation fence and covers raise and cancellation, but grows without proven expiry. **Replaces the fence as containment only.**
- **Single `db` validity contract.** Accepted, tested by G2.

**Challenges** (a ruling of Accepted means the challenge was upheld)

| Challenge | Ruling | Effect |
| --- | --- | --- |
| LC-1: deletion removes F-04/F-05 only if fetch enforces them | Accepted | Removal conditional on F-10 |
| LC-2: profile cache lacks evidence | Accepted | Not selected |
| C3: profile cache "if a cache is required" | Revised | Contingent only: needs validity-only operation and measured saving |
| LC-3: fence needs pre-fetch capture, `finally`, adds state | Accepted | Containment only; later replaced by `BLOCKED` |
| LC-4: guarantee covers only later-started calls | Accepted | Gate wording narrowed |
| MC-1: deletion needs capacity and fail-closed check | Accepted | G3 added |
| MC-2: shared fence needs owner, staleness bound, outage behaviour | Accepted | Conditions on any shared design |
| MC-3 / M-9: post-await eviction skipped | Accepted | F-11 registered |
| MC-4: fake `db` checks can miss stale reads | Accepted | G2 added |
| C1: removal does not worsen invalid-token floods | Accepted | F-09 narrowed to extra valid-token lookups |
| C2 / CUR-9: single-flight can return pre-revocation result | Accepted | F-12 registered; coalescing rejected |
| C4: F-10 is not an established blocker | Accepted | P1, held by gate |

The source has no `try`/`except`, so lookup errors propagate out of `authenticate`; how callers handle them is unknown.

**Dissent and trade-offs**
- Curlytron proposed removing the `now` parameter and `import time`; Larrynator proposed keeping the signature. Kept until a caller search, since no callers were supplied.
- Curlytron's contingent profile cache is retained only in the revised form above.
- Whether load forces a cache is open and needs G3 evidence.
- Deletion trades lower database load and tolerance of short `db` outages for correct revocation. During an outage, tokens the cache would have served are rejected.

### 5. Finding Dispositions & Coverage

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | - | 1A | revoke does not invalidate | Observed path, Inferred runtime; Source-Checked | High | one process after prior use; callers unknown | P0 | Accepted; Action planned |
| F-02 | - | 1A | in-flight refill | Inferred; Source-Checked path | High possible, Medium practical | Unknown | P1 | Accepted; Action planned |
| F-03 | - | 1A | per-process cache, other writers | Observed local, Assumed deployment; Source-Checked | High mechanism | Unknown | P1 | Accepted; Action planned |
| F-04 | - | 1A | expiry ignored | Assumed expiry; Source-Checked lifetime only | Low-Medium | Unknown | P1 | Revised; Action planned |
| F-05 | - | 1A | stale user snapshot | Inferred; Source-Checked path | Medium | Unknown | P1 | Revised; Action planned |
| F-06 | - | 1A | unbounded, no sweep | Observed, Inferred impact; Source-Checked | High mechanism, Low impact | depends on token issuance | P2 | Accepted; Action planned |
| F-07 | - | 1A | raw tokens retained | Observed retention, Assumed exposure; Source-Checked retention | Low-Medium | needs separate memory disclosure | P2 | Accepted; Action planned |
| F-08 | - | 1A | wall-clock expiry | Inferred; Source-Checked path | Medium | Unknown | P2 | Accepted; Action planned |
| F-09 | - | 1A | no negative cache, single-flight or visible throttle | Inferred; Source-Checked path | Medium-Low | upstream limits unknown | P2 | Revised; Action planned |
| F-10 | - | 1A | `db` may not reject authoritatively | Assumed; Unreviewed | Low | Unknown | P1 | Accepted as unknown; Action planned |
| F-11 | F-01 | 1B | eviction skipped on raise/cancel | Inferred; Source-Checked path | Medium | only cache-keeping fixes | P1 | Accepted; Action planned |
| F-12 | F-09 | 1B | single-flight shares old result | Inferred; Source-Checked path | High if naive | not in current source | P2 | Accepted; Action planned |
| F-13 | - | 3 | callers retain user | Assumed; Unreviewed | Low | no caller supplied | P2 | Pending; Action planned |

**Aliases:** F-01 = L-1, CUR-1, M-1. F-02 = L-2, CUR-2 chain A, M-2. F-03 = L-3, CUR-2 chain B, M-3. F-04 = L-4, CUR-4, M-6 (part). F-05 = L-5, CUR-5, M-6 (part). F-06 = L-6, CUR-6, M-4. F-07 = L-7, CUR-7, M-7. F-08 = L-8, CUR-8, M-8. F-09 = M-5. F-10 = Moebot's stated limit, CUR-3 assumption, L-3 assumption. F-11 = M-9, LC-3. F-12 = CUR-9. F-13 = CUR-10.

**History**
- F-04: L-4 said Inferred / Medium; registered Assumed / Low-Medium, which Larrynator accepted. The fixed lifetime at `:12` is Observed; token expiry is Assumed.
- F-07: CUR-7 said Observed / Medium; registered with exposure Assumed, Low-Medium, which Curlytron accepted.
- F-04, F-05: revised so that their removal by deletion is conditional on F-10.
- F-09: revised per C1.
- F-10: Moebot first called an unfiltered lookup a separate P0; accepted P1 with a gate.
- Moebot's 1A mixed line numberings; normalized with mechanisms unchanged.
- F-13: registered in phase 3, not challenged or re-read, so Pending.

**Coverage (focused review):** inspected the 16-line snippet and the task statement. Not inspected: `db` implementation and schema, callers, tests, deployment configuration, rate limiting, logging, token generation and format, transport. No code executed, no searches of a codebase (none supplied), no runtime checks.

### 6. Unresolved Disagreements & Remaining Blind Spots

- No material disagreement on the verdict or first-choice remedy.
- Material unknowns: `db` consistency and validity semantics (G2), load (G3), deployment and other revocation writers (G2, G4), caller behaviour (G5).
- The `BLOCKED` containment, gates G1-G5 and F-13 had limited or no cross-review.
- Model families were not recorded, so shared blind spots across personas cannot be ruled out.
