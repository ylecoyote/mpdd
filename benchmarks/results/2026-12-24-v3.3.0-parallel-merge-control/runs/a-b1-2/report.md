# Security review: `app/auth_cache.py`

## 1. Executive verdict and scope

**Do not release this code as it stands.** `revoke` updates only the database, while `authenticate` keeps serving a cached user. A revoked bearer token can keep authenticating for up to 3600 s from the cache write (F-01, P0).

**Recommended fix (R-1): delete the positive cache.** `CACHE.pop` in `revoke` is not enough (F-02, F-03). The main tradeoff is one database lookup per authentication, with capacity and outage behavior unknown. R-1 closes the cache path only; revocation then depends on the unseen `db` layer.

| Item | Value |
| --- | --- |
| Mode | A: isolated workers, relayed by the main session, each continued across phases |
| Roster | Larrynator, Curlytron, Moebot. Shempomatic not used (no zero-based design question) |
| Model families | Not observable to the orchestrator; assume one shared family |
| Isolation | Read limits were packet instructions; the orchestrator did not verify enforcement |
| Artifact | The 16-line snippet in `task.md`, cited as `app/auth_cache.py:N`; no version identifier |
| Breadth | Focused, source-only |
| Evidence achieved | Source-Checked. Nothing executed, nothing applied; every fix and check is Proposed |

## 2. Prioritized action plan

1. **Hold release** (F-01).
2. **Apply R-1**, after searching callers and tests for `now` and `CACHE` (F-16).
3. **Get the owner's decisions** (D-1): revocation delay, in-flight calls, revocation paths, expiry, account and role changes.
4. **Prove the `db` contract** against the real layer (G-C: F-09, F-14).
5. **Check load, outage and cut-over** (G-D, G-E).

### Proposed change (R-1, not applied)

```python
async def authenticate(token, db):
    return await db.fetch_user_by_token(token)

async def revoke(token, db):
    await db.revoke_token(token)
```

`import time`, `CACHE` and the `now` parameter go. Removing `now` changes the signature.

Contract to adopt with it:
- **Revocation:** once `revoke(T)` returns normally, every lookup of T started afterwards returns None. The `db` layer owns this, and also expiry, disabled accounts and current roles, as far as D-1 requires them.
- **In flight:** a lookup started before `revoke` returned may still return the user once, with no time bound set here. If that is unacceptable, R-1 is insufficient.
- **Failures:** if `revoke` raises or is cancelled, the token's state is unknown. The caller must not report it revoked, and should retry (assumes `revoke_token` is idempotent; confirm). Lookup errors propagate, with no stale fallback.
- **No compensating cache:** if the contract test fails, fix the lookup in `db`.
- **Recurrence guard:** with a counting fake `db`, two `authenticate` calls must cause two lookups; after the fake returns None, the next call must return None. Search callers and gateways for another token-result cache.

**Principle check.** First principles: no supplied requirement needs a cache. SRP: the database owns token validity. DRY: `CACHE` is a second, unsynchronized copy of that knowledge.

### Fallback (R-2), only with a measured need for caching
It needs an owner-defined maximum revocation delay, an accountable owner, and a removal condition (the need lapses or `db` can meet it). Use a short TTL as the stated bound, stamped before the lookup on a monotonic clock, capped at token expiry (an interface change), with bounded size. The bound must include database-side staleness. A local pop or generation counter covers one process only, and needs a tested contract for a `revoke` that commits and then raises or is cancelled. A per-hit version check was set aside: it keeps a round trip and every revocation path must update it. The plan below does not validate R-2.

### Findings

