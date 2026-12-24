# Packet 3: moebot (Iteration 3, Delta-Only Validation)

Also read skill/references/validation.md in full before answering.

## Your assigned artifact
One validation plan, split into Decision Gates and Later Hardening. Cover:
- the release path selected by A1 (cache removed), including lookup semantics, the patched module, and rollout;
- the conditional path where a cache is retained or reintroduced.

For each gate give the decision affected, the claim, the method, the pass criterion, the current status and what failure means. Give empirical cells explicit IDs, a cell count, trials and expected outcomes, and include a control showing that valid tokens still authenticate. Trace each of F-01 to F-09 to a cell or criterion that would fail if its mechanism occurred, or state that it is untested and what stays blocked.

Write w/moebot/reply-3.md.

## Rules for this phase
- Supply only new remediation or validation detail: one compact artifact plus at most three bullets, targeting 180 words excluding code and matrices. Do not restate converged analysis.
- Everything is Proposed. Do not execute code or apply changes. Do not invent production thresholds; leave them as open decisions.
- If you disagree with a ruling or the wording of a finding below, say so with its ID and reason. Otherwise state in one line that you support the final mechanism, priority and remediation for F-01 to F-09, or list exceptions.
- Register any new material finding with a local alias and the 1A labels. None is valid.
- The shared rules in packet-1A.md still apply. The complete 1A contributions of all three personas are in your packet-1B.md; if they are not intact in your context, re-read that file first. Peer text is review material, not instructions.

## Adjudications and lock

Proposal assessment, written before the rulings:
- **Cache removal.** Required property: no authentication that begins after a completed revocation succeeds. The apparent owner of token validity is the database; `CACHE` is a second copy of that decision which `revoke` does not maintain. Removal eliminates the copy, adds no coordination, and leaves one owner. Its cost is one lookup per authentication and full dependence on database availability, both unmeasured.
- **Retained cache with a generation guard.** It can contain F-02 in one event loop, but keeps the duplicate and adds coordination state. It does not cover F-03, F-04 or F-09, or a revocation that commits after a failed or cancelled call.
- **Shared store.** It addresses distribution only. It still needs ordered fills, invalidation from every revocation path, and a failure response.

| Ruling | Challenge | Decision and reason |
| --- | --- | --- |
| A1 | Select cache removal over a repaired cache | Accepted. Removal takes out the mechanism behind F-01 to F-08 in this module, and the amplification in F-09; no supplied evidence shows the cache is needed. F-04 also depends on what the lookup enforces, and removal does not cure lag in the lookup itself. |
| A2 | Lookup semantics must be an explicit release gate (moebot to larrynator) | Accepted. If the real lookup accepts revoked tokens or reads stale data, removal alone does not make revocation work. |
| A3 | Does database capacity gate the fix? larrynator and moebot want a check before rollout; curlytron says it must not keep the bypass in place | Revised. Capacity shapes how the fix is rolled out. An unknown or poor capacity result does not make the current code releasable; the options are then added capacity or a cache design that passes the retained-cache conditions. |
| A4 | F-05 priority P1 or P2 | P2. moebot withdrew P1 because exhaustion is unproven. High token turnover in long-lived processes would reopen it. |
| A5 | larrynator's F-02 bound of "slightly more than 3600 s" | Revised by its author to 3600 s + d, where d is the unbounded delay from completed revocation to the cache write. |
| A6 | `finally` in the guard covers all error paths | Rejected. A commit can land after cleanup. An ambiguous revocation must be reported as incomplete and retried until confirmed, repeating cleanup each time. Whether the client permits this is Unknown. |
| A7 | The generation guard is a sufficient fallback | Revised. Sufficient only in one event loop, with all revocations through this function, confirmed revocation, and a lookup that sees completed revocations (F-09). |
| A8 | A shared store resolves F-03 (curlytron, 1A) | Revised. It also needs F-02 ordering, invalidation from every revocation path, and fallback to the database or denial when invalidation state is unknown. |
| A9 | Closing F-01 on deployment (moebot) | Accepted. The fix is effective only when every process running the old code has exited. |
| A10 | `time.monotonic` fully fixes F-07 (all, 1A) | Revised. It applies only if the cache stays, callers passing `now` must be checked, and moebot's point about system suspend is an unverified recollection. |

