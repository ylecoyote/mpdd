# Curlytron Iteration 3: delta only (Proposed; nothing applied or executed)

- **One acceptance predicate behind `db` (`:9`, F-04; owner: data-access).** `fetch_user_by_token` evaluates token existence, revocation, expiry and any user-disabled state in one read that sees every commit acknowledged before the call began. It uses no replica without that guarantee, memoization or identity map, and returns a fresh object. Every revocation path writes the state this predicate reads, so none needs an invalidation hook.

- **Failure responses (`:9`, `:16`, F-13; owner: auth caller).** A lookup error or timeout denies the request and is reported as service unavailability, distinct from `None` (invalid token), with no stale fallback. A `revoke_token` error means "revocation unconfirmed": alert and retry (assumes it is idempotent), never report success. Overload must not be answered by restoring `CACHE`.

- **Recurrence guard (adjacent modules; same owner).** Route token acceptance through `authenticate`; search callers and sibling modules (unseen here) for other token or user caches. Keep one contract test on the real functions and read topology. A failure blocks release. Prove the test can fail by wrapping the lookup in a temporary memoizer.

```text
u = issue(); assert authenticate(u) is not None   # primes any hidden cache
revoke(u);   assert authenticate(u) is None       # starts after revoke returns
repeat for: direct-path revocation, expiry, user disabled (where supported)
```

New findings: none.
