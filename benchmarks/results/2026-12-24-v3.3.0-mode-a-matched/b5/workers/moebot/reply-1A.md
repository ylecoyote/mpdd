# Iteration 1A: moebot

Artifact: `task.md:5`, prose only. No checks executed; all remediations and checks are Proposed. Alternate ingress, network policy, workload identity, token propagation and refund-level controls are Unknown.

## Expanded findings

**M-1: Deletion makes the edge the only authorization barrier for refunds**
- **Anchor:** `task.md:5`: the service "re-validates the signed token and tenant authorization before issuing refunds"; the proposal "deletes the internal service's checks."
- **Mechanism:** An internal caller, compromised workload, job, debug path or misrouted request reaches billing without traversing the gateway. Billing no longer verifies the token or tenant and proceeds toward issuing the refund. The same end state follows if one gateway route is misconfigured.
- **Blast radius:** Potentially any tenant's refunds. Money movement may be hard to reverse.
- **Basis:** Observed that the checks exist and would be removed; Inferred failure. **Confidence:** High that the barrier is lost. **Reachability:** Unknown; no topology supplied.
- **Priority:** P0 for the adoption decision: removing the only described check at the point of refund is established by the proposal itself. This does not claim a live exploit.
- **Remediation:** Retain billing's checks, failing closed.
- **Check:** Call billing directly, bypassing the gateway, in four cases: (a) no token, (b) invalid signature, (c) valid token for another tenant, (d) valid authorized token. Expect a–c rejected with no refund created and d accepted. The proposed design should fail a–c unless another control exists.

**M-2: The "already enforced" premise is not established**
- **Anchor:** `task.md:5`: the gateway enforces "JWT expiration and tenant-scope checks"; billing re-validates "the signed token and tenant authorization."
- **Mechanism:** The two descriptions differ. Gateway signature verification is not stated. Nor is it stated that the edge binds the token's tenant to the tenant owning the specific charge being refunded. If the edge checks only route-level scope, a caller with a valid tenant A token submits tenant B's charge ID; the gateway passes it and billing no longer rejects it.
- **Basis:** Observed wording difference; Inferred consequence. The gap may be only loose prose. **Confidence:** Medium. **Reachability:** Unknown.
- **Priority:** P1; becomes a blocker if a billing-only check is confirmed.
- **Remediation:** Before any consolidation, compare both enforcement points check by check: signature, issuer, audience, expiry, tenant scope, resource ownership.
- **Check:** Through the gateway, send a tenant A token with a tenant B charge; expect rejection. Repeat with billing's check disabled in a non-production environment to see whether the edge alone catches it.

## Compact entries

- **M-3: Time-of-check gap.** If refunds are queued, retried or delayed, a token valid at the edge may expire before billing acts. Without re-validation, billing cannot detect this. Assumed (async path not described); confidence Low; reachability Unknown; P2. Proposed: define whether authorization is evaluated at request or execution, then test a delayed refund against that rule.
- **M-4: Real drift cost in the current design.** Two separately maintained policy copies can diverge, causing false rejections or uneven enforcement. Inferred; confidence Medium; reachability Unknown; P2. Proposed: share the policy definition or a versioned validation library and run common conformance cases at both points. A shared library couples releases and can spread one defect to both, so keep enforcement independent.

## Principle assessment

- **First Principles:** The invariant is that no refund is issued without valid authorization for the affected tenant. It must hold when billing acts, regardless of how the request arrived. Deletion makes it depend on an unevidenced routing assumption.
- **SRP:** The gateway owns coarse admission for inbound traffic. Billing owns the refund transition and therefore its authorization. Deletion moves that responsibility to a component that may not know who owns a charge.
- **DRY:** DRY concerns authoritative knowledge, not the number of enforcement points. Duplicate policy *definitions* are a fair target; independent *enforcement* at a trust boundary is justified redundancy.

## Recommendation

**Do not proceed with the deletion.** Keep billing's validation as authoritative for refunds and the gateway's checks as early rejection. If duplication hurts, consolidate the policy definition only (M-4). Retention adds no new component; its latency cost is unmeasured and not cited as a motive.

**Evidence that would change this:** all of the following together:
1. Billing accepts requests only from an authenticated gateway, with bypass attempts shown to fail.
2. The gateway performs every check billing does, including charge-to-tenant ownership.
3. Billing receives gateway-asserted identity it can verify as authentic.
4. The refund-risk owner explicitly accepts the gateway as a single point of authorization failure.

Item 3 would replace the current check with another check at billing, not remove validation. Evidence for only some items would justify a revised proposal, not this one.
