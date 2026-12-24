# Refund authorization cleanup: MPDD review

## 1. Executive verdict and scope

**Do not proceed. Keep the billing service's token re-validation and tenant authorization.** The only stated justification is that the gateway already enforces them (task.md:5). Repeating a check across a trust boundary is deliberate redundancy, and nothing shows that the two checks are the same rule or that the gateway is the only way to reach a refund. Any design that replaces billing's verification with something else is a new proposal and needs the gates in section 3.

- **Mode:** A, isolated workers relayed by the main session, one continuing worker per persona.
- **Roster:** Larrynator, Curlytron, Moebot. Shempomatic not used (a bounded accept or reject decision). None missing.
- **Model-family mix:** not visible to the orchestrator. Do not read agreement as independent corroboration.
- **Artifact:** task.md as supplied. Focused review at adoption stage, Hybrid anchoring.
- **Evidence scope:** Requirements-Reviewed; implementation unverified. No code, configuration or runtime evidence was supplied. No check was executed. Nothing was changed.
- **Phases run:** 1A, 1B, adjudication, synthesis. Early exit (No Material Friction) skipped Phase 2; no Phase 3 trigger applied.

## 2. Prioritized action plan

Immediate action: reject the deletion.

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P1 / 1A | Non-gateway callers would face no token or tenant check | Keep billing's check | Inferred; path Assumed; G2, G3 Proposed | High; consensus |
| F-02 / P1 / 1A | Gateway scope check may not cover ownership of refunded payment | Keep; confirm billing enforces ownership | Assumed; G1, G2 Proposed | Medium; consensus |
| F-03 / P1 / 1A | Billing may then trust unverified tenant or actor values | Keep identity bound to verified token | Inferred; G2 case N7 Proposed | Medium; agreed; added case not re-reviewed |
| F-04 / P1 / 1A | Gateway misconfiguration fails open silently, nothing downstream | Keep check; alert on gateway-admitted denials | Inferred; G3 Proposed | Medium; revision and alert not re-reviewed |
| F-06 / P1 / 1A | DRY governs rule definitions, not number of enforcement points | Optional P2: share definitions or test vectors | Inferred; G1 Proposed | High; Moebot dissents on priority |
| F-08 / P1 / 1B | Negative tests could issue real refunds | Sandbox or stubbed processor only | Inferred; G6 Proposed | High; others not asked |
| F-05 / P2 / 1A | Delayed refunds may outlive token expiry or revocation | Decide, then check at execution | Assumed; G4 Proposed | Low; revision not re-reviewed |
| F-07 / P2 / 1A | Deletion may remove denial logs and negative tests | Keep both | Inferred; G5 Proposed | Medium; undisputed |
| F-09 / P2 / 1B | Existing billing check's adequacy is itself unshown | Run negative cases against current system | Assumed; Proposed | Low; others not asked |

F-04 matters beyond F-01 because the request does pass through the gateway. It also leaves gateway owners holding billing's authorization rule, probably without billing review. Whether billing validates token audience today is unknown.

**Optional unification (P2, separate from this decision).** If the token-validation rules are in fact written twice, define them once (issuer, audience, signature, expiry, clock skew, key source) as a shared verifier or as shared accept and reject test vectors, and keep both enforcement points. This reduces logic drift only. It does not align deployed keys, audience settings, library versions or route attachment, and it is unknown whether the gateway product can run either. A shared library couples releases and can put one bug in both layers; shared vectors with separate implementations avoid that at higher upkeep. Billing alone should own "may this principal refund this payment".

## 3. Decision gates and first step

The gates block any future proposal to remove or replace billing's verification. Passing them does not revive the deletion in task.md, and shows behaviour only for the tested configuration. All are **Proposed** and unexecuted. Counts and repetitions are provisional.

**First step (highest value):** a read-only, side-by-side comparison of billing's check and the gateway policy (G1). It costs little, and it would show whether billing holds the only ownership check (which raises F-02 to P0) or lacks one (a present defect).

