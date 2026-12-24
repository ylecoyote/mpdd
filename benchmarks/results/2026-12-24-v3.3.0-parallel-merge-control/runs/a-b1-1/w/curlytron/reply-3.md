# Curlytron: Iteration 3 (delta only; Proposed, nothing executed)

Context: replies re-read from the packets; nothing unrecoverable.

- **One validity predicate, owned by the token store.** Require `fetch_user_by_token` to return `None` for revoked, expired, disabled or deleted principals in a single authoritative read (primary or read-after-write, no inner cache). Failure: errors and timeouts propagate and authentication is denied, with no last-known-good fallback. Owner: token-store maintainer. Run the same revoke/disable/expire vectors against the real adapter; this is what closes F-11, F-04 and F-05.

- **Pin the no-copy property, not just the revoke sequence.** An out-of-band change and a second store catch a cache reintroduced under any key or invalidation scheme on `revoke()`:

```python
assert await authenticate(t, db_a) == user
db_a.disable_directly(t)                  # bypasses revoke()
assert await authenticate(t, db_a) is None   # F-03, F-05
assert await authenticate(t, db_b_without_t) is None  # F-12 (run after a fill via db_a)
```

- **Cache exception gate.** Any later cache (here or in a caller) needs: measured need, owner-approved maximum revocation delay, store-scoped key, and these vectors rewritten to assert that bound. Otherwise reject in review.

## New finding (compact)

- **c-10:** A caller that authenticates once and keeps the result (long-lived connection, session object) stays authorized after revocation, even with R1. Basis: Assumed (no callers supplied); reachability Unknown. P2; check callers, re-authenticate per request or bound session age.
