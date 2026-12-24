# Moebot 1A: independent contribution

Mode: Strategy. Evidence scope: requirements only (task.md). No code, config, topology or runtime was supplied, so implementation is unverified.

**Recommendation: do not proceed with the deletion as proposed.** The DRY premise is weak. The two checks may share a rule, but they sit at different enforcement points. Removing the service's check changes who is allowed to move money.

## Expanded findings

**m-1: the refund operation loses its own authorization** (suggested P0 for the proposal decision)
- Anchor: task.md:5 (service "re-validates the signed token and tenant authorization before issuing refunds"; proposal deletes those checks).
- Failure mode: any request that reaches the billing service without passing the gateway, or passes a misconfigured gateway route, is refunded with no token or tenant check. Ways in (Assumed, not established): direct mesh or VPC access, a sibling service or batch job calling billing, a new route added without the policy, a debug or port-forward session, SSRF from another workload.
- Blast radius: unauthorized or cross-tenant refunds. Money leaving is hard to claw back.
- Basis: that the service-side barrier is removed is Observed from the proposal text. That a bypass path exists is Assumed; reachability is Unknown. Confidence: High that defence is lost, Low on current exploitability.

**m-2: the gateway cannot be assumed to check what the service checks** (P1)
- Anchor: task.md:5 (gateway enforces "expiration and tenant-scope checks"; service re-validates "the signed token and tenant authorization").
- Failure mode: the text does not say the gateway verifies the signature, issuer or audience. It also does not say "tenant-scope" at the edge equals "tenant authorization" at the service. A scope claim matching the route tenant differs from checking that this principal may refund this particular invoice, account or order. If the service check is resource-level, the gateway cannot replace it without billing data.
- Blast radius: a valid token for tenant A refunds tenant B's object (object-level authorization gap) through the normal front door, with no bypass needed.
- Basis: the wording difference is Observed. That the checks are not equivalent is Inferred; the actual predicates are unknown.

**m-3: failures become silent and hard to recover from** (P1)
- Anchor: task.md:5 (the only other enforcement is at the edge).
- Failure mode: after deletion, a 2 AM gateway change (auth plugin disabled to debug, fail-open on JWKS fetch error, route-order or path-normalization mistake) has no second rejection point. The refund succeeds and looks normal, so there are no 401/403s in billing to alert on.
- Blast radius: every refund during the whole misconfiguration window, discovered by reconciliation rather than alarms.
- Basis: Assumed gateway behaviours, to be falsified against the real config.

## Other material findings (compact)

- **m-4 (P1, Inferred):** Time-of-check gap. Expiry checked at the edge says nothing about expiry or tenant revocation at the time of issue if the request is queued, retried or replayed internally (task.md:5 places the check at the edge). Whether any async path exists is Unknown.
- **m-5 (P1, Inferred):** Identity propagation. Without re-validating the signed token, billing would have to trust forwarded headers or body fields for tenant and principal. Any internal caller could forge them, and the audit trail would record an unverified actor. The replacement mechanism is not stated in task.md.
- **m-6 (P2, Inferred):** The deletion couples billing's security to gateway config owned elsewhere (ownership Assumed). Every gateway change then becomes a billing-authorization change without billing's review or tests.

## Principle check (proposal: delete the service checks)

- **First Principles:** The invariant is "a refund is issued only for a principal authorized for that tenant and resource". The point that performs the irreversible action has to be able to establish it. Deleting the check does not remove that need; it moves it to an assumption about network topology.
- **SRP:** The gateway owns coarse admission. Billing owns authorization of refunds. The deletion hands billing's invariant to the gateway.
- **DRY:** Running the same rule at two trust boundaries is intentional redundancy. The real DRY risk is two diverging definitions of the rule. Fix that with one shared policy or validation library plus shared test vectors, enforced at both points.

## Alternative

Keep both checks. If drift or maintenance is the actual complaint, share the claim-validation code and test vectors, and keep the resource-level authorization in billing. The complaint behind the proposal is not stated beyond "DRY violation".

## What would change the recommendation (Proposed, not executed)

Narrowing the service check would need all of the following: a predicate-by-predicate equivalence table (signature, algorithm, issuer, audience, expiry, tenant, role, resource ownership); proof that billing is reachable only via the gateway (network policy and mTLS caller identity, tested from a non-gateway workload); a verified identity propagation mechanism; and an accountable owner accepting the residual risk. Even then, I would keep tenant and resource authorization in billing.