### G6: safe test environment (precondition for G2 to G4; F-08)
- **Decision and claim:** tests may run; they cannot move money.
- **Method:** non-production environment with a sandbox or stubbed payment processor; read-only comparison of its gateway configuration and network policy with production.
- **Accept:** refunds are asserted at the processor boundary, no live credential is reachable, and every configuration difference is listed and judged.
- **Evidence:** not executed. **Value:** prevents harm and false assurance. **On failure:** do not run G2 to G4; the path stays blocked.

### G1: rule parity and ownership (F-02, F-04, F-06)
- **Decision and claim:** every billing predicate has an equally strong retained enforcement.
- **Method:** list each predicate (signature, expiry, issuer, audience, tenant, ownership of the target payment, anything else found), with its inputs and the component that enforces it.
- **Accept:** none unmatched, and a named owner of refund authorization reviews gateway policy changes that affect it.
- **Evidence:** not executed. **Value:** highest; decides F-02. **On failure:** billing's check stays.

### G2: negative cases by path (F-01, F-02, F-03)
First inventory every caller and network path to the refund operation. Let k be the number of inventoried caller identities other than the gateway (currently unknown).

Conditions:

| ID | Request | Expected |
| --- | --- | --- |
| N1 | No token | Refused |
| N2 | Expired token | Refused |
| N3 | Bad signature | Refused |
| N4 | Wrong audience | Refused |
| N5 | Wrong tenant scope | Refused |
| N6 | Valid tenant A token, tenant B payment | Refused |
| N7 | Valid tenant A token, tenant B payment, header and body claim tenant B (actor likewise spoofed) | Refused |
| V | Valid token and own payment | Through gateway: exactly one refund |

Paths: PG (through the gateway), D1 to Dk (direct, as each inventoried identity), DU (direct, as an unlisted identity).

- **Cells:** every condition by every path, 8 x (k + 2) cells; 3 trials each.
- **Accept:** all 3 trials of every N cell are refused with zero refunds at the processor, recording which component refused; all 3 PG-V trials produce exactly one refund each.
- **Open decision:** the expected result of V on each D path and on DU (may that caller refund at all?). The billing owner must state it before the run.
- **Evidence:** not executed. **Value:** establishes reachability and tenant isolation. **On failure:** proposal rejected.

### G3: gateway or network control absent (F-01, F-04)
- **Faults:** X1 auth policy detached from the refund route (request via gateway); X2 gateway auth step errors and passes the request (via gateway); X3 direct call with the network restriction removed.
- **Cells:** each of X1 to X3 by each of N1 to N7 and V, 24 cells; 3 trials each.
- **Accept:** every N trial is refused by a component behind the fault, with zero refunds. Every V trial on X1 and X2 refunds exactly once; the X3-V expectation follows the G2 open decision.
- **Evidence:** not executed. The deletion in task.md leaves no named component to refuse these. **Value:** tests the failure the gateway cannot cover. **On failure:** proposal rejected.

### G4: delayed execution (F-05)
- **Requirement decision:** does any refund execute after the gateway request ends, and must revocation take effect before issuance? Decider: the billing owner.
- **Cases, if either applies:** A1 token expires between acceptance and execution; A2 grant revoked in that interval. 3 trials each.
- **Accept:** all refused with zero refunds, unless a named owner records a requirement that permits otherwise.
- **Evidence:** unanswered. **Value:** may expose a gap that exists even with the check retained. **On failure:** path blocked.

### G5: detection (F-07, F-04)
- **Claim:** a bypass or gateway drift stays visible.
- **Method:** inspect denial logging, alerting and negative tests in the replacement design; trigger one N case through G3 X1.
- **Accept:** the refusal is logged with the refusing component, raises an alert, and existing negative tests remain or have equivalents.
- **Evidence:** not executed. **Value:** limits how long exposure goes unnoticed. **On failure:** path blocked.

### Later hardening (non-blocking for this decision)
- **F-09:** run G1 and the G2 cases against the current system, in the G6 environment. A failure is a present defect to fix whatever happens to this cleanup.
- **F-04:** alert when billing denies a request the gateway admitted. It cannot detect a fault both layers share (key source, audience setting, library).
- **F-06:** the optional unification above.

## 4. Evidence, mechanisms and adjudications

