# Curlytron: Iteration 3 (Delta-Only)

Everything is **Proposed**; nothing was executed or applied.

## Artifact: cache data, never the decision

If caching returns, every authentication still makes a current validity read. Only profile data may be cached, under a version supplied by that read.

```python
# Sketch: fetch_token_status and fetch_profile are new, assumed database calls.
async def authenticate(token, db, profiles):
    status = await db.fetch_token_status(token)  # current read, every call
    if status is None:                           # revoked, expired or disabled
        return None
    key = (status.user_id, status.version)
    profile = profiles.get(key)
    if profile is None:
        profile = await db.fetch_profile(*key)   # exactly this version, or raise
        profiles.put(key, profile)               # bounded, immutable values
    return profile
```

| Element | Requirement |
| --- | --- |
| Owner | The database owns validity and version. The auth module owner is the only one who may approve caching here. |
| Transition | Revocation, expiry and disablement make `status` `None`. Any role or profile change advances `version` in the same transaction. |
| Neighbouring modules | Call `authenticate` for each request; never keep its result beyond that request. |
| Limits | Fixed maximum entries with eviction; no tokens in keys or values. The size is an open decision. |
| Failure response | If the status read or a needed profile read fails, raise and deny. Never fall back to a cached profile without a current status. |
| Recurrence check | At every authenticated entry point: authenticate, revoke **directly in the database**, authenticate again; expect denial. Repeat with a second worker, and with a role change. |

**Why this shape:** a stale or late cache fill cannot grant access, so no generation guard or invalidation broadcast is needed. It saves only the profile read. If that saving is not measurable, keep no cache.

## Containment if the vulnerable version is running

| Step | Operation | If it fails |
| --- | --- | --- |
| 1 | Confirm the real lookup denies revoked tokens and reads current data. | F-01 stays open; fix the lookup first. |
| 2 | Until the fix is deployed, after each **confirmed** revocation, restart every old process. | Take any process that cannot be restarted out of service. Retry an ambiguous revocation until confirmed, then restart. |
| 3 | Deploy cache removal, then drain and stop all old processes by an owner-set deadline. | Force-stop them at the deadline. |
| 4 | Block rollback to the cached version. | If the new version fails, fix forward or stop serving authenticated traffic. |
| 5 | Confirm from the process inventory that no old version remains, then run the recurrence check on the deployed version. | F-01 stays open. |

**F-01 can be closed** when steps 1, 3, 4 and 5 have recorded passing results.

- **After closure:** review access by revoked tokens between each revocation and the last old process exit. Invalidate any session or credential issued from that access, because it can outlive the cache.
- **Open decisions:** the owner's name, drain deadline, cache size, and whether the database can supply an atomic version.

I support the final mechanism, priority and remediation for F-01 to F-09, with no exceptions. No new findings.
