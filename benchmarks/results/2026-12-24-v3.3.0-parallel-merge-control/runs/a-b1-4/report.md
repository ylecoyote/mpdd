# Security review: `app/auth_cache.py`

## 1. Executive verdict and scope

**Do not release or adopt this code as it stands.** `revoke` never touches the cache, so a token that was already used keeps authenticating after revocation, for up to an hour after it was cached (longer in the race or clock cases below). **Recommended fix: delete the cache** and ask the database on every call. The main tradeoff is one lookup per authentication, and database capacity is unknown.

The verdict assumes that revocation is meant to take effect once `revoke` returns. If a delay is intended, a named owner must state the maximum and accept that risk.

- **Mode:** Mode A with relayed isolated workers. Each persona was one continuing agent. The orchestrator passed files only.
- **Roster:** Larrynator, Curlytron, Moebot. Shempomatic not active. No missing contributions, no retries.
- **Model family:** not reported to the orchestrator. Treat it as possibly shared; agreement is not independent corroboration.
- **Artifact:** the snippet in `task.md` (no version id). Line numbers count `import time` as line 1.
- **Breadth and evidence:** focused, source-only, decision stage assumed to be adoption/release. Code-path claims are Source-Checked. Nothing was executed or applied: runtime behavior is Inferred, every fix and check is Proposed.
- **Not inspected:** callers, the `db` implementation, deployment, configuration, logs, tests. None were supplied.

## 2. Prioritized action plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | Cache hit ignores revocation for up to 3600 s | Delete cache | Observed, Source-Checked; fix Proposed | High; consensus |
| F-02 / P1 / 1A | In-flight lookup re-caches a revoked token | Delete cache; eviction alone fails | Inferred, Source-Checked | High mechanism; consensus on deletion |
| F-03 / P1 / 1A | Other processes and direct `db` writes never invalidate | Delete cache | Process-local Observed; deployment Assumed | Deployment unknown; consensus on deletion |
| F-10 / P1 / 1A | `db` lookup might not reject revoked tokens | Confirm contract (G2) | Assumed; unknown | Low; all accept gating |
| F-04 / P1 / 1A | Fixed lifetime ignores token expiry | Delete cache; confirm `db` enforces expiry | Expiry semantics Assumed | Low-Medium |
| F-05 / P1 / 1A | Disabled users or changed roles stay stale | Delete cache; confirm `db` returns current data | Inferred | Medium |
| F-11 / P1 / 1B | Eviction after `await` skipped on error or cancel | Moot if deleted | Inferred, Source-Checked | Medium |
| F-13 / P2 / 3 | Callers might retain `user` past revocation | Search callers (G5) | Assumed; Pending | Low; only Curlytron asked |
| F-12 / P2 / 1B | Request coalescing would share pre-revocation results | Do not add it | Proposal risk, not in source | High |
| F-09 / P2 / 1A | No throttle or negative cache | Check upstream throttle; add no negative cache | Inferred | Medium-Low |
| F-06 / P2 / 1A | Cache grows without eviction or bound | Removed by deletion | Observed | High mechanism, low impact |
| F-07 / P2 / 1A | Raw tokens kept as dictionary keys | Removed by deletion | Retention Observed; exposure Assumed | Low-Medium |
| F-08 / P2 / 1A | Wall-clock step can extend entries | Removed by deletion | Inferred | Medium |

### Next actions, in order
1. **Hold release** of the current code.
2. **Write the G1 regression tests** and see them fail on the current source.
3. **Delete the cache** (patch below, Proposed).
4. **Get answers on `db`** (G2) and capacity (G3).
5. **Search callers** for `CACHE`, `now=` and retained `user` results (G5).
6. **Roll out completely** before calling F-01 closed (G4).

```python
import time

async def authenticate(token, db, now=time.time):  # `now` unused; drop after caller search
    return await db.fetch_user_by_token(token)

async def revoke(token, db):
    await db.revoke_token(token)
```