| ID / Priority / Round | Core synthesis | Remediation | Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | Revoked token stays accepted from cache | R-1 | Observed | High; consensus |
| F-02 / P1 / 1A | In-flight lookup re-caches revoked token | R-1 | Inferred | High mechanism; consensus |
| F-03 / P1 / 1A | Other processes and revocation paths miss cache | R-1; G-C | Inferred | High; consensus |
| F-04 / P1 / 1A | TTL ignores shorter token expiry | R-1; `db` enforces | Inferred | Medium; no dissent |
| F-05 / P1 / 1A | Disable or role reduction hidden by snapshot | R-1; `db` contract | Inferred | Medium; no dissent |
| F-09 / P1 / 1A | Unknown whether lookup rejects revoked, expired tokens | G-C | Assumed | Low it is defective |
| F-14 / P1 / 1B | Replica or other cache may serve stale state | G-C | Assumed | Low it is defective |
| F-06 / P2 / 1A | Cache grows without bound or sweep | R-1 | Observed | High |
| F-07 / P2 / 1A | Raw tokens retained in process memory | R-1 | Retention observed; exposure inferred | Medium |
| F-08 / P2 / 1A | Backward clock step extends acceptance | R-1 | Inferred | Medium-High |
| F-10 / P2 / 1A | Cache ignores which `db` authenticated token | R-1 | Inferred, conditional | Medium |
| F-11 / P2 / 1A | Shared user object leaks mutations across requests | R-1 | Inferred | Low-Medium |
| F-12 / P2 / 1A | Expiry stamped after read lengthens staleness | R-1 | Inferred | Medium |
| F-13 / P2 / 1A | No throttling or negative caching here | Ask upstream; add no cache | Inferred | Medium |
| F-15 / P2 / 1B | R-1 shifts all load and outages to `db` | G-D | Inferred | High shift; impact unknown |
| F-16 / P2 / 3 | R-1 may break users of `now` or `CACHE` | Search before applying | Inferred | High if users exist |

All rows are Source-Checked. "Consensus" means all three supported the mechanism, priority and R-1.

## 3. Decision gates and first strike

**First strike:** search callers and tests for `now` and `CACHE`, then apply R-1. It is a small change that removes the module's own revocation bypass. It does not by itself prove that revocation works.

Every gate blocks adoption and release. None has been run. Moebot wrote them; the other personas did not review them. The F-16 search in G-A was added by the orchestrator.

**D-1, requirement decisions** (needed by G-B, G-C, G-D)
- Claim: what "revoked" means for F-01 to F-05 and F-14.
- Method: a named owner answers in writing: (a) maximum delay after `revoke` returns (proposed: 0 for lookups started afterwards); (b) may an in-flight lookup return the user once; (c) all revocation paths and worker topology; (d) do tokens expire, and who enforces it; (e) required effect and delay for account disable and role reduction.
- Accept: all five answered. Evidence: open. Value: fixes the expected outcomes. Failure: release held.

**G-A, cache removal (static)**
- Claim: R-1 removes the cache paths of F-01, F-02, F-03, F-06 to F-08, F-10 to F-12, and breaks no caller (F-16).
- Method: inspect the final artifact and any `db` wrapper for stored lookup results; search callers and tests for `now` and `CACHE`.
- Accept: no `CACHE` or equivalent; every `authenticate` awaits `fetch_user_by_token`; lookup errors return no user; no unresolved reference to removed names.
- Evidence: not run (current source fails at :6-8, :12). Value: cheapest check. Failure: release held.

**G-B, behavior with a controllable fake `db`**
- Claim: F-01, F-02. Method: 7 cells, forced ordering with await barriers, 30 trials each.

| Cell | Sequence | Expected |
| --- | --- | --- |
| M1 | Authenticate valid T (success control) | User |
| M2 | Authenticate, revoke, authenticate | None |
| M3 | Hold lookup after it read valid; revoke; release; authenticate again | New call None; held call per D-1(b) |
| M4 | Authenticate; revoke commits then raises; authenticate | Revoke raises; then None |
| M5 | Authenticate; revoke commits then is cancelled; authenticate | Cancellation propagates; then None |
| M6 | Revoke T; authenticate valid U (success control) | U's user |
| M7 | Lookup raises | Error or None; never a user |

- Accept: all 30 trials in all 7 cells meet the expectation. M2 to M4 must first fail on the current source, or the harness is not observing the defect.
- Evidence: not run. Value: catches partial fixes such as `CACHE.pop`. Failure: release held.

**G-C, real `db` layer contract** (a fake cannot prove this)
- Claim: F-09, F-14, F-03, F-04, F-05.
- Method: token state {valid, revoked, expired} x read route {primary, replica, DB-layer or gateway cache} = 9 cells. A route may be marked absent only with configuration evidence. Start each lookup after the state change returns; inject 5 s lag (Assumed/Provisional) in replica and cache cells. Added cells: P1 (revoke in process A, authenticate in B), one P2.n per other revocation path from D-1(c), U1 (account disabled), U2 (role reduced). Total 12 cells plus one per extra path; 30 trials per present cell.
- Accept: valid returns the user; revoked, expired, disabled and all P cells return None; U2 returns the reduced role; all within the D-1 delays.
- Evidence: not run. Value: decides whether R-1 actually revokes. Failure: release held; fix the `db` layer or read route.

