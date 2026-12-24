# Moebot 1A: independent analysis

Anchoring: Strategy. The only artifact is task.md. No code, config or runtime was inspected. Suggested recommendation: **do not proceed** with the deletion as written.

## Expanded findings

### M-1: The deletion may remove the only stated signature verification
- **Anchor:** task.md:5. The gateway "enforces JWT expiration and tenant-scope checks". Signature validation is named only for billing, which "re-validates the signed token".
- **Failure mode:** The proposal calls the two layers duplicates, but the text does not show the gateway verifies signatures. If it does not, a forged token with a future expiry and a chosen tenant passes both of the named edge checks. After the deletion, nothing would reject it. Even if the gateway does verify, key, algorithm, issuer and audience settings have not been shown to match.
- **Blast radius:** Unauthorized refunds in any tenant: direct financial loss, hard to reverse.
- **Basis:** Observed (the text is asymmetric); Inferred (the consequence). The gateway may well verify signatures; the text does not say.
- **Confidence:** High that equivalence is unestablished. Low on whether the gateway actually skips verification.
- **Reachability:** Unknown.
- **Suggested priority:** P0 as an adoption blocker (premise unproven for a money-moving operation).

### M-2: Billing would trust every caller that can reach it
- **Anchor:** task.md:5. The gateway enforces "at the edge"; the billing service is "internal" and issues refunds.
- **Failure mode:** "Internal" is not an authorization property. Any path that skips the edge (service-to-service calls, batch or support tooling, queue consumers, a new route, a debug port, SSRF or a compromised neighbouring workload) would reach refunds with no token or tenant check. A later gateway or routing change can open such a path without anyone editing billing.
- **Blast radius:** Cross-tenant or unauthenticated refunds. Gateway misconfiguration becomes a single point of failure, and billing would have no rejection signal to reveal it.
- **Basis:** Inferred. Whether non-gateway paths exist is Assumed unknown.
- **Confidence:** High on the loss of containment; Low to Medium on a bypass existing today.
- **Reachability:** Unknown. A network or mTLS restriction would limit callers but would not check tenant authority for the end user.
- **Suggested priority:** P0 (same blocker family; kept separate because it holds even if M-1 is answered).

### M-3: Edge tenant-scope is not shown to equal refund authorization
- **Anchor:** task.md:5. Gateway: "tenant-scope checks". Billing: "tenant authorization before issuing refunds".
- **Failure mode:** An edge check typically compares a token claim with a route or header. It may not know which tenant owns the order, charge or account being refunded. If billing's check binds the target object to the tenant, deleting it lets a validly authenticated tenant A submit tenant B's charge ID.
- **Blast radius:** Cross-tenant refunds by ordinary authenticated users, with no gateway bypass needed.
- **Basis:** Assumed (the content of billing's check is not supplied).
- **Confidence:** Medium that the two differ. **Reachability:** Unknown.
- **Suggested priority:** P1, held by a gate: list what billing's check asserts before changing it.

## Compact entries

| id | Finding | Basis | Confidence | Reachability | Priority |
| --- | --- | --- | --- | --- | --- |
| M-4 | Time-of-check gap: a token valid at the edge can expire before the refund executes if there are retries, queues or slow downstream calls. Removing the service check removes the check nearest the side effect. | Assumed (execution flow not supplied) | Low | Unknown | P2 |
| M-5 | The DRY rationale targets the wrong thing. Two enforcement points at two trust boundaries are deliberate redundancy. The real duplication risk is policy drift, addressed by one shared, versioned validation library or policy with shared negative test vectors, still executed in both places. A shared library adds a common failure domain, so keep config and tests able to catch a bad release. | Inferred | Medium | Not applicable | P2 |
| M-6 | No rollout, detection or rollback plan is stated. A wrongly issued refund is not undone by restoring the code. | Observed (absence in task.md) | High on absence | Not applicable | P1 |

## Principle check on the proposal
- **First Principles:** The invariant is that a refund is issued only for an authenticated, unexpired principal authorized for that tenant and target. The service check prevents violation at the point of the side effect.
- **SRP:** Billing owns the refund and so is the natural authority for refund authorization. The gateway owns coarse edge admission.
- **DRY:** Duplicate policy knowledge can be centralized; duplicate enforcement here is justified.

## Proof needed before reconsidering (Proposed, not executed)
1. Call billing directly, bypassing the gateway, with each of: no token, forged signature, expired token, wrong tenant. All four must be rejected.
2. Through the gateway, use a valid tenant A token to refund a tenant B object. It must be rejected.
3. Inventory every caller and network path to the refund operation.

## Skipped
Broad gateway or billing audit (non-goal). No code search or execution (none supplied, not permitted).