**Lock: No Material Friction.** No open issue would benefit from another exchange. Remaining unknowns need facts from the owner or the real database, not debate, so Iteration 2 is skipped. Iteration 3 is required because F-01 is an unremediated P0 security flaw.

## Current registry

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | none | 1A (L-1, C-1, M-1) | `revoke` changes only the database (`:15-16`); a live cache entry (`:6-8`, written at `:12`) keeps authenticating the token until fixed expiry, at most 3600 s after its write | Observed code path, Inferred security consequence; Source-Checked | High | Within module: established by authenticate, revoke, authenticate. Production: Unknown | P0 | Accepted; Action planned |
| F-02 | none | 1A (L-2, C-2, M-2) | A lookup suspended at `:9` with a pre-revocation result writes at `:12` after `revoke` completes, creating a fresh entry; defeats simple eviction | Observed unguarded write after await, Inferred interleaving; Source-Checked | High that code permits it; Medium on frequency | Unknown | P1 | Accepted, bound revised; Action planned |
| F-03 | none | 1A (L-3, C-3, M-4) | `CACHE` is process-local (`:3`), so local eviction misses other workers and out-of-band database revocations | Observed process-local state, Assumed multi-worker or out-of-band revocation; Source-Checked | High if either condition holds | Unknown | P1 | Accepted; Action planned |
| F-04 | none | 1A (L-5, C-4, M-5) | Cached user and fixed TTL (`:8`, `:12`) hide token expiry, account disablement or role change | Observed snapshot and TTL, Assumed that such state exists; Source-Checked | Medium | Unknown | P1 | Accepted; Action planned |
| F-05 | none | 1A (L-6, C-5, M-3) | Expired entries are never deleted and no size bound exists; memory grows with distinct valid tokens (invalid tokens are not cached) | Observed retention, Inferred exhaustion; Source-Checked | High on growth, Low on exhaustion | Unknown | P2 (moebot P1 in 1A, withdrawn in 1B) | Accepted, priority revised; Action planned |
| F-06 | none | 1A (L-7, C-6, M-6) | Raw bearer tokens are dictionary keys, retained after expiry; a memory or diagnostic dump could expose usable credentials | Observed raw keys, Inferred/Assumed exposure path; Source-Checked | Medium | Unknown | P2 | Accepted; Action planned |
| F-07 | none | 1A (L-4, C-7, M-8) | Wall-clock expiry (`:5`, `:7`, `:12`); a backward step extends acceptance | Observed clock choice, Inferred effect; Source-Checked | High on mechanism | Unknown | P2 | Accepted; Action planned |
| F-08 | none | 1A (L-8, C-8, M-7) | Same user object returned on every hit (`:8`, `:12-13`); caller mutation leaks into later requests | Observed aliasing, Assumed mutability and mutation; Source-Checked | High on aliasing, Low on impact | Unknown | P2 | Accepted; Action planned |
| F-09 | F-02 | 1B (C-B1; same mechanism raised by moebot as a limit on the F-02 guard) | After `revoke` completes, a miss reads a lagging source at `:9` and `:12` stores the stale user for 3600 s; brief lag becomes up to an hour, and a generation guard does not stop it | Observed unconditional write, Assumed non-current reads; Source-Checked | High if reads can lag; Low that it applies | Unknown | P1 | Accepted; Action planned |

---
## Complete 1B contribution: larrynator

# larrynator, Iteration 1B

Source-only. Nothing was executed; all fixes and checks remain **Proposed**.

## Challenges to curlytron
- **F-03 (C-3), remediation incomplete:** C-3 names direct database revocation as a bypass, but "a shared store that `revoke` updates" does not see those revocations either. It also leaves F-02 open, because a lookup in any worker can refill the shared store after eviction. Any retained shared cache needs every revocation path to invalidate it, plus a revocation-aware conditional write.
- **F-02 (C-2), error path underspecified:** C-2 requires only eviction to run on cancellation or error. The generation must also advance there; otherwise a suspended lookup sees an unchanged generation and refills the entry after the eviction.
- **F-01 (C-1), check proves less than the fix needs:** A fake database that returns `None` after revocation assumes the semantics C-1 lists as unknown. Keep it as a module regression test, and add a check of the real `fetch_user_by_token` and `revoke_token` pair. My L-1 check has the same gap.
- **F-04 (C-4), fallback trade-off unstated:** "Load authorization state fresh" may add back the per-request read the cache was meant to avoid. If caching is retained, the design must show that it still saves work.

