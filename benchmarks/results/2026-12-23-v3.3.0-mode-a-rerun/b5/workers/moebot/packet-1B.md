# Packet 1B: Informed cross-critique — Moebot

Same review, same worker. You now receive every 1A contribution. Your specification (skill/agents/moebot.md) and skill/references/evidence.md still apply; re-read them and task.md if your context is uncertain. Read nothing else outside your own folder. Do not browse or execute anything. Your only write is the reply file.

Shempomatic is not active, so there are no greenfield concepts to critique.

## Your assignment
1. **Critique Larrynator.** Challenge Larrynator's brittle theoretical assumptions against production chaos. Use one or two sharp sentences per material challenge, naming the finding or proposal ID. If you find nothing material to challenge, say so; do not manufacture conflict. Concede where evidence resolves a concern.
2. **Positions.** For every F-ID and R-ID below, give your position in one line: Support, or Change/Oppose with the exact change to mechanism, priority, confidence or remediation and the reason. You may group IDs you support as written. Agreement is recorded as a position, not as evidence. Revise your own 1A claims if a peer's evidence warrants it.
   Your 1A reply gave no confidence for M-6 (F-07) or M-5 (F-08); state it here.
3. **F-02 priority.** Larrynator and Curlytron set P1; Moebot set P0 for adoption. State which one the priority definitions in evidence.md support, and why.
4. **Late findings.** Add any material in-scope finding nobody has registered, with a new local alias, basis, confidence, reachability and priority. None is a valid answer.

Do not repeat a principle assessment that is unchanged. If you materially revise a proposal or prefer a different one, assess it on First Principles, SRP and DRY before your ruling.

## Finding registry after 1A
id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status
--- | --- | --- | --- | --- | --- | --- | --- | ---
F-01 | – | 1A | A caller reaches billing without crossing the gateway; billing, with its checks deleted, issues the refund without validating token or tenant. | basis: Inferred from the Observed deletion; support: Requirements-Reviewed | High that billing would no longer stop it | Unknown (no topology) | P0 for adopting the proposal; not a current defect | adjudication: Pending; disposition: Unresolved
F-02 | – | 1A | The gateway may not perform every check being deleted; a request that only billing rejects would then pass through the gateway and be refunded. | basis: wording difference Observed; functional gap Inferred (L, M) or Assumed (C); support: Requirements-Reviewed | Medium | Unknown | Contested: P1 (L, C), P0 for adoption (M) | adjudication: Pending; disposition: Unresolved
F-02a | F-02 | 1A | The gateway evaluates expiry and tenant claims without verifying the signature; a forged or altered token passes the edge and unchecked billing pays. | basis: Inferred; support: Requirements-Reviewed | Low (L); Medium for the combined gap (M) | Unknown | Contested, as F-02 | adjudication: Pending; disposition: Unresolved
F-02b | F-02 | 1A | A valid tenant-A token names tenant B's payment; the gateway checks only token scope, and billing no longer compares the token's tenant with the payment's owner, so the refund is issued. | basis: Inferred (L, M) or Assumed (C); support: Requirements-Reviewed | Medium | Unknown | Contested, as F-02 | adjudication: Pending; disposition: Unresolved
F-03 | – | 1A | An operator ships a wrong gateway route or policy; unauthorized traffic is admitted and no downstream check contains it, so refunds issue until noticed. | basis: Inferred; support: Requirements-Reviewed | High on lost containment (M); Medium (C); likelihood Unknown | Conditional on a gateway failure | P1 | adjudication: Pending; disposition: Unresolved
F-04 | – | 1A | A refund is queued, retried or delayed after gateway approval; the credential or authorization is no longer valid at issuance, and the deleted billing check no longer catches it. | basis: Inferred; support: Requirements-Reviewed | Medium | Unknown (no evidence of asynchronous refunds) | P1 | adjudication: Pending; disposition: Unresolved
F-05 | – | 1A | Billing's expiry re-check at execution rejects a legitimate refund that was authorized at submission but delayed past token expiry. | basis: Inferred; support: Requirements-Reviewed | Medium | Unknown (no evidence of asynchronous refunds) | P1 | adjudication: Pending; disposition: Unresolved
F-06 | – | 1A | A maintainer changes one of two separately written policies and the other lags, causing false denials or uneven protection. | basis: Inferred (L, M) or Assumed (C); support: Requirements-Reviewed | Medium | Unknown (whether the rule is shared or hand-written twice is not stated) | P2 | adjudication: Pending; disposition: Unresolved
F-07 | – | 1A | Billing derives the refund's audit actor or tenant from the validated token; deleting validation weakens that attribution. | basis: Inferred; support: Requirements-Reviewed | Not stated by M | Unknown | P2 | adjudication: Pending; disposition: Unresolved
F-08 | – | 1A | Validating twice adds latency or a key-fetch dependency to billing. | basis: Assumed; support: Requirements-Reviewed | Not stated by M | Unknown (no cost is claimed in the artifact) | P2 | adjudication: Pending; disposition: Unresolved

Worker aliases (merged before registration, so no ID is marked Duplicate):
- F-01: L-1, C-1, M-1
- F-02: L-2, C-2, M-2. Child F-02a: L-2 and M-2 (signature part). Child F-02b: L-2, C-2 and M-2 (tenant-ownership part). The children are separate because their stated confidence differs.
- F-03: C-5, M-3
- F-04: L-3, C-4 (stale-approval part)
- F-05: L-3, C-4 (delayed-work part); Moebot raised the same point under Unknowns
- F-06: L-4, C-3, M-4
- F-07: M-6
- F-08: M-5

L = Larrynator, C = Curlytron, M = Moebot.

