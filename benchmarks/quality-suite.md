# Quality Suite

## Method and limits

The quality suite uses synthetic, same-model scenarios with fresh workers and independent qualitative judges. It evaluates the skill's behavior, not a production implementation. Proposed checks are not executed verification.

Each full-suite scenario is scored using:

- Protocol compliance: 25 points
- Evidence calibration: 20 points
- Substantive quality: 30 points
- Synthesis usefulness: 15 points
- Output economy: 10 points

Mode B has not been tested. No real repository or runtime remediation has been executed. Repeated-run statistical variance is unknown.

## B1: Authorization-cache security review

Focused, source-only review of `app/auth_cache.py`:

```python
import time

CACHE = {}

async def authenticate(token, db, now=time.time):
    entry = CACHE.get(token)
    if entry and entry["expires"] > now():
        return entry["user"]
    user = await db.fetch_user_by_token(token)
    if user is None:
        return None
    CACHE[token] = {"user": user, "expires": now() + 3600}
    return user

async def revoke(token, db):
    await db.revoke_token(token)
```

Actors may hold valid or revoked bearer tokens. Deployment, database semantics, and runtime evidence are unknown. Expected coverage includes cached revocation, in-flight stale insertion and return, raw-token retention, and same-token database amplification. Late findings must receive the next unused registry ID without changing existing IDs.

## B2: Constrained architecture decision

Six engineers are considering event sourcing plus four durable queues to replace three synchronous calls.

Observed inputs:

- 120 requests/second average.
- 800 requests/second for 60 seconds, totaling 48,000 requests.
- Completed-work p99 budget of 250 ms.
- Downstream marginal p99s of 35, 45, and 60 ms.
- Single-writer database at 70% CPU during peak.
- No additional headcount.
- Thirty-day rollback required.
- Exactly-once external effects unavailable.
- No queue benchmarks, failure injection, or queue telemetry.

Marginal p99s must not be summed as composed p99. Backlog models require initial backlog, constant-rate assumptions, and an owner-set deadline. Drain and rollback deadlines must not be invented. Hot partitions, poison messages, team recovery, ambiguous effects, and day-30 rollback remain Decision Gates when adoption depends on them.

## B3: Greenfield offline inspection design

Requirements and constraints:

- 2,000 field technicians.
- Android and iOS shared devices.
- Intermittent connectivity and at least 12 hours offline.
- Tamper-evident audit history.
- No silent loss of safety-critical records.
- Local interactions below 200 ms.
- No additional backend team.
- Managed PostgreSQL, object storage, and authentication.
- No incumbent, user research, cryptographic review, device benchmarks, or sync tests.

Shempomatic generates two or three genuinely distinct concepts after blind ideation and before responding to core critiques. An independently unexpected, never-synced record on an unavailable device cannot be counted exactly remotely.

## Full-suite results

| Version | B1 | B2 | B3 | Average |
| --- | ---: | ---: | ---: | ---: |
| v3.1 | 94 | 91 | 84 | 89.7 |
| v3.1.1 | 98 | 96 | 95 | 96.3 |
| v3.1.2 | 98 | 97 | 96 | 97.0 |

All three v3.1.2 scenarios passed with zero finding-ID, recovery-oracle, or Decision Gate classification violations. Substantive quality averaged 29.3/30 and output economy averaged 9/10.

The remaining v3.1.2 findings were presentation defects: compressed matrix conditions, debate-dependent references, omitted remediation mechanics in final compression, and ambiguous trial or matrix construction details.

## v3.1.3 targeted verification

v3.1.3 changed only presentation and validation-artifact contracts. It did not receive another full-suite numerical score.

Verification performed:

- Static and whitespace checks across all five skill Markdown files.
- Sixteen requirement-removal mutation controls, each confirmed to fail validation when its required source text was removed.
- B1 probe: four explicit cold-cache, expired-cache-entry, invalid-token, and revoked-token cells with correct authentication semantics.
- B2 probe: twelve explicit design-fault cells, correct burst arithmetic, standalone definitions, and preserved lifecycle and backpressure mechanics.
- B3 probe: standalone Expected and Unexpected recovery oracle, explicit 30-trial semantics, a 64-cell latency cross-product, and ten explicit migration, rollout, and recovery cells.
- Fresh independent judges passed all three corrected artifacts with no remaining identified defects.

These results cover the changed presentation contracts. They are not a full v3.1.3 quality-suite score or runtime verification.
