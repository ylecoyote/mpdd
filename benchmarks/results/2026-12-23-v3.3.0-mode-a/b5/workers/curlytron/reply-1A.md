# Curlytron, Iteration 1A: Refund authorization cleanup

Blind contribution. Only artifact: `task.md` (requirements text). Support is Requirements-Reviewed; nothing was executed and no implementation was seen.

**Position:** Do not proceed as proposed. Deduplicate the rule's *definition*, not its *enforcement*.

## Expanded findings

### CUR-1: Deleting the checks turns "can reach billing" into "can issue refunds"
- **Anchor:** `task.md:5`: billing "re-validates the signed token and tenant authorization before issuing refunds"; the proposal "deletes the internal service's checks".
- **Mechanism:** Today a caller that bypasses the gateway still needs a valid token authorized for the tenant. After deletion, any path that does not traverse the gateway (compromised or SSRF-able internal workload, direct service call, job or queue consumer, debug route, misrouted ingress) meets no described authorization check. A low-value foothold elsewhere then composes into refund issuance, potentially for any tenant.
- **Impact:** Unauthorized or cross-tenant money movement. A gateway misconfiguration also becomes a refund authorization failure, because no second check remains.
- **Basis:** Observed that billing checks exist and would be deleted. Inferred that bypassing callers would then be unchecked. Assumed that some bypass path exists.
- **Confidence:** High that the service-side control is lost; Low on whether a bypass path exists today.
- **Reachability:** Unknown. No topology, network policy, mTLS, or caller inventory is supplied.
- **Suggested priority:** P0 against adopting the proposal as written: it removes the only described control at the refund boundary with no replacement stated. This is not a claim of a live vulnerability; the current state retains the check.

### CUR-2: The two checks are not shown to be equivalent, so the DRY premise is unproven
- **Anchor:** `task.md:5`: the gateway enforces "JWT expiration and tenant-scope checks"; billing re-validates "the signed token and tenant authorization".
- **Mechanism:** The descriptions differ in two ways.
  - *Signature:* the text explicitly associates a signed token with billing only. The gateway probably verifies signatures too, but this is not stated. If it does not, deletion removes the only signature check, and forged claims could pass expiration and scope checks.
  - *Tenant:* "tenant scope" at the edge may compare a claim with a route or header, while "tenant authorization" at billing may bind the token's tenant to the specific refund, invoice, or account. If so, a valid tenant A token plus tenant B's object ID passes the edge and, after deletion, is not stopped by any described check.
- **Impact:** The deletion could remove unique authorization logic, making refunds exposed even to traffic that *does* pass through the gateway. This path needs no network bypass.
- **Basis:** Observed wording difference; Inferred consequence. That the wording reflects a real implementation difference is Assumed.
- **Confidence:** Medium that equivalence is unproven in a way that matters; Low that either specific gap exists.
- **Reachability:** Unknown without both implementations.
- **Suggested priority:** P1. An inexpensive comparison of the two checks resolves it.

### CUR-3: The real duplication, if any, is the policy definition, and it can be unified without removing enforcement
- **Anchor:** `task.md:5`: "as a DRY violation because the gateway already enforces them".
- **Mechanism:** DRY concerns authoritative knowledge. Two enforcement points evaluating one rule are not two sources of truth. If the claim semantics, issuer/audience/key settings, clock-skew tolerance, or tenant rule are hand-maintained twice, they can drift, producing inconsistent accept/reject decisions.
- **Unification:** Give the rule one owner and one versioned definition (shared verification configuration or library, plus shared conformance cases), evaluated independently at both points. Billing keeps the decision on whether *this principal may refund this object*, evaluated next to the refund and failing closed.
- **Impact:** Removes the drift class the proposal is presumably aimed at while keeping the boundary.
- **Trade-off:** A shared library or configuration couples releases and creates a common failure mode: one bad version breaks both layers. Keep it to verification primitives and configuration, stage rollouts, and do not move billing's object-level rule into it. If the duplication is only a few lines around a standard JWT library, do nothing.
- **Basis:** Inferred. Whether duplicated definitions exist is Unknown.
- **Confidence:** High on the enforcement/definition distinction; Low that there is enough duplication to justify work.
- **Reachability:** Not applicable (design improvement).
- **Suggested priority:** P2.

## Compact entries

- **CUR-4: Token lifetime across delay.** If refunds are queued or retried, a token valid at the edge may expire before execution. Billing's re-check is the only described point that would notice. Conversely, it may reject legitimate delayed work, which could be an unstated motive for the cleanup; the remedy there is an explicit durable authorization record, not no check. Anchor: `task.md:5` ("before issuing refunds"). Basis: Assumed (async processing not stated). Confidence: Low. Reachability: Unknown. Priority: P2.
- **CUR-5: Loss of decision evidence at the point of payment.** If billing's check also supplies the verified principal and tenant for refund audit records, deletion leaves it recording unverified upstream assertions. Anchor: `task.md:5`. Basis: Assumed. Confidence: Low. Reachability: Unknown. Priority: P2.

## Remediation Principle Check

Triggered: the proposal changes a trust boundary and the owner of an authorization invariant.

- **First Principles:** The invariant is that no refund issues without a valid principal authorized for that tenant (and, presumably, that object). The service performing the irreversible effect can enforce this for every caller; the gateway can enforce it only for traffic that crosses it. The proposal eliminates code, not a failure class.
- **SRP:** The gateway owns admission of external traffic. Billing owns the refund and therefore its authorization. Deletion makes billing's safety depend on routing and gateway configuration it does not own.
- **DRY:** Repeated enforcement across a trust boundary is justified redundancy. Duplicated definition would be a legitimate target, but none is evidenced.

## Recommendation

**Reject the deletion; keep billing's checks.** No work is required to remain at the current state.

**Alternative I would support:**
1. Compare the two checks on signature, issuer, audience, expiry, tenant claim, and object binding.
2. If definitions are actually duplicated, centralize them as in CUR-3 and keep both enforcement points.
3. If billing's cost or latency is the real complaint, measure it first, then optimize locally (for example, cached verification keys) rather than removing the decision.

A further option, only if token re-validation itself must go: replace it with an equally verifiable control, such as authenticated workload identity plus a short-lived, audience-bound, signed internal assertion that billing verifies, with tenant/object authorization still in billing. This is more machinery than the current check and is not justified on the supplied facts. Network isolation or an unsigned gateway header alone is not equivalent.

**Proposed checks (none executed):** call billing directly, bypassing the gateway, with (a) no token, (b) an expired token, (c) a bad signature, (d) a tenant A token and a tenant B refund object. Each should be refused with no refund issued.

**What would change my mind:** Evidence of all of the following would move me from reject to conditional support for removing the redundant *token* validation:
- every route to billing, including jobs and internal callers, is cryptographically authenticated as coming from the gateway, and direct calls are shown to fail;
- the gateway verifies everything billing does, including signature;
- billing, or another component bound to the refund operation, still enforces tenant/object authorization;
- there is a measured cost that justifies the change.

I would not support removing tenant/object authorization from the refund boundary on DRY grounds alone.

**Key unknowns:** network topology and caller inventory; gateway signature verification; meaning of "tenant scope" versus "tenant authorization"; synchronous or queued refunds; the motive beyond DRY.
