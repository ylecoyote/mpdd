# Refund authorization cleanup: focused review

## 1. Executive Verdict & Scope

**Do not delete the billing service's signed-token and tenant-authorization checks.** Keep them alongside the gateway's checks. Two layers enforcing a security rule at different trust boundaries is not, by itself, a DRY defect. If drift between them is the real worry, share the rule and its test cases, not the single point of enforcement.

- **Mode:** Strategy Mode, single reviewer. No personas, debate or cross-model check, so no consensus or independent corroboration is claimed. The other review roles and phases in the reference files are not used.
- **Artifact:** the proposal as described in `task.md`. No source code, configuration, topology or policy was supplied.
- **Breadth:** focused on whether to delete the internal checks.
- **Evidence achieved:** Requirements-Reviewed; implementation unverified. Nothing was executed.

## 2. Prioritized Action Plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P1 / 1 | Non-gateway paths to billing could issue unauthorized refunds | Keep billing service checks | Inferred; Requirements-Reviewed; fix Proposed | Medium on reachability; single reviewer |
| F-02 / P1 / 1 | Edge tenant check may not bind the refunded resource | Billing authorizes tenant against the actual refund target | Assumed; Requirements-Reviewed; fix Proposed | Medium; single reviewer |
| F-03 / P2 / 1 | Duplicate rule logic can drift | Share validation library or policy and test cases | Assumed; Requirements-Reviewed; fix Proposed | Low; single reviewer |

The recommendation to reject the deletion holds on the current evidence: the proposal's only justification is that the gateway already checks, and that does not show every refund request passes the gateway or that the edge check covers the refunded resource.

## 3. Decision Gates & First Strike

These gates had no persona review. They block adoption of the deletion until answered. All are Proposed and unexecuted.

| Gate | Type / tests | Method | Accept only if | If it fails |
| --- | --- | --- | --- | --- |
| G-1 | Static / F-01 | Inventory every caller and network route to billing refunds: services, jobs, queues, admin tools, debug ports | Every path passes the gateway, enforced by authenticated transport such as mTLS identity plus network policy | Deletion stays blocked |
| G-2 | Empirical, matrix M below / F-01 | Call billing directly, bypassing the gateway, in a test environment | All negative cells rejected, control succeeds | Deletion stays blocked |
| G-3 | Empirical and static / F-02 | Trace how the refund target's owning tenant is resolved; send cross-tenant refunds through the gateway | Every cross-tenant request is denied by an identified component | Deletion stays blocked; if billing is that component, keep its check |
| G-4 | Requirement / all | Security and billing owners state whether defense in depth is required for money movement | A named decision-maker records the answer | Deletion stays blocked |

**Matrix M (Assumed / Provisional), 5 cells, 1 trial each, deterministic checks.** Run against the current service and, for any candidate deletion, the final build. No refund may be created in cells M1 to M4.

| Cell | Direct request to billing | Expected |
| --- | --- | --- |
| M1 | No token | Rejected |
| M2 | Expired token | Rejected |
| M3 | Invalid signature | Rejected |
| M4 | Valid token for tenant A, refund owned by tenant B | Rejected |
| M5 | Valid token and authorized tenant (control) | Refund issued once |

G-2 passing on a build without the internal checks would require some other control to reject M1 to M4. That control must be named. Network isolation alone does not address M4 through the gateway, which G-3 tests.

**First strike:** run G-1. It is a read-only inventory and it shows whether any route to refunds skips the gateway. One such route settles the question against deletion. A clean result does not by itself permit deletion; G-2 to G-4 remain.

## 4. Evidence, Mechanisms & Adjudications

**Given in the task (Observed as proposal statements, not verified in code):** the gateway enforces JWT expiration and tenant scope; billing re-validates the signed token and tenant authorization before refunds.

**F-01: bypass.** Gateway enforcement protects only requests that traverse it. If any internal caller, compromised workload, misrouted ingress or queue consumer can reach billing, then after deletion a forged, expired or wrong-tenant request can cause a refund. Whether such a path exists is Unknown. The consequence is financial loss and cross-tenant action.

**F-02: check not equivalent.** "Tenant-scope check" at the edge and "tenant authorization before issuing refunds" may not be the same rule. A gateway can typically compare token claims with request attributes, but may not know which tenant owns the invoice or charge being refunded. In that case a tenant A token with a tenant B invoice ID would pass the edge. Whether this gateway resolves ownership is Unknown.

**F-03: drift.** Two implementations can diverge in issuer, audience, clock skew or tenant semantics. This justifies consolidating the definition, not removing enforcement.

**Remediation Principle Check.**
- DRY concerns one authoritative representation of a rule. A shared library or policy satisfies it while keeping two enforcement points.
- SRP places authorization of a refund with the component that owns the refund and its resource data.
- The cost of keeping both checks is some latency, key-distribution upkeep and test maintenance. None is quantified, and nothing supplied suggests it outweighs the exposure.

**Challenge considered.** "The service is internal, so only the gateway can reach it." Ruling: Rejected as a basis for deletion, since "internal" is a description and no enforced reachability constraint was supplied. G-1 can change the F-01 assessment. It would not resolve F-02.

## 5. Finding Dispositions & Coverage

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | none | 1 | Gateway bypass reaches unchecked refunds | basis: Inferred; support: Requirements-Reviewed | Medium | Unknown | P1 | adjudication: Accepted; disposition: Action planned |
| F-02 | none | 1 | Edge check misses refund-resource ownership | basis: Assumed; support: Requirements-Reviewed | Medium | Unknown | P1 | adjudication: Accepted; disposition: Action planned |
| F-03 | none | 1 | Separate implementations drift | basis: Assumed; support: Requirements-Reviewed | Low | Unknown | P2 | adjudication: Accepted; disposition: Action planned |

Acceptance means the risk claim stands as worded, conditionally; it does not establish that a defect exists. F-01 and F-02 are not labelled P0 because reachability is unestablished; gates G-1 to G-4 are what hold the deletion.

**Coverage.** Inspected: `task.md` and the three reference files. Not inspected: source, gateway and service configuration, network policy, caller inventory, key management. No searches or checks were run.

## 6. Unresolved Disagreements & Remaining Blind Spots

No disagreement to report (single reviewer). Unknown: whether billing is reachable around the gateway, whether the two tenant checks are equivalent, whether a compliance rule requires service-level authorization, and the cost of retaining the checks. Refund replay and idempotency were not assessed and are outside this proposal.
