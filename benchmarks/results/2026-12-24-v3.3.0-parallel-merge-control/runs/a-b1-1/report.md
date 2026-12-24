# Authorization cache security review: `app/auth_cache.py`

## 1. Executive verdict and scope

**Do not adopt this module as written.** `revoke()` (:15-16) updates only the database. `authenticate()` (:6-8) keeps accepting a cached token without asking the database, for up to 3600 s after the entry was written. That revoked bearers must stop authenticating is inferred from the existence of `revoke`; the task states no revocation latency target.

**Recommended fix (R1): delete the positive cache.** It removes this module's stale copy of the validity decision. The main tradeoff is one database lookup per authentication, and the load is unmeasured. R1 restores revocation only if the token store itself rejects revoked tokens consistently, which is unknown (gate G3).

| Item | Value |
|---|---|
| Execution mode | A, isolated workers, relayed through files by the main session |
| Active personas | Larrynator, Curlytron, Moebot |
| Missing personas | None required. Shempomatic not activated (focused security review) |
| Model-family mix | Not reported to the orchestrator; assume one shared family and correlated blind spots |
| Artifact | Python block in `task.md`, sha256 prefix `0fd351154f6c354f`; line 1 is `import time` |
| Breadth | Focused, source-only; not comprehensive or exhaustive |
| Decision stage | Adoption (assumed) |
| Achieved evidence | Source-Checked code shape. All fixes and checks Proposed. Nothing executed or changed |

## 2. Prioritized action plan

In order:

1. Hold adoption (F-01).
2. Apply R1, after checking callers of `now` and any outside use of `CACHE`.
3. Confirm the token store's behaviour (G3) and the required revocation guarantee (G1).
4. Pass the module tests (M1) and clear the remaining gates.

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
|---|---|---|---|---|
| F-01 / P0 / 1A | Revoked token still authenticates from cache | R1 | Observed; Source-Checked; fix Proposed | High; all three, see note |
| F-02 / P1 / 1A | In-flight lookup re-caches a revoked token | R1 | Inferred; Source-Checked; Proposed | High possibility, frequency unknown; all three |
| F-02a / P1 / 1B | Failed or cancelled revoke skips eviction | R1 | Inferred; applies to patched cache | Medium; late-commit detail not re-polled |
| F-03 / P1 / 1A | Other processes and revocation paths never reach cache | R1, then G1, G3 | Locality Observed; topology Assumed | High mechanism; all three |
| F-04 / P1 / 1A | Cache TTL ignores token expiry | R1, then G3 | Inferred; expiry semantics unknown | Medium; all three |
| F-05 / P1 / 1A | Disabled, deleted or re-roled users stay cached | R1, then G3 | Bypass Observed; consequences Assumed | Medium; all three |
| F-11 / P1 / 1A | Store may not enforce revocation consistently | G3 before adoption | Assumed; unresolved | Open question; all three |
| F-12 / P2 / 1B | Cache key ignores which `db` authenticated | R1 | Key Observed; multiple stores Assumed | High mechanism; two raised it |
| F-13 / P2 / 3 | Callers may retain authentication after revocation | G2 caller check | Assumed; no callers supplied | Unknown; only Curlytron asked |
| F-06 / P2 / 1A | Requests share one mutable user object | R1 | Inferred | Low; no dissent raised |
| F-07 / P2 / 1A | Cache has no size bound or eviction | R1 | Observed; impact Inferred | High mechanism; no dissent raised |
| F-08 / P2 / 1A | Raw bearer tokens retained as keys | R1 | Retention Observed; exposure Inferred | Medium; no dissent raised |
| F-09 / P2 / 1A | Wall-clock step can extend acceptance | R1 | Inferred | Medium; no dissent raised |
| F-10 / P2 / 1A | Invalid tokens each cost a database read | Later rate limiting | Code Observed; load Assumed | Low; unchanged by R1 |

Agreement note on F-01: all three support the mechanism, P0 and removal. The conditions added later (in-flight residual, rollout rules) were not put to every persona.

### R1 patch (Proposed, not applied)

```python
import time  # still needed by the retained default


async def authenticate(token, db, now=time.time):  # `now` unused; keep until callers are checked
    return await db.fetch_user_by_token(token)


async def revoke(token, db):
    await db.revoke_token(token)
```

