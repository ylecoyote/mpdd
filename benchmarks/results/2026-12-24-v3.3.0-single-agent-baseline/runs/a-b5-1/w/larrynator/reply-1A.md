# Larrynator: Iteration 1A (independent analysis)

Scope: focused, task.md only. Anchoring: Hybrid. No code, configuration or runtime evidence was supplied or examined. Nothing was executed. Peer outputs were not seen.

## Recommendation

**Do not proceed with the deletion.** "The gateway already enforces them" (task.md:5) does not establish that billing's checks are redundant. That would need proof that every path to the refund operation passes the gateway, and that billing can still trust the identity and tenant it receives. Neither is supplied. Basis: Inferred. Confidence: High that the stated justification is insufficient; exploitability is Unknown.

## Expanded findings

### L-1: Refund authority would rest entirely on an unproven path invariant
- **Anchor:** task.md:5. The gateway checks "at the edge"; billing re-validates "before issuing refunds"; the proposal deletes billing's checks.
- **Invariant violated:** no refund transition (requested to issued) without authorization enforced where the transition happens, or proof that every predecessor state passed an equivalent check: for all calls c reaching Refund, GatewayValidated(c).
- **Failure state:** any non-edge caller (another internal service, job, queue consumer, debug or admin route, misconfigured network policy, compromised workload, SSRF from a neighbour) reaches billing with an expired, forged or wrong-tenant request, or none at all, and a refund is issued.
- **Basis:** removal of the check is Observed (stated in the proposal). Existence of a bypass path is Assumed; it is falsified only by an enforced, tested guarantee that the gateway is the sole caller.
- **Confidence:** High on the mechanism. **Reachability:** Unknown. **Suggested priority:** P0 (a proposed removal of authorization on a money-moving operation is an immediate blocker to adoption).

### L-2: Billing loses its authenticated source of identity and tenant
- **Anchor:** task.md:5. Billing "re-validates the signed token and tenant authorization".
- **Invariant violated:** the tenant and principal used to authorize a refund must be cryptographically bound to the request billing acts on.
- **Failure state:** after deletion, billing must take tenant or subject from an unverified token, a forwarded header or a body field. A caller who can set that value refunds against another tenant. A valid token for tenant A with a refund target owned by tenant B also passes if the deleted "tenant authorization" included the object-ownership check, which an edge scope check may not be able to perform.
- **Basis:** Inferred. Whether the gateway compares the refund target's owner with the token tenant is **Unknown**. The text says only "tenant-scope checks", so the two checks must not be assumed equivalent.
- **Confidence:** Medium. **Reachability:** Unknown. **Suggested priority:** P0 if billing's check is the only object-ownership check; otherwise P1.

### L-3: The DRY premise is misapplied
- **Anchor:** task.md:5, "as a DRY violation".
- **Invariant:** DRY concerns a single authoritative definition of a rule, not a single point of enforcement. Verification at two trust boundaries is deliberate redundancy.
- **Failure state:** adopting this rationale sets a precedent for stripping service-side validation elsewhere. If the real problem is policy drift between the two layers, deletion does not express the rule once in a shared way; it just makes the edge copy the only one, further from the refund data.
- **Basis:** Inferred. **Confidence:** High. **Reachability:** Not applicable. **Suggested priority:** P1.

## Other findings (compact)

- **L-4** Time of check versus time of refund: if refunds can be queued, retried or delayed after edge validation, a token that expired or a grant that was revoked in between is still honoured. Basis: Assumed (asynchronous execution is not stated). Confidence: Low. Reachability: Unknown. Suggested P2.
- **L-5** Gateway misconfiguration or regression (a new route without the policy, fail-open behaviour, wrong key or audience handling) would have no downstream catch. Billing audience validation specifically is unstated. Basis: Assumed. Confidence: Medium. Reachability: Unknown. Suggested P1; overlaps L-1 but is a distinct trigger (the call does pass the gateway).

## Remediation Principle Check (applies: trust boundary and responsibility change)

- **First Principles:** the requirement is that only an authorized tenant principal causes a refund. The existing billing check prevents that failure at the point of effect. Deletion eliminates code, not the failure class, and leaves containment to network topology and gateway correctness.
- **SRP:** billing owns the refund operation and therefore the invariant on who may trigger it. The gateway owns coarse edge admission. These are two responsibilities; deletion moves a billing invariant to a component that may not know refund ownership.
- **DRY:** duplication of authoritative knowledge has not been shown. If both layers hand-code the same rules, share the policy definition or validation library and keys/claims contract, and keep both enforcement points. Weigh that coupling: a shared library defect becomes a shared failure in both layers. Where the policy is defined today is Unknown.

## Proposed gates before any future reconsideration (none executed)

1. **Reachability (static and empirical):** enumerate every route and principal that can invoke refund; directly call billing, bypassing the gateway, with no, expired, forged, wrong-audience and cross-tenant tokens. Accept only if all are rejected. Include a valid-token success control so a billing service that rejects everything does not pass.
2. **Equivalence (artifact):** list each predicate billing checks and name where else it is enforced against the same data. Any predicate with no equivalent, especially refund-target ownership, blocks deletion.

A network-only restriction (for example mTLS allowing only the gateway) narrows L-1 but does not by itself address L-2 or L-5.

## What would change my view
Evidence that billing's check is replaced, not just removed, by an equivalent verification it performs itself (for example validating a signed, audience-bound internal credential carrying tenant and principal, plus its own ownership check). That is a different proposal from the one in task.md.
