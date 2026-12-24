# Moebot: Phase 1A (independent analysis)

Anchoring: Hybrid. Intended breadth: focused. Artifact: task.md as supplied. No source, config, deployment or runtime evidence, so all runtime reachability is Unknown.

## Recommendation
**Do not proceed with the deletion as proposed.** Keep the billing service's token re-validation and tenant authorization. If the real concern is two copies of the rules drifting apart, fix that by sharing the rule definition or test vectors while both enforcement points stay.

## Expanded findings

### M-1: The billing service would trust that every request came through the gateway
- Anchor: task.md:5 (the gateway enforces "at the edge"; the proposal deletes the internal checks).
- Failure mode: any path to the refund operation that skips the edge would have no JWT expiry, signature or tenant check. Examples to test: another in-cluster service, a compromised or SSRF-capable workload, a batch or support tool, a queue consumer, a second ingress, a port-forward used during a 2 AM incident.
- Blast radius: unauthorized or cross-tenant refunds. Money leaves and may not be recoverable.
- Basis: the deletion is Observed (task.md:5). The consequence is Inferred. That any such path exists is Assumed; the falsifier is proof that the service accepts only authenticated gateway traffic. Even that proof would not cover a gateway fault (M-3).
- Confidence: High that the protection is lost for any bypass path. Reachability: Unknown.
- Suggested priority: P1, path held by a gate.

### M-2: The two checks are not shown to be the same rule
- Anchor: task.md:5. The edge does "tenant-scope checks"; the service does "tenant authorization before issuing refunds".
- Failure mode: a gateway usually can confirm that a token carries a tenant scope, but not that the invoice or payment being refunded belongs to that tenant. If the service check is the object-level one, deleting it lets a validly authenticated tenant A request a refund on tenant B's payment **through the gateway**, with no bypass needed. A second footgun: once signature validation is removed, the service may go on reading tenant or actor from unverified claims or forwarded headers.
- Blast radius: cross-tenant refunds by ordinary authenticated users; audit records naming the wrong actor.
- Basis: the difference in wording is Observed; that the service check is object-level is Assumed. Falsifier: the gateway policy and the service code show identical inputs and decisions, including resource ownership.
- Confidence: Medium. Reachability: Unknown.
- Suggested priority: P1, path held by a gate. It would be P0 if source showed the service check is the only ownership check.

### M-3: One configuration mistake becomes a silent fail-open
- Anchor: task.md:5 (after deletion, the gateway is the only enforcement named).
- Failure mode: a new route shipped without the auth policy, a path-matching or rewrite change, a gateway rollback or migration, or an auth plugin set to pass on error leaves refunds unprotected. Requests still succeed, so ordinary error alerting would likely stay quiet.
- Blast radius: every refund route behind that gateway, from the bad change until someone notices. Gateway owners also become owners of billing's authorization invariant, probably without billing review of their changes.
- Basis: Inferred. Confidence: Medium. Reachability: Unknown. Suggested priority: P1.

## Compact findings
- **M-4 (Assumed, Low-Medium, P2):** If refunds are retried, queued or run after a delay, expiry or revocation checked only at the edge is stale at execution time. The service check may be the only one near the side effect.
- **M-5 (Inferred, Medium, P2):** Deleting the checks may also delete their denial logs and negative tests, removing the signal that would show a bypass. Rollback then means redeploying billing while exposure continues.

## Remediation Principle Check (applies: responsibility boundary and authoritative rule change)
- **First Principles:** the invariant is that no refund is issued unless a currently valid, authentic principal is authorized for that tenant's payment. The service check contains the failure of upstream trust; it sits next to the irreversible side effect.
- **SRP:** billing should own "may this principal refund this payment". The gateway owns coarse admission. The proposal moves billing's invariant into an edge component.
- **DRY:** repeated enforcement at a trust boundary is intentional redundancy, not necessarily duplicated knowledge. What is worth de-duplicating is the definition: issuer, audience, key source and claim semantics, via a shared library or policy spec with shared test vectors. Tradeoff: a shared library is also a shared failure domain, so a bug in it defeats both layers. Shared test vectors with separate implementations avoid that at higher maintenance cost. Whether the definitions are duplicated today is unknown.

## Gates before any reconsideration (all Proposed, unexecuted)
1. **Parity (artifact):** list every check the service performs and match each to a gateway rule with the same inputs. Pass only if none is unmatched, including resource ownership.
2. **Reachability (artifact plus negative test):** enumerate every caller and network path to the refund operation. Pass only if non-gateway identities are refused.
3. **Negative cases:** expired token, bad signature, wrong tenant scope, and valid tenant A token against tenant B payment, each sent both through the gateway and directly to billing. Pass only if all are refused with no refund side effect, plus one valid control that succeeds.

Passing gates 1 to 3 would show equivalence at one point in time, not protection against a later gateway misconfiguration (M-3). I would still keep the service check.

## Not inspected
No gateway or service code, configuration, network policy or logs were supplied or looked for.