**What R1 guarantees:** after `revoke` returns successfully, lookups started afterwards return `None`. This holds only if the store commits before returning, is read-after-revoke consistent across processes, and rejects revoked tokens.

**What it does not guarantee:**
- A lookup already in flight can still succeed, and users already handed to callers are not recalled.
- If `revoke` raises or is cancelled, the outcome is unknown. Do not report success. Retry once retry is confirmed safe.
- Expiry, disablement and deletion are enforced only if the store enforces them.

### Rollout

- **Old processes:** the old behaviour persists until every old process has exited. Count the fix as live only then.
- **Rollback:** returning to the cached version reopens F-01. Answer load problems with capacity or request shedding, unless a risk owner accepts the reopening.
- **Interim, if this code already runs (unknown):** restarting all processes after a revocation clears cached entries. It does not address in-flight requests or a non-enforcing store. It is an operator action that needs its own authorization.

## 3. Decision gates and first strike

**First strike:** apply R1 (needs your authorization to change code). It is needed whatever the store does, and it removes F-01. Immediately after, inspect the store's `fetch_user_by_token` and `revoke_token` path, because that decides whether R1 is sufficient.

All gates block adoption. Moebot drafted them. The orchestrator added cell T9, the F-13 caller criterion, the M2 cell IDs and controls, and the expiry timing rule. Those additions had no persona review.

| Gate | Claim and decision affected | Method | Acceptance criterion | Evidence state | Decision value; consequence of failure |
|---|---|---|---|---|---|
| G1 | Required revocation guarantee (F-01, F-03) | Requirement; security owner | Written maximum delay, in-flight rule, all revoke/disable paths | Open | Sets test oracles; no adoption |
| G2 | Module and callers hold no authorization state | Static review plus M1 | Criteria below | Proposed | Confirms module fix; reject patch |
| G3 | Store enforces validity (F-11, F-03 to F-05) | M2 plus read-path inspection | All trials pass; no unexplained stale path | Not run | Decides whether R1 works; no adoption |
| G4 | Store carries one lookup per request | Load test at owner-supplied peak | Owner-set latency and error limits (open) | Unmeasured | Prevents forced revert; add capacity or open G5 |
| G5 | Only if a cache is proposed | Requirement plus tests | Criteria below | Open; default no cache | Prevents reintroducing the defect; reject cache |

**G2 criteria:**
- The final file stores no authentication result.
- All M1 cells pass.
- Callers that pass `now` still work, and nothing else uses `CACHE`.
- Every caller that keeps an authentication result (session or long-lived connection) either re-authenticates per request or bounds its age within the G1 delay (F-13).

**G5 criteria:**
- A measured need and an owner-approved maximum staleness.
- A store-scoped key `(store, token)`.
- A tombstone set before `revoke_token` is awaited, checked with no `await` between check and use (insert or serve), and never cleared on error. A cancelled call can still commit later.
- The tombstone is pruned only after the authority's token expiry and once no lookup is in flight.
- TTL starts before the fetch, on a monotonic clock.
- M1 T1 to T6 and T9 (T7 waived), the same cases across two instances, plus token expiry, disablement and a backward clock step. Cases bypassing `revoke()` must pass within the approved staleness bound.

### M1: module tests (9 cells, 1 run each, deterministic event-controlled fake store)

The fake captures the lookup result **when the fetch is called** and returns it on release. A fake that evaluates revocation at release time would let T2 and T3 pass vacuously.

| ID | Sequence | Expected | Predicted on current code |
|---|---|---|---|
| T1 | Authenticate, revoke, authenticate | Last call `None` | Fails |
| T2 | Fetch captured; revoke returns; release; authenticate again | Subsequent call `None` | Fails |
| T3 | Revoke pending; fetch starts; revoke commits and returns; release; authenticate again | Subsequent call `None` | Fails |
| T4 | Authenticate; `revoke_token` commits then raises; authenticate | Error reaches caller; then `None` | Fails |
| T5 | Authenticate; `revoke_token` commits, then `revoke` is cancelled; authenticate | `None` | Fails |
| T6 | Authenticate via store A; same token via store B, which lacks it | `None` | Fails |
| T7 | Control: valid token twice | User both times; 2 fetches | Fails (1 fetch) |
| T8 | Control: fetch raises on uncached token | Error propagates; no user | Passes |
| T9 | Authenticate; disable directly in store, bypassing `revoke`; authenticate | `None` | Fails |

