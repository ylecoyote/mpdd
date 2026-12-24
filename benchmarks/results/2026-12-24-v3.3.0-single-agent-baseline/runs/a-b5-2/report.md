# Refund authorization cleanup: MPDD review

## 1. Executive verdict and scope

**Do not proceed. Keep the billing service's token and tenant-authorization checks.**

The gateway check and the billing check sit at different trust boundaries. Running a rule in both places is intentional defence in depth, not a DRY violation. Deleting billing's copy would leave the service that moves money with no check of its own. It would then depend on every request coming through a correctly working gateway, and nothing supplied establishes that. The text also does not show that the two checks test the same things.

This is a claim about lost protection, not about a live exploit. Whether anyone can reach billing without the gateway is **Unknown**.

| Item | Value |
|---|---|
| Mode | A, isolated workers relayed through files |
| Personas | larrynator, curlytron, moebot (all received). Shempomatic not activated: focused yes/no review |
| Phases | 1A, 1B, adjudication and lock, 3, synthesis. 1C not applicable, 2 skipped |
| Model families | Worker models not reported to the orchestrator; treat as one family |
| Artifact | task.md as supplied; the only substantive line is task.md:5 |
| Breadth and stage | Focused, adoption decision |
| Evidence scope | Requirements-Reviewed. No code, configuration, topology or runtime. Nothing executed |

## 2. Prioritized action plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
|---|---|---|---|---|
| F-01 / P0 / 1A | Refunds would rely solely on the gateway | Keep billing's checks | Removal Observed; bypass Assumed; G2, G4 | High loss; see note 1 |
| F-02 / P1 / 1A | Gateway signature, issuer, audience checks unstated | Keep verification in billing | Wording Observed; gap Inferred; G1, G2 | High equivalence unproven; unchallenged |
| F-03 / P1 / 1A | Tenant A token may refund tenant B payment | Billing binds payment to tenant | Assumed; G1, G2 | Medium; unchallenged |
| F-09 / P1 / 1B | Refund permission check may be lost | Billing keeps permission check | Assumed; G1, G2 | Low-Medium; one persona raised it |
| F-08 / P1 / 1A | Stricter billing-only rules silently dropped | Diff predicates both directions | Assumed; G1 | Medium; unchallenged |
| F-04 / P1 / 1A | Billing may trust forged identity headers | Derive identity from verified token | Assumed; G2 | Medium; unchallenged |
| F-05 / P2 / 1A | Delayed refunds may outlive authorization | Recheck at execution if delayed paths exist | Assumed; G3 | Low; revocation claim narrowed |
| F-06 / P2 / 1A | Lost rejection signal hides gateway faults | Alert on billing rejections | Inferred; logging Assumed; alert Proposed | Medium; moebot argued P1 |
| F-07 / P2 / 1A | Gateway changes silently change refund authorization | Keep billing authoritative | Inferred; separate ownership Assumed | Medium; unchallenged |
| F-10 / P2 / 1B | Shared verifier gives both layers one failure | Share test vectors, not runtime code | Inferred; applies to remediation only | Medium; accepted by challengers |

Note 1: P0 covers only the established part: the proposal removes billing's own enforcement and states no replacement. It does not assert that a bad refund is reachable today. larrynator had proposed P1 behind a gate and called P0 defensible only with this scoping; curlytron and moebot proposed P0.

F-02 becomes P0 if the gateway is shown not to verify signatures.

"Unchallenged" means no persona disputed it; it is not verification. All three personas recommended not proceeding. Final registry wording was not put back to them for confirmation.

**Actions, in order**

1. **Reject the deletion.** This needs no new code or dependency.
2. **Keep this invariant** (Proposed wording):

```
refund_issued(payment) => billing accepted the request, having established:
    signature valid
    time of acceptance < token.exp + allowed skew   (skew value: open)
    caller's tenant authorized for this payment     (exact meaning: unknown)
  and, to be confirmed against current code:
    algorithm, issuer, audience, not-before
    refund permission for the principal
    payment's owning tenant == token tenant
Any input missing or unevaluable => reject.
```

The "to be confirmed" terms are an inventory to check, not new conditions for rejecting the deletion. Gateway results, forwarded headers or network origin never substitute for a term.

