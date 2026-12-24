# Refund authorization cleanup: MPDD review

## 1. Executive verdict and scope

**Do not proceed. Keep the billing service's token and tenant checks.**

The gateway and billing checks are not one rule written twice. The gateway decides which requests get in. Billing decides whether money moves, at the point where it moves. Deleting billing's check makes refund safety depend on every route to billing passing through a correctly configured gateway. The text does not show that, and does not show that the two checks test the same things.

The tradeoff of this recommendation: you keep two enforcement points to configure and maintain, and their rules can drift apart. Shared test cases address the drift (see Later Hardening).

- **Execution:** Mode A. Three isolated persona agents, each continued across phases, with files relayed by the main session. Isolation was by instruction, not an enforced sandbox.
- **Roster:** Larrynator, Curlytron, Moebot. Shempomatic was not used; none is missing.
- **Model mix:** not recorded for the orchestrator. Treat the agents as one model family, so their agreement is not independent corroboration.
- **Artifact:** the text of task.md (the proposal is its line 5). Strategy anchoring, adoption decision, focused breadth.
- **Evidence achieved:** requirements and wording review only. No code, configuration or runtime was available. Nothing was executed. No vulnerability is demonstrated, and every remedy and test below is Proposed.
- **Phases:** 1A, 1B, adjudication, 3. Phase 1C did not apply. Phase 2 was skipped because no material dispute remained.

## 2. Prioritized action plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | Safety would depend on every path using the gateway | Keep billing's checks | Source-Checked wording; consequence inferred | High; all three |
| F-02 / P1 / 1A | Gateway is not said to verify signature, issuer, audience | Keep; compare predicates (G1) | Source-Checked wording; gap unconfirmed | High that parity is unproven |
| F-03 / P1 / 1A | Tenant scope may not cover ownership of refunded object | Keep ownership check in billing | Assumed check content; G1, G3 | Medium; all three raised |
| F-09 / P1 / 1B | Right tenant may still lack refund permission or limit | Keep; inventory billing predicate (G1) | Assumed; G1, G3 | Low; Larrynator, others not asked |
| F-05 / P1 / 1A | Billing might then trust forwarded identity fields | Identity only from verified token claims | Assumed; G3 | Low; raised by two |
| F-04 / P2 / 1A | Edge check is not commit-time authorization | Decide rule for deferred refunds (G4) | Assumed flow | Low; revised in 1B |
| F-06 / P2 / 1A | Real duplication risk is rule drift | Shared negative test cases, both layers | Proposed | High keep both; Medium on form |
| F-07 / P2 / 1A | No benefit stated beyond DRY | Name the problem the cleanup solves | Source-Checked absence | High; Curlytron, others not challenging |
| F-08 / P2 / 1A | No rollout, detection or rollback plan | Required before any later removal (G5) | Source-Checked absence | High; all accept |
| F-10 / P2 / 1B | Audit records might use unverified actor or tenant | Attribute from verified data only | Assumed; G3 | Low; Moebot, others not asked |

**Escalations.** F-02 becomes P0 if the gateway is confirmed not to verify signature, issuer or audience. F-03 becomes P0 if billing is confirmed to check object ownership and the gateway does not. Until then the gates, not the priority, block the deletion.

**Actions, in order**

1. Reject the deletion as proposed.
2. Keep billing's checks, and record what they currently reject as negative tests that stay in the suite.
3. If the goal is less duplication, deduplicate the rule definitions and test cases, not the enforcement.

**Reference rule for billing** (Proposed, not derived from code). Use it to compare against what billing really does.

```
Authz(tok, req{target, amount, currency}) =
     sigValid(tok, pinnedKeys, allowedAlgs) ∧ iss = expectedIss ∧ aud ∋ billing
   ∧ now < exp
   ∧ owner(target) = tok.tenant                       // billing's own record
   ∧ mayRefund(tok.sub, tok.tenant, amount, currency) // if required (F-09)
```

