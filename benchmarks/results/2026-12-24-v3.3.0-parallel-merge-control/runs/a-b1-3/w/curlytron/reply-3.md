# Curlytron: Phase 3 (delta-only remediation)

All Proposed; nothing executed. No dissent from any ruling. No new material finding. Context was complete. Table and column names below are Assumed, since `db` is not supplied.

- **One validity predicate, owned by `db` (F-04, F-05, F-09, F-11).** `fetch_user_by_token` (`:9`) evaluates it in one statement on the primary, using the database clock. Disabling a principal then needs no per-token revocation. A database error or timeout propagates from `authenticate`: no user and no fallback, reported as unavailable rather than invalid (F-14). `revoke_token` (`:16`) is idempotent; on an exception the caller treats the outcome as unknown and retries, never reporting success.

```sql
SELECT p.id, p.roles
FROM tokens t JOIN principals p ON p.id = t.principal_id
WHERE t.token = :token AND t.revoked_at IS NULL
  AND t.expires_at > now() AND p.disabled_at IS NULL;

UPDATE tokens SET revoked_at = COALESCE(revoked_at, now()) WHERE token = :token;
```

- **Only if R-B survives (closes its F-04 gap):** the same query also returns `remaining`, the seconds to `t.expires_at` by the database clock. Set `expires = started + min(T, remaining)` with monotonic `started`. The read follows `started`, so the entry cannot outlive the token, and app and database clocks are never compared.

- **Only if in-flight requests must also be stopped (F-13):** the service performing a protected action re-runs that predicate with `FOR SHARE OF t, p` inside the action's own transaction. Revocation or disablement then waits for running guarded actions, and later ones see it. This assumes PostgreSQL-style row locks and actions committed in that database. Bound transaction time, or revocation can stall.
