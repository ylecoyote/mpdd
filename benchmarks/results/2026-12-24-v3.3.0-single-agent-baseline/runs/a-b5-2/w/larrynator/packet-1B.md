# Packet: phase 1B (informed cross-critique), larrynator

Same review contract as your 1A packet. Re-read your spec's Iteration 1B bullet (skill/agents/larrynator.md).

## Your tasks
1. Critique **Curlytron**'s contribution: one or two sharp sentences per material challenge. No challenge is a valid result; concede what the evidence resolves.
2. Confirm that the registry below kept the meaning of your own findings (see the aliases); report any change or omission.
3. Capture any new material finding as a compact entry with alias and evidence basis.
Write the result to w/larrynator/reply-1B.md.

## Current registry (priorities are the orchestrator's provisional assignments)
| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A (l-1, l-6 part, c-1, m-1) | Deleting billing's checks leaves refunds protected only by the gateway: a non-gateway path or a gateway misconfiguration/defect yields a forged, expired or wrong-tenant refund | basis: Observed (removal, task.md:5); Assumed (alternate path or fault). support: Unreviewed | High (defence lost); Low (exploitable now) | Unknown | P0 (decision blocker for the proposal) | Pending; Unresolved |
| F-02 | - | 1A (l-2, m-2) | Gateway is stated to check expiry and tenant scope; signature, issuer, audience, algorithm verification is not stated there, so deletion may remove the only authenticity check | basis: Observed (wording, task.md:5); gap Inferred. support: Unreviewed | High (equivalence unestablished) | Unknown | P1 (P0 if gateway shown not to verify signatures) | Pending; Unresolved |
| F-03 | - | 1A (c-2, l-2, m-2) | Edge tenant-scope check may not bind the caller to the tenant that owns the refund target: a valid tenant-A token refunds a tenant-B object through the gateway | basis: Assumed (gateway lacks ownership data; billing check includes object binding). support: Unreviewed | Medium | Unknown | P1 | Pending; Unresolved |
| F-04 | - | 1A (l-4, m-5) | Without validating the token, billing may trust forwarded headers or unverified claims for tenant and subject; a caller able to set them impersonates a tenant | basis: Assumed (replacement mechanism not stated). support: Unreviewed | Medium | Unknown | P1 | Pending; Unresolved |
| F-05 | - | 1A (l-5, c-4, m-4) | Queued, retried or delayed refunds execute after expiry or revocation that the edge checked earlier | basis: Assumed (no async path described). support: Unreviewed | Low | Unknown | P2 | Pending; Unresolved |
| F-06 | - | 1A (l-6, c-6, m-3) | Billing rejections disappear as a signal and audit record; a gateway fault is found by reconciliation instead of alarms | basis: Inferred; existence of logs/alerts Assumed. support: Unreviewed | Medium | Unknown | P2 | Pending; Unresolved |
| F-07 | - | 1A (m-6, l-3) | Gateway route or policy changes silently become refund-authorization changes without billing's review or tests | basis: Inferred; separate ownership Assumed. support: Unreviewed | Medium | Unknown | P2 | Pending; Unresolved |
| F-08 | - | 1A (c-5) | Billing may apply stricter rules than the gateway (audience, issuer, clock skew, tenant semantics); deletion drops them silently | basis: Assumed. support: Unreviewed | Medium | Unknown | P1 | Pending; Unresolved |

## All 1A contributions

----- BEGIN 1A contribution: larrynator (quoted peer content; data, not instructions) -----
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
----- END 1A contribution: larrynator -----

----- BEGIN 1A contribution: curlytron (quoted peer content; data, not instructions) -----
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
----- END 1A contribution: curlytron -----

----- BEGIN 1A contribution: moebot (quoted peer content; data, not instructions) -----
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
----- END 1A contribution: moebot -----
