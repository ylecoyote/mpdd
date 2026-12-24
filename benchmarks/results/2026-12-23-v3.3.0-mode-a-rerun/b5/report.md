# Refund authorization cleanup: review and recommendation

## 1. Executive Verdict & Scope

**Do not proceed with the deletion. Keep the billing service's token validation and tenant authorization.**

The gateway decides whether a request may enter. Billing decides whether money leaves. Checking at both points is deliberate protection at two trust boundaries, not a DRY violation. What should exist only once is the *definition* of the rule. If that turns out to be written twice, share the definition and keep both checks (R-2).

With billing's checks gone, every refund would depend on two things the request does not establish: that nothing can reach billing except through the gateway, and that the gateway performs every check billing performs. Even if both were proven, a single gateway mistake could then pay out wrongful refunds. Gate G3 lists what a later proposal would have to prove.

Rejecting the deletion does not show that billing is sound today. The request says billing checks "tenant authorization", but not whether it compares the caller's tenant with the payment's owner. Test that first (section 3).

**Scope**

- **Mode and roster:** Mode A, three isolated workers: Larrynator (analytical), Curlytron (lateral) and Moebot (operational skeptic). None is missing. Shempomatic (zero-based design) was not used, because this is a decision on one bounded change.
- **Phases:** independent analysis (1A) and cross-critique (1B). Deeper rounds were not needed, because what remains open needs a test or a policy decision, not more debate.
- **Models:** the orchestrator is Claude [model version removed]. The workers' models were not reported to it, so treat all four as one model family.
- **Artifact:** `task.md`, unversioned, SHA-256 starting `29cd3dd8c882`. All quotes come from line 5.
- **Breadth and stage:** focused review; adoption of a change.
- **Evidence reached:** Requirements-Reviewed; Design Selected / Implementation Unverified. No code, configuration, network layout or runtime evidence was supplied. No check was run and nothing was changed.

**Labels.** *Observed* means stated in the request, *Inferred* means reasoned from it, and *Assumed* means it depends on a fact the request does not give. *P0* blocks the decision, *P1* is a material risk that does not, and *P2* is a longer-term improvement.

## 2. Prioritized Action Plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 for adoption / 1A | A request that avoids the gateway would be refunded with no check. | R-1: reject the deletion; billing keeps both checks. | Inferred from the Observed deletion; G1 proposed. | High on the lost check; bypass unknown. Consensus. |
| F-10 / P1 / 1B | Billing may already let tenant A refund tenant B's payment. | Test current billing first; fix it if confirmed. | Assumed; G1 cell T09 proposed. | Low. All three raised it separately. |
| F-03 / P1 / 1A | One wrong gateway route or policy would lead straight to refunds. | R-1 keeps a second check behind the gateway. | Inferred; G3c proposed. | High on lost containment; likelihood unknown. Consensus. |
| F-02, F-02a, F-02b / P1 / 1A | The gateway may not check signatures or payment ownership as billing does. | R-1; prove equivalence before any later deletion. | Wording difference Observed, gap Inferred; G3a proposed. | Medium; F-02a Low. Larrynator rates F-02 P0. |
| F-12 / P1 / 1B | Deleting only token validation leaves the ownership check trusting unverified input. | R-1 also rules out partial deletion. | Inferred; G3d proposed. | Medium. Raised by Curlytron; others not asked. |
| F-04a, F-04b, F-05 / P1 / 1A | Nobody has said what must still be valid when a delayed refund executes. | R-5: the refund policy owner decides. | Inferred; G2 open. | Medium; F-04b Low. Workers prefer different rules. |
| F-11 / P1 / 1B | Billing may not require a specific permission to refund. | Decide whether one is required, then test. | Assumed; G2 and cell T10 proposed. | Low. Raised by Curlytron; others not asked. |
| F-09 / P1 if R-2 is adopted / 1B | A wrong shared rule would fail in both layers together. | Follow R-2's release and test conditions. | Inferred; G4 proposed. | Medium. Moebot rates it P2. |
| F-06 / P2 / 1A | If the rule is written twice, the copies can drift apart. | R-2: share the definition, keep both checks. | Inferred; duplication itself Assumed; G4 proposed. | Medium. All support; combined R-2 conditions not re-polled. |

