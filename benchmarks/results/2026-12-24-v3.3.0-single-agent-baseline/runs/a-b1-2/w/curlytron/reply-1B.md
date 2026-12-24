# Curlytron 1B: cross-critique of Moebot (source-only, nothing executed)

## Challenges

1. **M-1, "assumption to confirm: revocation sooner than 1 hour" (`:12`, `:15-16`):** The question should not soften F-01, since a `revoke` operation that leaves the token usable is a defect for adoption unless a named owner accepts a staleness bound. A missing requirement is not tolerance.

2. **M-2 and next action 3, "database is the single authority" (`:9`):** I support deletion, but it restores revocation only if F-04 holds. A lagging replica or a cache inside `db` would be a surviving second copy, so F-04 must gate the remedy and not sit beside it.

3. **Next action 4, regression checks (`:9`, `:16`):** Once the cache is gone, checks (a) and (b) against a fake `db` pass because of how the fake is written, and say nothing about F-04. At least check (a) needs the real `fetch_user_by_token` and `revoke_token` against the deployed read topology.

4. **M-6, coalescing (`:6-9`):** Agreed that it should not be added, for a stronger reason: a caller arriving after `revoke` could join a fetch started before it and receive the revoked user, which extends F-02 to requests that never read stale data themselves.

## Concessions
- **M-2, TTL counted from before `:9`:** Correct and worth keeping. If a cache is retained and reads are current, this bounds F-02, F-03 and F-12 staleness with no invalidation coordination, provided elapsed time is measured monotonically (M-7). It is containment within an owner-stated bound, not "revoked means rejected".
- M-3 and M-5: no material challenge. Hashing keys (M-5) does nothing for staleness or growth.

## Remediation assessment: delete the cache
- **First Principles:** It eliminates the stale-copy class in this file; it does not cover staleness below `db` (F-04).
- **SRP:** Validity is owned by the database alone.
- **DRY:** It removes the duplicated validity rule. No new state or coordination is added.
- **Open cost:** one read per authentication, unmeasured.

## Registry check
- **F-02:** Meaning kept, but one variant from CUR-2 was dropped: evicting **before** `await db.revoke_token` (`:16`) also fails, because a concurrent `authenticate` can refill the entry before the commit. Please restore it, so that "pop first" is not taken as the fix.
- **F-01, F-03, F-04, F-05, F-06, F-08, F-09, F-10:** my meaning is kept.

## New findings
None.