**Guarantee and its limit:** after `revoke(T)` returns successfully, every `authenticate(T)` started afterwards, in any process, returns `None`. This holds only if:
- a committed revocation is visible to every later fetch (no lagging replica or internal cache);
- the fetch returns `None` for revoked tokens (and for expired tokens and disabled users, where those exist) and current user data otherwise;
- lookup failures raise and never yield a user.

A request already in flight when the revocation commits can still be accepted once. A `revoke` that raises or is cancelled is unconfirmed; retry it (idempotent revocation is assumed).

### Only if load proves a cache is necessary
This is a new decision. An owner must first state a maximum revocation delay, then G1 to G3 are re-run on the new design.
- **Single-process containment:** before `await db.revoke_token`, do `BLOCKED.add(token); CACHE.pop(token, None)`. After the fetch in `authenticate`, write to the cache only if `token not in BLOCKED`, with no `await` between check and write. A blocked token is never cached again, whether revocation succeeds, raises or is cancelled.
- **What it does not fix:** F-03, F-04, F-05. `BLOCKED` grows with no proven safe expiry. It assumes one event loop. Curlytron and Moebot did not review it.
- **Also needed:** size bound, hashed keys, monotonic clock.
- **Recorded debt:** structural alternative is deletion. Deferral would rest on measured load. Obligation: meet the gates and the stated delay. Owner: unassigned, must be named. Remove the cache when the database can carry the load.
- **Not selected:** caching the profile while checking validity on each request needs a `db` operation the source does not show and has no demonstrated saving. A shared invalidation channel needs an owner, a staleness bound and defined behavior when it is down.

## 3. Decision gates and first strike

**First strike:** write the R1 to R3 tests from G1 against the current source. They are expected to fail, which would turn F-01 and F-02 from inferred into reproduced and give the fix a test that can detect a wrong patch. This review did not run them.

All gates are Proposed and unexecuted. G1 to G4 come from Moebot's phase 3; the orchestrator added G5, which no persona reviewed.

### G1: revocation ordering (F-01, F-02, F-11, F-12)
- **Decision:** may the fix close F-01?
- **Claim:** `authenticate` calls started after revocation commits are rejected.
- **Method:** fake `db` with barriers; 5 cells, 1 trial each because order is forced. T is the token; C1 to C3 are `authenticate` calls.

| Cell | Start state | Sequence | Expected |
| --- | --- | --- | --- |
| R1 | T cached | `revoke` returns; authenticate | `None` |
| R2 | cache empty | C1 reads valid and is held; `revoke` returns; C2 starts; release C1; C3 | C2, C3 `None`; C1 not asserted |
| R3 | cache empty | `revoke` held before commit; C1 completes; release `revoke`; C2 | C2 `None` |
| R6 | T cached | `revoke_token` commits then raises; authenticate | caller sees error; `None` |
| R7 | T cached | `revoke_token` commits, `revoke` cancelled; authenticate | `None` |

- **Accept:** 5 of 5. R1 to R3 must fail on the current source. R2, R6, R7 must fail against a variant that only pops after the await, and R3 against one that only pops before it.
- **Value / if it fails:** rejects eviction-only patches; hold release.

### G2: real read path (F-01, F-03, F-04, F-05, F-10)
- **Decision:** is deleting the cache sufficient?
- **Claim:** the production lookup, including replicas and any `db`-side cache, reflects committed changes.
- **Method:** prime T through `authenticate` in process A, commit the change from process B, call `authenticate` in A immediately. 6 cells x 30 trials (provisional), fresh token and user per trial.

| Cell | Change | Expected |
| --- | --- | --- |
| E1 | `revoke()` | `None` |
| E2 | revocation written directly to `db` | `None` |
| E3 | token expires | `None` |
| E4 | user disabled | `None` |
| E5 | user deleted | `None` |
| E6 | role downgraded | new role returned |

- **Accept:** all 30 in every applicable cell. A cell is not applicable only by a recorded owner decision. The owner must confirm E4 to E6 as requirements.
- **Value / if it fails:** answers F-10; fix the read path and hold release.

