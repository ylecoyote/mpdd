# Curlytron: Iteration 1A

**Recommendation: do not proceed as written.** Keep validation in billing. Unify the *policy definition* if it is in fact duplicated, not the *enforcement*.

Evidence support is Requirements-Reviewed only. All remediations and checks are Proposed; none has been executed.

## Expanded findings

**C1: Deletion makes network position the refund credential** (P0 for this decision)
- **Anchor:** task.md:5, "deletes the internal service's checks... because the gateway already enforces them".
- **Mechanism:** An actor who reaches billing without traversing the gateway (compromised or misrouted internal workload, SSRF through another service, job, alternate ingress) submits a refund request. Today billing rejects a missing or invalid token. After deletion, no described control at billing does, so a refund can issue for an attacker-chosen tenant.
- **Basis:** Observed that the described checks are removed; Inferred that a bypass then succeeds. Confidence High in the loss of the control. Reachability of a non-gateway path: Unknown.
- **Why it blocks:** The proposal's premise needs every refund path to pass through the gateway, and nothing supplied establishes that. This blocks adoption; it is not a claim of a live vulnerability.
- **Remediation:** Retain fail-closed token validation and tenant authorization in billing, before any refund side effect.
- **Check:** Call billing directly, bypassing the gateway, with (a) no token, (b) a forged signature, (c) an expired token, (d) a valid token for tenant A against tenant B's refund, (e) a valid, authorized request. Pass: a-d are rejected with no refund created; e succeeds.

**C2: The two checks are not shown to be equivalent** (P1)
- **Anchor:** task.md:5. The gateway enforces "JWT expiration and tenant-scope checks"; billing "re-validates the signed token and tenant authorization".
- **Mechanism:** The text attributes signature validation explicitly only to billing. "Tenant scope" (the token may act in tenant T) may also differ from "tenant authorization" (this principal may refund this resource in T). If either gap is real, a request passing the gateway (forged claims, or in-scope but unauthorized for the refund) is stopped only by billing. Deletion then opens an exploit *through* the front door, with no bypass needed.
- **Basis:** Wording difference Observed; semantic gap Inferred. Confidence Medium. Reachability Unknown: "re-validates" may imply that the gateway also verifies signatures.
- **Remediation:** Map each billing check to its gateway equivalent, including signature, issuer, audience, expiry, principal, tenant and refund ownership. Treat unmatched rows as billing-owned.
- **Check:** Send C1 cases b and d through the gateway and record which layer rejects each. If the gateway admits either, raise C2 to P0.

**C3: Unify the policy, keep both enforcement points** (P1, structural alternative)
- **Anchor:** task.md:5, the "DRY violation" rationale.
- **Principles:** The invariant is that no refund issues without valid authority over that tenant's funds (First Principles). Billing owns the refund side effect, so it owns the final decision; the gateway owns coarse admission (SRP). DRY governs authoritative knowledge. Two evaluations at different trust boundaries are justified redundancy; two independently maintained rule *definitions* would be real duplication. Whether that exists is Unknown.
- **Remediation:** If definitions are duplicated, give each shared rule one authoritative, versioned source (issuer, audience, key source, scope semantics) evaluated locally by both layers. Keep refund-specific rules only in billing. Avoid a shared runtime authorization call unless justified, since it adds a common failure domain. If definitions already share a source, change nothing.
- **Basis:** Inferred. Confidence High in the principle, Low in the need for refactoring.
- **Check:** Run one shared set of token/tenant vectors against both layers; the shared rules must agree.

## Compact findings

- **C4, single-fault collapse (P1):** A gateway route misconfiguration, or a new route omitting its policy, becomes sufficient for unauthorized refunds, where today billing must also fail. Inferred; confidence High; likelihood Unknown. Check: disable gateway policy on a test route and confirm billing still rejects.
- **C5, time-of-use gap (P2):** If refunds are queued, retried or delayed, a token valid at the edge may be expired, or the authority revoked, at execution. Billing's check may be the only later evaluation. Assumed; confidence Low; reachability Unknown. Check: establish whether asynchronous paths exist and what authority they should carry.
- **C6, attribution loss (P2):** If billing derives the audit principal or tenant from the validated token, deletion may leave refunds attributed to unverified caller input. Assumed; confidence Low; reachability Unknown. Check: trace the source of refund audit identity.

## What would change the recommendation

Network restriction alone would not: it authenticates a path, not a tenant's authority. I would reconsider *replacing* (not simply removing) billing's checks given all of:
1. Evidence that every refund path, including jobs and internal callers, traverses the gateway or an equivalent enforcement point.
2. A cryptographically verifiable, short-lived, audience-bound assertion carrying principal and tenant, which billing verifies.
3. A completed C2 mapping with no unmatched rows, and refund-resource authorization still performed by billing.

Even then billing verifies *something*. Measured cost or defects from the current checks would strengthen the case for C3; none is supplied.
