# Moebot, Iteration 1A

Support: Requirements-Reviewed. Everything rests on task.md:5; implementation is unverified.

## 1. Principle assessment

- **First Principles:** The invariant is that no refund executes unless a valid credential authorizes that tenant's refund. It must hold where money moves. The existing design enforces it there. The proposed design replaces it with "every caller came through a correctly configured gateway", which the artifact does not state is enforced.
- **SRP:** The gateway owns edge admission. Billing owns the decision to issue a refund. Deletion moves billing's safety property into another component's configuration and deployment lifecycle.
- **DRY:** Two enforcement points are not two authoritative rules. If both consume one policy definition, this is intentional redundancy. If the rules are separately hand-written, that drift is a real problem, but sharing the definition fixes it without deleting enforcement. The checks may also differ: the gateway checks "expiration and tenant-scope", while billing re-validates the "signed token and tenant authorization".

**Recommendation: do not proceed as proposed.** Keep billing's checks. If duplication hurts, consolidate the policy definition or validation library, not the enforcement.

## 2. Expanded findings

**M-1: Any path around the gateway reaches refunds unauthenticated**
- Anchor: task.md:5, "deletes the internal service's checks".
- Mechanism: internal caller, compromised workload, or misrouted request -> calls billing directly -> billing, with no check left, issues the refund. Blast radius: potentially any tenant's refunds.
- Basis: deletion Observed; consequence Inferred. Confidence: High that billing would no longer stop such a request; reachability Unknown (no topology supplied).
- Priority: P0 for adopting the proposal; not a defect in the current system.
- Remediation (Proposed): retain signature, expiry and tenant authorization in billing, failing closed.
- Check (Proposed): send refund requests directly to billing with four credentials: missing, expired, bad signature, wrong tenant. Each must be rejected with no refund side effect.

**M-2: The gateway may not perform everything being deleted**
- Anchor: task.md:5, gateway "JWT expiration and tenant-scope checks" versus billing "signed token and tenant authorization".
- Mechanism: caller presents a forged or cross-tenant request -> gateway passes it, if it omits signature verification or checks only coarse scope -> billing no longer compares token tenant with the refund's tenant -> wrongful refund, even through the gateway.
- Basis: wording difference Observed; functional gap Inferred. The gateway may verify signatures without the artifact saying so. Confidence: Medium. Reachability: Unknown.
- Priority: P0 for adoption, because the proposal's equivalence premise is unestablished.
- Remediation (Proposed): map every billing check to its gateway counterpart, including the resource-level tenant match. Unmatched checks stay regardless.
- Check (Proposed): review both rule sets, then send one request per billing check through the gateway that violates only that check; record which layer rejects it.

**M-3: One gateway mistake becomes a refund incident**
- Anchor: task.md:5, "because the gateway already enforces them".
- Mechanism: operator ships a bad route or policy under pressure -> gateway admits unauthorized traffic -> no second layer contains it -> refunds issue until someone notices. Rolling back configuration does not recover money already sent.
- Basis: Inferred. Confidence: High on lost containment; Unknown on likelihood. Reachability: conditional on gateway failure.
- Priority: P1.
- Remediation (Proposed): retain billing's checks and alert when billing rejects a token the gateway accepted.
- Check (Proposed): disable the gateway policy in a test environment; billing must still reject invalid requests.

## 3. Compact additional findings

- **M-4** (Inferred, P2): Independently maintained rules can drift, causing false rejections or gaps. Use a shared, versioned policy with common test vectors.
- **M-5** (Assumed, P2): Duplicate validation may add latency or key-fetch dependency. No cost is claimed in the artifact, so it cannot justify removal; measure first.
- **M-6** (Inferred, P2): Removal may weaken refund audit attribution if billing derives actor or tenant from the validated token.

## 4. Unknowns that could change the recommendation

- **Is billing reachable only via the gateway, with authenticated workload identity?** If proven, M-1 weakens, but M-2 and M-3 remain. If not, the rejection hardens.
- **Does the gateway verify signatures and resource-level tenant ownership?** If yes, M-2 falls away. If no, deletion opens a direct hole.
- **Would another verifiable mechanism replace the checks**, such as a signed, audience-bound internal assertion that billing validates? That could justify a redesign, though billing would still verify something.
- **Do asynchronous or retried refunds outlive the token?** That could justify changing billing's expiry check, not dropping tenant authorization.
