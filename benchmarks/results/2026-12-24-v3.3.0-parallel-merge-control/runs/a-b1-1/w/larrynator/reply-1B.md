# Larrynator: Iteration 1B (critique of Curlytron)

Source-only; nothing executed or changed.

## Concessions
I support c-1's mechanism, P0 priority and removal remedy, including its principle check. I also support the mechanisms in c-2 and c-3, with the limits below. c-4 to c-8 match my l-4 to l-8 closely enough that I raise no material challenge to them.

## Challenges

1. **c-1 (scope of what removal fixes):** Removing `CACHE` eliminates staleness that this module introduces, but not all of c-3 or c-4: a lagging replica, a cache inside `db`, or a lookup that does not enforce expiry would preserve them. "Removes ... in one change" should be conditional on the whole of g-1, not only on the lookup rejecting revoked tokens.

2. **g-1 / proposed check (interleaving):** The "forced interleaving where `revoke` completes between :9 and :12" states no expected result, and after removal line 12 no longer exists while the in-flight call can still return the user it read before revocation. The check should assert that a *subsequent* `authenticate` returns `None`; requiring the in-flight call to fail is a stronger invariant that cache removal does not provide.

3. **c-2 (generation fallback):** The design omits the lifetime of its own generation or tombstone state: if it is pruned while a lookup is in flight, the recheck at line 12 can pass, and if it is never pruned it grows without bound. It also needs eviction, or a generation check on every hit, stated explicitly for entries cached before a successful revoke; this strengthens the case for removal.

4. **c-1 (patch delta, minor):** Reducing `authenticate` to a single return is sound, but the signature includes `now=time.time`. Dropping that parameter would break any caller that passes it; callers are unknown, so check them or keep it through the change.

## Registry meaning check (l-*)
- l-1 to l-8 keep their meaning in F-01 to F-09, with l-4 split across F-04 and F-05 as intended. The l-1 precondition is carried in F-11.
- **One omission:** the l-1 residual is not recorded. Even with no cache, a request whose lookup completed before the revocation committed can still finish. Please record it under F-01's remediation, so that removal is not reported as giving instantaneous revocation.

## New findings
None.
