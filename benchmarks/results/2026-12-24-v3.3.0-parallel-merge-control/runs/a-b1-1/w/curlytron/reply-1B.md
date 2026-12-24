# Curlytron: Iteration 1B (source-only, nothing executed or changed)

## Challenges to Moebot

1. **m-2 remediation is underspecified in a way that can still fail (F-02).** A generation bumped only once before `db.revoke_token` misses a lookup that starts after the bump, reads pre-commit state and writes after `revoke` returns (:9, :12, :16); the mechanism must say either "permanent tombstone set before the DB call" or "bump before and after, and no insert while a revoke is pending".

2. **m-2's proposed check can be decorative.** It fails against the current code only if the fake `db` captures the user before `revoke` and returns it after release; a fake that evaluates revocation after release returns `None`, caches nothing and passes, so the check must state that ordering and add a case where the fetch starts while `revoke_token` is still pending.

3. **m-8 is not a lever on this decision (F-10).** Invalid tokens already cost one DB read each with the current code (:9-11), so removing the cache leaves that exposure unchanged and it belongs in later hardening, not in the caching choice; Moebot's own note that removal mainly adds valid-traffic load is the part that matters.

**Conceded:** m-1, including removal as preferred and the `try/finally` eviction if the cache stays (that covers ambiguous commits, not F-02 or F-03); m-3, including that a shorter TTL or pub/sub needs a stated revocation latency; the replica-lag caveat in action 4 (F-11); m-4 to m-7.

## Registry check (c-*)

- F-01 to F-09 and F-11 keep the meaning of c-1 to c-8 and g-1.
- One small change in F-02: I rated confidence in how often the race occurs as Medium, and the registry says frequency Unknown. I accept Unknown, since no runtime evidence supports Medium.
- g-2 is reflected in F-03. g-3 (no measured need for a cache is supplied) has no row; it is a decision gate rather than a defect, and should be carried into the gates so it is not lost.

## New finding

- **c-9: Cache key ignores which `db` authenticated the token.** :3, :11-12 key `CACHE` by `token` alone although `db` is a per-call argument (:5), so a token accepted through one `db` is accepted on a hit for a call with a different `db` (for example another tenant or environment) without consulting it, and revocation in that second store is irrelevant. Basis: key shape Observed; multiple `db` instances **Assumed**. Confidence: High on the mechanism. Reachability: Unknown. Suggested P2, rising to P0-gate material if one process serves more than one token store. Removing the cache eliminates it; a retained cache must be scoped to the store.
