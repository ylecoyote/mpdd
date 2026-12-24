# Curlytron: 1B cross-critique

## Critique of Moebot

I agree with the recommendation and with m-1, m-2 and m-5. The challenges are:

1. **Shared code (Principle check and Alternative; this also corrects my c-3):** one shared validation library at both points turns "intentional redundancy" into a common-mode failure, so an algorithm, audience or JWKS-handling bug passes both and also silences the second rejection m-3 relies on. Make the shared authority the policy and negative test vectors, and treat shared verifier code as optional until drift is actually shown.
2. **"What would change the recommendation":** reachability proof plus mTLS authenticates the gateway, not the end user, so it does not contain a defective or compromised gateway, and a one-time test does not survive the next route or mesh change. The narrower simplification is to share or thin the rule definition while billing still verifies a signed assertion (the original token, or a short-lived request-bound one), not to build a proof package that licenses removing verification.
3. **m-3:** "every refund during the whole misconfiguration window" overstates it, since only requests that should have been rejected are wrong and they need not exist in every window. The alerting benefit also exists only if billing rejections are logged and watched (Assumed), so the gate should check for that alert.
4. **m-4 (P1):** P2 as in F-05 fits better, because no asynchronous path is described. Where one exists, re-validating an expired JWT would reject legitimate retries, so the current check is not the fix and an execution-time authorization record is needed.

## Registry confirmation

- F-03 (c-2), F-05 (c-4) and F-06 (c-6) keep my meaning. F-01 keeps c-1.
- c-1 also said billing would have to trust caller-supplied identity or tenant values. That part is carried by F-04, which should list c-1 among its aliases.
- F-08 (c-5): I said divergence is unknown in both directions and the predicates should be diffed before consolidating. The registry keeps only the billing-stricter direction. That is the direction that matters for deletion, but the diff still applies to any shared-definition remedy.
- c-3 (define the rule once, keep both enforcement points, billing authoritative and fail-closed) is a remediation, not a finding, so it has no row. It should be carried into adjudication as the proposed alternative, with its shared-library trade-off.

## New material finding

- **c-7:** A shared verifier library or centrally pushed policy would give gateway and billing one failure domain, so a single defect could approve a bad refund at both. Basis: Inferred (applies only if the c-3 or m "shared library" option is adopted). Confidence: Medium. Suggested priority: P2, a condition on the remediation rather than on the current system.
