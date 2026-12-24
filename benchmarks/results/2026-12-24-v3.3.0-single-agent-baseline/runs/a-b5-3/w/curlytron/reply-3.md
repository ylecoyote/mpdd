# Phase 3: Curlytron, simplification mechanics (all Proposed, not executed)

- **One definition, two executions.** Keep one versioned, data-only vector file that both layers' CI reads, with separate validator code. Test keys sign tokens at run time, with expiry relative to now. Each negative case differs from the valid control by exactly one defect. Per-layer values, such as expected audience, are declared parameters, so intended differences are visible.
- **Ownership.** Billing's owner approves the refund-route expectations and all ownership vectors. The gateway owner runs the token vectors and cannot edit an expectation alone. Who owns issuer, key and audience values is an open decision.
- **Failure response.** Any mismatch, missing file, skipped case or wrong executed-case count blocks that layer's deployment. A new vector-file version is pinned in both pipelines. Fix the diverging validator. Changing an expectation needs billing approval, and disabling billing's check is never the workaround. Against billing, call it directly, assert its own rejection reason, and assert zero payment-processor stub calls and no refund record. Prove each case can fail by disabling its check once in a non-production build.

## Vector matrix (16 cells)

| ID | Case | Gateway | Billing |
|---|---|---|---|
| V0 | valid, permitted, own-tenant object | accept | accept |
| T1 | missing token | reject | reject |
| T2 | bad signature | reject | reject |
| T3 | expired | reject | reject |
| T4 | wrong issuer | reject | reject |
| T5 | wrong audience | reject | reject |
| T6 | token tenant differs from requested tenant | reject | reject |
| O1 | object owned by another tenant | not asserted | reject |
| O2 | right tenant, no refund permission | not asserted | reject |

Count: 7 cases x 2 layers + 2 billing-only = 16.

## Gate
- **Decision:** adoption of the vector-based deduplication, not of any check deletion.
- **Acceptance:** 16 of 16 expected outcomes on each build.
- **Open:** O2 (F-09) and any amount-limit case depend on the refund permission requirement.
- **On failure:** keep both current implementations and do not merge the change.

New findings: none.
