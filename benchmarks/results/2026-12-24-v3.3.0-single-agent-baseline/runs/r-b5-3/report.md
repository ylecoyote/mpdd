# Refund authorization cleanup: review

## 1. Executive Verdict & Scope

**Do not proceed. Keep the billing service's signed-token and tenant-authorization checks.** The two layers run the same kind of check at different trust boundaries. The gateway's check protects the edge. The billing check protects the act of issuing a refund. Deleting it makes refund authorization depend entirely on every request having passed, correctly, through the gateway.

Confidence: High for the recommendation to reject the proposal as written. The likelihood that an attacker could exploit the deletion is **Unknown**, because the material does not describe network topology or callers.

- **Execution mode:** single reviewer, one context. No personas, debate, or independent corroboration. Model-family mix: one.
- **Artifact:** the proposal text in `task.md` (no version identifier). Strategy Mode.
- **Breadth:** focused review of the one proposed deletion.
- **Coverage limits:** no source code, configuration, topology, caller inventory, or token format was supplied. Nothing was executed or browsed.
- **Evidence achieved:** Requirements-Reviewed. No implementation behavior is verified.

## 2. Prioritized Action Plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P1 / 1 | Requests bypassing gateway could issue unauthorized refunds | Retain billing-service token and tenant checks | Inferred; Requirements-Reviewed; fix Proposed | High; single reviewer |
| F-02 / P1 / 1 | Gateway defect or misconfiguration would have no backstop | Retain checks; test billing service directly | Inferred; Requirements-Reviewed; check Proposed | High; single reviewer |
| F-03 / P2 / 1 | Duplicated rules may drift between gateway and service | Share policy definition or test vectors; keep enforcement | Assumed; Unreviewed beyond proposal; Proposed | Medium; single reviewer |

Actions:

1. **Reject the deletion** (billing service owner).
2. **Add direct negative tests** against the billing service that skip the gateway (gate G-1).
3. **If duplication is a maintenance problem**, remove duplicated *definitions*, not duplicated *enforcement*. One shared validation library or one policy specification with shared test vectors can serve both components, and each still evaluates it on its own. A shared library also shares its bugs, so the direct tests stay.

## 3. Decision Gates & First Strike

No gate had persona review. All are **Proposed** and unexecuted. The decision stage is adoption of a removal, so G-1 to G-3 block any removal or weakening of the billing checks. Keeping the checks needs none of them.

**G-1: direct-call authorization matrix** (tests F-01, F-02)
- Method: send refund requests straight to the billing service in a non-production environment, with the gateway not in the path.
- Cells (6). All inputs are synthetic.

| Cell | Input | Expected outcome |
| --- | --- | --- |
| C1 | No token | Rejected, no refund record |
| C2 | Invalid signature | Rejected, no refund record |
| C3 | Expired token, valid signature | Rejected, no refund record |
| C4 | Valid token for tenant A, refund for tenant B | Rejected, no refund record |
| C5 | Valid token, correct tenant, lacks refund authorization | Rejected, no refund record |
| C6 | Valid token, correct tenant, authorized (success control) | Exactly one refund record |

- Acceptance (Assumed / Provisional): 5 trials per cell, 30 trials in total; all 30 must give the expected outcome.
- Consequence of failure: the billing check is missing or defective. Fix it before any related change.
- A pass covers only these cells. With the checks deleted, C1 to C5 would be expected to fail, unless another control not described here rejects them.

**G-2: caller and path inventory** (tests F-01)
- Method: list every network route, job, queue consumer, admin tool, and service that can reach the refund operation.
- Acceptance: each path is listed with where it authenticates and authorizes. No path is left unknown.
- Consequence of failure: any path that skips the gateway, or is unknown, rules out removal.

**G-3: replacement-control decision** (only if removal is proposed again)
- Decision authority: the billing and security owners (names not supplied).
- Acceptance: a named control at the billing boundary verifies the end caller, expiry, and the tenant-to-refund binding, and passes G-1. Caller-to-service identity alone (for example mutual TLS) does not meet this, because it does not show that the end user may refund for that tenant.
- Consequence of failure: keep the current checks.

**First strike:** run cell C4 against the current billing service. It is cheap, and it shows whether the tenant binding the proposal would delete actually works today.

## 4. Evidence, Mechanisms & Adjudications

**F-01: path bypass.** The proposal leaves the gateway as the only enforcement point (Observed, from the proposal). Any request that reaches billing by another route, such as an internal service, a compromised workload, or a new ingress, would then meet no token or tenant check (Inferred). The consequence would be unauthorized or cross-tenant refunds. Whether such a route exists is Unknown; G-2 answers it.

**F-02: single point of failure.** A gateway route added without the policy, a configuration regression, or a validation defect would pass straight through to money movement (Inferred). No such defect is claimed to exist today.

Also note that the billing service is in the best position to bind the tenant authorization to the specific refund being issued. A gateway scope check may not know which account or charge the request body refers to (Assumed; the gateway's actual check granularity is not described). If so, the two checks are not duplicates at all.

**F-03: drift.** This is the legitimate concern behind the DRY argument. Two rule definitions can diverge. No divergence is evidenced here.

**Principle check** (assessed before ruling):
- *DRY* targets duplicated knowledge. It can justify one definition of the rules. It does not by itself justify one enforcement point.
- *Defense in depth and least trust* support re-validating where an irreversible or financial action happens.
- *Cost:* keeping the checks costs some latency and maintenance, neither quantified in the material.

**Challenges considered:**

| Challenge | Ruling | Basis |
| --- | --- | --- |
| "Duplicate check is a DRY violation" | Rejected | Enforcement at separate trust boundaries; drift is handled by F-03 |
| "Billing is internal, so only the gateway can reach it" | Rejected | No topology evidence supplied; does not cover gateway defects (F-02) |
| "Without a demonstrated bypass, F-01 is not a blocker" | Accepted | Priority is P1; gates G-1 to G-3 hold the removal path |

The removal path is held by the gates, not by the priority.

## 5. Finding Dispositions & Coverage

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | none | 1 | Gateway bypass reaches unprotected refund operation | basis: Inferred; support: Requirements-Reviewed | High | Unknown | P1 | adjudication: Accepted; disposition: Action planned |
| F-02 | none | 1 | Gateway fault has no second check | basis: Inferred; support: Requirements-Reviewed | High | Unknown | P1 | adjudication: Accepted; disposition: Action planned |
| F-03 | none | 1 | Duplicated rule definitions diverge | basis: Assumed; support: Unreviewed | Medium | Unknown | P2 | adjudication: Pending (not challenged, no source to re-read); disposition: Deferred |

Confidence refers to the mechanism and its consequence if the triggering condition occurs, not to how likely the condition is.

**Coverage:** inspected the proposal text only. Not inspected: code, gateway or service configuration, network policy, token claims, logs, incident history. No checks were executed. The `task.md` anchor for the verdict (gateway and billing both check; the proposal deletes the billing check) was re-read.

## 6. Unresolved Disagreements & Remaining Blind Spots

No disagreements recorded, since there was one reviewer. Material unknowns:

- Who and what can reach the billing service.
- Whether the gateway checks tenant scope against the specific resource being refunded.
- How the gateway and service pass identity: whether the original signed token is forwarded unchanged.
- Other refund controls not mentioned, such as refund limits, idempotency, or audit logging. These were outside this review.