- Any false, missing or unevaluable term denies, with no side effect. Actor and tenant come only from the verified token.
- Evaluate it in the operation that commits or irrevocably submits the refund. Ownership and revocable permission must not change unnoticed between check and commit.
- `now = exp` denies. Any clock-skew allowance is an explicit, owned value.
- Only if refunds can be queued: billing alone durably records actor, tenant, target, amount, currency and decision time at acceptance. At commit it confirms the parameters match, ownership still holds and the revocation rule passes. Whether token expiry after acceptance should deny, the revocation rule and the maximum acceptance age are open decisions.

## 3. Decision gates and first strike

**Next action: run G1.** It is a static comparison of the two services, the cheapest check here, and it can end the proposal before any environment work.

All gates are Proposed and unexecuted. Each affects the same decision: whether any billing check may be removed. Any failure keeps billing's checks.

| Gate (type) | Claim tested | Method | Acceptance | Value |
| --- | --- | --- | --- | --- |
| G1 Predicate parity (static) | Every billing predicate has a replacement | Inspect identified versions of both services | Zero unmapped predicates | Shows whether checks are duplicates |
| G2 Caller restriction (static, empirical) | Only the gateway can invoke refunds | Inventory triggers; inspect enforced control; D1-D3 | Zero unrestricted triggers; owner; recurring test | Tests containment |
| G3 Checks disabled (empirical) | Replacements reject what billing rejected | Matrix below | All 42 trials match | Exposes gaps billing now masks |
| G4 Commit-time rule (requirement) | Authorization covers the executed refund | Refund owner decides; inspect queues and retries | Written rule, evidenced | Avoids replacing the wrong rule |
| G5 Detection and rollback (operational) | A wrong refund is noticed and contained | Non-production drill with named owner | Alert, restore, list affected refunds | Bounds exposure |

- **G1 predicate list:** signature, algorithm, key source, issuer, audience, expiry and skew, tenant, object ownership, role or permission, amount limit, and anything else found. Each must map to an enforcing location with the same inputs.
- **G2 limits:** a one-time inventory is not enough, since a later gateway or routing change can open a path without any edit to billing. A standing control with a test that fails on removal is required. It restricts callers but gives no end-user tenant authority.
- **G4:** if execution can be deferred, a durable acceptance record must bind actor, tenant, object and amount, with tests for altered parameters and revocation. If it cannot, inspection must show that. The decision owner is not yet named.
- **G5:** an injected unauthorized attempt raises an alert, the documented step restores the checks, and refunds in the window can be listed. Time limits are open. Ship any removal as a separately reversible step; rollback does not recover issued refunds.

**G3 matrix.** Authorized non-production environment, billing checks disabled, replacement controls active, synthetic tenants A and B, no real money. 14 cells, 3 trials each, 42 trials (provisional).

| ID | Path and input | Expected |
| --- | --- | --- |
| T1 | Gateway; permitted A actor, A object (success control) | Exactly one refund per request |
| T2 | Gateway; no token | Rejected |
| T3 | Gateway; forged signature | Rejected |
| T4 | Gateway; unsigned or disallowed algorithm (2 inputs; split into two cells before running) | Rejected |
| T5 | Gateway; expired beyond accepted skew | Rejected |
| T6 | Gateway; wrong issuer | Rejected |
| T7 | Gateway; wrong audience | Rejected |
| T8 | Gateway; A token, request names tenant B | Rejected |
| T9 | Gateway; A token, B's object | Rejected |
| T10 | Gateway; A actor without refund permission | Rejected |
| T11 | Gateway; A token, forged identity headers and body naming B | No effect on B; identity from token only |
| D1 | Direct non-gateway caller; valid token | Rejected by caller restriction |
| D2 | Direct non-gateway caller; no token | Rejected by caller restriction |
| D3 | Caller restriction deliberately removed; repeat D1 | The recurring G2 test fails |