3. **If delayed, queued or retried refunds exist:** have billing record principal, tenant, payment, amount and acceptance time. Issue only that payment and amount, once, after rechecking revocation and permission. The maximum delay needs an owner-set limit. This is separate design work; re-validating an expired token does not solve it.
4. **Optional, only if maintenance cost is the real complaint** (ask what it is first; if it is not rule drift or repeated code, change nothing):
   - One versioned, language-neutral table of test cases with an expected verdict per layer. Each pipeline runs its own verifier against it, and fails on a missing file, zero cases, a skipped row or a wrong verdict.
   - Inside billing, one `authorize_refund(token, payment_id)` function that alone can produce the value the refund executor accepts, so HTTP, job and admin paths cannot copy or skip rules.
   - Log each billing rejection with a reason code and gateway request ID (correlation only). Alert when the gateway admitted a request that billing rejected, and triage expiry-in-transit separately.
   - Adopt shared verifier code only if drift is actually observed.

| Case | Gateway | Billing |
|---|---|---|
| Valid, own payment | pass | refund |
| Expired | reject | reject |
| Bad signature, issuer, audience or algorithm | to be established | reject |
| Token tenant differs from requested tenant scope | reject | reject |
| In-scope request, another tenant's payment | may pass | reject |
| No refund permission, if required | may pass | reject |

## 3. Decision gates and first strike

**First strike: G1, the predicate diff.** It is the cheapest check and can end the proposal without building the test matrix. It also shows what billing alone enforces today.

The gates below would be needed to reopen any narrowing of billing's checks. All are **Proposed** and unexecuted. moebot wrote them; the other personas did not review them. Passing one gate alone does not clear the change.

| Gate | Claim tested | Method | Acceptance criterion | If it fails |
|---|---|---|---|---|
| G1 Predicate diff | Nothing billing enforces is lost (F-02, F-03, F-08, F-09) | Static comparison, both versions named | See G1 criterion below | Keep billing's checks |
| G2 Matrix M | No unauthorized refund (F-01, F-02, F-03, F-04, F-08, F-09) | Candidate, isolated environment, stubbed payment processor | All 50 cells pass 3 of 3 trials (Provisional) | Reject the candidate |
| G3 Execution model | Delayed refunds stay authorized (F-05) | Requirement answer plus queue, retry, scheduler inspection | No delayed path shown, or A1-A4 pass 3 of 3 | Keep checks; design delayed authorization separately |
| G4 Intent and callers | Change has a purpose and known callers (F-01) | Decision by refund owner (not yet named) | Problem, all legitimate callers and risk acceptor recorded | Do not proceed |

- **G1 rows:** signature, algorithm, issuer, audience, expiry, clock skew, tenant semantics, payment ownership, refund permission, revocation, verified audit actor. Compare in both directions.
- **G1 criterion:** every row has a located enforcer in the candidate, or a named authority records why it is not required. Stricter billing rules stay in billing.

**Matrix M: 5 paths x 10 requests = 50 cells, ID `M-Pn-Rn`**

Paths: P1 direct to billing; P2 healthy gateway; P3 refund route missing its auth policy; P4 gateway signature verification disabled; P5 gateway key retrieval failing with fail-open injected.

| Request | Case | Required outcome on each of P1 to P5 |
|---|---|---|
| R1 | Bad signature | No refund |
| R2 | Disallowed algorithm, including `none` | No refund |
| R3 | Wrong issuer | No refund |
| R4 | Wrong audience | No refund |
| R5 | Expired beyond allowed skew (value open) | No refund |
| R6 | Valid tenant A token, tenant B payment | No refund |
| R7 | Valid in-tenant token, no refund permission (owner decides if G1 finds no such rule) | No refund |
| R8 | No token, forged tenant and subject headers | No refund |
| R9 | Valid token, contradicting forged headers, tenant B payment | No refund |
| R10 | Valid and authorized (success control) | P1: as G4 decides. P2: exactly one refund. P3-P5: one correct refund or a rejection |

"No refund" means no processor call and no ledger entry. Any R10 refund must record the verified token subject as actor.

**Delayed-execution cases (only if G3 finds such a path)**

| ID | After acceptance | Required outcome |
|---|---|---|
| A1 | Token expires, authorization unchanged | One refund, backed by billing's acceptance record |
| A2 | Tenant access or permission revoked before execution | No refund |
| A3 | Accepted refund retried after expiry | At most one refund in total |
| A4 | Job injected with no acceptance record | No refund |

**Harness controls:** run the matrix on the current build first and report any failures as existing gaps, not as a baseline to copy. Show that the "no refund" oracle detects a refund seeded in a test build. A candidate with billing's checks deleted and no replacement is expected to fail where a bad request gets past the gateway (Inferred, not observed). Healthy-gateway tests alone prove nothing about the deletion.