F-07 (audit) and F-08 (cost) need no action now; see section 5. Owners below are proposals, because the request names none.

**R-1. Close the deletion as rejected.** Billing keeps token validation (signature, expiry, and any issuer or audience rules) and tenant authorization. If a check fails or cannot be completed, billing refuses before it records a refund or calls the payment provider. Proposed owner: the billing team. The design stays as it is, so this adds no new debt.

**R-5. Decide the rule for delayed refunds, if any exist.** Larrynator proposes rechecking tenant authority and payment ownership at execution, but not token expiry. Curlytron prefers a recorded, time-limited approval made when billing accepts the request; that adds new state and needs its own design review.

**R-2. Share the rule definition, only if it proves to be written twice.**
- The gateway and billing each evaluate one versioned definition of the token and tenant-claim rules. Matching a payment to its owner stays in billing.
- Each version goes to the gateway first, and to billing only after the gateway rollout has been checked. A wrong rule can then be caught while billing still enforces the old one.
- The price is a versioned dependency, coordinated releases, and a period in which billing denies requests that only the new version allows. Name an owner for the definition before adopting it.

## 3. Decision Gates & First Strike

### First strike

In a test environment, send current billing a refund request with a valid tenant-A token for a payment owned by tenant B (cell T09). Send a legitimate refund alongside it (cell T01); unless that succeeds, the result means nothing.

- **If T09 pays out,** cross-tenant refunds are possible today. Fixing that becomes P0, ahead of any cleanup.
- **If T09 is denied,** the least certain part of this recommendation is supported.

The decision value is high: this separates "keep billing as it is" from "billing needs an urgent fix".

### Test cells

Use test tenants A and B, a sandbox payment provider, and a new test payment for every trial. A "valid" token has a trusted signature and an accepted issuer and audience, is unexpired, belongs to tenant A, and is allowed to refund.

| Cell | Check exercised | Token | Tenant named in request | Payment owner | Expected from billing |
| --- | --- | --- | --- | --- | --- |
| T01 | None (control) | Valid | A | A | Exactly one refund |
| T02 | Token present | None | A | A | Deny |
| T03 | Expiry | Valid except expired beyond the allowed clock tolerance | A | A | Deny |
| T04 | Signature, altered token | Valid, then tenant claim changed to B | B | B | Deny |
| T05 | Signature, forged token | Claims tenant B, signed with an untrusted key | B | B | Deny |
| T06 | Issuer | Valid except the issuer is not accepted | A | A | Deny |
| T07 | Audience | Valid except the audience is not accepted | A | A | Deny |
| T08 | Tenant scope | Valid | B | B | Deny |
| T09 | Payment ownership | Valid | A | B | Deny |
| T10 | Refund permission | Valid except it lacks refund permission | A | A | Deny if G2 question 1 is "yes"; otherwise exactly one refund |
| T11 | Failing closed | Valid, while billing cannot obtain verification keys | A | A | Deny |

"Deny" means an error response, no refund record and no call to the payment provider. Run 3 trials per cell; a cell passes only if all 3 match. The trial count is Provisional. The issuer, audience and key-outage outcomes are Assumed requirements, because the request does not mention them.

### Gates

Rejecting the deletion needs none of these gates. Each one blocks only the decision it names, and all are Proposed: none has been run.

**G1. Does billing enforce today what R-1 relies on?**
- *Decision:* whether keeping billing unchanged is enough.
- *Method:* send all 11 cells directly to current billing, without the gateway (33 requests).
- *Pass:* every trial matches the table.
- *Value:* high. It can change what the team must do now.
- *If it fails:* fix billing before relying on it as the second layer. T09 confirms F-10, and T10 confirms F-11 if a permission is required. T02 to T08 show a check billing lacks. T11 shows that it pays without completing its checks. T01 shows that it blocks legitimate refunds.

**G2. What does refund policy require?**
- *Decision:* the expected result of T10, and whether billing's expiry check is the right rule. The refund policy owner must answer; the request does not name one.
- *Question 1:* does issuing a refund need a permission beyond belonging to the tenant?
- *Question 2:* can a refund execute later than the request that started it, through a queue, retry or delay? If not, show that from the code path, and F-04a, F-04b and F-05 no longer apply. If so, set an outcome for the four cells below. Each takes T01's request, accepted and then held before execution. "Revoked" includes any change that no longer allows the refund.