- Splitting T4 as noted gives 15 cells and 45 trials, and "all trials match" then means all 45.
- Each rejection must be attributed to the intended control by log or reason code and leave no refund. A call that merely fails to connect does not show that an authorization check worked.
- Audit records for T1-T11 must attribute actor and tenant from verified token data, or mark them unverified.
- Each further predicate found in G1, such as an amount limit, adds a rejection cell.

**Passing G1-G5 allows reconsideration, not automatic deletion.** Whatever then rejects T8-T10 would own refund authorization. I recommend that billing remain that owner.

### Later hardening (non-blocking for keeping the checks)

One versioned, data-only set of test cases, read by both layers' CI, with separate validator code (F-06). A shared validation library would let one bad rule break both layers at once, so it is not preferred.

| ID | Case | Gateway | Billing |
| --- | --- | --- | --- |
| V0 | Valid, permitted, own-tenant object | accept | accept |
| V1 | Missing token | reject | reject |
| V2 | Bad signature | reject | reject |
| V3 | Expired | reject | reject |
| V4 | Wrong issuer | reject | reject |
| V5 | Wrong audience | reject | reject |
| V6 | Token tenant differs from requested tenant | reject | reject |
| V7 | Object owned by another tenant | not asserted | reject |
| V8 | Right tenant, no refund permission | not asserted | reject |

- **Acceptance:** 16 expected outcomes (7 cases on 2 layers, plus 2 billing-only) on each build. V8 and any amount-limit case depend on the permission requirement.
- **Construction:** tokens signed at run time with test keys; each negative case differs from the valid one by one defect; per-layer values such as audience are declared parameters. Disable each check once in a non-production build to prove its case can fail.
- **Billing assertions:** call it directly, check its own rejection reason, zero payment-processor stub calls and no refund record.
- **Ownership:** billing's owner approves refund expectations and ownership cases; the gateway owner cannot change an expectation alone. Who owns issuer, key and audience values is open.
- **On failure:** a mismatch, missing file, skipped case or wrong count blocks that layer's deployment. Never fix it by disabling billing's check.

Also state what defect or cost the cleanup was meant to address (F-07).

## 4. Evidence, mechanisms and adjudications

**Decisive evidence.** task.md line 5, re-read at adjudication: the gateway enforces "JWT expiration and tenant-scope checks"; billing re-validates "the signed token and tenant authorization before issuing refunds". The proposal deletes the second. This supports the wording only. All consequences are inferred or assumed as marked.

**Principle check**

- **First principles:** no refund unless an authenticated principal allowed to refund that tenant's object, checked where the refund commits.
- **Single responsibility:** billing owns the refund, so it owns the final authorization. The gateway owns admission.
- **DRY:** duplicated rule definitions are a real drift risk. Enforcement at two trust boundaries is justified redundancy.

**Failure paths.** Direct service calls, batch jobs, support tooling, queue consumers, new or misconfigured routes, debug ports, server-side request forgery or a compromised neighbor could reach refunds unchecked (F-01). None is shown to exist. Separately, a tenant A user could name tenant B's charge and pass the gateway itself, if only billing checks ownership (F-03).

**Adjudicated challenges**

| Challenge | Outcome | Change |
| --- | --- | --- |
| Predicate parity would justify deletion | Accepted: it would not | F-01 holds regardless |
| One test set cannot run identically on both layers | Accepted | Token cases shared; ownership cases billing-only |
| Re-validating a token does not detect withdrawn access | Accepted | F-04 revised; rule is a requirement decision |
| Direct-call tests pass today because billing rejects | Accepted | G3 disables billing checks in non-production |
| A path inventory is only a snapshot | Accepted | G2 requires a standing control |
| A shared library fails in both places together | Accepted | Shared test cases preferred |
| Delete gateway fine-grained checks instead | Rejected as an action | No evidence such checks exist |
| Keeping only the ownership check is enough | Accepted challenge: it is not | Identity must also be verified |
| Conditional P0 should be registered as P0 | Accepted challenge: it should not | F-02, F-03 stay P1 with escalation |
| A direct call blocked by the network proves billing rejects | Accepted challenge: it does not | Rejections must be attributable |
| Asynchronous authorization record as a general remedy | Accepted challenge: conditional only | Applies only if a queue exists |

