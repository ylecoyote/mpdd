# Authorization cache review: `app/auth_cache.py`

## 1. Executive verdict and scope

**Do not adopt or release this code as written.** `revoke()` never invalidates the authentication cache, so a process that has cached a token keeps accepting it after revocation, normally for up to 3600 s (longer if a lookup is in flight). The recommended fix is to **remove the positive cache**, after confirming that the database lookup itself rejects revoked and expired tokens. The main tradeoff is one database read per authentication; the load impact is unknown.

| Item | Value |
| --- | --- |
| Mode | MPDD v3.3.0, Mode A: one isolated agent per persona, continued across phases; files relayed by the main session |
| Active personas | Larrynator, Curlytron, Moebot. None missing. Shempomatic not added (focused bug review) |
| Model mix | Not reported to the orchestrator; treat as shared-family, so agreement is weak corroboration |
| Artifact | The 16-line Python block in task.md, SHA-256 prefix `24498370855c3927`; line 1 is `import time` |
| Breadth | Focused; not exhaustive |
| Decision stage | Adoption/release (assumed), so gates block |
| Evidence achieved | Source-Checked for the code paths. Nothing executed; every fix and check is Proposed and unverified |

Not covered: callers, database implementation, deployment, transport, token generation and storage, logging, rate limiting. None was supplied.

## 2. Prioritized action plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | Revocation leaves the cached user accepted | Remove cache | Observed, Source-Checked; fix Proposed | High; consensus |
| F-02 / P1 / 1A | In-flight miss re-caches a revoked token | Remove cache | Inferred, Source-Checked ordering; fix Proposed | Medium; consensus |
| F-03 / P1 / 1A | Other processes and revokers never reach local cache | Remove cache; store owns validity | Scope Observed, deployment Assumed; Proposed | Medium; consensus |
| F-04 / P2 / 1A | Cache may outlive token expiry | Remove cache; store rejects expired | Inferred; Proposed | Low-Medium; no dissent |
| F-05 / P2 / 1A | Cached user hides disablement or role reduction | Remove cache; store returns current state | Inferred; Proposed | Medium; no dissent |
| F-06 / P2 / 1A | Entries are never deleted or bounded | Remove cache | Observed; Proposed | High; no dissent |
| F-07 / P2 / 1A | Raw bearer tokens retained as dictionary keys | Remove cache | Observed; Proposed | High; no dissent |
| F-08 / P2 / 1A | Backward clock step lengthens validity | Remove cache | Inferred; Proposed | Low; no dissent |
| F-09 / P2 / 1A | Eviction-after-revoke fix fails if revoke raises after commit | Do not rely on eviction | Inferred; applies to rejected fix | Medium; no dissent |
| F-10 / P2 / 1B | Late write extends exposure past 3600 s | Remove cache | Inferred, Source-Checked ordering; Proposed | High on ordering; no dissent |
| F-11 / P2 / 1B | Cached user object is shared across calls | Remove cache; return fresh object | Sharing Observed, mutation Inferred; Proposed | Low; no dissent |

"Consensus" means all three personas supported mechanism, priority and remedy. "No dissent" means the others saw the final record and raised no objection, without separately endorsing it.

### Recommended actions, in order

1. **Confirm the store contract (gate G-1).** It decides whether removing the cache is enough.
2. **Write the revocation tests (matrix M) and watch M2 fail on the current code.**
3. **Search for callers that pass `now=`**, then apply the delta below.
4. **Run gates G-2 and G-3** against the final module. Answer G-4 (load).
5. **Only if G-4 shows a cache is required,** take G-5 to a named security authority. Do not restore the current cache.

Proposed delta (not applied):

```python
async def authenticate(token, db):
    return await db.fetch_user_by_token(token)

async def revoke(token, db):
    await db.revoke_token(token)
```

`import time`, `CACHE` and the `now` parameter go.

**Revocation invariant.** Once `revoke(T)` has returned successfully, no `authenticate(T)` call that *starts* afterwards returns a user, in any process. A call overlapping the revoke may still succeed. That this is the intended meaning of "revoke" is Assumed.

**Required store contract (currently Unknown):**
- `fetch_user_by_token` returns `None` for revoked, expired or disabled-account tokens; returns current role state in an object not shared between calls; a read starting after a successful revoke sees it, including through replicas and database-layer caches.
- `revoke_token` returns only once the revocation is visible to later reads and raises on failure. After a raise or cancel the outcome is unknown, so retry must be safe.
- Future validity rules (logout-all, disablement) belong in the store operation, not in callers. Other authenticators, if any, should reuse it without storing its result.