### G3: load and failure behavior
- **Decision:** can every request go to `db`?
- **Claim:** `db` carries peak authentication load, and lookup failures never authenticate.

| Cell | Condition | Trials | Expected |
| --- | --- | --- | --- |
| L1 | stated peak request rate | 3 runs | within latency, error and headroom limits |
| L2 | 2x peak (provisional) | 3 runs | same limits, or bounded rejection |
| D1 | lookup raises | 1 | no user returned |
| D2 | lookup hangs | 1 | no user; fails within stated deadline |
| D3 | `revoke_token` raises before commit | 1 | caller gets the error, never success |

- **Accept:** every run of all 5 cells.
- **Open decisions:** peak rate, run duration, latency, error and headroom limits, lookup deadline. The patch sets no deadline, so D2 needs one in the `db` layer or caller.
- **Value / if it fails:** decides whether a cache is needed; hold deployment and take the retention decision above.

### G4: artifact and rollout (F-01, F-03)
- **Decision:** may revocation be declared effective in production?
- **Claim:** no running instance keeps a validity answer in this module.
- **Method:** (a) diff review: no cache, memoization or request coalescing; (b) inventory instances by version and probe each with a test token revoked after rollout. One cell per instance, one probe each.
- **Accept:** zero pre-fix instances and every probe rejected. Old processes in a rolling deploy still accept cached revoked tokens.
- **Value / if it fails:** catches stragglers; terminate them, F-01 stays open. Restarting processes clears entries but does not fix the code.

### G5: retention by callers (F-13)
- **Decision:** does the revocation guarantee hold end to end?
- **Claim:** no caller reuses the returned `user` as proof of authentication beyond the request.
- **Method:** search callers for memoization, session storage and long-lived connections.
- **Accept:** none found, or each calls `authenticate` again before every protected operation and denies on `None` or error.
- **Value / if it fails:** finds revocation bypasses outside this file; hold the revocation claim for those paths.

### Later hardening (non-blocking)
F-09: confirm an upstream throttle and load-test an invalid-token flood. Also keep a regression test that fails if a repeat call skips `db`.

## 4. Evidence, mechanisms and adjudications

- **F-01:** `:15-16` only calls `db.revoke_token`. `:6-8` returns `entry["user"]` without consulting `db`. `:12` sets a 3600 s lifetime. A holder authenticates once, the token is revoked, and later calls in that process still succeed until expiry.
- **F-02:** call A misses and awaits `:9`, reading pre-revocation state. Revocation completes, including any eviction. A resumes and writes a fresh 3600 s entry at `:12`. Evicting before the await at `:16` can also be refilled. Real likelihood depends on unknown timing and `db` semantics.
- **F-03:** `CACHE` (`:3`) belongs to one process. Revocation in another process, or written directly to `db`, never clears it.
- **F-04 / F-05:** the lifetime at `:12` ignores token expiry, and the returned object is a snapshot. Whether tokens expire or `user` carries privileges is unknown.
- **F-06 to F-08:** nothing deletes or caps entries; only accepted tokens are inserted (`:9-11`). Raw tokens are the keys. Expiry uses `time.time` (`:5`, `:7`, `:12`).

**Principle check (deletion versus keeping the cache).** The requirement is that revoked tokens stop working, and the second copy of validity is what creates F-01 to F-03. Deletion leaves `db` as the single owner and one validity rule. Eviction, fences or shared invalidation keep the copy and add state and coordination. No latency requirement was supplied to justify that.

| Challenge | Ruling | Effect on the recommendation |
| --- | --- | --- |
| Deletion fixes expiry and stale users only if `db` enforces them | Accepted | F-04, F-05 removal conditional on G2 |
| Deletion raises `db` load; an outage now rejects all requests | Accepted | G3 added |
| Removal does not worsen invalid-token floods (they already reach `db`) | Accepted | F-09 narrowed to existing behavior |
| In-flight calls are outside the guarantee | Accepted | Guarantee worded as calls started afterwards |
| Eviction after the await is skipped on error or cancel | Accepted | F-11; G1 R6, R7 |
| Fake-`db` tests can pass while replicas serve stale reads | Accepted | G2 added |
| Single-flight can recreate the race without a cache | Accepted | F-12; not to be added |
| Unfiltered `db` lookup should be a separate P0 | Revised | P1 with a release gate, since unestablished |
| Profile cache as the fallback design | Revised | Contingent only, not selected |
| Shared invalidation as a cheap fallback | Accepted as challenge | Needs owner, bound, outage behavior |
| Generation fence for a kept cache | Revised | Replaced by the simpler one-way blocked set |

