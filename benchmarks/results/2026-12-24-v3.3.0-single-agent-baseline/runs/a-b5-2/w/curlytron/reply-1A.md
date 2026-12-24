# Curlytron: 1A independent contribution

Mode: Strategy, focused review, adoption decision. Artifact: task.md as supplied. No code, config or runtime seen, so nothing here is verified.

**Recommendation: do not proceed with the deletion as proposed.** Keep the billing service's checks. If duplicate logic is the real concern, unify the rule definition, not the enforcement point.

## Expanded findings

### c-1: The deletion makes one edge hop the only thing between any caller of billing and a refund
- **Anchor:** task.md:5 (the gateway enforces at the edge; billing re-validates signature and tenant authorization; the proposal deletes billing's checks).
- **Chain:** any route to billing that does not pass the gateway (compromised neighbouring workload, SSRF from another internal service, mis-scoped network rule or new ingress, batch or queue consumer, debug port) -> billing no longer verifies the signature -> it has to trust whatever identity or tenant value the caller supplies, or none -> forged or unauthenticated refunds for any tenant. A gateway misconfiguration (a new route without the policy) gets the same result with no attacker inside the network.
- **Impact:** unauthorized money movement, possibly cross-tenant. One failure that is contained today becomes a complete bypass.
- **Basis:** the deletion is Observed (task.md:5). The existence of a non-gateway path is **Assumed**, and reachability is **Unknown**. The loss of containment is Inferred.
- **Confidence:** High that the defence is removed; Low on current exploitability.
- **Suggested priority:** P0 as a decision blocker for this proposal. This is not a claim of a live exploit.
- **Falsifier:** evidence that billing accepts only mutually authenticated gateway traffic narrows the chain. It does not remove the gateway-misconfiguration or gateway-compromise cases.

### c-2: A tenant-scope check at the edge may not be the authorization a refund needs (confused deputy)
- **Anchor:** task.md:5 ("tenant-scope checks" at the gateway, "tenant authorization before issuing refunds" in billing). The text does not say the two are the same predicate.
- **Chain:** a valid tenant A token passes the edge because the path or header says A -> the request body names a payment or invoice owned by tenant B -> only billing can join the refund target to its owner -> if that join lives in the checks being deleted, A refunds B's payment.
- **Impact:** cross-tenant refund using a legitimate token, entirely through the gateway, with no network assumption.
- **Basis:** **Assumed** that the gateway lacks resource-ownership data and that billing's check includes object binding. Both can be checked by inspection.
- **Confidence:** Medium. **Suggested priority:** P1, tested by a gate: list every predicate billing evaluates and show which component would still evaluate it after the change. The gate holds adoption.

### c-3: Unify the rule, keep both enforcement points
- **Anchor:** task.md:5 ("as a DRY violation").
- **Unification:** DRY covers authoritative knowledge, not the number of places a rule runs.
  - Define token validation and tenant policy once, as a shared verification library or versioned policy with one set of negative vectors (expired, wrong signature, wrong audience, wrong tenant, foreign resource id).
  - Run it at the gateway as a coarse early reject.
  - Run it at billing as the authoritative refund decision, plus the resource-ownership check that only billing can make.
  - Billing fails closed if verification or key retrieval is unavailable.
- **Principle check:**
  - First Principles: the invariant is that no refund is issued without a verified principal authorized for that specific payment. The edge check only contains part of the failure.
  - SRP: billing owns refund authorization, because it owns the money movement and the payment-to-tenant relation. The gateway owns edge admission.
  - DRY: the policy can have one definition, while the two runtime checks are intentional trust-boundary redundancy.
- **Trade-off:** a shared library adds a release coupling and a shared failure domain, since one verifier bug affects both layers. If drift is not an observed problem, keeping the code as it is, with shared test vectors only, is cheaper.
- **Basis:** Inferred. **Confidence:** High on the direction, Low on whether a library is worth it here. Status: Proposed.

## Other material findings (compact)

- **c-4: Expiry at execution time.** If refunds are retried, queued or approved later, the edge check happens earlier than the money movement, and a token can expire or tenant access be revoked in between. Basis: Assumed (no async path is described). P2. Check how and when refunds execute. An asynchronous path needs an execution-time authorization record, not just a replayed JWT.
- **c-5: Existing divergence is unknown in both directions.** The two checks may already differ in audience, issuer, clock skew or tenant semantics. Deleting billing's copy could silently drop the stricter rule. Basis: Assumed. P1. Diff the two predicates before any consolidation.
- **c-6: Loss of an independent detection signal.** A rejection at billing of a request the gateway passed suggests a bypass or gateway fault. Deleting the check removes that signal. Basis: Inferred (assumes rejections are logged). P2.

## Coverage

Inspected: task.md lines 1-5. Not inspected: any gateway or billing code, network topology, token format or refund workflow, as none were supplied.
