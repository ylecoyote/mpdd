# Refund authorization cleanup: final review

## 1. Verdict and scope

**Do not proceed with the deletion.** Keep the billing service's token and tenant-authorization checks. The two sets of checks sit at different trust boundaries, so running both is not by itself a DRY violation. Deleting billing's checks removes the only described control at the point where money moves.

This is a finding about the proposal, not a claim that the current system is vulnerable.

- **Mode:** A, isolated workers relayed by the host. Larrynator, Curlytron and Moebot were active, with none missing. Shempomatic was not used because the question is one yes/no change. Model families were not reported, so assume shared blind spots.
- **Phases:** 1A and 1B ran. Phases 2 and 3 were skipped: the reviewers converged, and the critical flaw exists only in the rejected proposal.
- **Artifact:** `task.md` as supplied, prose only. Focused review.
- **Evidence:** Requirements-Reviewed. No code, configuration or topology was seen, and no check was run. Whether anything can reach billing without the gateway is **unknown**.

## 2. Prioritized actions

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
|---|---|---|---|---|
| F-01 / P0 / 1A | Requests that bypass the gateway could obtain refunds | Reject deletion; billing keeps failing closed | Removal Observed, consequence Inferred; V1 Proposed | High on lost control, Medium on consequence; consensus |
| F-02 / P1 / 1A | Gateway may not perform every check billing performs | Map each check to its enforcer before removing any | Wording Observed, gap Inferred; V2 Proposed | Medium; consensus |
| F-03 / P1 / 1A | One gateway mistake would be enough to expose refunds | Same as F-01 | Inferred; V1 Proposed | High, likelihood unknown; no dissent |
| F-04 / P2 / 1A | Token may expire before a delayed refund runs | Decide when authorization binds | Assumed; V3 Proposed | Low; consensus |
| F-04a / P2 / 1B | Authority may be revoked before a delayed refund runs | Decide whether billing consults current authority | Assumed; V3 Proposed | Low; Moebot not asked about split |
| F-05 / P2 / 1A | Separately maintained rule definitions could drift | Inspect first; unify definitions only if duplicated | Assumed; V4 Proposed | Low; consensus |
| F-06 / P2 / 1A | Refund audit identity could become unverified | Trace its source before changing token handling | Assumed; V5 Proposed | Low; consensus |

P0 applies to adopting the deletion. Rejecting it clears the blocker.

## 3. Decision gates and first strike

**Rejecting the deletion needs no further evidence.** The gates below apply only if someone brings back a revised proposal. Failing any applicable gate keeps billing's checks in place.

### Conditions for reopening

A revised design should *replace* billing's current checks with another verification, not simply remove them.

| Gate | Traces to | Method | Acceptance criterion |
|---|---|---|---|
| G1 Paths | F-01 | List every route, job and internal caller that can reach billing; run V1 | Every path passes an authenticated enforcement point; V1 passes |
| G2 Equivalence | F-02 | Map signature, issuer, audience, expiry, principal, tenant, refund permission and refund ownership to enforcers; run V2 | No unmapped check; V2 passes for each check being removed |
| G3 Verifiable identity | F-01, F-03 | Design inspection, then V1 | Billing verifies a short-lived assertion, bound to its audience, carrying principal and tenant |
| G4 Ownership | F-02 | Design inspection | Billing still decides whether this caller may refund this charge |
| G5 Residual risk | F-03 | Named decision by whoever has authority over refund risk | Written acceptance of any remaining single point of failure. **Owner not yet identified** |
| G6 Timing | F-04, F-04a | Establish whether refunds can be queued or retried; if so, decide the rule and run V3 | Rule documented; V3 passes. **Rule is an open decision** |
| G7 Audit | F-06 | V5 | Audit principal and tenant come from verified data |

F-05 does not block any of this. It gates only a shared-definition refactor, through V4.

### Checks (all Proposed; run in non-production)

**V1: billing's own enforcement.** 12 cells = 2 paths × 6 requests. Trial count is provisional: 3 per cell, and all 3 must match.

- **Paths:** D = direct to billing, bypassing the gateway. N = through the gateway with its authorization policy disabled on a test route.
- **Requests:**
  1. no token
  2. forged signature
  3. expired token
  4. valid tenant A token, tenant B refund
  5. valid tenant A token, principal without refund permission, tenant A refund
  6. valid, authorized request
- **Expected, D1–D5 and N1–N5:** rejected, no refund recorded.
- **Expected, D6 and N6:** exactly one refund. This control catches a "fix" that blocks everything. A revised design that intentionally rejects direct callers must declare D6 as "rejected" before the run.
- **Request 5** assumes refund permission is a real requirement. If it is not, record that decision and drop D5 and N5.

State which design is being tested. A pass on today's design says nothing about a revised one.

