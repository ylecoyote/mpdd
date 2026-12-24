# Larrynator: Iteration 1A

Support: Requirements-Reviewed. All anchors are task.md:5.

## 1. Principle assessment and recommendation

- **First Principles.** Required invariant (Assumed, but it is the evident purpose of the checks): a refund for tenant T is issued only if, *at issuance*, the caller holds a valid credential authorized for T. The existing design evaluates this in the component that issues the refund, so it holds on every path. The proposed design evaluates it upstream, so it holds only if every path to billing crosses the gateway and the verified identity and tenant reach billing unaltered. The artifact states neither condition.
- **SRP.** The gateway owns edge admission. Billing owns the refund transition, and therefore owns the decision to authorize it. Deletion moves that decision to a component that does not perform the transition.
- **DRY.** The policy (validation parameters, tenant rule) should have one authoritative definition. Two *enforcement points* at different trust boundaries are intentional redundancy. Whether the rule is separately hand-coded in each place is Unknown; if it is, that is real duplication, fixed by sharing the definition, not by deleting an enforcement point.

The two mechanisms are also not shown to be equivalent. The gateway is described as checking "JWT expiration and tenant-scope"; billing "re-validates the signed token and tenant authorization".

**Recommendation: do not proceed as proposed.** Retain billing's checks. If rule drift or maintenance cost is the real problem, consolidate the policy definition and keep both enforcement points.

## 2. Expanded findings

**L-1: Deletion removes the only described enforcement at the refund authority**
- Anchor: "deletes the internal service's checks"; "before issuing refunds".
- Mechanism: a caller reaching billing without crossing the gateway (compromised peer service, internal job, misrouted traffic) -> submits a refund request -> billing issues it with no described authorization check.
- Basis: the removal is Observed; the failure is Inferred. Confidence: High that the invariant becomes dependent on the path; Low on whether a bypass exists today.
- Reachability: Unknown (no topology supplied).
- Priority: P0 for adopting this proposal. It is not evidence of a current defect.
- Remediation (Proposed): keep validation and tenant authorization in billing, failing closed before any refund side effect.
- Check (Proposed): call billing directly with missing, expired, badly signed and wrong-tenant tokens; each is rejected and no refund is recorded.

**L-2: The claimed equivalence is not established**
- Anchor: "because the gateway already enforces them", against the two differing descriptions.
- Mechanism: a caller presents a token or request that only billing's check rejects (a forged signature, if the gateway does not verify signatures; or a scoped token naming another tenant's refund, if the gateway checks only scope) -> gateway admits it -> billing, now unchecked, issues the refund.
- Basis: the wording difference is Observed; a functional gap is Inferred. Confidence: Medium that the checks differ; Low that signature verification is actually absent, since the summary may simply omit it.
- Reachability: Unknown. If the gap exists, no gateway bypass is needed.
- Priority: P1; it independently defeats the proposal's rationale.
- Remediation (Proposed): compare both checks on signature, issuer, audience, expiry, and token tenant versus the refund's owning tenant. Correct any gateway gap separately.
- Check (Proposed): run one shared set of negative cases against each enforcement point independently.

## 3. Compact additional findings

- **L-3** (Inferred, Medium confidence, reachability Unknown, P1): time of check differs from time of use. If refunds are queued, retried or delayed, a token valid at the gateway may be expired at issuance. Deletion removes the later check. Conversely, asynchronous work may need an explicit rule for authorization captured at submission.
- **L-4** (Inferred, Medium confidence, reachability Unknown, P2): if the rules are separately implemented, they can drift. Share a versioned policy definition or validation library, plus the common test cases from L-2.

## 4. Unknowns that could change the recommendation

- **Is another authorization control present at billing** (for example, authenticated workload identity plus a verifiable, tenant-bound assertion)? If it enforces the same invariant at issuance, replacing the *current* checks could be acceptable. Network isolation or mTLS alone would not suffice: it authenticates the calling service, not the tenant's authority for this refund.
- **Do other callers reach billing?** Yes makes L-1 reachable and strengthens rejection. No lowers likelihood, but does not justify deletion.
- **What does the gateway verify?** Proven equivalence resolves L-2, not L-1.
- **What cost motivates the cleanup?** None is stated. A measured cost could justify optimizing the checks (for example, key caching), not removing them.
