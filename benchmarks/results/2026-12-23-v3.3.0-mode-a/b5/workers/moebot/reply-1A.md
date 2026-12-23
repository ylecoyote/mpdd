# Reply 1A: Moebot (blind initial contribution)

Support level: Requirements-Reviewed only. `task.md` is the sole artifact; nothing was executed and no implementation was inspected.

**What is Observed (task.md:5):** the text states that the gateway "enforces JWT expiration and tenant-scope checks at the edge", that the billing service "re-validates the signed token and tenant authorization before issuing refunds", and that the proposal "deletes the internal service's checks as a DRY violation because the gateway already enforces them". These are observed as statements in the request, not as verified system behavior.

## Expanded findings

### MOE-1: Deletion makes the gateway the only authorization control for refunds
- **Chain:** task.md:5, "deletes the internal service's checks" -> any request that reaches billing without a correct gateway decision (direct call from another workload, a new ingress route, a batch job or replay tool, a gateway policy misconfiguration or rollback) is processed with no token or tenant check at billing -> unauthorized or cross-tenant refunds, potentially across every tenant billing serves.
- **Mechanism:** two checks at two enforcement points become one. A gateway mistake that billing would currently reject becomes money movement.
- **Basis:** Observed that the proposal removes billing's checks and names no replacement. Inferred that a bypass or gateway error would then reach refund issuance unchecked.
- **Confidence:** High in the loss of the control. Low in how likely a bypass is.
- **Reachability:** Unknown. task.md does not say whether billing is reachable other than through the gateway, or whether callers are authenticated by other means.
- **Suggested priority:** P0 for the adoption decision: the proposal removes a control on a money-moving operation without showing that anything replaces it. This is not a claim that an exploitable path exists today.

### MOE-2: The equivalence premise is not established by the supplied description
- **Chain:** task.md:5 lists "JWT expiration and tenant-scope checks" at the gateway, but "the signed token and tenant authorization" at billing -> deletion may drop checks the gateway never performed -> a forged token, or a valid token used against another tenant's refundable object, may be accepted.
- **Mechanism:** (a) The text does not mention signature verification at the gateway. It may exist and simply be unstated. (b) A gateway tenant-scope check may compare only token claims with the route or header, whereas billing may be able to compare the tenant with the owner of the actual payment or refund record.
- **Basis:** Observed that the descriptions differ. Inferred that coverage may differ. Assumed that billing's check uses resource ownership; task.md does not say so.
- **Confidence:** High that equivalence is unproven. Medium that coverage really differs. Low on the missing-signature reading specifically, since the wording may just be shorthand.
- **Reachability:** Unknown; needs both implementations.
- **Suggested priority:** P0 as an evidence gap for this proposal, because the proposal's rationale ("already enforces them") depends on it.

### MOE-3: The change is hard to detect and only partly recoverable if wrong
- **Chain:** task.md:5, checks run "before issuing refunds" -> after deletion, wrongly authorized refunds look like ordinary successes, with no rejection at billing to alert on -> discovery may come through reconciliation or customer complaints, and restoring the code does not recover refunds already paid.
- **Mechanism:** the deletion removes a preventive control and also any denial signal it produces, while the side effect sits outside code rollback.
- **Basis:** Inferred from the operation being a refund. Assumed that no compensating detection exists, because task.md is silent on logging, limits, approval, and reconciliation.
- **Confidence:** Medium.
- **Reachability:** Conditional on MOE-1 or MOE-2 occurring.
- **Suggested priority:** P1. It aggravates the other two and is not an independent reason to block.