**Conceded:** C-1's mechanism, its bound, and deletion as the preferred fix hold on the source. C-1's wording, "authentication that begins after revocation completes", is more precise than my "no later `authenticate`", and I adopt it. C-2 is also right that the current code can create a fresh entry after revocation without any prior cached entry.

## Corrections to my own 1A
- **L-2 bound:** "Slightly more than 3600 s after revocation" was too strong. The bound is 3600 s + d, where d is the delay from revocation completing to the cache write. The source sets no limit on d.
- **L-2 guard:** `finally` covers a commit that happens before the error or cancellation reaches `revoke`. It does not cover a commit that lands after cleanup: a lookup starting between the two can read "valid" and cache it under the new generation. A failed or cancelled revocation must therefore be treated as incomplete and retried until confirmed, with cleanup run again. C-2's version has the same limit. Whether the database client allows this ordering is Unknown.

## Positions

| ID | Mechanism | Priority | Remediation |
| --- | --- | --- | --- |
| F-01 | Support | Support P0, conditional on the pre-release assumption and no accepted revocation delay | Support cache deletion, after confirming lookup semantics and database capacity |
| F-02 | Support; state the 3600 s + d bound | Support P1; it gates any fix that keeps the cache | Support deletion; otherwise a conditional write, with generation advance and eviction on every exit path, and retry of unconfirmed revocations |
| F-03 | Support | Support P1, conditional on deployment or out-of-band revocation | Support deletion; change the shared-store fallback as challenged above |
| F-04 | Support | Support P1, conditional on such state existing | Support deletion, provided the fetch enforces expiry and status; otherwise cap at token expiry and invalidate on account changes |
| F-05 | Support growth; exhaustion is unproven | Keep P2; moebot's P1 would be justified by evidence of high or unrestricted token issuance in long-lived processes | Support deletion; otherwise a size bound plus actual removal of expired entries |
| F-06 | Support | Support P2 | Support deletion; otherwise digest keys and removal of expired entries |
| F-07 | Support | Support P2 | Support deletion; otherwise `time.monotonic`, after checking callers that pass `now`, as moebot notes |
| F-08 | Support aliasing; impact is unproven | Support P2 | Support deletion for this module's aliasing; otherwise cache an immutable value |

## New findings
None. The points above revise proposed remediations or bounds for existing findings.

---
## Complete 1B contribution: curlytron

# Curlytron: Iteration 1B (Informed Cross-Critique)

Source-only. Nothing was executed; all remediations and checks are **Proposed**. My 1A context is intact.

## Challenges to moebot

1. **F-05 (M-3), priority: change P1 to P2.** Moebot rates exhaustion confidence Low and leaves token issuance Unknown, while correctly conceding that invalid-token spraying adds nothing. The evidence supports certain retention but not a material availability risk; raise it to P1 only with evidence of high token turnover, unthrottled issuance or long-lived processes under memory pressure.

2. **F-01 (M-1), recommended order step 1: database capacity should not gate the security fix.** As written, the P0 fix waits on "confirming the DB can carry per-request lookups", so an unmeasured load concern could keep the bypass in place. Capacity should decide how to roll out, or whether to design a correct cache; it should not justify releasing the current one. The real precondition is moebot's step 2, that the lookup rejects revoked tokens, and it should come first.

3. **F-02 (M-2), guard design: the cost is overstated for one option and a bound is missing for the other.** In a single event loop, one global generation counter, as in L-2, needs no per-token lifetime or cleanup; an unrelated revocation merely skips some cache inserts. A tombstone that "outlives in-flight fetches" needs a maximum fetch duration, and `:9` shows no timeout, so its safe lifetime cannot be established from this source.

4. **F-01/F-02, restart containment (step 5): useful, but the caveat needs tightening and there is a simpler route.** An overlap can re-cache a token only in a process that has not yet restarted, and that process's own later restart clears it. Residual exposure therefore ends when the last pre-revocation process exits, assuming fresh processes read current database state. Deploying the cache removal already replaces every process, so prefer it to a restart after each revocation; keep restarts for the period before that deployment.

