# Curlytron, Iteration 1A (independent)

Mode: Hybrid. Artifact: task.md as supplied. Stage: adoption. Focused review. No source, configuration or runtime evidence, so all statements about deployed behaviour are Inferred or Assumed. All checks are Proposed and unexecuted.

**Recommendation: do not proceed.** Keep the billing service's checks. To remove duplication, unify the rule definitions, not the enforcement points.

## Expanded findings

### CU-1: Deletion turns "can reach billing" into "can refund"
- **Anchor:** task.md:5 (the gateway enforces "at the edge"; the billing service is internal and re-validates the token and tenant authorization before issuing refunds; the proposal deletes those checks).
- **Chain:** A foothold or ordinary bug elsewhere (compromised sibling service, SSRF, debug or admin route, misconfigured ingress, batch job or queue consumer calling billing directly) reaches billing without crossing the gateway. After deletion, billing cannot distinguish that call from a gateway-approved one. An expired, forged, wrong-tenant or absent token is then not rejected, and money moves.
- **Impact:** Unauthorized and cross-tenant refunds. The blast radius grows from "defeat the gateway check" to "reach the network segment".
- **Basis:** the deletion is Observed (task.md:5). Existence of a non-gateway path is Assumed. **Falsifier:** an enforced, tested control (for example mutual TLS with a caller allow-list) proving that only the gateway can reach refund operations. Even that leaves billing trusting the gateway, including its bugs.
- **Confidence:** High that the defence is removed; reachability **Unknown**. **Suggested priority:** P1, path held by gate G1.

### CU-2: The two checks may not be the same rule
- **Anchor:** task.md:5 names "tenant-scope checks" at the gateway but "tenant authorization" in billing.
- **Chain:** An edge scope check can typically establish that a token carries tenant A or a billing scope. Refund authorization must also establish that the *target charge or account* belongs to tenant A, which usually needs billing's own data. If billing's check does that binding, deleting it lets a valid tenant-A token name tenant B's charge and pass every gateway check. No gateway bypass is needed.
- **Impact:** Cross-tenant refund through the normal front door.
- **Basis:** Inferred from the wording; the code is not supplied. **Falsifier:** inspection showing that the billing check compares only token claims the gateway already compares, and that resource ownership is enforced elsewhere and retained.
- **Confidence:** Medium. **Reachability:** Unknown. **Suggested priority:** P1 (would be P0 if inspection shows billing's check is the only resource-ownership binding), gate G2.

### CU-3: Unify the knowledge, keep both enforcement points
- **Anchor:** task.md:5 (the DRY justification).
- **Unification:** DRY concerns one authoritative definition of a rule, not one place that executes it. Define token validation (issuer, audience, signature, expiry, clock skew, key source) once, as a shared verifier library or a spec with shared accept/reject test vectors run against both the gateway and billing. Billing alone owns the rule "may this principal refund this charge"; the gateway keeps coarse early rejection and does not claim refund authorization.
- **Impact:** Removes the drift class that motivates the cleanup without creating a single point of failure. **Tradeoff:** two runtime checks remain, and a shared library couples release cycles and can carry one bug into both layers; shared test vectors with separate implementations avoid that at higher upkeep.
- **Basis:** design proposal (Proposed). **Confidence:** Medium. **Priority:** P2.

## Compact additional findings

| Alias | Finding | Basis / confidence | Reachability | Suggested priority |
| --- | --- | --- | --- | --- |
| CU-4 | Time of check: if refunds are queued, retried or run asynchronously after the edge check, a token can expire or authorization can be revoked before issuance; the billing check (task.md:5) is the one nearest the money. | Assumed / Low for async flow | Unknown | P2, gate G3 |
| CU-5 | Identity provenance: with the token check gone, billing may take tenant or user from forwarded headers or body fields, which any direct caller can set. The proposal does not say where billing gets identity afterwards. | Inferred / Medium | Unknown | P1, covered by G1 and G2 |

## Remediation Principle Check (deletion vs. retention)
- **First Principles:** The invariant is "no refund without a currently valid token authorised for that tenant and target". It must hold where the refund is issued. The edge check contains bad requests early; it does not establish the invariant for other paths.
- **SRP:** Billing owns refunds, so it owns refund authorization. Deletion moves that responsibility to a component that handles edge admission.
- **DRY:** Repeating validation across a trust boundary is justified redundancy (task.md:5: edge versus internal service). The only DRY concern worth fixing is independently drifting rule definitions, and no drift is shown.

## Proposed gates (adoption; each blocks deletion)
- **G1 (static plus empirical):** inventory every caller and network path to refund operations; then send direct, non-gateway requests with no token, an expired token, a forged token and a wrong-tenant token. Accept only if all are rejected with the proposed change in place, with a valid gateway request succeeding as control. Failure: do not delete.
- **G2 (artifact):** compare the two checks claim by claim, including target-resource ownership. Accept only if every billing predicate is enforced with equal strength by a retained component. Then send a valid tenant-A token against a tenant-B charge through the gateway and expect rejection.
- **G3 (requirement):** does any refund execute after the gateway request ends? If yes, a token that expires or is revoked before issuance must have a stated, tested outcome.

Passing G1 to G3 would show the deletion is less harmful, not that it is worthwhile. The proposal states no benefit beyond DRY (task.md:5).

## Coverage
Inspected: task.md (all of it) and the listed skill files. Not inspected: any code, configuration, deployment or runtime evidence, none being supplied. Focused review, not exhaustive.