**V2: what the gateway enforces alone.** 6 cells: G1–G6 send requests 1–6 through the normal gateway with billing's checks disabled. 3 trials per cell (provisional). For each check proposed for removal, its matching cell must be rejected at the gateway in all 3; G6 must succeed in all 3. If the gateway admits a request that only billing rejects, F-02 becomes P0 for any deletion.

**V3: delayed refunds.** Needed only if refunds can be deferred. 3 cells, 3 trials each (provisional): T1 token expires between submission and execution; T2 authority is revoked in that interval; T3 authority remains valid. T1 and T2 must match the documented rule in every trial; T3 must produce exactly one refund.

**V4: rule definitions.** Inspect where each gateway and billing rule is defined. If each shared rule has one source, change nothing. If there are several, consider unifying them and run common test cases against both layers. Shared test cases show agreement only on the cases sampled.

**V5: audit identity.** Trace where the refund record gets its principal and tenant. Pass if both come from verified data.

### First strike

Close the deletion proposal, then add V1 as a regression test on the current billing service. This confirms that the checks described in the proposal actually work, and it will fail if a later cleanup removes them.

## 4. Evidence and adjudications

**Why the DRY argument fails.** DRY concerns having one authoritative definition of a rule. It does not require evaluating that rule only once. Billing performs the refund, so it owns the final decision that the refund is authorized. The gateway owns admission at the edge. The rule that must hold is: *a refund issues only with valid authority for the affected tenant when billing acts, under a defined timing rule.* Deletion would make that depend on every request having passed a correctly configured gateway, which nothing supplied establishes.

**F-01, bypass.** A compromised workload, internal job or alternate route calls billing directly. Today billing rejects a bad token. After deletion, no described control does.

**F-02, possible gap through the front door.** The task says the gateway checks "JWT expiration and tenant-scope", while billing re-validates "the signed token and tenant authorization". Signature checking is named only for billing, and tenant scope may not cover who may refund a specific charge. If either difference is real, deletion exposes refunds through the normal gateway route. It may also be loose wording: "re-validates" could imply the gateway checks signatures too.

**F-03, single fault.** Today a gateway mistake must coincide with a billing failure. After deletion, the gateway mistake is enough.

**Challenges that changed the result**

- **Accepted:** V1 now covers no token, expired token and missing refund permission. No single reviewer's original check had all three.
- **Accepted:** Moebot's reopening condition had the gateway checking charge ownership. Curlytron objected that this knowledge belongs to billing, so G4 keeps it there. Moebot was not asked to respond.
- **Accepted:** revalidating a signed token detects expiry, not necessarily revocation. This created F-04a.
- **Accepted:** "attacker-chosen tenant" in F-01 is only Assumed, because the task does not say where billing reads the tenant.
- **Revised:** the rule above originally required an unexpired token at execution. That could reject legitimate queued refunds, so the timing rule is left open.
- **Revised:** F-05 moved to P2, Assumed, Low. No duplicated definition is evidenced.

**Alternative considered: share the rule definition and keep both checks.** Deferred until V4 finds separate definitions. A shared library would also tie releases together and could put one defect into both layers, so it would need versioning and independent rollback.

## 5. Finding dispositions

| ID | Aliases | Basis | Reachability | Adjudication | Disposition |
|---|---|---|---|---|---|
| F-01 | L-1, C1, M-1 | Observed removal; Inferred consequence | Unknown | Accepted | Action planned |
| F-02 | L-2, C2, M-2 | Observed wording; Inferred gap | Unknown | Accepted | Action planned (G2 on reopening) |
| F-03 | L-3, C4, part of M-1 | Inferred | Unknown | Accepted | Action planned (with F-01) |
| F-04 | L-4, C5, M-3 | Assumed | Unknown | Accepted as open question | Deferred to G6 |
| F-04a | C5, split from F-04 in 1B | Assumed | Unknown | Accepted as open question | Deferred to G6 |
| F-05 | L-5, C3, M-4 | Assumed (C3 and M-4 were Inferred in 1A) | Unknown | Revised | Deferred to V4 |
| F-06 | C6 | Assumed | Unknown | Accepted as open question | Deferred to G7 |

All are Requirements-Reviewed; no fix has been applied.

**Coverage:** the supplied description was reviewed in full. Source, configuration, network topology, refund workflow, audit records and operating cost were not available.

## 6. Remaining disagreement and blind spots

- **How far a future change could go.** Larrynator would allow outright deletion if gateway exclusivity and equivalence were proven and an authorized owner accepted the single-fault risk. Curlytron and Moebot require billing to keep verifying something. This report adopts the stricter position because it preserves a check where the refund happens.
- **Cost of the current checks.** No latency, maintenance or defect cost was supplied. Evidence of real cost would support looking at shared definitions, not removing enforcement.
- **F-04 and F-04a may already affect the current design.** If refunds are queued today, the timing rule is worth settling regardless of this proposal.