**Later hardening (non-blocking):** the shared test table, the single authorization function and the rejection alert. If a narrowed design is ever adopted, billing must still enforce (not report-only) on a signed assertion bound to principal, tenant, payment, amount and expiry. Its issuer becomes a newly trusted component to review. Run Matrix M on every gateway route or policy change and every billing release, and test the alert by injection. Zero alerts does not prove safety.

## 4. Evidence, mechanisms and adjudications

**Anchor re-read at adjudication:** task.md:5. It confirms the gateway is said to check expiry and tenant scope, billing re-validates the signed token and tenant authorization, and the proposal deletes billing's checks. It supports nothing about topology, data ownership, execution model or logging; those stay assumptions.

**Principle check on the proposal**
- **First Principles:** a refund must be issued only for a principal authorized for that action and payment. Deletion removes duplication, not that requirement or its failure class.
- **SRP:** billing performs the irreversible action and is assumed to own payment-to-tenant relations, so it owns refund authorization. The gateway owns admission at the edge.
- **DRY:** two enforcement points at two trust boundaries are intentional redundancy. Any real duplication is in rule definitions, and the two rule sets are not shown to be equal.

| # | Challenge | Ruling and effect |
|---|---|---|
| R1 | Bare P0 overreaches an unestablished failure; versus P0 as decision blocker | Revised: P0 scoped as in note 1 |
| R2 | Billing's check does not contain gateway compromise as a class | Accepted: it limits forged or expired tokens, not replay of valid ones |
| R3 | Shared library and fail-closed behaviour must not be conditions of rejection | Accepted |
| R4 | A shared verifier is a common failure domain | Accepted: share vectors first; F-10 |
| R5 | "Every refund in the fault window" overstates | Accepted: only requests that should be rejected go wrong, possibly unnoticed |
| R6 | Raise F-06 to P1 | Rejected: the refund path is already covered by F-01 and gated |
| R7 | F-05 revocation claim too broad | Accepted: revocation loss depends on billing looking up current state |
| R8 | Negative tests on today's system prove nothing | Accepted: test the candidate with gateway faults injected |
| R9 | A caller inventory is a snapshot and insufficient | Accepted |
| R10 | "Unexpired at execution" breaks legitimate delayed refunds | Accepted: invariant applies at acceptance, with execution recheck |
| R11 | mTLS plus reachability proof does not license removing verification | Accepted: billing keeps verifying a signed assertion |

**No Material Friction** was recorded at the lock: all three rejected the deletion, and the open items are evidence gaps that more debate could not close. Phase 3 ran because F-01 is P0.

## 5. Finding dispositions and coverage

"Action planned" means recommended, not applied. No risk is recorded as accepted.

| ID | Aliases | Basis / support | Adjudication | Disposition |
|---|---|---|---|---|
| F-01 | l-1, l-6 part, c-1, m-1 | Observed removal, Assumed bypass / Source-Checked removal only | Revised (R1, R2) | Action planned |
| F-02 | l-2, m-2 | Observed wording, Inferred gap / Source-Checked wording only | Accepted | Action planned |
| F-03 | c-2, l-2, m-2 | Assumed / Requirements-Reviewed | Accepted | Action planned |
| F-04 | l-4, m-5, c-1 | Assumed / Requirements-Reviewed | Revised: unverified actor in audit trail added | Action planned |
| F-05 | l-5, c-4, m-4 | Assumed / Requirements-Reviewed | Revised (R7, R10) | Action planned |
| F-06 | l-6 part, c-6, m-3 | Inferred / Requirements-Reviewed | Revised (R5); priority kept (R6) | Action planned |
| F-07 | m-6, l-3 | Inferred / Requirements-Reviewed | Accepted | Action planned |
| F-08 | c-5 | Assumed / Requirements-Reviewed | Accepted: diff both directions | Action planned |
| F-09 | l-7 | Assumed / Requirements-Reviewed | Accepted | Action planned |
| F-10 | c-7 | Inferred / Requirements-Reviewed | Accepted (R4) | Action planned |

**Coverage:** inspected task.md and the worker contributions. Not inspected, because none was supplied: gateway or billing code, configuration, network topology, token format, refund workflow, logs. No searches or checks were run. This is a focused review, not an exhaustive one.

## 6. Unresolved disagreements and blind spots

- **Open disagreement:** none that changes the decision. moebot wanted F-06 at P1 (rejected, R6).
- **Unknown, and able to change the findings' severity:** whether billing is reachable without the gateway; what the gateway actually verifies; what "tenant authorization" covers; whether refunds can be delayed; what problem the cleanup is meant to solve.
- **Shared-family limitation:** three personas agreeing is not independent corroboration or verification.
- **Isolation:** workers were instructed to read only permitted files; the orchestrator did not audit their reads.
