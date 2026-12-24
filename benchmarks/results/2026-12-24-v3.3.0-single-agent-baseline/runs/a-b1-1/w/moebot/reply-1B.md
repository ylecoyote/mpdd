# Reply 1B: moebot

## Challenges to larrynator

**CH-1 (L-1 invariant, L-2, F-01/F-02).** "Once `revoke(token)` has returned, `authenticate(token)` must not yield a user" cannot be met by cache removal alone: a call whose `db.fetch_user_by_token` (:9) read "valid" before the revoke committed can still return that user afterwards. Restate it for calls that start after `revoke` returns, and make treatment of in-flight calls a separate requirement decision (basis Inferred; DB ordering unknown).

**CH-2 (remediation 1).** Removing the cache is the right default, but "tradeoff: one DB read" understates the rollout risk: DB read volume rises by an unmeasured factor and cached tokens no longer ride out a DB outage. Release needs a load and DB-availability answer as a gate, so that an incident does not lead someone to put the unfixed cache back.

**CH-3 (remediation 2).** A generation check that only rejects stale writes (:12) does nothing to an entry written before another process revokes; the shared revocation state must also be read on every hit (:6-8), with defined fail-closed behavior when it is unreachable.
- Principle check, once: First Principles, this compensates for a copy that need not exist; SRP, it adds a second invalidation owner beside `db`; DRY, validity would live in `db`, the cache and the generation store. Reject unless measured load shows that a shared per-hit read is materially cheaper than `fetch_user_by_token`.

**CH-4 (proposed checks).** All three checks can pass in one process against a fake `db` while F-03, F-04 and a lagging replica remain. Add a two-process revoke case, a revocation made outside this `revoke`, and a run against the real `db` read path; without these, L-3 has no test.

No challenge to L-4 through L-7.

## New material finding

**MB-9 (parent F-01).** A candidate fix that evicts after `await db.revoke_token(token)` (:16) skips eviction if that await raises or is cancelled after the revoke has committed, leaving the revoked token cached while the DB shows it revoked. Any cache-keeping fix needs eviction in `finally` plus a fault-injection check. Basis: Inferred (failure semantics of `revoke_token` unknown). Confidence: Medium. Reachability: Unknown. P2, and moot if the cache is removed.

## Registry confirmation

Meaning of my findings was kept in F-01 to F-07. Corrections and changes:

1. **My anchor error:** in reply-1A, MB-1 and MB-2 cite `revoke` as app/auth_cache.py:36-37. The correct lines are **15-16** (I used line numbers of the packet file, not of the listing). The ":17 area" in MB-4 is also spurious; its anchors are :6-8 and :12. Mechanisms are unchanged.
2. **F-10:** my qualification was dropped. "Unknown/revoked tokens are never cached" holds only for a token with no existing entry; a token cached before revocation stays cached (F-01), and F-02 can cache one during revocation. Suggested wording: "a DB result of None is never cached."
3. **F-03:** my basis for MB-3 was Inferred; the registry has Assumed. I accept Assumed for topology and external revocation paths; the process-locality of :3 is Observed.
4. **F-02:** my High confidence was only that the source permits the interleaving; Medium for actual occurrence is consistent with that.
