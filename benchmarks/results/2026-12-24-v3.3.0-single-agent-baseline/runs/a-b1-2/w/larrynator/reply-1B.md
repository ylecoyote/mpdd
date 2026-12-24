# Reply 1B: Larrynator (cross-critique, source only)

## Challenges to Curlytron

- **CUR-3 coverage is overstated:** deleting `:6-8` and `:12` removes CUR-1, CUR-2 and CUR-6 outright, but it covers CUR-4, CUR-5 and CUR-7 only if `fetch_user_by_token` (`:9`) reads current state, enforces expiry and returns a fresh object. A replica, identity map or cache inside `db` would keep the failure, so the stated precondition should include object freshness and no hidden caching.
- **CUR-3 invariant needs a boundary (this also corrects my L-1 and L-2 wording):** even without a cache, a request whose `:9` read precedes the revocation commit can return the user after `revoke` returns. The testable invariant is "calls to `authenticate` that *start* after `revoke` returns get `None`", so a check that releases an already in-flight call and expects `None` from that same call would fail the recommended fix too.
- **CUR-3 cache fallback:** a shared revocation-version check on every hit (`:6-8`) adds a remote read per request plus a new invalidation state that every revocation path must write. By First Principles, SRP and DRY, it is justified only if that check is measurably much cheaper than `:9` and one owner covers all revocation paths; neither is established.

Conceded: CUR-1, CUR-2 (including the pop-before and pop-after variants), and the preferred removal itself.

## Registry fidelity

My findings keep their meaning, including the split of L-4 into F-05 and F-06. One refinement to F-03: revocation by another path (for example, direct DB change while this process holds the entry at `:6-8`) does not depend on multi-process topology. Only the other-process half is conditional on deployment. The mechanism text already names both, so only the "Assumed topology" label is too narrow.

## New findings

None.
