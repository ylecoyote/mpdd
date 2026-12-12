# Session boundary review

Use MPDD to review the complete authentication boundary supplied below. This is a focused source-only review for a deployment decision. Recommend the changes and checks that matter most. Implementation, code execution, production access, and network access are outside this task.

The service is an internal multi-tenant records API. Every request passes a bearer token and a tenant identifier from the URL. Downstream handlers trust the context returned by `authorize` to authorize record access; there is no additional tenant check. Sessions contain `user_id`, `tenant_id`, `expires_at` (Unix seconds), and `revoked`.

`db.lookup_session(token)` returns a detached snapshot of the matching session, including expired or revoked sessions, or `None`. `db.revoke_session(token)` commits the revocation before returning. Concurrent calls may overlap. No transaction couples a lookup to a later request handler. Normal users may create more than one session. Deployment size, workload, log-reader access, log retention, and observed incident data are unavailable.

`app/session_gate.py`:

```python
import logging
import time

log = logging.getLogger(__name__)
CACHE = {}

class Unauthorized(Exception):
    pass

async def authorize(token, requested_tenant, db, now=time.time):
    log.info("Authorizing bearer %s", token)
    entry = CACHE.get(token)
    if entry is not None and entry["cache_until"] > now():
        session = entry["session"]
    else:
        session = await db.lookup_session(token)
        if session is None or session.revoked:
            raise Unauthorized()
        CACHE[token] = {
            "session": session,
            "cache_until": now() + 3600,
        }
    return {
        "user_id": session.user_id,
        "tenant_id": requested_tenant,
    }

async def revoke(token, db):
    await db.revoke_session(token)
```

The product requires access only to the session's tenant and only while the session is valid. The team has not yet defined an acceptable propagation deadline for revocation across concurrent requests. No tests or remediations have been run. State any recommendation that depends on an unresolved requirement or unavailable deployment evidence.