## 3. Decision gates and first strike

**First strike:** ask the database owner for the `fetch_user_by_token` contract with the query or implementation as evidence (G-1). It is cheap, and if the lookup does not reject revoked tokens the proposed fix fails.

| Gate | Claim (findings) | Method | Acceptance criterion | Evidence now | Decision value | If it fails |
| --- | --- | --- | --- | --- | --- | --- |
| G-1 Store contract | Removal is sufficient (F-02 to F-05, F-11) | Owner states contract, with implementation evidence | Store contract above holds; "tokens never expire" needs owner confirmation | Unknown | Decides if removal works | Block release; fix store read path |
| G-2 Static | No positive auth state (F-01, F-03, F-06 to F-08, F-10, F-11) | Inspect final module and any fetch wrapper | Nothing holds tokens or users across calls; every call reaches store | Current source fails | Cheapest proof | Block release |
| G-3 Behavior | Revocation and state changes take effect (F-01 to F-05, F-08 to F-11) | Matrix M, final module, store meeting G-1 | 13 cells, 20 of 20 trials each (provisional); N/A only with G-1 evidence | Not run | Catches what inspection misses | Block release |
| G-4 Load | One read per request is affordable | Owner sets peak rate and latency limit; load test without cache | Both limits met (values open) | Unknown | Settles need for cache | Go to G-5 |
| G-5 Cache, only if required | Bounded revocation delay is acceptable | Named security authority decides; design review | Maximum delay D written, covers all processes and revokers; expiry enforced; size capped; token retention decided | No authority, D or design | Makes exposure explicit | No cache; release stays blocked |

**Matrix M (13 cells).** Each cell ends with a new `authenticate` call. M1, M2 and M4 to M13 authenticate the token successfully first. M3 starts with no cached entry.

| Cell | Action before the final call | Expected | Finding |
| --- | --- | --- | --- |
| M1 | No change (control) | user | rejects a deny-all fix |
| M2 | `revoke` in the same instance | None | F-01 |
| M3 | A fetch reads "valid" and is held; `revoke` returns; fetch is released | None (held call may return user) | F-02, F-10 |
| M4 | `revoke` in another process | None | F-03 |
| M5 | Revocation written directly to the store | None | F-03 |
| M6 | Token expires | None | F-04 |
| M7 | Account disabled | None | F-05 |
| M8 | Role reduced | user with reduced role | F-05 |
| M9 | Caller mutates the returned user | unmodified user | F-11 |
| M10 | `revoke_token` commits, then raises | None | F-09 |
| M11 | `revoke` cancelled after commit | None | F-09 |
| M12 | Wall clock steps back 2 h, then `revoke` | None | F-08 |
| M13 | `revoke`, then fetch through the production read path | None | G-1 consistency |

F-06 and F-07 are covered by G-2 only. Run M5, M6 and M7 as store-side changes that bypass `revoke()`, so that any reintroduced cache is caught.

**If G-5 approves a cache:** G-2 becomes a review of the approved design, and G-3 is rerun with M2 to M5 and M10 to M13 expecting None for calls starting D or more after the revocation commits, plus K1 (hold a fetch longer than D across `revoke`; a call D after revocation returns None; F-10), K2 (insert cap + 1 valid tokens; size stays within cap; F-06) and K3 (inspect retained keys against the G-5 decision; F-07). Expiry and account-state cells still apply.

**Later hardening (non-blocking):** document the revocation invariant beside `revoke`.

The gates were written by Moebot in phase 3. The orchestrator's later change to M3 (start with no cached entry) had no persona review.

## 4. Evidence, mechanisms and adjudications

**F-01.** `authenticate` stores the user at :12 with a 3600 s lifetime; a hit returns it at :6-8 without consulting the store; `revoke` (:15-16) only calls `db.revoke_token`. An actor holding a revoked token is still accepted by that process until the entry expires. Use does not extend the entry. Exploitability in a deployment is Unknown; P0 rests on revocation being meant to take effect.

**F-02 / F-10.** A miss suspends at :9. `revoke` completes. The miss resumes with its pre-revocation result and writes it at :12, even if `revoke` had evicted the entry. Evicting only before :16 also allows a concurrent miss to refill. Because `now()` at :12 is read after the await, exposure from revocation is the remaining fetch delay plus 3600 s. A short TTL therefore bounds staleness only if expiry is stamped from before :9. Whether the store can produce this ordering is Unknown.

