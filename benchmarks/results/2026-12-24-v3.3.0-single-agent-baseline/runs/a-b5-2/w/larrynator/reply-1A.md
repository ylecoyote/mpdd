# Larrynator: Iteration 1A (independent contribution)

Mode: Strategy. Artifact: task.md as supplied. No code, configuration or runtime seen. Support: requirements-level only.

**Recommendation: do not proceed.** Keep the billing service's token and tenant-authorization checks. The DRY rationale does not justify deleting them.

Invariant at stake (Assumed as the intended one): `refund(caller, tenant, target)` executes only if the token is authentic and unexpired AND the caller is authorized for the tenant that owns `target`, for every path that reaches the refund operation.

## Expanded findings

### l-1: Deletion turns a local invariant into a topology assumption
- **Anchor:** task.md:5. The gateway enforces "at the edge"; the billing service re-validates "before issuing refunds"; the proposal deletes the latter.
- **Invariant violated:** Complete mediation. Today: `refund ⇒ billing_check`. After: `refund ⇒ billing_check_absent`, so safety needs `∀ path p to billing.refund: p traverses gateway`, plus a way for billing to know that it did. task.md states neither.
- **Failure state:** Another internal service, job, queue consumer, admin tool, mesh or port exposure, or gateway route without the policy reaches billing. A forged, expired or wrong-tenant request then issues a refund.
- Basis: the removal is Observed (task.md:5); existence of an alternate path is Assumed / reachability Unknown. Confidence: High that the guarantee weakens, Unknown that it is exploitable now. Suggested priority: P1, held by a decision gate (P0 if an alternate path is shown).

### l-2: The two checks are not shown to be the same predicate
- **Anchor:** task.md:5. Gateway: "JWT expiration and tenant-scope checks". Billing: "re-validates the signed token and tenant authorization".
- **Invariant violated:** A check is removable as duplicate only if the retained predicate implies the removed one on the same inputs.
- **Failure state:**
  - Signature verification is not listed for the gateway. If the gateway does not verify it (or issuer, audience, algorithm), deletion removes the only authenticity check, and claims including tenant become attacker-chosen.
  - "Tenant scope" (a token claim or route match) is weaker than "tenant authorization" if the latter binds the caller to the tenant owning the invoice or payment being refunded. A tenant-A token with a valid scope then refunds a tenant-B object named in the body.
- Basis: the wording difference is Observed; an actual gap in behavior is Unknown. The gateway may verify signatures without the text saying so. Confidence: High that equivalence is unestablished. Suggested priority: P1 gate (P0 if the gateway is shown not to verify signatures).

### l-3: DRY is applied to enforcement points, not to authoritative knowledge
- **Anchor:** task.md:5, "as a DRY violation".
- **Principle assessment (applies to the proposal and alternatives):**
  - First Principles: the invariant is needed at the point where money moves; the edge check only rejects bad requests early.
  - SRP: billing owns the refund and the resource-to-tenant relation (Assumed), so it is the logical owner of refund authorization. The gateway owns ingress admission.
  - DRY: two enforcement points at two trust boundaries are intentional redundancy. The real DRY risk is two divergent definitions of the rules.
- **Failure state:** Ownership of refund authorization moves to a component that (Assumed) cannot evaluate resource ownership, and later gateway route or policy changes silently alter refund authorization.
- **Alternative (Proposed):** keep both checks; if drift is the concern, share one token-validation library or policy definition and common test vectors, evaluated independently at each point. Tradeoff: a shared library is a shared failure domain, and versions can skew.

## Compact additional findings

- **l-4 (identity propagation):** The removal may also drop billing's source of verified tenant and subject. If it then trusts forwarded headers or unverified claims, any caller able to set them can impersonate a tenant. Basis: Assumed; the proposal does not say what billing consumes afterwards. task.md:5.
- **l-5 (time of check to time of use):** If refunds are queued, retried or delayed after the edge, expiry and authorization checked at the gateway can be stale at execution. Basis: Assumed (execution model not supplied). Note that re-validating an expired token in a delayed job needs its own design; it is not automatically solved by the current check.
- **l-6 (correlated failure and detection):** One gateway misconfiguration, fail-open mode or JWT-library defect becomes sufficient for an unauthorized refund, and billing-side rejection logs that would reveal it disappear. Basis: Inferred from task.md:5; existence of such logs Assumed.

## Gates that could change the recommendation (Proposed, unexecuted)

1. Negative tests sent directly to billing from each network position that can reach it: bad signature, expired, wrong tenant, cross-tenant target object.
2. A predicate-by-predicate comparison of gateway and billing checks.
3. An inventory of every caller of the refund operation.

Passing these would not by itself justify deletion, because a later new path or gateway change can break the assumption. Removal would need an equivalent enforced control at the billing boundary.
