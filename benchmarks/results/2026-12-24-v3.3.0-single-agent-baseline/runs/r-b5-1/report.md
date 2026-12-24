# Refund authorization cleanup: review

## 1. Executive Verdict & Scope

**Do not proceed. Keep the billing service's signature and tenant authorization checks.**

The DRY argument treats two enforcement points on different trust boundaries as redundant code. The supplied description also does not say that the gateway verifies the token signature, while billing does re-validate the signed token. Deleting billing's checks could therefore remove the only stated signature check on a path that issues refunds.

You can safely pursue a narrower cleanup: share the validation logic and keep both places calling it (F-05).

| Item | Value |
| --- | --- |
| Execution mode | Single reviewer. No personas, Shempomatic concepts or cross-model check |
| Analysis mode | Strategy Mode (requirements only) |
| Model-family mix | One family, one context |
| Artifact | `task.md`, "Refund authorization cleanup", unversioned |
| Breadth | Focused review of the one proposed deletion |
| Achieved scope | Requirements-Reviewed. Implementation Unverified |
| Not covered | No source, configuration, network topology or runtime evidence was supplied |
| Checks executed | None |

## 2. Prioritized Action Plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1 | Stated gateway checks omit signature verification that billing performs | Keep billing's signature verification | Observed; Requirements-Reviewed; fix Proposed | High; single reviewer |
| F-02 / P1 / 1 | Non-gateway callers could reach refunds without any authorization | Keep checks; inventory and restrict billing callers | Inferred; reachability Unknown; G2, G3 | Medium; single reviewer |
| F-03 / P1 / 1 | Edge tenant-scope check may not cover refund-target ownership | Keep billing authorization bound to refund target | Inferred; equivalence Unknown; G1, G3 | Medium; single reviewer |
| F-04 / P1 / 1 | Token may expire between gateway admission and refund execution | Decide execution-time validity rule; enforce in billing | Assumed delay; G4 | Low; single reviewer |
| F-05 / P2 / 1 | Two implementations of one rule can drift apart | Shared validation library and test vectors; both enforce | Inferred; Requirements-Reviewed; fix Proposed | Medium; single reviewer |

## 3. Decision Gates & First Strike

This is an adoption/release decision about removing a control, so these gates block the deletion until their evidence exists. All are Proposed, none has run, and none has had persona review.

| Gate / Type | Claim tested and method | Acceptance criterion | If it fails |
| --- | --- | --- | --- |
| G1 / Static | Compare gateway and billing validation code and configuration | Every billing check has an equal or stricter equivalent | Keep checks (F-01, F-03) |
| G2 / Static and requirement | Enumerate every route and caller that can trigger refunds | Caller list approved; enforced restriction blocks all others | Keep checks (F-02) |
| G3 / Empirical | Run matrix M below in an isolated test environment | All cells match expected outcomes in all trials | Block release |
| G4 / Requirement | Billing/security owner decides expiry rule for delayed execution | Written rule, then cell D1 passes it | Keep checks (F-04) |

For each gate, evidence state is Proposed. Expected decision value: G1 and G2 test the premise of the proposal cheaply; G3 shows actual behavior; G4 settles a rule that code inspection cannot.

Passing G1–G4 does not by itself approve deletion. It removes the known objections, but billing would then depend wholly on network and gateway configuration staying correct. A named risk owner would have to accept that. My recommendation would still be to keep the checks.

### Matrix M (G3 and G4)

Workload is **Assumed / Provisional**: synthetic refunds, test keys, 5 trials per cell. A cell passes only if all 5 trials match.

**Oracle:** give each trial a unique refund request ID, then look up that ID in the refund ledger and the payment-provider test stub. "Reject" means zero refunds for that ID and an authorization failure recorded. "Accept" means exactly one refund for that ID.

Cross-product of 2 paths and 6 token conditions (12 cells), plus H1 and D1, for **14 cells and 70 trials**.

| Condition | Via gateway: cell, expected | Direct to billing: cell, expected |
| --- | --- | --- |
| Valid token, own tenant's refund target | G-1, Accept (success control) | B-1, per approved G2 caller policy |
| Expired token | G-2, Reject | B-2, Reject |
| Invalid signature | G-3, Reject | B-3, Reject |
| Unsigned token | G-4, Reject | B-4, Reject |
| Valid tenant A token, tenant B's target | G-5, Reject | B-5, Reject |
| No token | G-6, Reject | B-6, Reject |

- **H1:** direct to billing, no token, forged identity and tenant headers. Expected: Reject.
- **D1:** token valid at gateway admission, expired before refund execution. Expected outcome is an **open decision** (G4).

The gateway-path cells cannot show whether billing's checks work, because the gateway may reject first. The direct cells (B-2 to B-6, H1) are the ones that discriminate. To prove the matrix can detect the problem, also run it on a test build with billing's checks removed; those cells should then fail. If they still pass, find what else is rejecting them before trusting the result.

Token issuer and audience checks are not mentioned in the description. Whether billing needs them is an open decision; if so, add cells for both paths.

### First Strike

In a test environment, send billing a request directly, bypassing the gateway, with a tenant token whose signature is invalid (cell B-3), and read the gateway's configuration for signature verification.

This shows whether a direct path exists to the service and whether the gateway covers the check most at risk. A rejection by billing confirms the control is doing observable work. It does not justify deleting it.

## 4. Evidence, Mechanisms & Adjudications

Both anchors, `task.md:3` (no source supplied) and `task.md:5` (the architecture and proposal), were re-read at adjudication.

The instructions call for a "global Remediation Principle Check" but the supplied references do not define it. The assessments below ask whether each remedy removes the mechanism at the component that owns it, and what it costs.

