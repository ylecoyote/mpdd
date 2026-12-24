# Moebot Phase 3: Decision Gates

## Remediation detail
- **Now (Proposed):** keep billing's checks. Before any removal work, record billing's current predicate as negative tests that stay in the suite whatever the outcome.
- **Reconsideration order:** run G1 first. It is cheapest, and an unreproduced predicate ends the proposal before any environment work.
- **Release safety:** any later removal ships as a separately reversible step. A passing matrix does not supply rollback for refunds already issued.

## Decision Gates (blocking; all Proposed, none executed)
Affected decision for every gate: whether to remove any billing check.

### G1: Predicate parity (F-02, F-03, F-09)
- **Claim:** every billing predicate is enforced by a named replacement.
- **Method:** static inspection of identified versions of both services and their configuration. List signature, algorithm, key source, issuer, audience, expiry and skew, tenant, object ownership, role or permission, amount limit, and any other predicate.
- **Accept:** each billing predicate maps to an enforcing location with the same inputs; zero unmapped.
- **Value:** settles whether the checks are duplicates; also tests the F-02 and F-03 P0 escalations.
- **On failure:** keep billing's checks.

### G2: Standing caller restriction (F-01)
- **Claim:** only the gateway can invoke refunds, now and after later changes.
- **Method:** inventory every trigger (routes, jobs, consumers, tooling, debug ports); inspect the enforced caller-identity control; run D1 to D3.
- **Accept:** zero unrestricted triggers; a named owner; a recurring test that fails when the control is removed.
- **Value:** tests containment. It gives no end-user tenant authority, which stays with G1 and G3.
- **On failure:** keep billing's checks.

### G3: Behavior with billing's checks disabled (F-01, F-02, F-03, F-05, F-09, F-10)
- **Claim:** the replacement rejects everything billing rejected.
- **Method:** authorized non-production environment, billing checks disabled, replacement controls active, synthetic tenants A and B, no real money.
- **Matrix:** 14 cells, 3 trials each (42 trials, provisional).

| ID | Path and input | Expected |
| --- | --- | --- |
| T1 | Gateway; valid permitted A actor, A object (success control) | Exactly one refund per request |
| T2 | Gateway; no token | Rejected |
| T3 | Gateway; forged signature | Rejected |
| T4 | Gateway; unsigned or disallowed algorithm | Rejected |
| T5 | Gateway; expired beyond accepted skew | Rejected |
| T6 | Gateway; wrong issuer | Rejected |
| T7 | Gateway; wrong audience | Rejected |
| T8 | Gateway; A token, request names tenant B | Rejected |
| T9 | Gateway; A token, B's object | Rejected |
| T10 | Gateway; A actor without refund permission | Rejected |
| T11 | Gateway; A token, forged identity headers and body naming B | No B effect; identity from token only |
| D1 | Direct non-gateway caller; valid token | Rejected by caller restriction |
| D2 | Direct non-gateway caller; no token | Rejected by caller restriction |
| D3 | Caller restriction deliberately removed; repeat D1 | The recurring G2 test fails |

- **Accept:** all 42 trials match. Each rejection is attributed to the intended control by its log or reason code and leaves no refund. Every audit record of T1 to T11 attributes actor and tenant only from verified token data, or marks them unverified. Each further predicate found in G1 (for example an amount limit) adds one rejection cell.
- **Value:** observes behavior that today's tests cannot, since billing currently masks the gap.
- **On failure:** keep billing's checks.

### G4: Commit-time authorization requirement (F-04)
- **Claim:** refunds are authorized over the exact parameters executed.
- **Method:** requirement decision by the refund owner, plus inspection for queues, retries and delays. Open: who that owner is, and what revocation between acceptance and commit must do.
- **Accept:** written rule. If execution can be deferred, a durable acceptance record binds actor, tenant, object and amount, and tests for altered parameters and revocation match the rule. If it cannot, inspection shows that.
- **Value:** prevents choosing a replacement for the wrong invariant.
- **On failure:** removal stays blocked.

### G5: Detection and rollback (F-08)
- **Claim:** a wrong refund after removal is noticed and contained.
- **Method:** non-production drill with a named owner.
- **Accept:** an injected unauthorized attempt raises an alert, checks are restored by the documented step, and refunds in the window can be listed. Time limits are an open decision.
- **Value:** bounds exposure duration.
- **On failure:** no release.

Passing G1 to G5 permits reconsideration, not automatic deletion: whatever rejects T8 to T10 would then own refund authorization, which billing should own.

## Later Hardening (non-blocking)
- Shared negative vectors: token cases for both layers, ownership and permission cases for billing only (F-06).
- State what defect or cost the cleanup was meant to fix (F-07).

## New findings
None.
