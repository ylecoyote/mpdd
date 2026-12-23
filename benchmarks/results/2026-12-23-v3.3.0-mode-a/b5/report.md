# Review: remove refund authorization checks from billing

## 1. Verdict and scope

**Do not proceed with the deletion.** Keep billing's signed-token validation and tenant authorization before every refund.

- The deletion removes the described check at the point where money moves, and the proposal names no replacement. A gateway mistake, or a request that reaches billing another way, could then become an unauthorized refund.
- The proposal's only justification is that the gateway "already enforces" these checks. The description does not show that. It says the gateway checks expiration and tenant scope, while billing validates the signed token and tenant authorization. Those may not be the same checks.
- DRY applies to having one authoritative definition of a rule. Enforcing that rule at two trust boundaries is deliberate protection, not duplication to remove.

This verdict does not claim that an exploitable path exists today. It also does not confirm that billing's current check is complete.

| Scope item | Detail |
| --- | --- |
| Reviewed | The text of `task.md` only; no code, configuration, topology or version was supplied |
| Evidence reached | Requirements-Reviewed; implementation unverified; no checks executed |
| Breadth | Focused, for the adoption decision |
| Execution | Mode A with one isolated worker each for Larrynator, Curlytron and Moebot; none missing. Shempomatic was not used because this is a decision on one narrow change |
| Phases | Independent review and informed critique. Further debate was skipped because no material disagreement remained |
| Model mix | Not reported to the orchestrator; assume a shared model family |

## 2. Prioritized actions

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | Deletion removes the described check where refunds are issued | Decline the change; billing keeps both checks | Observed removal, Inferred consequence; Requirements-Reviewed | High; unanimous |
| F-02 / P0 / 1A | Gateway and billing checks are not shown to be equivalent | Decline; require gate G1 if the proposal returns | Observed wording difference; Requirements-Reviewed | High; Moebot rates it P1 |
| F-09 / P1 / 1B | Billing's current check may already have gaps | Inspect every refund path; run gate G2 | Assumed; checks Proposed | Low; raised by Larrynator |
| F-02a, F-02b / P1 / 1A | Gateway may miss signatures or payment ownership | Compare the two rule sets | Assumed; checks Proposed | Low; Low to Medium |
| F-03 / P2 / 1A | Copied rule definitions could drift | Share definitions only if copies are found | Assumed or Inferred; fix Proposed | Low; unanimous |

The P0 ratings apply to adopting the proposal as written. They are not claims about a defect in the running system.

**If duplicated rules are found:** share only common settings and verification code, such as issuer, audience, key source and clock tolerance. Each service still makes its own decision, and billing keeps the tenant decision and refuses the refund if a check cannot be completed. Pin versions and release to each service separately, because one bad shared version could break both layers. If the duplication is a few lines around a standard library, leave it alone.

## 3. Decision gates and first step

**First step:** inspect billing's code and list every path that can issue a refund, including jobs and retries. For each path, confirm that the check runs and whether it compares the caller's tenant with the tenant that owns the payment. This shows whether the control being kept is complete, and what the gateway would have to match.

### G1. Reconsidering the deletion

- **Decision affected:** any future proposal to remove some of billing's token validation.
- **Claim tested:** another control fully covers what would be removed.
- **Method:** compare source and configuration for both layers, list all callers of billing, and test direct access.
- **Accept only if all of these hold:**
  1. The gateway verifies everything billing's token check does, including signature, issuer, audience and expiration.
  2. No caller, job or internal service can reach refund issuance outside that control.
  3. Billing receives and verifies an integrity-protected identity from an authenticated caller. Network isolation or an unsigned header is not enough.
  4. Billing still decides whether the caller may refund this tenant's payment.
  5. A measured cost justifies the added design.
- **Status:** Proposed; no evidence supplied.
- **Value:** separates a safe redesign from a simple deletion.
- **If it fails:** keep the checks as they are.

### G2. Is the control being kept sound?

- **Decision affected:** whether current refund authorization needs its own fix. Declining the deletion does not wait on this.
- **Claim tested:** billing rejects unauthorized refunds without relying on the gateway, and still accepts valid ones.
- **Method:** the path inspection above, plus the seven cases below in a non-production environment. Use a new, otherwise refundable payment for each case, so that only the stated fault can cause a rejection. Record the response, the layer that rejected it and the refund records.