**F-03.** `CACHE` (:3) is local to one process. No eviction in `revoke` reaches other workers, and revocations made elsewhere never call it. Whether either exists is Unknown.

**F-04, F-05.** :12 ignores token expiry and keeps the user snapshot. Impact depends on unknown token and user semantics. F-05 should become P1 if callers authorize from the returned object.

**F-06, F-07.** Nothing deletes entries. Only store-accepted tokens are inserted (:10-12), so random invalid tokens cannot grow the cache. Retention matters if memory or dumps are exposed.

**F-08.** :5 defaults to wall-clock time, so a backward step lengthens entries.

**F-09.** A fix that evicts after :16 leaves the entry live if the revoke commits and then raises or is cancelled. Evicting in `finally` covers that but not F-02 or F-03.

**F-11.** :8 and :12 share one object among callers; a mutation would persist if the object is mutable and a caller changes it.

### Principle check for the selected remedy

- **First principles:** the requirement is that a revoked token stops working. Removing derived state eliminates the cache-borne failure instead of compensating for it. No latency or load requirement justifies the cache.
- **SRP:** the token store owns validity.
- **DRY:** validity is now decided in two places (:6-8 and :9); removal leaves one, within the supplied code.

**Alternatives not selected:** eviction in `revoke` (leaves F-02, F-03, F-09); short TTL (containment only, and see F-10); per-hit revocation or version check, profile-only cache, or tombstone/generation (new, unevaluated designs needing store operations or coordination state that the artifact does not show). Any interim containment would need an owner, an accepted delay and a removal condition.

### Challenges and rulings

| Challenge | Ruling | Effect |
| --- | --- | --- |
| Invariant must cover calls that start after revoke returns | Accepted | Invariant reworded |
| TTL counts from the write, not the read | Accepted | Added F-10; F-01 Revised |
| Removal fixes F-04/F-05 only if store rejects expired and returns current state | Accepted | Contract widened |
| Cache fallbacks are unevaluated designs | Accepted | Not selected |
| Cache hits do not extend the lifetime | Accepted | Wording narrowed |
| F-06 does not show a restart consequence | Accepted | Claim dropped |
| `finally` eviction still leaves F-02 and F-03 | Accepted | Eviction not selected |
| Several Moebot line citations were wrong | Accepted | Corrected by Moebot; mechanisms unchanged |
| After the lock (orchestrator): M3 with a warmed cache would not exercise the in-flight miss | Accepted | M3 starts with no entry |

## 5. Finding dispositions and coverage

| ID | Basis / support | Adjudication | Disposition | Worker aliases |
| --- | --- | --- | --- | --- |
| F-01 | Observed / Source-Checked | Revised (bound narrowed by F-10) | Action planned | L-1, C1, M-1 |
| F-02 | Inferred / Source-Checked | Revised (early eviction also insufficient) | Action planned | L-2, C2, M-2 |
| F-03 | Observed and Assumed / Source-Checked for local scope | Accepted | Action planned | L-3, C3, part of M-1 |
| F-04 | Inferred / Source-Checked for code | Accepted | Action planned | L-4, C4, M-4 |
| F-05 | Inferred / Source-Checked for code | Accepted | Action planned | L-5, C5, M-5 |
| F-06 | Observed / Source-Checked | Accepted | Action planned | L-6, C6, M-3 |
| F-07 | Observed / Source-Checked | Accepted | Action planned | C7, part of M-3 |
| F-08 | Inferred / Source-Checked | Accepted | Action planned | C8, M-6 |
| F-09 | Inferred / Source-Checked for code | Accepted | Action planned | M-7 |
| F-10 (child of F-02) | Inferred / Source-Checked | Accepted | Action planned | N-1, M-8 |
| F-11 | Inferred / Source-Checked for sharing | Accepted | Action planned | L-7 |

"Action planned" is a recommendation; nothing was applied.

Phases run: 1A, 1B, adjudication and lock, 3, synthesis. 1C skipped (no Shempomatic). Phase 2 skipped: No Material Friction, since remaining questions are missing facts that more debate cannot settle. Phase 3 ran because a P0 remains.

## 6. Unresolved items and blind spots

- No unresolved disagreement among the personas.
- Unknown: store semantics and read consistency, process count, other revocation paths, token expiry, contents and use of `user`, callers, load, and whether code outside this block touches `CACHE`.
- Source-only review by agents that are presumably of one model family; no runtime evidence.

**Next action:** obtain the store contract (G-1).