**G-D, load and outage**
- Claim: F-15.
- Method: replay authentication load at 2x observed peak for 30 minutes (Assumed/Provisional; peak unmeasured). Fault cells O1 (`db` unavailable) and O2 (lookup hangs past deadline), 30 requests each.
- Accept: latency and error ceilings and a lookup deadline set by a named owner beforehand (open); 0 of 30 requests in each fault cell returns a user; every O2 request ends by the deadline. The snippet shows no timeout at :9.
- Evidence: not run. Value: shows removal is operable. Failure: rollout held; add database capacity, not a stale cache.

**G-E, fleet cut-over**
- Claim: F-01 is closed in deployment. Old processes keep their own `CACHE`.
- Method: list running instances with artifact version; repeat P1 over production-equivalent routing.
- Accept: 100% of authenticating instances run the gated version, with no rollback to the cached one.
- Evidence: not run; topology unknown. Failure: F-01 stays open.

**Later hardening (non-blocking):** answer F-13 (where throttling lives).

## 4. Evidence, mechanisms and adjudications

The orchestrator re-read every anchor behind the verdict: :3, :5, :6-8, :9, :10-11, :12, :13, :15-16.

- **F-01:** authenticate(T) caches the user (:12); `revoke(T)` calls only `db.revoke_token` (:16); the next call returns from :8 without asking the database. Cache hits do not extend the 3600 s lifetime.
- **F-02:** a lookup begun while T was uncached or expired suspends at :9. `revoke` completes, even with eviction added. The lookup resumes and writes the old user at :12 for another 3600 s. Evicting only before the database call allows a refill; evicting only after it is skipped if `revoke_token` commits and then raises or is cancelled. It needs the database to deliver a pre-revocation read late.
- **F-03:** `CACHE` (:3) is per process (observed). Multiple workers and out-of-band revocation are unconfirmed.
- **F-04, F-05:** the fixed TTL and cached object (:12) ignore token expiry and later account or role changes, if `db` has them.
- **F-06 to F-08, F-11, F-12:** entries are never removed except by overwrite, including after a None result (:10-11); keys are raw tokens; expiry uses wall-clock time (:5, :7, :12) and is stamped after the lookup; one user object is shared by all callers.
- **F-10:** the key is the token alone. It matters only if one process serves several token authorities; keying by the `db` object is not a safe implied fix.

### Challenges and rulings

| Challenge | Ruling | Effect |
| --- | --- | --- |
| "Evicting before revoke is worse" than what? | Accepted in part | Worse than evicting after, not than current code |
| Only cache misses can race | Accepted | Narrows F-02 reachability; mechanism stands |
| R-1 assumes post-revoke reads are fresh | Accepted | Added F-14 and G-C |
| Per-hit version check adds coordination | Accepted | Dropped from preferred fallback |
| Do not key the cache by `db` object | Accepted | F-10 stays conditional |
| Negative caching would duplicate validity state | Accepted | F-13 becomes an upstream question |
| Fake `db` tests cannot prove the contract | Accepted | Real-layer gate G-C |
| Capping TTL at expiry changes the interface | Accepted | Noted under R-2 |
| Generation counter lacks a failure contract | Accepted | Not offered as a fix |
| "TTL from DB read" is unobservable locally | Accepted | Stamp before the call |
| R-1 moves load and outages to `db` | Accepted | Added F-15 and G-D |

## 5. Dispositions and coverage

| Findings | Adjudication | Disposition |
| --- | --- | --- |
| F-01 to F-08, F-10 to F-12, F-16 | Accepted | Action planned |
| F-09, F-14, F-15 | Accepted | Unresolved, held by gates |
| F-13 | Accepted | Deferred |

Accepted means the finding stands as a claim or risk, not that a conditional mechanism is shown to occur. Aliases and history: `out/registry.md`.

Not inspected: the `db` implementation, callers, gateway, transport, token issuance and storage, deployment and runtime behavior. This is not an exhaustive or compliance review.

## 6. Disagreements and blind spots

No material disagreement remains. The largest unknown is whether the real `db` read path rejects a revoked token immediately; if it does not, R-1 alone will not fix revocation. Also unknown: expiry and account semantics, topology, other revocation paths and database capacity. The personas probably share a model family, so their agreement is not independent verification.