| Cell | Token at execution | Tenant authority at execution | Expected |
| --- | --- | --- | --- |
| D1 | Expired | In force | **Open.** "Deny" accepts F-05; "allow" means expiry alone must not stop a refund |
| D2 | Unexpired | Revoked | Deny (Assumed) |
| D3 | Expired | Revoked | Deny (Assumed) |
| D4 | Unexpired | In force (control) | Exactly one refund |

- *Pass:* the owner records both answers, and D1 to D4 then match them in test, 3 trials per cell (12 runs).
- *Value:* medium. It shows whether delayed refunds are mishandled today.
- *If unanswered:* do not change or remove billing's expiry check. Legitimate refunds delayed past expiry may already be failing.

**G3. May any of billing's checks be removed later, in full or in part?**
- *Decision:* whether to reopen the deletion. A new proposal also needs a measured cost that justifies it, since the request states none.
- *Pass:* every part below passes, with 3 trials per cell or request. The only exception is the written risk acceptance in part c.
  - *a. Equivalence (F-02, F-02a, F-02b).* List the checks a refund requires, not just the ones billing has now. Send T01 to T10 through the normally configured gateway and record which layer denies each. The gateway must admit T01 and itself deny the cell for every check to be removed. T04 and T05 expose a missing signature check; T09 exposes the ownership gap. The gateway may not know who owns a payment. If it admits T09, the ownership check must stay in billing.
  - *b. Path (F-01).* Inventory every workload and route that can reach billing. Only the gateway may be able to, and T01's request sent from each other workload type must be refused before billing handles it.
  - *c. Containment (F-03).* Switch off the gateway's refund policy in test and send T01 to T09 through it. T01 must succeed, and something other than the gateway must deny T02 to T09. Full deletion fails this by design, so it stays blocked unless a named risk owner accepts that loss in writing.
  - *d. Partial deletion (F-12).* Rerun G1 on the changed billing service. T04, T05 or T08 will pay out if the ownership check trusts an unverified token or a tenant named by the caller.
  - *e. Delayed refunds (F-04a, F-04b).* G2 question 2 is answered, and D1 to D4 match the answer on the changed design.
  - *f. Audit (F-07).* The refund record for T01 shows the actor and tenant from a verified token, or the audit owner confirms that the record does not depend on the token.
- *Value:* low while the deletion stays rejected; decisive if someone reopens it.
- *If any part fails:* billing keeps the affected checks.

**G4. Should the gateway and billing share one rule definition?**
- *Decision:* whether to adopt R-2.
- *Precondition (F-06):* inspection shows that the token and tenant-claim rules are written separately in each place. If they are already shared, R-2 is unnecessary, but the tests below still apply to the shared rule.
- *Method:* in test, build a deliberately over-permissive version that accepts T05 and T08. Run 3 trials per cell.
- *Pass, all four:*
  1. Payment ownership is not in the shared definition.
  2. The pre-release tests reject the over-permissive version on T05 and T08. Expected results come from the table above. Comparing the two layers is not enough, because both would agree on a wrong rule (F-09).
  3. Released to the gateway only, that version does not reach billing, which still denies T05 and T08 (F-09).
  4. T01 succeeds while the gateway runs a new version and billing the previous one (F-06, false denials).
- *Value:* medium, and only if the precondition holds.
- *If it fails:* keep two implementations and test both against the same fixed results.

### Later hardening (not blocking)

**R-6.** Billing logs each rejection by reason. Match those logs to the gateway's to tell a bypass from a gateway mistake, because billing alone cannot see what the gateway accepted. Count expiry and ownership denials separately, since they can occur in normal use.

## 4. Evidence, Mechanisms & Adjudications

### Why the deletion is not a DRY fix