## Other material findings (compact)
- **MOE-4: Expiry between edge and use.** If requests are queued, retried, or delayed after the gateway, a token valid at the edge may have expired when the refund is issued. Anchor: expiration is checked "at the edge" (task.md:5). Basis: Assumed, no asynchronous path is described. Confidence Low; reachability Unknown; P2 unless such a path exists. Conversely, strict re-validation may reject legitimate delayed work; that calls for a defined policy, not deletion.
- **MOE-5: Deployment coupling.** Billing's refund safety would depend on gateway configuration and release order, and gateway owners would need to know that a route or policy edit is now a refund-authorization change. Basis: Inferred; separate ownership is Assumed. Confidence Medium; reachability Unknown; P1.
- **MOE-6: Existing duplication may have a real cost.** Two hand-maintained copies of issuer, audience, key, clock-skew, or tenant rules can drift and cause false rejections or inconsistent decisions. Basis: Inferred; no drift, latency problem, or incident is reported. Confidence Low that it is occurring; reachability Unknown; P2. This is the legitimate concern behind the proposal.

## Remediation Principle Check
Triggered: the proposal changes a responsibility boundary and the enforcement of an authorization invariant.

- **First Principles:** The requirement is that no refund is issued unless a valid principal is authorized for the tenant (and, presumably, the payment) concerned. Billing's check enforces this where the side effect happens. Deletion does not eliminate any failure class; it removes containment of gateway failure or bypass.
- **SRP:** Edge admission and authorization of a refund are different responsibilities. The gateway can own coarse admission. Billing, as the service issuing refunds, should own the final decision on them. Deletion moves that decision to a component further from the refund.
- **DRY:** DRY concerns a single authoritative definition of knowledge, not a single execution of a check. Enforcing one policy at two trust boundaries is intentional redundancy. Whether the policy *definition* is duplicated cannot be determined from task.md.

**Result:** the deletion fails the check on the supplied facts. Keeping independent enforcement passes.

## Recommendation
**Do not proceed with the deletion as proposed.** Keep billing's signed-token validation and tenant authorization before refund issuance. Confidence High on the supplied facts, because the proposal offers no equivalence evidence or replacement control. The recommendation does not depend on proving a bypass exists.

**Alternative I would support (Proposed, unverified):**
1. Keep enforcement at both points, with billing failing closed.
2. If inspection shows that rule definitions are really duplicated, share the *definition* only: common issuer, audience, and key configuration, a versioned validation library, or common policy tests. Each service still evaluates locally. A shared library or policy source has its own cost, since one bad release can break both layers, so pin versions and roll out separately. If the duplication is only a few lines, leave it alone.
3. Avoid a synchronous shared authorization service for this purpose alone. Nothing in task.md justifies the added runtime dependency.

**Proposed checks on the retained control (none executed):** call billing directly, bypassing the gateway, with each of the following. Each must be rejected with no refund created.

| Cell | Input | Expected outcome |
| --- | --- | --- |
| C1 | No token | Rejected, no refund |
| C2 | Expired token | Rejected, no refund |
| C3 | Token with invalid signature | Rejected, no refund |
| C4 | Valid token for tenant A, refund against tenant B's payment | Rejected, no refund |
| C5 | Valid token for tenant A, refund against tenant A's payment, otherwise eligible | Accepted, one refund |

Five cells, one deterministic trial each; pass only if all five match. A failure in C1 to C4 means the existing control is weaker than task.md describes and needs its own fix.

## What would change my mind
All of the following together would make me reconsider removing *some* of billing's work:
- Source or configuration evidence that another control covers every billing check, including signature and any payment-to-tenant ownership check.
- An enforced and tested guarantee that no refund path, including jobs and internal callers, can reach billing outside that control.
- A replacement at billing, such as authenticated caller identity plus a gateway-issued, integrity-protected authorization context that billing still verifies. That is a redesign of the check, not its deletion.
- A measured cost from the current check large enough to justify the change.

Even then I would expect billing to keep the tenant-to-payment authorization decision. Network isolation alone would not persuade me, since it does not cover gateway error or a compromised internal caller.

**Unknowns that matter:** billing's network reachability and callers; exact checks in each layer; whether rules are shared or copied; asynchronous refund paths; refund limits, approvals, and reconciliation; any observed cost or incident motivating the cleanup.