## 5. Finding dispositions and coverage

Aliases: L = Larrynator, CUR = Curlytron, M = Moebot. Round 1A unless noted.

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | - | 1A: L-1, CUR-1, M-1 | revoke leaves cache entry | Observed; Source-Checked | High | one process, after one use | P0 | Accepted; Action planned |
| F-02 | - | 1A: L-2, CUR-2, M-2 | in-flight refill | Inferred; Source-Checked | High mechanism | Unknown | P1 | Accepted; Action planned |
| F-03 | - | 1A: L-3, CUR-2, M-3 | per-process cache, other writers | Observed and Assumed; Source-Checked | High mechanism | Unknown | P1 | Accepted; Action planned |
| F-04 | - | 1A: L-4, CUR-4, M-6 | lifetime ignores expiry | Assumed; Source-Checked (lifetime only) | Low-Medium | Unknown | P1 | Revised; Action planned |
| F-05 | - | 1A: L-5, CUR-5, M-6 | stale user data | Inferred; Source-Checked | Medium | Unknown | P1 | Revised; Action planned |
| F-06 | - | 1A: L-6, CUR-6, M-4 | unbounded growth | Observed; Source-Checked | High, low impact | depends on token issuance | P2 | Accepted; Action planned |
| F-07 | - | 1A: L-7, CUR-7, M-7 | raw tokens retained | Observed; Source-Checked | Low-Medium | needs memory disclosure | P2 | Accepted; Action planned |
| F-08 | - | 1A: L-8, CUR-8, M-8 | wall-clock expiry | Inferred; Source-Checked | Medium | Unknown | P2 | Accepted; Action planned |
| F-09 | - | 1A: M-5 | no throttle or negative cache | Inferred; Source-Checked | Medium-Low | Unknown | P2 | Revised; Deferred |
| F-10 | - | 1A: stated unknowns (M, CUR-3, L-3) | lookup may accept revoked tokens | Assumed; Unreviewed | Low | Unknown | P1 | Accepted as unknown; Action planned |
| F-11 | F-01 | 1B: M-9, LC-3 | eviction skipped on error or cancel | Inferred; Source-Checked | Medium | only if cache kept | P1 | Accepted; Action planned |
| F-12 | F-09 | 1B: CUR-9 | single-flight shares old result | Inferred; Source-Checked | High if coalescing is naive | not in current code | P2 | Accepted; Action planned |
| F-13 | - | 3: CUR-10 | callers retain `user` | Assumed; Unreviewed | Low | Unknown | P2 | Pending; Unresolved |

History: F-04 was submitted by Larrynator as Inferred/Medium and registered as Assumed/Low-Medium (accepted by Larrynator). Moebot's 1A mixed two line-numbering schemes; anchors were normalized with unchanged mechanisms, and Moebot confirmed this.

**Coverage:** inspected the whole snippet for revocation, concurrency, expiry, resource use and token handling. Excluded everything outside it. This is a focused review, not an exhaustive one.

## 6. Unresolved disagreements and blind spots

- No open disagreement on the first-choice fix. The open question is whether real load forces a cache; G3 answers it.
- Unknown: `db` revocation and read consistency, token expiry, contents of `user`, process count, other revocation paths, callers, request rate, upstream rate limits, and how errors are handled above this module.
- Who owns the risk and the gates is not identified.
- The personas may share a model family, so they may share blind spots.

**Most useful next action:** run the G1 tests R1 to R3 against the current code, once execution is authorized.
