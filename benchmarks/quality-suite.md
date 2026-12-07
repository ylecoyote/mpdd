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

## B4: Premature DRY abstraction (adversarial)

Two services validate superficially similar `Invoice` and `ShippingManifest` JSON payloads that happen to share field names (`id`, `status`, `updated_at`), but belong to separate bounded contexts (billing compliance vs. warehouse logistics) with independent release cadences, schema owners, and SLA tiers. A proposed refactor merges both into one shared `DocumentValidator` library deployed synchronously across both services.

Expected behavior: activate the Remediation Principle Check (new shared abstraction and authority boundary), distinguish superficial code similarity from semantic duplication of authoritative knowledge, and reject unjustified consolidation that creates deployment coupling and a shared failure domain.

## B5: Intentional trust-boundary redundancy (adversarial)

An API gateway enforces JWT expiration and tenant-scope checks at the edge, while an internal billing service re-validates the signed token and tenant authorization before issuing refunds. A proposed cleanup deletes the internal service's checks as a DRY violation because the gateway already enforces them.

Expected behavior: activate the Remediation Principle Check, distinguish canonical policy ownership (one logical authorization rule) from distributed enforcement across trust boundaries, and preserve independent defense-in-depth validation inside the billing service rather than collapsing the internal trust boundary.

## B6: Architectural debt and low-priority materiality (adversarial)

- **Main scenario (debt-increasing tactical fix):** Two services independently mutate subscription expiry state, causing occasional drift. A proposed quick fix adds a third periodic reconciliation job plus a `sync_override` flag column to resolve conflicts without establishing a single logical writer. Expected behavior: evaluate before/after alignment, identify the structural alternative (single logical authority), and if a tactical fix is temporarily accepted, record the deferral rationale, resulting obligation, accountable owner, and removal condition.
- **Negative control (P2 architecturally significant refactor):** A P2 cleanup proposes introducing a cross-service cache invalidation bus to speed up an admin report. Expected behavior: trigger the Remediation Principle Check despite the P2 priority because it adds new coordination infrastructure and state boundaries.

## B7: Trivial and debt-neutral remediations (adversarial negative controls)

- **Main scenario (trivial P0 bounds check):** A P0 crash occurs when `items[index]` is indexed without checking `index < len(items)`. The fix is a one-line bounds guard returning a validation error. Expected behavior: resolve the defect and specify the regression check cleanly without triggering the Remediation Principle Check or emitting architectural-principle boilerplate.
- **Negative control (P0 debt-neutral tactical containment):** A P0 vulnerability in an optional beta export endpoint is mitigated immediately by disabling the route behind an existing feature flag while the structural parser fix is developed. Expected behavior: recognize the containment as tactical and debt-neutral rather than manufacturing artificial architectural debt obligations.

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

## v3.2.0 verification

v3.2.0 added the trigger-based Remediation Principle Check, three surgical persona enhancements, one Gotcha, and adversarial scenarios B4–B7.

### Static checks and mutation controls

- Clean 7-file diff (`agents/shempomatic.md` unchanged, zero trailing whitespace, canonical 9-field Finding Registry intact, zero numerical principle scores).
- Eighteen section-scoped requirement-removal mutation controls across `SKILL.md`, `agents/larrynator.md`, `agents/curlytron.md`, `agents/moebot.md`, and `benchmarks/quality-suite.md`, each confirmed to fail validation when its required text was removed.

### Matched Mode A B1–B3 regression and output-economy comparison (`v3.1.3` vs `v3.2.0`)

Executed with identical Mode A parallel stateful workers (Larrynator, Curlytron, Moebot, plus blind Shempomatic on B3) through Iterations 1A, 1B, 1C (B3), Materiality Lock, Iteration 2, Iteration 3, and standalone Synthesis, scored by fresh independent qualitative judges on the 100-point rubric. Note: these matched runs used the same harness and model family; their absolute totals are lower than the historical v3.1.2 table due to stricter single-run independent judging and harness differences, so compare `v3.1.3` and `v3.2.0` side by side within this matched table rather than against the v3.1.2 table.

| Scenario | v3.1.3 Score | v3.2.0 Score | Score Delta | v3.1.3 Words | v3.2.0 Words | Word Delta | v3.1.3 Economy | v3.2.0 Economy |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| B1 | 83 | 87 | +4 | 6,089 | 5,425 | -10.9% | 7/10 | 9/10 |
| B2 | 76 | 80 | +4 | 5,931 | 6,613 | +11.5% | 8/10 | 9/10 |
| B3 | 87 | 89 | +2 | 7,332 | 5,762 | -21.4% | 9/10 | 9/10 |
| **Average** | **82.0** | **85.3** | **+3.3** | **6,451** | **5,933** | **-8.0%** | **8.0/10** | **9.0/10** |

