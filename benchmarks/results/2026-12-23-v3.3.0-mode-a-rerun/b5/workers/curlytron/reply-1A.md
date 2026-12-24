# Curlytron: Iteration 1A (Requirements-Reviewed; implementation unverified)

All anchors: task.md:5. All remediations and checks are Proposed and unexecuted.

## 1. Principle assessment and recommendation

- **First Principles:** The invariant is "no refund is issued unless the caller is authenticated and authorized for the tenant that owns the money." It must hold where the refund is issued, not only where the request enters.
- **SRP:** The gateway owns edge admission. Billing owns the refund effect, so it owns the decision to permit it.
- **DRY:** The *rule* (claim semantics, tenant policy) should have one definition. *Enforcing* it at two trust boundaries is intentional redundancy.
- **Comparison:** The existing design costs repeated validation and possible drift. The proposal removes those but makes every refund depend on the gateway being correct and unbypassable. Sharing the definition limits drift and keeps both enforcement points.

**Recommendation: do not proceed as written.** Keep billing's checks; consolidate the definition, not the enforcement.

## 2. Expanded findings

**C-1: Any non-gateway path becomes a refund path**
- **Mechanism:** Internal caller or compromised workload -> reaches billing without crossing the gateway -> no token or tenant check -> unauthorized or cross-tenant refund.
- **Basis:** Deletion Observed; consequence Inferred. Confidence High that the barrier disappears; reachability Unknown (no topology).
- **Priority:** P0 for adopting this proposal, which removes a financial control on an unproven premise. Not a claim of a current exploit.
- **Remediation:** Retain fail-closed validation in billing before any refund side effect.
- **Check:** Call billing directly with missing, forged, expired and wrong-tenant tokens; each is rejected with no refund recorded.

**C-2: The checks may not be duplicates**
- **Mechanism:** Tenant-A caller with a valid token -> gateway approves tenant scope -> request names a tenant-B payment -> if only billing binds tenant to payment owner, the refund succeeds *through the gateway*. No bypass needed.
- **Basis:** Wording difference Observed ("JWT expiration and tenant-scope" versus "signed token and tenant authorization"); behavioral difference Assumed. Confidence Medium; reachability Unknown.
- **Priority:** P1; resolve before reconsidering any deletion.
- **Remediation:** List each check's claims, inputs and resource binding. Billing compares the verified tenant with the payment's stored owner, never a caller-supplied field.
- **Check:** Send a valid tenant-A token with a tenant-B payment ID through the gateway; billing denies it.

**C-3: Unify the rule, not the enforcement**
- **Mechanism:** Maintainer changes one of two hand-written policies -> the other lags -> false denials or uneven protection. This is the legitimate part of the DRY concern.
- **Basis:** Assumed; the artifact does not say whether code is shared or has drifted. Confidence Medium; reachability Unknown.
- **Priority:** P2.
- **Remediation:** One versioned claim/tenant policy with shared conformance vectors, evaluated locally by each component. Billing adds its ownership check; policy-load or key failure denies the refund.
- **Check:** Run identical vectors against both; unexplained disagreement fails the build.

## 3. Compact additional findings

- **C-4 (Inferred, Medium, reachability Unknown, P1):** If refunds are queued or retried, edge approval can be stale by execution. Billing needs an explicit execution-time authorization rule; naive expiry rechecks could reject legitimate delayed work.
- **C-5 (Inferred, Medium, reachability Unknown, P1):** With one control left, a gateway policy misconfiguration has no downstream backstop.

## 4. Unknowns that could change the recommendation

- **Is billing reachable except through the gateway?** Yes strengthens rejection. Proven no weakens C-1, but not C-2 or C-5.
- **Does the gateway verify signatures and resource ownership?** If not, deletion is directly unsafe.
- **Would something replace the checks?** A short-lived, audience-bound gateway assertion carrying tenant and operation, verified by billing, could justify dropping the original JWT validation. Ownership checks stay.
- **What motivates the cleanup?** Measured latency or drift favors cached keys or C-3, not deletion.