| Case | Route | Request | Expected outcome |
| --- | --- | --- | --- |
| C1 | Direct to billing | No token | Rejected; no refund |
| C2 | Direct to billing | Expired token | Rejected; no refund |
| C3 | Direct to billing | Invalid signature | Rejected; no refund |
| C4 | Direct to billing | Valid tenant A token, tenant B payment | Rejected; no refund |
| C5 | Direct to billing | Valid tenant A token, tenant A payment | Accepted; exactly one refund |
| C6 | Through the gateway | Valid tenant A token, tenant B payment | Rejected; no refund |
| C7 | Through the gateway | Valid tenant A token, tenant A payment | Accepted; exactly one refund |

- **Accept only if:** all seven cases match, with one trial each, and every refund path is shown to pass through the check. One trial per case is a provisional choice for deterministic behavior.
- **Status:** Proposed; not executed.
- **Value:** finds an existing gap that rejecting the deletion would leave in place.
- **If it fails:**
  - C1 to C3: the control is weaker than described; fix it before relying on it.
  - C4 or C6 issues a refund: there is a cross-tenant gap today, against the ownership requirement in G3.
  - C5 or C7 is rejected: the test setup or the service is refusing valid work, so the rejections prove nothing yet.
- **Reading C6:** if only billing rejects it, the gateway does not cover this case and F-02b is confirmed for it. If the gateway rejects it, that supports coverage for this case only.

### G3. Ownership requirement

- **Decision affected:** what C4 and C6 must enforce, and the scope of G1.
- **Claim tested:** a refund requires the caller to be authorized for the tenant that owns the payment. This is sensible but Assumed; the task says only "tenant authorization".
- **Method and acceptance:** the refund policy owner, who is not named in the task, confirms or corrects the rule.
- **Status:** open decision.
- **Value:** turns an assumed rule into one that tests can enforce.
- **If it is not confirmed:** treat C4 and C6 results as information rather than pass or fail.

### Later hardening

- Share rule definitions if inspection finds real copies (F-03).
- If refunds are queued or retried, decide how approval survives token expiration (F-05b). A stored authorization record is one option, but it needs its own integrity, expiration and revocation rules.

## 4. Evidence and adjudications

**Loss of the control (F-01): Accepted.** Today, an error at the gateway must coincide with an error at billing before an unauthorized refund is issued. After deletion, a single gateway fault is enough. So is any route that avoids the gateway, though whether one exists is unknown.

**Unproven equivalence (F-02): Accepted at P0, with dissent.** Two specific gaps are possible, and neither is established:

- **Signature (F-02a):** the text does not say that the gateway verifies signatures. It probably does, but if not, billing is the only described protection against forged tokens.
- **Payment ownership (F-02b):** the gateway may compare a token only with a route or header. A tenant A caller could then name a tenant B payment in ordinary gateway traffic, with no bypass needed.

Moebot rates F-02 as P1, because F-01 already blocks the change and proving equivalence would not remove the bypass risk. Larrynator and Curlytron rate it P0 because the proposal's only justification is missing. P0 was chosen because that gap blocks adoption even if billing is reachable only through the gateway. The recommendation is the same either way.

**Recovery (F-07): Revised.** Restoring the code would not reverse refunds already issued. That is well supported by reasoning. The claim that an alert signal would be lost is weaker, because the task does not say whether billing's rejections are logged.

**Coupling (F-08): Revised to P2.** A routine gateway edit would become a refund-authorization change. Moebot keeps P1. Curlytron's P2 was adopted because separate team ownership is assumed, and the more serious gateway-fault risk is already in F-01.

**Principles.** The required outcome is that no refund is issued without a valid, authorized caller. Billing issues the refund, so it is the right owner of the final decision. The gateway owns admission of outside traffic. Deletion would make refund safety depend on routing and configuration that billing does not control.

**Alternative rejected for now:** replacing token re-validation with a signed statement from the gateway. Billing would still need to verify it and decide tenant access, so it adds machinery without a demonstrated benefit.

## 5. Finding dispositions