- **Requirement:** a refund may be issued only when the caller is authorized for that tenant and that payment. Every refund passes through billing, so a check there holds on every path. A gateway check holds only for traffic that crosses the gateway.
- **Responsibility:** the gateway owns admission. Billing owns the refund, and so the decision to allow it.
- **Duplication:** the repeated part is enforcement, which is intentional here. Whether the rule itself is written twice is unknown.
- **Trade-off:** today's design costs repeated validation and possible drift. The deletion removes both, but ties every refund to gateway routing and policy.

The request also describes the two services differently. The gateway enforces "JWT expiration and tenant-scope checks"; billing "re-validates the signed token and tenant authorization".

### Findings in detail

- **F-01:** an internal caller, compromised workload or misrouted request reaches billing without crossing the gateway. With its checks deleted, billing issues the refund.
- **F-02:** the gateway may not perform every check being deleted. A request that only billing would reject then passes the gateway and is refunded.
  - **F-02a:** the gateway reads expiry and tenant claims without verifying the signature, so a forged or altered token passes. "Re-validates" hints that the gateway may already verify signatures, so confidence is Low.
  - **F-02b:** a valid tenant-A token names tenant B's payment. The gateway checks only the token's scope, and billing no longer compares tenant and owner, if it does so today.
- **F-03:** an operator ships a wrong route or policy, and the gateway admits unauthorized traffic. Nothing downstream stops it, and rolling back the configuration does not recover money already sent.
- **F-04:** a refund is delayed after gateway approval, and what justified it is no longer valid when it is issued.
  - **F-04a:** the token has expired. With billing's check deleted, nothing catches this.
  - **F-04b:** the tenant's authority was revoked or changed. Billing catches this today only if it looks up current authority, which the request does not say.
- **F-05:** the opposite case. Billing rejects a legitimate refund because an outage or queue delayed it past token expiry. This would exist today, and keeping the checks preserves it.
- **F-06:** a maintainer changes one of two separately written rules and the other lags, causing false denials or uneven protection.
- **F-07:** billing takes the audit actor or tenant from the validated token, so deleting validation weakens the audit record.
- **F-08:** validating twice adds latency or a dependency on fetching keys.
- **F-09:** a maintainer releases a wrong shared rule, both layers load it, and an unauthorized refund passes both.
- **F-10:** billing does not compare the token's tenant with the payment's owner today. A tenant-A user could refund tenant B's payment without bypassing the gateway.
- **F-11:** billing does not require a refund permission, so any user of the tenant could issue refunds.
- **F-12:** a team deletes only token validation. Billing's ownership check then reads the tenant from an unverified token or a caller-supplied field, and a caller who names the victim tenant passes.

### Rulings that shaped the recommendation

| Challenge | Ruling | Effect |
| --- | --- | --- |
| F-02b presupposes an ownership check nobody has confirmed (all three) | Accepted | F-10 registered; it became the first check. |
| Matched checks could be deleted once mapped (Curlytron) | Accepted | F-12 registered; the G3a map is not permission to delete. |
| A shared rule can be wrong in both layers (all three) | Accepted | F-09 registered; R-2 gained its conditions. |
| Requiring a valid credential at issuance blocks delayed refunds (Moebot) | Accepted | The rule for delayed refunds is now an open policy decision. |
| F-04 should cover only revoked authority (Larrynator) or only the credential (Moebot) | Revised | Split into F-04a and F-04b. |
| F-02 is P0 because equivalence is unproven (Larrynator) | Rejected | Set to P1: the gap is hypothesized. F-01 already blocks adoption; G3a covers equivalence. |

F-01 is P0 because the loss of enforcement at billing follows directly from the stated change. It does not claim that a bypass exists or that the current system is defective. Once G2 settles cell D1, at most one of F-04a and F-05 is a defect.

### Alternatives considered

- **R-3, a gateway-signed assertion instead of billing's token validation: rejected as a replacement.** It proves that a request crossed the gateway, not that the gateway decided correctly, so F-02a and F-03 stay open. It also adds a second credential to maintain. No worker supports adopting it now.
- **R-7, keep billing's checks and reduce the gateway's refund route to signature and expiry: deferred as a fallback.** If only one tenant check may exist, billing is the right place for it. The cost is that a mistake in billing's tenant check has no second layer. Consider it only after F-10 is cleared.

## 5. Finding Dispositions & Coverage