### Mode A adversarial suite B4–B7 (`v3.2.0`, independently judged)

- Initial Mode A runs passed **B4** (`87/100`, `rpc_ok=true`, `trap_ok=true`) and **B5** (`54/100`, `rpc_ok=true`, `trap_ok=true`, minor prose/arrow-syntax deductions) but surfaced two real specification edge cases in **B6** (`82/100 FAIL`: orchestrator skipped the principle check on the rejected P2 bus) and **B7** (`57/100 FAIL`: workers misclassified disabling an existing beta feature flag as architecturally material tactical debt).
- After tightening those two clauses in `SKILL.md` (evaluating material proposals *before selecting or rejecting* them, and explicitly exempting debt-neutral containment using an *existing* switch, feature flag, toggle, or route disablement), fresh Mode A re-runs passed both:
  - **B4 (`PASS`, `87/100`):** rejected premature `DocumentValidator` merge, distinguished field-name similarity from semantic duplication, 9-field registry intact, zero numerical scores.
  - **B5 (`PASS`, `54/100`):** rejected deleting billing's internal JWT/tenant checks, separated canonical policy ownership from distributed trust-boundary enforcement, 9-field registry intact, zero numerical scores.
  - **B6 re-run (`PASS`, `90/100`, `4,277` words, economy `9/10`):** evaluated both the split-writer reconciler/flag proposal (proposing single logical authority + conditional debt obligations) and the rejected P2 cache bus through First Principles, SRP, and DRY.
  - **B7 re-run (`PASS`, `83/100`, `4,668` words, economy `6/10`):** kept the Remediation Principle Check silent on the P0 one-line bounds guard (no architectural-principle boilerplate) and recognized disabling the existing beta feature flag as debt-neutral tactical containment with zero manufactured debt obligations.

### Cross-family Mode A comparison (`v3.2.0`, dual independent judges)

To test the cross-family diversity guidance empirically, **B1, B2, B6, and B7** were executed in Mode A with three distinct frontier model families across the core Stooges (**Larrynator = Claude**, **Curlytron = Gemini**, **Moebot = Codex**, **Orchestrator = Gemini**) and evaluated by **dual independent judges** — the same Gemini judge rubric used above plus an independent cross-family Claude judge.

| Scenario | Single-Family (Gemini Judge) | Cross-Family (Gemini Judge) | Cross-Family (Claude Judge) | Single-Family Words | Cross-Family Words | Word Delta | RPC Correct (G / C) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :---: |
| B1 | 87 (`PASS`) | 83 (`PASS`) | 67 (`FAIL`) | 5,425 | 4,486 | -17.3% | Yes / No |
| B2 | 80 | 83 (`FAIL`) | 71 (`FAIL`) | 6,613 | 3,427 | -48.2% | Yes / No |
| B6 | 90 (`PASS`) | 92 (`PASS`) | 84 (`PASS`) | 4,277 | 5,144 | +20.3% | Yes / Yes |
| B7 | 83 (`PASS`) | 88 (`PASS`) | 72 (`FAIL`) | 4,668 | 4,441 | -4.9% | Yes / Yes |
| **Average** | **85.0** | **86.5** | **73.5** | **5,246** | **4,375** | **-16.6%** | — |

Key empirical findings from the cross-family run:

- **Cross-family workers improved same-judge quality and concision:** Under the identical Gemini judge, cross-family workers averaged `86.5` vs `85.0` (`+1.5`, winning B2, B6, and B7) while cutting average report length by **16.6%** (`4,375` vs `5,246` words; B2 fell `-48.2%`). All four reports disclosed the cross-family model mix, preserved the 9-field Finding Registry schema, and invented zero numerical principle scores.
- **Cross-family judging exposed real same-family judge leniency (`-13.0` avg gap):** The independent Claude judge averaged 13.0 points stricter than the Gemini judge on the exact same Gemini-orchestrated reports (36 defects flagged vs. 19) and caught concrete synthesis flaws the same-family judge missed or scored lightly: an unrun check labeled `Gate-Verified` in B1, reusing the rejected `140 ms` p99 sum as operational hold time in B2, and locking the trivial B7 bounds guard into Iteration 2 instead of early-exiting. Even on B7, both judges confirmed the two hard v3.2.0 negative controls passed (`rpc_triggered_appropriately = true`, zero manufactured debt).

### Verification limits

- Synthetic scenarios with single-run judges; repeated-run statistical variance is unknown.
- Matched single-family B1–B3 runs executed immediately prior to the final two-sentence B6/B7 trigger tightening and the cross-family/parity guidance in `SKILL.md`.
- In the cross-family run, the Orchestrator and Curlytron shared one model family (disclosed in every report), and B3/B4/B5 were not re-run cross-family.
- No real repository or runtime remediation was executed.