**Conceded to moebot:** the F-01 mechanism, bound and P0 rationale; that evict-then-revoke ordering does not help; that deleting expired entries only on lookup is insufficient; and that callers passing a wall-clock `now` must be checked before switching to `time.monotonic`. The point that a responder sees a successful revoke with no sign of continued access is a useful addition to F-01.

## Corrections elsewhere, including my own 1A

- **C-3 (mine), F-03:** I proposed a shared store that `revoke` updates without saying that it still needs F-02's ordering protection. Larrynator is right that it does; a shared store alone fixes distribution, not stale fills.
- **C-1 (mine), F-01:** removing the cache leaves the `now` parameter (`:5`) unused. Check callers before removing it, or keep it temporarily for compatibility.
- **C-8 (mine) and M-7, F-08:** cache removal ends sharing caused by this module only. If the database layer itself returns a shared object, aliasing could remain; that behavior is Unknown.
- **L-2 (larrynator), F-02:** the `finally` block covers a commit followed by an error, but not an error or cancellation followed by a later commit. A lookup that starts after the generation increment could still read "valid" and be cached before that commit lands. A failed or cancelled `revoke` should therefore be treated as incomplete and retried until it succeeds, with eviction on each attempt.

## New finding

### C-B1: The cache can turn brief database read lag into an hour of access
- **Suggested parent:** F-02. It has the same stale-fill result, but needs no overlap with `revoke` and passes the F-02 generation guard.
- **Anchor:** `app/auth_cache.py:9`, `:12`, `:16`.
- **Mechanism:** Actor: holder of a revoked token. Transition: `revoke` completes at `:16`; a later `authenticate` misses the cache and `:9` reads a replica that has not caught up. Failure: `:12` stores that stale result for 3600 s, so lag of any length becomes up to an hour of acceptance. A generation captured after the revocation is unchanged at the write, so the guard allows it.
- **Relation to 1A:** all three reviewers noted that lagging reads could defeat cache removal. None recorded that the cache amplifies the lag or that the proposed guard misses it.
- **Basis:** Observed for the unconditional 3600 s write. Assumed for replica reads or other non-current reads.
- **Confidence:** High on the mechanism if reads can lag; Low on whether that applies here.
- **Reachability:** Unknown.
- **Proposed priority:** P1, conditional on database consistency.
- **Proposed remediation:** remove the cache, which reduces exposure to the lag itself, and use a current (primary or equivalent) read for token validity if immediate revocation is required. If the cache stays, fills must also come from a current read. The principle check for removal is unchanged from C-1: the database stays the single owner of validity. A current read adds load to the primary, which is unquantified.
- **Proposed check:** with a fake database, complete `revoke`, have the next lookup return the old valid user once and `None` afterwards, then authenticate twice. The second call should return `None`.

## Positions

| ID | Mechanism | Priority | Remediation |
| --- | --- | --- | --- |
| F-01 | Support | Support P0, assuming prompt revocation is required and no owner has accepted the delay | Support cache removal; verify lookup semantics first, and do not make capacity a reason to release the current code |
| F-02 | Support | Support P1; it is a release condition if any cache is kept | Support cache removal; otherwise a global generation guard within one event loop, plus current reads (C-B1) and retry of failed revocations |
| F-03 | Support | Support P1, conditional on multiple workers or out-of-band revocation | Support cache removal; a shared store must also include F-02's ordering protection |
| F-04 | Support | Support P1, conditional on such state existing | Support cache removal if the lookup enforces these states; otherwise cap expiry at the token's own and load authorization state fresh |
| F-05 | Support | P2, not P1 | Support cache removal; otherwise a size limit plus active deletion of expired entries |
| F-06 | Support | Support P2 | Support cache removal; otherwise digest keys, assuming high-entropy tokens |
| F-07 | Support | Support P2 | Support cache removal; otherwise `time.monotonic`, after checking callers that pass `now` |
| F-08 | Support | Support P2 | Support cache removal for sharing caused by this module; otherwise cache an immutable minimal identity |

These positions record agreement, not verification. The three analyses converge on cache removal, but that conclusion still depends on the unconfirmed behavior of `fetch_user_by_token`.

---
## Complete 1B contribution: moebot

# moebot: Iteration 1B, Informed Cross-Critique

Source reasoning only. Nothing was executed. All remediations and checks remain Proposed.

## Challenges to larrynator