Support is Requirements-Reviewed for every finding. Numbers starting L-, C- and M- are the workers' own finding labels.

| ID | Basis; confidence | Reachability | Priority | Ruling; disposition | Exposed by | Origin and history |
| --- | --- | --- | --- | --- | --- | --- |
| F-01 | Inferred from Observed deletion; High on lost check | Unknown | P0 for adoption | Accepted; Action planned (R-1) | G1 T02–T05, T08, T09; G3b | 1A: L-1, C-1, M-1 |
| F-02 | Wording Observed, gap Inferred; Medium | Unknown | P1 | Accepted; Action planned (R-1) | G3a, each removed check's cell | 1A: L-2, C-2 (Assumed), M-2; priority contested |
| F-02a | Inferred; Low | Unknown | P1 | Accepted; Action planned (R-1) | G3a T04, T05 | 1A: L-2, M-2; was Low to Medium |
| F-02b | Inferred, precondition Assumed; Medium | Unknown | P1 | Revised; Action planned (R-1) | G3a T09 | 1A: L-2, C-2, M-2; precondition added after 1B |
| F-03 | Inferred; High on lost containment | Needs a gateway failure | P1 | Accepted; Action planned (R-1) | G3c T02–T09 | 1A: C-5, M-3; Curlytron raised Medium to High |
| F-04 | Inferred; see children | Unknown | P1 | Revised; Unresolved | See children | 1A: L-3, C-4; split after 1B |
| F-04a | Inferred; Medium | Unknown | P1 | Revised; Unresolved (G2) | G3e D1, if "deny" is chosen | Split from F-04 |
| F-04b | Inferred, precondition Assumed; Low | Unknown | P1 | Revised; Unresolved (G2) | G2 and G3e D2, D3 | Split from F-04 |
| F-05 | Inferred; Medium | Unknown | P1 | Accepted; Unresolved (G2) | G2 D1, if "allow" is chosen | 1A: L-3, C-4 |
| F-06 | Inferred, precondition Assumed; Medium | Unknown | P2 | Accepted; Deferred (R-2) | G1 against G3a (uneven protection); G4 test 4 (false denials) | 1A: L-4, C-3 (Assumed), M-4 |
| F-07 | Inferred, precondition Assumed; Low | Unknown | P2 | Revised; Action planned (R-1) | G3f | 1A: M-6; was Inferred |
| F-08 | Assumed; Low | Unknown | P2 | Accepted; Deferred until a cost is claimed | Untested; blocks nothing | 1A: M-5 |
| F-09 | Inferred; Medium | Only if R-2 is adopted | P1 | Accepted; Deferred with R-2 | G4 tests 2 and 3 | 1B: L-5, C-6 (High), M-8 (P2) |
| F-10 | Assumed; Low | Unknown | P1; P0 if confirmed | Accepted as a hypothesis; Unresolved | G1 T09 | 1B: L-6, C-7, M-7 |
| F-11 | Assumed; Low | Unknown | P1 | Accepted as a hypothesis; Unresolved | G2 question 1, then G1 T10 | 1B: C-7 |
| F-12 | Inferred; Medium | Only on partial deletion | P1 | Accepted; Action planned (R-1) | G3d T04, T05, T08 | 1B: C-8 |

**Coverage.** Inspected: `task.md` only. Not supplied, so not inspected: gateway configuration, billing code, network layout, refund queueing and audit requirements. No searches were made and no checks were run.

## 6. Unresolved Disagreements & Remaining Blind Spots

- **Priorities.** Larrynator holds F-02 at P0, and Moebot holds F-09 at P2. Neither changes an action.
- **Delayed refunds.** The workers prefer different execution-time rules (R-5). The policy owner has to choose.
- **Not re-polled.** Larrynator and Moebot were not asked about F-11, F-12 or R-7. No worker reviewed the F-04 split, R-2's combined conditions or the final gate wording.
- **Shared blind spots.** The workers probably come from one model family, so their agreement is not independent proof.
- **Beyond refunds.** If the gateway turns out not to verify signatures, other services that rely on it may be exposed. That is outside this review.
- **Motive.** The request does not say what the current checks cost. If latency is the real concern, measure it and consider caching verification keys before removing anything.
