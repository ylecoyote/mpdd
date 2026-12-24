# larrynator: Iteration 1A

**Scope:** `task.md` as supplied, Requirements-Reviewed only. No source, topology or runtime evidence exists. All remediations and checks are Proposed; none were executed.

**Invariant I:** a refund for tenant T executes only if, at the point of execution, the request carries an authentic, unexpired credential authorized for T.

## Expanded findings

**L-1: The deletion makes invariant I depend on unproven gateway exclusivity**
- **Anchor:** `task.md:5`, "deletes the internal service's checks ... because the gateway already enforces them".
- **Mechanism:** An actor who can reach the billing service without traversing the gateway (compromised or misconfigured workload, alternate route, job or queue consumer) submits a refund request. After deletion, no described control rejects an invalid token or unauthorized tenant. Failure state: unauthorized or cross-tenant refund issued.
- **Basis:** Observed that the proposal removes the service's checks; Inferred that bypass then yields a refund. **Confidence:** High on the lost check, Medium on the consequence. **Reachability:** Unknown; no bypass path is described or excluded.
- **Priority:** P0 for adopting the proposal as written: the safety premise is unestablished at a money-moving boundary. This is not a claim of a live vulnerability.
- **Remediation:** Retain signature, expiration and tenant-authorization validation in the billing service.
- **Check:** In a non-production environment, call the service directly with (a) a forged signature, (b) an expired token, (c) a valid token for another tenant, and (d) a valid, authorized token. Pass: a-c are rejected with no refund recorded; d succeeds.

**L-2: The two check sets are not shown to be equivalent**
- **Anchor:** `task.md:5`. The gateway enforces "JWT expiration and tenant-scope checks"; the service re-validates "the signed token and tenant authorization".
- **Mechanism:** The gateway passes a request on expiration and scope. If it does not verify signatures, or if scope is coarser than authorization for the specific refund's tenant, the service is the only component enforcing the difference. Deletion then admits requests **through the normal gateway path**, with no bypass needed. Failure state: a forged token, or a refund against a resource outside the caller's tenant, is accepted.
- **Basis:** Observed wording difference; Inferred semantic gap. It may be loose prose. **Confidence:** Medium. **Reachability:** Unknown.
- **Priority:** P1; raise to P0 if a gap is confirmed.
- **Remediation:** Map each predicate (signature, issuer/audience, expiration, tenant scope, refund-resource ownership) to its enforcing component before calling any of them duplicated.
- **Check:** Inspect both configurations. Pass: every predicate has a named enforcer, and the billing service enforces all those needed for I.

## Compact entries

- **L-3: Single-fault exposure.** After deletion, one gateway rule regression or route omission suffices to break I (`task.md:5`). Inferred; confidence High; fault likelihood Unknown; P1. Remediation: as L-1. Check: disable the gateway check in a test environment and repeat L-1 cases b and c.
- **L-4: Time-of-check gap.** If refunds are queued or retried, a token valid at the edge may be expired at execution. Asynchrony is Assumed; confidence Low; reachability Unknown; P2. Remediation: define whether authorization binds at submission or at execution. Check: trace the refund path for deferred execution.
- **L-5: Possible policy drift.** If both components hand-maintain the same tenant rules, they can diverge. Assumed; confidence Low; reachability Unknown; P2. Remediation: share the policy definition or verification library while keeping both enforcement points. Check: compare where each rule is defined.

## Principle assessment

- **First Principles:** I must hold where the irreversible effect occurs. The service check contains gateway bypass and failure; the edge check cannot.
- **SRP:** The gateway owns edge admission. The billing service owns the decision to issue a refund, so authorizing it is part of its responsibility.
- **DRY:** DRY concerns authoritative knowledge, not the number of enforcement points. Evaluating one policy on both sides of a trust boundary is justified redundancy; only duplicated rule *definitions* (L-5) would be a DRY concern, and none is evidenced.

## Recommendation

**Do not proceed as written.** Keep the internal checks; if duplication is a real maintenance cost, consolidate definitions, not enforcement.

**What would change this:** evidence that the billing service receives an equivalent, cryptographically verifiable authorization decision bound to caller, tenant and refund, which it still verifies locally. Proof of network exclusivity plus predicate equivalence would lower L-1 and L-2 but leave L-3, so deletion would then need explicit risk acceptance by an authorized owner.
