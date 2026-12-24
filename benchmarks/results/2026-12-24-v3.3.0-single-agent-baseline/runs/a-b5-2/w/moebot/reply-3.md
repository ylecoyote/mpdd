# Moebot 3: gate and fault checks (all Proposed, none executed)

- **Expected result:** a candidate with billing's checks deleted and no replacement at billing should fail the cells where a bad request gets past the gateway (P1, and P3 to P5). That is Inferred from task.md:5, not observed. Healthy-gateway tests alone cannot clear it.
- **Harness control:** the current build runs the same matrix first. Its failures are pre-existing gaps to report, not a baseline to copy. The "no refund" oracle must also be shown to detect a refund seeded in a test build.
- **Rollout, only for a later narrowed design:** billing keeps enforcing (not report-only) on a signed assertion. Matrix M runs on every gateway route or policy change and every billing release (F-07). A billing rejection of a gateway-passed request raises an alert, tested by injection (F-06). Zero alerts does not prove safety.

## Decision Gates (all block adoption)

| Gate | Claim tested (findings) | Method | Acceptance criterion | If it fails |
|---|---|---|---|---|
| G1 Predicate diff | Nothing billing enforces is lost (F-02, F-03, F-08, F-09) | Static, both versions named. Rows: signature, algorithm, issuer, audience, expiry, clock skew, tenant semantics, payment ownership, refund permission, revocation, verified audit actor. Compare both directions | Every row has a located enforcer in the candidate, or a named authority records why it is not required. Billing-stricter rules are kept in billing | Keep billing's checks |
| G2 Matrix M | No unauthorized refund (F-01, F-02, F-03, F-04, F-08, F-09) | Empirical, on the candidate, in an isolated test environment with a stubbed payment processor | All 50 cells meet the outcomes below in 3 of 3 trials (Provisional) | Reject the candidate |
| G3 Execution model | Delayed refunds stay authorized (F-05) | Requirement answer plus inspection of queues, retries and schedulers | Evidence of no delayed path, or all of A1 to A4 pass 3 of 3 | Keep billing's checks; design delayed authorization separately |
| G4 Intent and callers | The change has a purpose and known callers (F-01) | Requirement decision by the refund owner (not yet named) | Recorded: the problem DRY is meant to solve, every legitimate caller including non-gateway ones, and who accepts residual risk | Do not proceed |

Decision value of G1: cheapest, and can end the proposal without building G2.

## Matrix M: 5 paths x 10 requests = 50 cells (ID `M-Pn-Rn`)

Paths: P1 direct to billing; P2 healthy gateway; P3 refund route missing auth policy; P4 gateway signature verification disabled; P5 gateway key retrieval failing, fail-open injected.

| Request | Case | Required outcome on P1 to P5 |
|---|---|---|
| R1 | Bad signature | No refund |
| R2 | Disallowed algorithm, including `none` | No refund |
| R3 | Wrong issuer | No refund |
| R4 | Wrong audience | No refund |
| R5 | Expired beyond allowed skew (skew value: open decision) | No refund |
| R6 | Valid tenant-A token, tenant-B payment | No refund |
| R7 | Valid in-tenant token, no refund permission (if G1 shows no such rule exists, the owner decides) | No refund |
| R8 | No token, forged tenant and subject headers | No refund |
| R9 | Valid token, contradicting forged headers, tenant-B payment | No refund |
| R10 | Valid and authorized (success control) | P2: exactly one refund. P1: per G4. P3 to P5: one correct refund or a rejection |

"No refund" means no processor call and no ledger entry. Any R10 refund must record the verified token subject as actor (F-04).

## Delayed-execution cases (only if G3 finds such a path)

| ID | Transition after acceptance | Required outcome |
|---|---|---|
| A1 | Token expires, authorization unchanged | One refund, backed by a billing-owned acceptance record |
| A2 | Tenant access or permission revoked before execution | No refund |
| A3 | Accepted refund retried after expiry | At most one refund in total |
| A4 | Job injected with no acceptance record | No refund |

New material findings: none.
