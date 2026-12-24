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