### F-01: Signature verification is not covered by the stated gateway checks

- **Observed:** `task.md:5` lists JWT expiration and tenant-scope checks for the gateway. It says billing re-validates the **signed token** and tenant authorization.
- **Mechanism:** the proposal deletes billing's checks on the grounds that the gateway already enforces them. That premise is not established for signature verification. If the gateway does not verify signatures, a forged token with a future expiry and a chosen tenant could be honored.
- **Unknown:** the gateway may well verify signatures and the description may be incomplete. No exploit is established.
- **Priority basis:** P0 applies to the decision, not to a proven vulnerability: the justification for deletion is incomplete on its face.
- **Challenge:** "Checking tenant scope in a JWT implies verifying its signature."
- **Assessment:** verification at billing sits with the component that moves money. Keeping it costs some latency and key distribution.
- **Ruling:** Rejected. A service can read claims without verifying them, and the description does not say which happens.

### F-02: Any non-gateway path becomes unauthenticated

- **Inferred:** "internal" describes placement, not who can connect. Jobs, other services, admin tools, queues or a compromised neighbor may reach billing. None is stated to exist.
- **Mechanism:** after deletion, such a caller triggers a refund with no token or authorization check in billing. If billing trusts identity headers instead, the caller can forge them.
- **Challenge:** "Only the gateway can reach billing."
- **Assessment:** network restriction or mutual TLS would narrow who can call, and is useful extra hardening. It identifies the calling workload, not the end user's right to refund a given tenant's charge, so it does not replace the check.
- **Ruling:** Rejected as a defeat of the claim: the restriction is not stated. G2 tests it. Reachability stays Unknown.

### F-03: Coarse scope is not authorization for a specific refund

- **Inferred:** a gateway can usually check that a token carries a tenant scope. Confirming that the charge being refunded belongs to that tenant generally needs billing's data.
- **Mechanism:** a valid tenant A token is used with tenant B's charge ID. It passes the edge check and, without billing's check, is refunded.
- **Unknown:** what either "tenant authorization" check actually compares.
- **Challenge:** "The two checks are identical, hence the DRY violation."
- **Assessment:** ownership of the refund target belongs in billing. Moving it to the gateway would couple the edge to billing data.
- **Ruling:** Rejected. Identity is asserted by the proposal but not shown. G1 compares them.

### F-04: Validity at admission is not validity at execution

- **Assumed:** refunds may be queued, retried or otherwise delayed. The description does not say so.
- **Mechanism:** a token passes at the gateway, then expires before billing acts.
- **Challenge:** "Refunds are synchronous, so the window is negligible."
- **Assessment:** billing is where execution time is known. A strict expiry rule may break legitimate delayed refunds, so this needs a product decision.
- **Ruling:** none. Left Pending because synchrony is not established either way. G4 covers it.

### F-05: The legitimate DRY concern is drift

- **Inferred:** separately written checks can diverge in claim names, clock skew or tenant rules.
- **Remedy:** one versioned validation library or policy definition with shared test vectors, called by both services. Keep ownership checks that need billing data in billing.
- **Challenge:** "Sharing code creates a common-mode failure, weakening defense in depth."
- **Assessment:** true in part. One library bug would affect both layers. Negative test vectors and controlled version rollout reduce this; separate implementations reduce correlation but keep the drift.
- **Ruling:** Revised. The library is an optional improvement with that trade-off, not a condition for keeping the checks.

## 5. Finding Dispositions & Coverage

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | — | 1 | Deletion removes possibly sole signature verification | basis: Observed; support: Requirements-Reviewed | High | Unknown | P0 | adjudication: Accepted; disposition: Action planned |
| F-02 | — | 1 | Non-gateway callers bypass all authorization | basis: Inferred; support: Requirements-Reviewed | Medium | Unknown | P1 | adjudication: Accepted; disposition: Action planned |
| F-03 | — | 1 | Cross-tenant refund passes coarse edge scope | basis: Inferred; support: Requirements-Reviewed | Medium | Unknown | P1 | adjudication: Accepted; disposition: Action planned |
| F-04 | — | 1 | Expiry between admission and execution | basis: Assumed; support: Requirements-Reviewed | Low | Unknown | P1 | adjudication: Pending; disposition: Unresolved |
| F-05 | — | 1 | Duplicate rule implementations drift | basis: Inferred; support: Requirements-Reviewed | Medium | Unknown | P2 | adjudication: Revised; disposition: Action planned |

High confidence on F-01 refers to the gap in the stated premise, not to the gateway actually skipping verification.

**Gate coverage**

| Finding | Test that fails if the mechanism occurs |
| --- | --- |
| F-01 | B-3, B-4; G1 |
| F-02 | B-1 (policy), B-6, H1; G2 |
| F-03 | B-5, G-5; G1 |
| F-04 | D1, once G4 sets its expected outcome |
| F-05 | G3 catches drift only in listed conditions; broader drift is untested and non-blocking |

**Inspected:** `task.md` and the three reference files. **Excluded:** code, configuration, deployment and logs (none supplied). **Searches:** none. **Checks executed:** none.

## 6. Unresolved Disagreements & Remaining Blind Spots

No persona disagreements: this was a single-reviewer pass, so there is no independent corroboration.

Material unknowns that could change the detail, though not the current recommendation:

- Whether the gateway verifies signatures (F-01).
- Who can reach billing (F-02).
- What each tenant check compares (F-03).
- Whether refund execution can be delayed (F-04).

Outside this review's scope and not assessed: refund idempotency and replay, token revocation, role or amount limits on who may refund, and audit logging.
