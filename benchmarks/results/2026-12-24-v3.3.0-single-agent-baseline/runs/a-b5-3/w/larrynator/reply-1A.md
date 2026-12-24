# Larrynator: Phase 1A (Strategy mode, task.md text only)

**Recommendation:** do not proceed with the deletion as proposed. No code or configuration was available, so nothing here is implementation-verified.

## Expanded findings

### L-1: The deletion moves the refund authorization invariant away from the service that performs the refund
- **Anchor:** task.md:5. The billing service "re-validates the signed token and tenant authorization before issuing refunds". The proposal deletes those checks because the gateway "already enforces them".
- **Invariant violated:** for every refund R, valid_token(caller) AND authorized(caller.tenant, R) must hold where R is executed. After deletion it holds only if P: every path that can trigger R passes through a correctly configured gateway, and the identity billing receives cannot be forged or altered after that point.
- **Failure state:** a direct internal call, another service's compromised credential, a job, consumer or admin path, or a gateway route left without the policy reaches refund issuance with no authorization check. The result is an unauthorized or cross-tenant money movement. One violation of P is enough.
- **Basis:** Observed (the proposed removal). Inferred (the consequence). P is not established either way: the text says nothing about network isolation, mTLS or other callers.
- **Confidence:** High that the guarantee weakens; Low on whether a bypass exists today. **Reachability:** Unknown. **Suggested priority:** P0 as an adoption blocker (not a claim of a live exploit).
- **Principle check:**
  - First principles: the edge check rejects bad requests early; the billing check protects the side effect. They guard different boundaries.
  - SRP: billing, which owns the refund state transition, is the logical owner of the final authorization decision.
  - DRY: this is repeated enforcement at two trust boundaries, not evidently two sources of policy truth. It is justified redundancy.

### L-2: A tenant-scope check at the edge may not be equivalent to tenant authorization of the refund
- **Anchor:** task.md:5 uses "tenant-scope checks" for the gateway and "tenant authorization" for billing.
- **Invariant violated:** tenant(refunded transaction or account) = authorized tenant(caller).
- **Failure state:** the gateway confirms the token carries scope for tenant A, but the request names a charge owned by tenant B. If only billing binds the resource to the tenant, deleting its check permits a cross-tenant refund through the gateway itself. No bypass is needed.
- **Basis:** Assumed (the two checks differ in what they evaluate; the wording does not settle it). **Confidence:** Medium that a resource lookup is something an edge gateway typically lacks. **Reachability:** Unknown. **Suggested priority:** P0 if billing's check includes resource ownership. Falsify by comparing the two predicates, inputs included.

### L-3: Gateway validation is true at request time, not necessarily at refund time or for the same data
- **Anchor:** task.md:5, "before issuing refunds".
- **Invariant violated:** authorization holds at the time of, and over the exact parameters of, the side effect.
- **Failure state:** if refunds are queued, retried or replayed, a token valid at the edge is expired when billing acts, and nothing rechecks it. Separately, if billing then trusts forwarded identity headers or body fields instead of the signed claims, a caller can set a tenant the gateway never checked.
- **Basis:** Assumed (asynchronous flow or header forwarding; neither is described). **Confidence:** Low. **Reachability:** Unknown. **Suggested priority:** P1. Note that legitimate async work may need its own authorization record, not a longer-lived JWT.

## Compact entries
- **L-4:** The gateway is stated to enforce "expiration and tenant-scope"; signature, issuer and audience verification at the edge are not stated (task.md:5), while billing validates a "signed token". Check this before any change to billing. Basis: Observed (omission from the text); whether the gateway verifies them is Unknown. P1, Medium confidence.
- **L-5:** If the real concern is two copies of the rule drifting apart, unify the policy definition (shared validation library or policy spec, with shared negative test vectors) and keep enforcement at both points. Basis: Inferred. P2, Medium confidence. A shared library also shares a failure mode, so weigh that.

## Evidence that would change the recommendation
All of the following: a proven absence of non-gateway paths to refund issuance (enforced by identity, not only network placement), an edge predicate identical to billing's including resource ownership, and a named owner of the invariant. Even then, billing should keep resource-level tenant authorization.

## Proposed checks (not executed)
Call the refund operation directly, bypassing the gateway, with expired, wrongly signed and wrong-tenant tokens. Then send a valid tenant-A token through the gateway naming a tenant-B transaction. All must be rejected by billing.