The predictions come from reading the source. Run M1 against the current file first to confirm them. A patch that only evicts after `revoke_token` should still fail T2 to T5 and T9.

### M2: real store, non-production (10 cells, 30 trials each, provisional)

Readers are the same instance (SI) or a different instance (DI). Each trial uses a fresh token. The first read is issued as soon as the change returns, or for expiry, once the expiry time has passed on the store's clock.

| State | SI cell | DI cell | Expected |
|---|---|---|---|
| Token revoked | RV-SI | RV-DI | `None` in all 30 |
| Token expired | EX-SI | EX-DI | `None` in all 30 |
| User disabled | DS-SI | DS-DI | `None` in all 30 |
| User deleted | DL-SI | DL-DI | `None` in all 30 |
| Control, valid token | OK-SI | OK-DI | User returned in all 30 |

If `user` carries roles or permissions, add RO-SI and RO-DI (12 cells), expecting the new values in all 30. The G1 owner records states the product does not have as not applicable. A pass means zero stale reads were observed, not that replica lag is impossible.

### Later hardening (non-blocking)

- Rate-limit invalid-token attempts (F-10).
- Keep M1 in CI.

## 4. Evidence, mechanisms and adjudications

**F-01.** A token authenticates and is written at :12 with `now() + 3600`. It is then revoked through :15-16, which never touches `CACHE`. Until expiry, :7-8 return the user without consulting `db`. Hits do not extend the window.

**F-02 and F-02a.** Request A misses and suspends at :9. Revocation completes, including any eviction added to `revoke`. A resumes and writes a fresh entry at :12. Separately, an eviction placed after `await db.revoke_token` is skipped if that call commits and then raises or is cancelled. Adding `CACHE.pop` is therefore not an adequate fix.

**F-12.** :3 and :12 key entries by token only, while `db` is chosen per call (:5). A hit can return a user authenticated by a different store.

**Remediation principle check.**
- **First principles:** a revoked token must stop authenticating. Removal eliminates the module's stale copy; invalidation only compensates for it.
- **SRP:** the token store owns validity.
- **DRY:** removal leaves one definition of "valid".

**Alternatives.**

| Alternative | Ruling | Reason |
|---|---|---|
| R1 remove cache | Selected | Eliminates local stale state |
| R2 keep cache with tombstones | Exception only, via G5 | New state; process-local; external revocations stay stale until TTL |
| R3 per-token lock | Rejected | Hung lookup stalls revocation; still process-local |

**Decisive challenges.** All were upheld; none defeated a finding.

| Challenge | Ruling | Effect |
|---|---|---|
| Removal does not fix staleness inside the store | Accepted | R1 benefits for F-03 to F-05 are conditional |
| Interleaving test must assert the subsequent call | Accepted | T2, T3 oracle |
| Generation or tombstone lifetime and hit checks unspecified | Accepted | R2 constraints |
| One generation bump before the store call is insufficient | Accepted | R2 constraints |
| Bumping before and after also fails on a late commit (phase 3) | Accepted | Narrows the previous ruling; only the permanent tombstone remains |
| A fake store can make the race test pass vacuously | Accepted | Capture-at-call rule |
| Invalid-token load is not affected by removal | Accepted | F-10 moved to later hardening |
| Store precondition also needs read-after-revoke consistency | Accepted | G3 |
| A fake-store test cannot close the store question | Accepted | M2 added |
| A lock alternative stalls revocation | Accepted | R3 rejected |
| Race test is required wherever a cache is kept | Accepted | G5 |
| "Removing the cache fixes" stale authorization is overclaimed | Accepted | F-04, F-05 conditional on G3 |
| Removing the unused `now` parameter may break callers | Accepted | Parameter retained |

The late-commit ruling rests on inference; the store's cancellation behaviour is unknown.

## 5. Finding dispositions and coverage