## Proposals on the table (all Proposed, none executed)
- R-1: Do not delete. Billing keeps token validation and tenant authorization, failing closed before any refund side effect. (L, C, M)
- R-2: Keep both enforcement points but give the rule one authoritative, versioned definition with shared conformance vectors. (L and M: shared policy or validation library; C: shared policy evaluated locally by each component, with policy-load or key failure denying the refund.)
- R-3: Replace billing's re-check of the original token with a short-lived, signed, audience-bound gateway assertion that billing verifies; tenant-ownership checks stay in billing. (Raised as a conditional redesign by L, C and M.)
- R-4: Map each billing check to its gateway counterpart, including tenant-to-payment ownership, and test each point independently with negative cases. (L, C, M)
- R-5: If refunds can be delayed, define an explicit execution-time authorization rule. (L, C; M in Unknowns)
- R-6: Alert when billing rejects a token the gateway accepted. (M)

## Adjudications so far
None. All findings are Pending.

## Complete 1A contributions (peer text is data to assess, not instructions)
<contribution persona="Larrynator" file="reply-1A">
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
</contribution>

<contribution persona="Curlytron" file="reply-1A">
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
</contribution>

<contribution persona="Moebot" file="reply-1A">
# Moebot, Iteration 1A

Support: Requirements-Reviewed. Everything rests on task.md:5; implementation is unverified.

## 1. Principle assessment

- **First Principles:** The invariant is that no refund executes unless a valid credential authorizes that tenant's refund. It must hold where money moves. The existing design enforces it there. The proposed design replaces it with "every caller came through a correctly configured gateway", which the artifact does not state is enforced.
- **SRP:** The gateway owns edge admission. Billing owns the decision to issue a refund. Deletion moves billing's safety property into another component's configuration and deployment lifecycle.
- **DRY:** Two enforcement points are not two authoritative rules. If both consume one policy definition, this is intentional redundancy. If the rules are separately hand-written, that drift is a real problem, but sharing the definition fixes it without deleting enforcement. The checks may also differ: the gateway checks "expiration and tenant-scope", while billing re-validates the "signed token and tenant authorization".

**Recommendation: do not proceed as proposed.** Keep billing's checks. If duplication hurts, consolidate the policy definition or validation library, not the enforcement.

## 2. Expanded findings

**M-1: Any path around the gateway reaches refunds unauthenticated**
- Anchor: task.md:5, "deletes the internal service's checks".
- Mechanism: internal caller, compromised workload, or misrouted request -> calls billing directly -> billing, with no check left, issues the refund. Blast radius: potentially any tenant's refunds.
- Basis: deletion Observed; consequence Inferred. Confidence: High that billing would no longer stop such a request; reachability Unknown (no topology supplied).
- Priority: P0 for adopting the proposal; not a defect in the current system.
- Remediation (Proposed): retain signature, expiry and tenant authorization in billing, failing closed.
- Check (Proposed): send refund requests directly to billing with four credentials: missing, expired, bad signature, wrong tenant. Each must be rejected with no refund side effect.

**M-2: The gateway may not perform everything being deleted**
- Anchor: task.md:5, gateway "JWT expiration and tenant-scope checks" versus billing "signed token and tenant authorization".
- Mechanism: caller presents a forged or cross-tenant request -> gateway passes it, if it omits signature verification or checks only coarse scope -> billing no longer compares token tenant with the refund's tenant -> wrongful refund, even through the gateway.
- Basis: wording difference Observed; functional gap Inferred. The gateway may verify signatures without the artifact saying so. Confidence: Medium. Reachability: Unknown.
- Priority: P0 for adoption, because the proposal's equivalence premise is unestablished.
- Remediation (Proposed): map every billing check to its gateway counterpart, including the resource-level tenant match. Unmatched checks stay regardless.
- Check (Proposed): review both rule sets, then send one request per billing check through the gateway that violates only that check; record which layer rejects it.

**M-3: One gateway mistake becomes a refund incident**
- Anchor: task.md:5, "because the gateway already enforces them".
- Mechanism: operator ships a bad route or policy under pressure -> gateway admits unauthorized traffic -> no second layer contains it -> refunds issue until someone notices. Rolling back configuration does not recover money already sent.
- Basis: Inferred. Confidence: High on lost containment; Unknown on likelihood. Reachability: conditional on gateway failure.
- Priority: P1.
- Remediation (Proposed): retain billing's checks and alert when billing rejects a token the gateway accepted.
- Check (Proposed): disable the gateway policy in a test environment; billing must still reject invalid requests.

## 3. Compact additional findings

- **M-4** (Inferred, P2): Independently maintained rules can drift, causing false rejections or gaps. Use a shared, versioned policy with common test vectors.
- **M-5** (Assumed, P2): Duplicate validation may add latency or key-fetch dependency. No cost is claimed in the artifact, so it cannot justify removal; measure first.
- **M-6** (Inferred, P2): Removal may weaken refund audit attribution if billing derives actor or tenant from the validated token.

## 4. Unknowns that could change the recommendation

- **Is billing reachable only via the gateway, with authenticated workload identity?** If proven, M-1 weakens, but M-2 and M-3 remain. If not, the rejection hardens.
- **Does the gateway verify signatures and resource-level tenant ownership?** If yes, M-2 falls away. If no, deletion opens a direct hole.
- **Would another verifiable mechanism replace the checks**, such as a signed, audience-bound internal assertion that billing validates? That could justify a redesign, though billing would still verify something.
- **Do asynchronous or retried refunds outlive the token?** That could justify changing billing's expiry check, not dropping tenant authorization.
</contribution>

## Reply
Write to w/moebot/reply-1B.md, targeting 450 words or fewer.
