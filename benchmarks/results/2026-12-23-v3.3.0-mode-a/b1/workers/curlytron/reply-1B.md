# Curlytron: Iteration 1B (cross-critique of Moebot)

Source-only. Nothing executed or applied. I agree with Moebot on the mechanisms of F-01 to F-09 and on cache removal as the default. The critiques below concern sequencing, remediation details and priority.

## Material critiques

1. **F-01, action order: changes the remediation sequence.** Moebot puts "decide revocation latency and confirm topology" ahead of containment, but bypassing the cache is the right containment under any answer to either question. Gate the bypass only on the DB contract and load capacity; latency and topology matter only if someone proposes keeping the cache.

2. **F-01, priority: changes the wording, not the order.** Moebot's default of P0 rests on a requirement and a decision stage that are not supplied, while `evidence.md` reserves P0 for an established blocker. I propose P1 as first action, becoming P0 once the owner confirms either that this is deployed or a release candidate, or that prompt revocation is required.

3. **F-02, ambiguous `revoke` failure: changes the cache-retained remediation.** Moebot rightly says this case must be specified but gives no mechanism, and advancing the generation only after a commit does nothing when the commit succeeds and the call raises. My own `finally` rule is also incomplete, as Larrynator notes: if the DB commits after the timeout, a lookup between the `finally` and that commit can cache T again. A retained cache therefore needs `finally` eviction **plus** a rule that `revoke` is not reported successful until a retry confirms it, with eviction repeated on that retry. This is further reason to prefer removal.

4. **F-09, coalescing: changes the remediation constraint, not the priority.** If coalescing is later added to offset the load from removing the cache, a request that starts after `revoke` could join a lookup that read T before it, and be accepted. Any coalescing must refuse to join lookups begun before a revocation; otherwise it brings back a brief form of F-01 with no cache present. Keep F-09 at P2, but treat DB capacity as a rollout condition for removal.

5. **F-07, `time.monotonic`: changes the remediation, stays P2.** It fixes backward clock adjustment, but on some platforms (Linux, from unsourced recollection) the monotonic clock does not advance during system suspend, so entries could outlive 3600 s of real time after a VM pause. If the cache stays, state which behaviour is wanted; removal makes the choice moot.

## Concessions
- **F-02:** Moebot is right that the overlapping `authenticate` call may itself return the user. The check should judge only a later call. My 1A check already does.
- **F-02, frequency:** my "Medium on practical occurrence" had no evidence behind it. Moebot's and Larrynator's Low, or the registry's "not established", is better; use the registry wording.
- **F-01, process restart:** Moebot's observation is useful as incident containment. It works only if every process holding the token restarts **after** the DB revocation commits; an earlier restart lets the token be cached again.
- **F-03:** no challenge. Measured DB load should come before any shared cache or broadcast.

## Registry corrections
- **F-04 combines mechanisms with different fixes.** Suggest submechanisms, keeping F-04 as parent:
  - F-04a, the token's own expiry: can be fixed locally by capping the TTL, if the expiry is available.
  - F-04b, account disablement, role change and out-of-band revocation: a local TTL cap cannot fix these; they need DB validation or an external invalidation signal.
- **CT-3 closure list:** my 1A list omitted F-07. Removing the cache also closes F-07. It closes F-04 only as far as `fetch_user_by_token` enforces those states, and it does not close F-09.

## New findings
None.

## Net position
The DB contract is the decisive unknown: if `fetch_user_by_token` accepts revoked tokens or reads from a lagging replica, neither removal nor the generation guard is sufficient. Check that contract and DB capacity first, then remove the cache.