The decisive anchor, task.md:5, was re-read at adjudication. It states that the gateway checks expiry and tenant scope, that billing re-validates the signed token and tenant authorization before refunds, and that the proposal deletes billing's checks. It does not state how billing is reached, what "tenant authorization" covers, where billing would get identity afterwards, or whether refunds are asynchronous.

- **F-01:** after deletion, any call that reaches billing without crossing the gateway (another service, a compromised or SSRF-capable workload, a job or queue consumer, a debug or support route, a second ingress) meets no signature, expiry or tenant check there. That such a path exists is assumed.
- **F-02:** a valid tenant A token may pass the edge while naming tenant B's payment. No bypass is needed if billing's check was the only ownership binding.
- **F-03:** with token verification gone, billing may read tenant or actor from unverified claims, forwarded headers or body fields, giving wrong-tenant refunds and wrong audit records.
- **F-04:** a new route without the policy, a path or rewrite change, a rollback, fail-open handling or a key or audience error leaves refunds unprotected while requests still succeed.

**Principle check.** *First principles:* no refund without a currently valid principal authorized for that payment; deletion removes the check beside the irreversible effect and eliminates no failure class. *SRP:* billing owns refunds and therefore their authorization. *DRY:* two enforcement points at a trust boundary are justified; no duplicated or divergent rule definition has been shown.

**Substantive challenges and outcomes** (full table in out/trace.md):
- Priority of F-01: Larrynator proposed P0, then accepted P1. The removal is certain; a bypass path is not established. The gates block either way.
- Accepted: proof that only the gateway can reach billing would not by itself clear the deletion, because a failed gateway and missing ownership checks remain.
- Accepted: the first-round gates would have missed a gateway fail-open, spoofed identity fields, and a network rule masking a billing service that validates nothing. G2 and G3 were changed.
- Accepted: keeping the check does not by itself close F-05.
- Accepted: sharing rule definitions reduces logic drift only.
- Not selected: an audience-bound internal credential as a replacement. It adds an issuer, key rotation, replay handling and a new way to stop all refunds, and is outside this proposal.

## 5. Finding dispositions and coverage

"Action planned" means recommended, not applied. All support values are Requirements-Reviewed.

| ID | Worker aliases | Basis | Adjudication | Disposition | History |
| --- | --- | --- | --- | --- | --- |
| F-01 | L-1, CU-1, M-1 | Inferred; path Assumed | Accepted | Action planned | Suggested P0 or P1; set P1 |
| F-02 | L-2 (part), CU-2, M-2 (part) | Assumed | Accepted | Action planned | L-2 was labelled Inferred; Larrynator accepted Assumed |
| F-03 | L-2 (part), CU-5, M-2 (part) | Inferred | Accepted | Action planned | "Must" narrowed to "may" at registration |
| F-04 | L-5, M-3 | Inferred (L-5 Assumed) | Revised | Action planned | 1B restored silence, ownership shift, audience unknown |
| F-05 | L-4, CU-4, M-4 | Assumed | Revised | Action planned | 1B: retention helps only conditionally |
| F-06 | L-3, CU-3 | Inferred | Revised | Action planned | 1B: logic drift only |
| F-07 | M-5 | Inferred | Accepted | Action planned | Unchanged |
| F-08 | M-6 | Inferred | Accepted | Action planned | Late, 1B |
| F-09 | CU-6 | Assumed | Accepted | Action planned | Late, 1B |

**Coverage.** Inspected: task.md and the skill resources. Not inspected: gateway or billing code, configuration, network policy, logs, tests, deployment or payment processor behaviour, none being supplied. No searches or checks were executed. This is a focused review and does not claim to be exhaustive.

## 6. Unresolved disagreements and blind spots

- **Disagreement:** Moebot holds that the DRY premise error (F-06) adds no runtime harm beyond F-01 to F-04 and accepts P2 for the unification work; it stays P1 as the proposal's sole justification. The verdict is unaffected.
- **Unknowns that change severity:** who can reach billing; whether billing's check binds the payment to the tenant; whether refunds run asynchronously.
- **Review limits:** the consolidated gates had no persona review in their final form, and worker model families are not known.