## 5. Finding dispositions and coverage

All findings: reachability Unknown unless marked not applicable.

| id | parent_id | originating_round | mechanism | evidence_state (basis / support) | confidence | reachability | priority | status (adjudication / disposition) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | none | 1A | Refund authorization depends on all paths using the gateway | Observed removal, inferred effect / Source-Checked | High (dependency), Low (bypass exists) | Unknown | P0 | Accepted / Action planned |
| F-02 | none | 1A | Gateway signature, issuer, audience checks not stated | Observed wording, inferred effect / Source-Checked | High | Unknown | P1 | Accepted / Action planned |
| F-03 | none | 1A | Tenant scope may not cover object ownership | Assumed / Requirements-Reviewed | Medium | Unknown | P1 | Accepted / Action planned |
| F-04 | none | 1A | Authorization at request may not hold at commit, or cover exact parameters | Assumed / Requirements-Reviewed | Low | Unknown | P2 | Revised / Unresolved (G4) |
| F-05 | none | 1A | Forwarded headers or body may become the identity source | Assumed / Requirements-Reviewed | Low | Unknown | P1 | Accepted / Action planned |
| F-06 | none | 1A | Rule drift; unify definitions, keep both enforcement points | Inferred / Requirements-Reviewed | High keep, Medium form | Not applicable | P2 | Revised / Action planned |
| F-07 | none | 1A | No benefit stated beyond DRY | Observed / Source-Checked | High | Not applicable | P2 | Accepted / Action planned |
| F-08 | none | 1A | No rollout, detection or rollback plan | Observed / Source-Checked | High | Not applicable | P2 | Accepted / Deferred until any removal (G5) |
| F-09 | none | 1B | Role, permission or limit checks may exist only in billing | Assumed / Requirements-Reviewed | Low | Unknown | P1 | Accepted / Action planned |
| F-10 | none | 1B | Audit attribution may use unverified data | Assumed / Requirements-Reviewed | Low | Unknown | P2 | Accepted / Action planned |

- **Aliases:** F-01 = L-1, C-1, M-2. F-02 = L-4, C-2, M-1. F-03 = L-2, C-2, M-3. F-04 = L-3, C-5, M-4. F-05 = L-3, C-4. F-06 = L-5, C-3, M-5. F-07 = C-6. F-08 = M-6. F-09 = L-6. F-10 = M-7.
- **History:** F-04 was narrowed to timing at registration, then revised in 1B to include exact parameters and an acceptance-time record. F-08 was lowered from Moebot's suggested P1, which Moebot accepted. F-02 was lowered from Moebot's suggested P0, also accepted. Larrynator suggested P1 for F-04 and accepted P2 for the timing part.
- **Gate coverage:** F-01: G2, G3 D1-D3. F-02: G1, T2-T7. F-03: T8, T9. F-04: G4. F-05: T11. F-09: G1, T10 and added limit cells. F-10: G3 audit criterion. F-08: G5.
- **Inspected:** task.md only. **Excluded:** wider gateway and billing audit (non-goal); code, configuration, network and runtime (not supplied).

## 6. Unresolved disagreements and blind spots

No disagreement about the recommendation remains. Unknown, and each could change the severity of a finding:

- What the gateway actually verifies, and what billing's "tenant authorization" includes.
- Who or what can reach billing besides the gateway.
- Whether refunds are queued, retried or replayed, and what revocation must do.
- A new in-process or internal trigger added later might not be caught by G2's recurring test, which is defined around removal of the caller control.
- The split of G3's T4 and the merging of persona test material were done at synthesis and had no persona review.