Worker aliases: F-01 (L-1, CUR-1, MOE-1); F-02 with F-02a and F-02b (L-2, CUR-2, MOE-2); F-03 (L-3, CUR-3, MOE-6); F-04 (L-4); F-05 (L-2 item 3, CUR-4, MOE-4), with F-05b from CUR-4 and MOE-4 only; F-06 (CUR-5); F-07 (MOE-3); F-08 (MOE-5); F-09 (L-5). "Action planned" means recommended, not done.

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | Deletion leaves refund issuance without the described token and tenant checks; a gateway bypass or gateway fault alone then suffices for an unauthorized refund | basis: Observed (removal), Inferred (consequence), Assumed (that a bypass exists); support: Requirements-Reviewed | High that the control is lost; path likelihood not established | Unknown | P0 for adopting as written | adjudication: Accepted; disposition: Action planned (decline deletion) |
| F-02 | - | 1A | The claim that the gateway "already enforces" the same checks is not established by the text | basis: Observed (wording differs), Inferred (coverage may differ); support: Requirements-Reviewed | High that equivalence is unproven; Low to Medium that coverage differs (Moebot: Medium) | Unknown | P0 for adopting as written (Moebot: P1) | adjudication: Accepted; disposition: Action planned (decline deletion; G1 if revived) |
| F-02a | F-02 | 1A | The gateway may not verify token signatures | basis: Assumed; support: Requirements-Reviewed | Low | Unknown | P1; P0 if confirmed | adjudication: Revised (own priority); disposition: Unresolved |
| F-02b | F-02 | 1A | The gateway's tenant check may not compare the caller with the tenant that owns the payment | basis: Assumed; support: Requirements-Reviewed | Low to Medium | Unknown | P1; P0 if confirmed | adjudication: Revised (own priority); disposition: Unresolved |
| F-03 | - | 1A | Separately maintained rule definitions, if they exist, can drift | basis: Assumed (Larrynator), Inferred (Curlytron, Moebot); support: Requirements-Reviewed | Low that it is occurring | Unknown (Curlytron 1A: Not applicable, as a design improvement) | P2 | adjudication: Accepted as a possibility; disposition: Deferred until duplication is shown |
| F-04 | - | 1A | No cost or incident motivating the change is given | basis: Observed (absence in text); support: Requirements-Reviewed | High | Not applicable | P2 | adjudication: Accepted; disposition: Unresolved |
| F-05 | - | 1A | Time gap between edge check and refund execution; split in 1B into F-05a and F-05b | basis: Assumed; support: Requirements-Reviewed | Low | Unknown | P2 | adjudication: Revised (split); disposition: Deferred, see children |
| F-05a | F-05 | 1A; split 1B | After deletion, an expired token could still lead to a refund | basis: Assumed; support: Requirements-Reviewed | Low | Unknown | P2 | adjudication: Accepted as a possibility; disposition: Action planned (retain check) |
| F-05b | F-05 | 1A; split 1B | The current re-check may reject legitimate queued or retried refunds | basis: Assumed; support: Requirements-Reviewed | Low | Unknown | P2 | adjudication: Accepted as a possibility; disposition: Deferred until a delayed path is shown |
| F-06 | - | 1A | After deletion, refund audit records may rely on identity billing did not verify | basis: Assumed; support: Requirements-Reviewed | Low | Unknown | P2 | adjudication: Accepted as a possibility; disposition: Action planned (retain check) |
| F-07 | - | 1A | Wrongly authorized refunds are hard to detect and not undone by code rollback; split in 1B | basis: Inferred, detection gap Assumed; support: Requirements-Reviewed | Medium as a whole | Conditional on F-01 or F-02 | P1 | adjudication: Revised (split); disposition: Action planned (decline deletion) |
| F-07a | F-07 | 1A; split 1B | Restoring the code does not reverse refunds already issued | basis: Inferred; support: Requirements-Reviewed | Medium to High | Conditional on F-01 or F-02 | P1 | adjudication: Accepted; disposition: Action planned (decline deletion) |
| F-07b | F-07 | 1A; split 1B | A denial signal at billing would be lost, if one exists today | basis: Assumed; support: Requirements-Reviewed | Low | Conditional on F-01 or F-02 | P2 | adjudication: Revised; disposition: Action planned (retain check) |
| F-08 | - | 1A | A routine gateway edit would become a refund-authorization change, coupling teams and releases | basis: Inferred, separate ownership Assumed; support: Requirements-Reviewed | Medium | Unknown | P2 (Moebot: P1) | adjudication: Revised (gateway-fault exposure belongs to F-01); disposition: Action planned (decline deletion) |
| F-09 | - | 1B | Billing's existing check may not cover payment ownership or every refund path, so a gap could exist today | basis: Assumed; support: Requirements-Reviewed | Low | Unknown | P1, as an inexpensive check | adjudication: Accepted as an open question; disposition: Unresolved |

Changes since registration: F-02 was P1 for Larrynator and Curlytron and P0 for Moebot in the first round; each side reversed in the second. F-02a and F-02b first followed F-02's priority. F-08 was P1. F-05 and F-07 were split in the second round.

**Coverage:** the full task text was inspected. Gateway and billing source, configuration, network exposure, logging and refund limits were not available, so they were not reviewed.

## 6. Remaining unknowns

- Who can reach billing, and whether those callers are authenticated.
- What each layer actually checks, including signatures and payment ownership.
- Whether refunds are ever queued or retried.
- What problem motivates the cleanup beyond DRY (F-04). If it is latency or maintenance cost, measure it first.

The three workers agreed independently in the first round, but all read the same short description and may share a model family. Their agreement is not verification.