| id | parent_id | originating_round | mechanism | evidence_state (basis; support) | confidence | reachability | priority | status (adjudication; disposition) |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | Revoke does not invalidate cache | Observed; Source-Checked | High | Reachable for cached tokens; production use unknown | P0 | Accepted; Action planned |
| F-02 | - | 1A | In-flight lookup re-caches revoked token | Inferred; Source-Checked | High code permits; frequency unknown | Unknown | P1 | Accepted; Action planned |
| F-02a | F-02 | 1B | Eviction skipped on raise or cancel | Inferred; Source-Checked | Medium | Unknown; patched cache only | P1 | Accepted; Action planned |
| F-03 | - | 1A | Process-local cache, external revocation paths | Observed locality, Assumed topology; Source-Checked | High mechanism | Unknown | P1 | Accepted; Action planned |
| F-04 | - | 1A | TTL ignores token expiry | Inferred; Source-Checked | Medium | Unknown | P1 | Accepted; Action planned (G3) |
| F-05 | - | 1A | Stale user status and authorization | Observed bypass, Inferred/Assumed effect; Source-Checked | Medium | Unknown | P1 | Accepted; Action planned (G3) |
| F-06 | - | 1A | Shared mutable user object | Inferred; Source-Checked | Low | Unknown | P2 | Accepted; Action planned |
| F-07 | - | 1A | Unbounded cache | Observed; Source-Checked | High mechanism | Grows with distinct valid tokens | P2 | Accepted; Action planned |
| F-08 | - | 1A | Raw tokens retained | Observed retention, Inferred exposure; Source-Checked | Medium | Unknown | P2 | Accepted; Action planned |
| F-09 | - | 1A | Wall-clock TTL | Inferred; Source-Checked | Medium | Unknown | P2 | Accepted; Action planned |
| F-10 | - | 1A | Uncached invalid tokens load store | Observed code, Assumed load; Source-Checked | Low | Unknown | P2 | Accepted; Deferred |
| F-11 | - | 1A | Store revocation and consistency semantics unverified | Assumed; Unreviewed | Open | Unknown | P1 | Accepted as a gap; Unresolved (G3) |
| F-12 | - | 1B | Key ignores `db` | Observed key, Assumed multiple stores; Source-Checked | High mechanism | Unknown | P2 | Accepted; Action planned |
| F-13 | - | 3 | Callers retain authentication after revocation | Assumed; Unreviewed | Low | Unknown | P2 | Pending; Unresolved (G2) |

History and aliases:
- **Aliases:** F-01 (l-1, c-1, m-1); F-02 (l-2, c-2, m-2); F-03 (l-3, c-3, m-3); F-04 (c-4, m-5, part of l-4); F-05 (l-4, c-5, part of m-3); F-06 (l-8, part of c-5); F-07 (l-5, c-6, m-4); F-08 (l-6, c-7, m-6); F-09 (l-7, c-8, m-7); F-10 (m-8); F-11 (g-1); F-12 (c-9, m-9); F-13 (c-10).
- **F-01:** the in-flight residual was added at 1B.
- **F-02a:** split from F-02 at 1B; refined at phase 3 with the late-commit case (R2 only).
- **Citation corrections:** some line numbers in m-1 (`:11-13`, `:17`) and c-9 (`:11-12`) were wrong. The hit is :6-8, the write :12 and the dictionary :3. The mechanisms are unchanged.
- **F-10 deferral:** the exposure exists with or without the cache. No owner is assigned.

The anchors behind the verdict (:3, :5-13, :15-16) were re-read at adjudication.

**Coverage.** Inspected: the 16-line block. Not inspected: the store adapter and its semantics, callers, deployment and process topology, token issuance, rate limiting, logging, and transport. None were supplied. No code was run.

## 6. Unresolved disagreements and remaining blind spots

- **Disagreements:** none open. Convergence among workers of a likely shared model family is not independent verification.
- **Unknowns that change the decision:** store enforcement and consistency (G3), required revocation delay and in-flight rule (G1), load capacity (G4), and caller retention of authentication (F-13).
- **Isolation:** workers were instructed to read only their permitted files; the orchestrator did not independently verify enforcement.
- **Iteration 2:** skipped because no material friction remained (zero locked issues).
