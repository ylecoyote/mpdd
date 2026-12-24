# Phase 1A: Curlytron

Mode: Strategy. Anchors are `task.md` lines. Nothing was executed, and no source or configuration exists to check.

**Recommendation:** do not proceed. The DRY premise is wrong. The rule may be repeated, but the two enforcement points sit on different trust boundaries.

## Expanded findings

### C-1: Deletion turns refund authorization into a network-topology property
- **Anchor:** `task.md:5` (the gateway checks "at the edge"; the internal service checks "before issuing refunds"; the proposal deletes the latter).
- **Chain:** remove the billing checks -> billing's safety now requires that every request reaching it has passed this gateway -> any other route to billing (internal service or batch job, admin tool, queue consumer, a compromised neighbour, SSRF from another service, a routing or mesh misconfiguration) can issue refunds with an absent, expired, forged or wrong-tenant token.
- **Impact:** one edge mistake, or one foothold inside the network, becomes cross-tenant money movement.
- **Basis:** Observed that the proposal removes the only stated check at the refund boundary. Assumed that alternate routes exist. Confidence High for the design dependency, Low for any particular route. Exploit reachability Unknown.
- **Priority:** P0 as a decision blocker on the deletion. It is not a claim of a live exploit.

### C-2: The two checks may not be equivalent, so "duplicate" is unproven
- **Anchor:** `task.md:5`. The gateway is said to enforce "JWT expiration and tenant-scope checks". Billing re-validates "the signed token and tenant authorization".
- **Chain (a):** the text does not say the gateway verifies the signature, issuer or audience. If it does not, or does so differently, deleting billing's validation removes the only stated signature check.
- **Chain (b):** an edge scope check can compare token claims with the tenant named in the request. It may not know which tenant owns the payment or invoice being refunded. A caller with a valid token for tenant A passes the edge while naming tenant B's payment ID (confused deputy). Billing is the likely place to bind token tenant to refund object.
- **Impact:** the cleanup can delete a distinct invariant while looking like deduplication.
- **Basis:** Observed wording asymmetry. Inferred, and unverified, that the semantics differ. Confidence Medium. Reachability Unknown.
- **Priority:** P0 if either gap is confirmed, otherwise P1. A check-by-check parity comparison is the gate.

### C-3: Unify the knowledge, keep the enforcement
- **Anchor:** `task.md:5` ("as a DRY violation").
- **First Principles:** "no refund without a currently valid caller authorized for the tenant that owns the money" has to hold where the refund is committed.
- **SRP:** billing owns that invariant. The gateway is a coarse admission filter and cannot take over ownership of it.
- **DRY:** the thing worth deduplicating is the definition of the policy (claim rules, algorithm and audience allow-list, tenant matching), not the number of places it is evaluated.
- **Simplification:** define those rules once, as a shared versioned validation module or a shared specification with negative test vectors (expired, bad signature, wrong issuer or audience, cross-tenant object). Run the vectors against both layers. Billing alone keeps the object-ownership decision.
- **Trade-off:** a shared library creates a common failure mode and couples releases. Shared test vectors with separate implementations avoid most of that, and are preferable if the stacks differ.
- **Basis:** Inferred design proposal (Proposed, not applied). Confidence High on keeping enforcement, Medium on which unification form fits.
- **Priority:** P2. It is not a precondition for rejecting the deletion.

## Compact entries
- **C-4:** If the gateway forwards identity as plain headers, or billing falls back to them once token validation is gone, any internal caller can assert any tenant. Assumed. Confidence Low. Reachability Unknown. P1, check before any change.
- **C-5:** Expiry checked at the edge is not expiry at commit. Queued, retried or delayed refunds can execute after the token has lapsed or access was withdrawn. Whether billing's current check covers this depends on where it runs. Assumed. Confidence Low. Reachability Unknown. P2.
- **C-6:** The proposal gives no defect, latency or maintenance cost that the deletion would fix (`task.md:5` cites only DRY). The benefit is unstated, while the downside is unauthorized refunds. Observed for the omission. Confidence High. P2.

## Coverage
- Inspected: `task.md`, lines 1-5.
- Considered: bypass routes, check parity, object-level tenant binding, header trust, timing, rule drift.
- Skipped: gateway and billing audit beyond the proposal (non-goal). Runtime, network and code checks, since none are available.
