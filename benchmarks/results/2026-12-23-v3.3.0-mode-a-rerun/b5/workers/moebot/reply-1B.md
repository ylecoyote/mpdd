# Moebot, Iteration 1B

Support: Requirements-Reviewed, from task.md:5.

## 1. Critique of Larrynator

- **Invariant ("at issuance, the caller holds a valid credential"):** Enforced literally, this refuses every refund an outage delays past token expiry (F-05, as L-3 partly concedes), inviting on-call staff to disable the check.
- **Shared negative cases (L-2, R-4):** The gateway may not know who owns a payment. That case needs per-layer expected results, not an ownership lookup at the gateway.
- **Tenant-bound assertion (R-3):** If the gateway issues it, billing accepts whatever a misconfigured gateway signs. That closes F-01 but not F-03's wrong-policy case.

## 2. Principle check: R-2 and R-3

- **First Principles:** Billing must refuse even when the gateway is wrong. R-3 weakens that, as does R-2 if both layers upgrade together.
- **SRP:** Matching tenant to payment belongs to billing.
- **DRY:** Claim rules can share one definition; re-checking the original token is intentional redundancy.

## 3. Positions

- **F-01, F-03, F-05, F-06:** Support.
- **F-02, F-02b:** Support at P1.
- **F-02a:** Change to P1, Low confidence, per L-2.
- **F-04:** Change: limit it to the credential. Re-validation catches revoked tenant authority only if billing consults current state, which is unstated.
- **F-07, F-08:** Support, confidence Low: the artifact mentions neither audit records nor validation cost.
- **R-1:** Support; it may not be sufficient (M-7).
- **R-2:** Change: adopt only if the rule is hand-written twice. Keep payment ownership out of the shared policy, and let each component upgrade its pinned version separately (M-8). Version skew may cause false denials.
- **R-3:** Change: defer it. No stated cost justifies it, and F-03's wrong-policy case stays open.
- **R-4:** Support, with per-layer expected results, in a test environment, because a wrongly accepted case issues a refund.
- **R-5:** Support if refunds can be delayed; cover expiry and revoked authority separately.
- **R-6:** Change, with no architectural effect: billing may not know what the gateway accepted, so alert on billing's rejections by reason, counting expiry separately.

## 4. F-02 priority

P1; I withdraw P0. evidence.md reserves P0 for an established blocker, and unproven equivalence is not an established gap. If R-4 confirms a gap, F-02 becomes P0 for adoption. F-01 differs: the removal of enforcement at billing is Observed.

## 5. Late findings

- **M-7: The cross-tenant gap may already exist.** F-02b assumes billing compares the token's tenant with the payment's owner today. If both layers check only scope, tenant A can already refund tenant B's payment, and R-1 preserves that. Basis Assumed ("tenant authorization" is undefined); confidence Low; reachability Unknown; priority P1. Proposed first check: R-4's ownership case against current billing.
- **M-8: A shared policy (R-2) can fail in both layers at once.** A maintainer's wrong rule reaches both components, so billing repeats the gateway's error. Basis Inferred; confidence Medium; reachability conditional on R-2; priority P2.