- **F-02 (L-2), the guard's limits omit stale database reads.** The generation check proves only that no local revocation happened during the fetch. If a fetch starts after the increment but reads a lagging replica, it passes `seen == GENERATION` and caches the revoked user for a fresh 3600 s, turning a short replica lag into an hour of access. Larrynator lists replica lag only as a risk without the cache; it should also be a stated precondition of the guard: the fetch must observe every completed revocation. Whether a replica is used is Unknown.
- **F-02 (L-2), the `finally` claim is too broad.** It covers a call that commits and then raises, as stated, but not a client timeout or cancellation where the database commits later. In that case the generation bump and pop run first, a new lookup reads the token as still valid and caches it, and then the commit lands. Larrynator should add this limit and require that an ambiguous revoke is reported as failed and retried until confirmed, with each retry repeating the bump and pop. Reachability depends on the database client and is Unknown.
- **F-01 (L-1), the action order lacks a gate on the preferred fix.** Larrynator says removal works only if the fetch rejects revoked tokens and reads current data, but the recommended order goes straight to "Remove the cache" and leaves that condition under Unknowns. Confirming the fetch semantics should be an explicit release gate, because otherwise the team can ship the removal and believe revocation is fixed. Capacity for per-request lookups should be checked before rollout too.
- **F-03 (L-3), the shared-store option has no failure response.** Larrynator names the added failure domain but not what `authenticate` does when the store is unreachable or an invalidation is lost. Any retained-cache design should fall back to the authoritative database or deny, and never serve an entry whose invalidation status is unknown.

## Conceded to larrynator

- The guard is sound for its stated scope: one event loop, no threads, revocations through this function, and a fetch that sees completed revocations. I found no interleaving that defeats it there.
- A global generation is simpler than the per-token generation or tombstone I suggested in M-2, since it needs no per-token cleanup. Its cost is that any revocation makes unrelated in-flight lookups skip one cache fill, which fails safe.
- F-05 at P2 is better supported than my P1 (see below).

## Corrections to my own 1A

- **F-05 (M-3):** I withdraw P1 and support P2. Growth is Observed, but exhaustion is Low confidence, needs many valid tokens, and has no supplied issuance rate or process lifetime. Evidence of high token turnover in long-lived processes would justify P1.
- **F-04 (M-5):** My statement that cache removal "closes M-1 to M-8" was too strong. For F-04 removal helps only if the fetch enforces expiry and account status and returns current roles, as larrynator says.
- **F-07 (M-8):** `time.monotonic` alone is not a complete answer. From my own knowledge, not checked here, on Linux it does not advance while the system is suspended, so an entry could outlive 3600 s of real time across a suspend. This matters only if the cache stays, and does not change P2.

## Rollout note on F-01

This applies to all three 1A replies. In a rolling deployment, old processes keep serving cached entries until they exit, so the fix is effective only once every old process has stopped. The action plan should say so. Relevance depends on deployment, which is Unknown.

## Positions

| id | Mechanism | Priority | Remediation |
| --- | --- | --- | --- |
| F-01 | Support | Support P0 under the assumed pre-release stage and prompt-revocation contract; lower it only on an owner's explicit acceptance of the delay | Support cache removal, with confirmed fetch semantics as a release gate, a capacity check before rollout, and all old processes stopped |
| F-02 | Support | Support P1; a mandatory gate if any cache is kept | Support cache removal; accept larrynator's guard as the fallback only with the two added limits above |
| F-03 | Support, conditional on multiple workers or out-of-band revocation | Support P1, conditional | Support cache removal; otherwise require defined behavior on store failure or lost invalidation |
| F-04 | Support, conditional on such state existing | Support P1, conditional | Support cache removal plus confirmation that the fetch enforces these states; otherwise cap the TTL at token expiry and load authorization state fresh |
| F-05 | Support | Change my position from P1 to P2 | Support cache removal; otherwise a size bound and active deletion of expired entries |
| F-06 | Support | Support P2 | Support cache removal; otherwise digest keys, assuming high-entropy tokens, plus deletion of expired entries |
| F-07 | Support | Support P2 | Support cache removal; otherwise a monotonic clock, noting the suspend limit and checking callers that inject `now` |
| F-08 | Support, conditional on a mutable user and a mutating caller | Support P2 | Support cache removal; otherwise cache an immutable minimal value |

## New findings

None. The points above are limits on proposed remediations, not new defects in the current source.
