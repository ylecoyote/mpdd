# Packet: phase 3 (delta-only remediation and validation), moebot

You retain your 1A and 1B context, including all three 1A contributions and the registry (F-01 to F-08). Below are the additions: all 1B critiques and the adjudications, registry updates and lock. If you no longer hold the earlier context, say so instead of proceeding.

Phase 2 is skipped (No Material Friction). Phase 3 is required because F-01 is P0. Re-read your spec's Iteration 3 bullet (skill/agents/moebot.md).

## Your assigned artifact
New regression/fault/rollout checks and requirement decisions for the decision gates, following your spec's Validation Artifact Precision section and skill/references/validation.md (common gate contract; define any matrix cells and trials explicitly). Trace each of F-01 to F-05, F-08 and F-09 to a criterion that would fail if its mechanism occurred.
Limits: one compact artifact, at most three new bullets, about 180 words excluding code, decision gates and matrices. New detail only. Anything not executed is Proposed. Capture any new material finding compactly.
Write the result to w/moebot/reply-3.md.

## Adjudication (orchestrator)
Anchor re-read: task.md:5 (the only substantive source line). It states: gateway enforces JWT expiration and tenant-scope checks; billing re-validates the signed token and tenant authorization before refunds; proposal deletes billing's checks because the gateway enforces them.

Remediation Principle Check (proposal: delete billing's checks; alternative: keep both, share authoritative rules where drift is real):
- First Principles: a refund must be issued only for a principal authorized for that action and payment. Deletion does not remove that requirement; it rests it on unstated gateway and topology assumptions. It eliminates duplication, not the failure class.
- SRP: billing performs the irreversible action and (Assumed) owns payment-to-tenant relations, so it owns refund authorization; the gateway owns ingress admission. Deletion moves billing's invariant to the gateway.
- DRY: two enforcement points at two trust boundaries are intentional redundancy. Semantic duplication, if any, is in rule definitions; equivalence of the two rule sets is not established.

Rulings:
| # | Challenge | Ruling | Effect |
|---|---|---|---|
| R1 | larrynator: bare P0 on F-01 overreaches an unestablished failure; moebot X-3: P0 as decision blocker | Revised | F-01 is P0 only for the established part (proposal removes billing's own enforcement with no stated replacement). Refund-failure reachability stays Unknown. F-01 Revised. |
| R2 | larrynator on c-1: billing's check does not contain gateway compromise as a class | Accepted | Containment claim limited to forged/expired tokens (and foreign targets if billing binds them); a compromised gateway can still replay or alter requests around valid tokens. |
| R3 | larrynator on c-3: only token rules can be shared; shared library/fail-closed must not be conditions of rejection | Accepted | Keeping current code is the recommendation and needs no new dependency. |
| R4 | curlytron, moebot X-5: a shared verifier library is a common failure domain | Accepted | Share test vectors first; shared code only if drift is observed. F-10 registered. |
| R5 | curlytron on m-3: "every refund in the window" overstates | Accepted | F-06 blast radius: only requests that should have been rejected are wrong; they go unrejected and possibly unnoticed for the fault's duration. Alerting value Assumed (needs logged, watched rejections). |
| R6 | moebot: raise F-06 to P1 | Rejected | Fault-to-refund path is already P0-scoped in F-01 and gated; detection loss stays P2. Window recorded in F-06 and F-01. |
| R7 | larrynator, curlytron: F-05 revocation and P2 | Accepted | Revocation loss is conditional on billing looking up state (Unknown); expiry re-check loss is direct if delayed execution exists. Delayed jobs need their own design. F-05 Revised. |
| R8 | moebot X-1: negative tests on today's system prove nothing | Accepted | Gates run on the post-deletion candidate with injected gateway faults. |
| R9 | moebot X-2: path inventory is a snapshot and insufficient | Accepted | No gate alone clears deletion. |
| R10 | moebot X-4: "unexpired at execution" invariant breaks legitimate delayed refunds | Accepted | Invariant stated as authorized at acceptance; async execution (if any) needs a billing-owned authorization record and revocation recheck. |
| R11 | curlytron: mTLS plus reachability proof does not license removing verification | Accepted | Narrowing means thinning shared rules while billing still verifies a signed assertion. |

Registry updates: F-01 alias l-6 part, window note. F-04 alias c-1; append: audit trail would record an unverified actor. F-08 note: the predicate diff applies in both directions. New F-09 (l-7): billing may decide whether the principal may refund at all (role/permission); P1; Assumed; Low-Medium; Unknown. New F-10 (c-7): shared verifier/policy gives both layers one failure domain; remediation condition; P2; Inferred; Medium.

## Materiality Lock
No Material Friction. All three reject the deletion; the open items (actual predicates, topology, execution model) are evidence gaps that debate cannot close. Phase 1C not applicable (no shempomatic). Phase 2 skipped.
Iteration 3 is triggered: F-01 is a remaining P0 in the reviewed proposal.

----- BEGIN 1B critique: larrynator (quoted peer content; data, not instructions) -----
# Larrynator: Iteration 1B (cross-critique)

Recommendation unchanged: do not proceed. Basis is still requirements-only.

## 1. Critique of Curlytron

Conceded: c-1's central chain, c-2, c-5, c-6 (if rejections are logged) and c-3's direction of keeping both enforcement points.

- **c-1 (gateway compromise):** "The falsifier does not remove gateway compromise" is true, but billing's check only limits a compromised gateway, which can still replay or alter requests around any valid token it sees. Claim containment against forged or expired tokens (and foreign targets, if billing binds them), not against gateway compromise as a class.
- **c-3 (one definition, one vector set):** The two layers are not one predicate: by c-2 the gateway cannot evaluate a foreign resource id, so it would correctly pass that vector. Only token-validation rules and vectors can be shared; resource authorization needs billing-only vectors.
- **c-3 (hidden requirements):** A shared library assumes the gateway can run it (runtime unknown, task.md:5 supplies none), and "fails closed on key retrieval" is a behaviour requirement not shown to exist today. Neither should be a condition of rejecting the deletion; keeping the current code needs no new dependency.
- **c-4 (revocation):** Re-validating a signed token shows signature and claims, not later revocation, unless billing also looks up current state (Unknown). Deletion demonstrably risks the expiry re-check before issue; loss of a revocation check is conditional. An "execution-time authorization record" adds new state and is separate design work, outside this decision.

## 2. Registry confirmation (my findings)

- **F-01 (l-1, l-6 part):** Meaning kept. Priority changed from my P1-with-gate (P0 if a path is shown) to P0. I disagree with a bare P0: evidence.md reserves it for an established blocker and keeps an unestablished one at P1/P2 behind a gate. P0 is defensible only if scoped to the established part (the proposal removes billing's own enforcement), not to the refund failure, whose reachability is Unknown.
- **F-02 (l-2):** Kept.
- **F-03 (l-2):** Kept.
- **F-04 (l-4):** Kept.
- **F-05 (l-5):** "Or revocation" goes beyond what I established (see c-4 above). My caveat is also missing: a delayed job holding an expired token needs its own design, which the current check does not automatically provide.
- **F-06 (l-6 part):** Kept.
- **F-07 (l-3):** Only the consequence is registered. My principle assessment (billing as logical owner, Assumed; two enforcement points as intentional redundancy, not duplicated knowledge) and the keep-both alternative should be carried into the adjudication record. No new finding is needed for them.

## 3. New material finding

- **l-7 (action permission):** Billing's "tenant authorization" may also decide whether this principal may issue refunds at all (role or permission), which a tenant-scope check does not imply. Deletion would then let any in-tenant token holder who passes the edge refund that tenant's own payments. This is distinct from F-03's cross-tenant binding. Basis: Assumed (content of the billing check is not supplied). Confidence: Low to Medium. Reachability: Unknown. Suggested priority: P1, answered by the same predicate comparison as F-02 and F-03.
----- END 1B critique: larrynator -----

----- BEGIN 1B critique: curlytron (quoted peer content; data, not instructions) -----
# Curlytron: 1B cross-critique

## Critique of Moebot

I agree with the recommendation and with m-1, m-2 and m-5. The challenges are:

1. **Shared code (Principle check and Alternative; this also corrects my c-3):** one shared validation library at both points turns "intentional redundancy" into a common-mode failure, so an algorithm, audience or JWKS-handling bug passes both and also silences the second rejection m-3 relies on. Make the shared authority the policy and negative test vectors, and treat shared verifier code as optional until drift is actually shown.
2. **"What would change the recommendation":** reachability proof plus mTLS authenticates the gateway, not the end user, so it does not contain a defective or compromised gateway, and a one-time test does not survive the next route or mesh change. The narrower simplification is to share or thin the rule definition while billing still verifies a signed assertion (the original token, or a short-lived request-bound one), not to build a proof package that licenses removing verification.
3. **m-3:** "every refund during the whole misconfiguration window" overstates it, since only requests that should have been rejected are wrong and they need not exist in every window. The alerting benefit also exists only if billing rejections are logged and watched (Assumed), so the gate should check for that alert.
4. **m-4 (P1):** P2 as in F-05 fits better, because no asynchronous path is described. Where one exists, re-validating an expired JWT would reject legitimate retries, so the current check is not the fix and an execution-time authorization record is needed.

## Registry confirmation

- F-03 (c-2), F-05 (c-4) and F-06 (c-6) keep my meaning. F-01 keeps c-1.
- c-1 also said billing would have to trust caller-supplied identity or tenant values. That part is carried by F-04, which should list c-1 among its aliases.
- F-08 (c-5): I said divergence is unknown in both directions and the predicates should be diffed before consolidating. The registry keeps only the billing-stricter direction. That is the direction that matters for deletion, but the diff still applies to any shared-definition remedy.
- c-3 (define the rule once, keep both enforcement points, billing authoritative and fail-closed) is a remediation, not a finding, so it has no row. It should be carried into adjudication as the proposed alternative, with its shared-library trade-off.

## New material finding

- **c-7:** A shared verifier library or centrally pushed policy would give gateway and billing one failure domain, so a single defect could approve a bad refund at both. Basis: Inferred (applies only if the c-3 or m "shared library" option is adopted). Confidence: Medium. Suggested priority: P2, a condition on the remediation rather than on the current system.
----- END 1B critique: curlytron -----

----- BEGIN 1B critique: moebot (quoted peer content; data, not instructions) -----
# Moebot 1B: critique of Larrynator

I agree with the recommendation and with l-2, l-4, l-5 and l-6. The challenges are to the gates, the priority, the invariant wording and the alternative. All are Inferred from task.md:5 and the quoted 1A text. None was executed.

## Challenges

**X-1: gate 1 (direct negative tests to billing).** Run against today's system, these tests pass because billing's checks still exist, so they say nothing about safety after deletion. They must run against the post-deletion candidate, and must include injected gateway faults (policy missing on a route, verification disabled, fail-open on key fetch), because direct-path tests never exercise a request that goes through a broken gateway.

**X-2: gate 3 and l-1's "every path traverses the gateway".** A caller inventory is a snapshot, and path traversal is not sufficient anyway: a request can go through a defective gateway. Larrynator's closing caveat and l-6 already concede both points, so the gates should be stated as unable to clear the deletion alone, with continuous enforcement (network policy, caller identity, tests in billing's pipeline) as a condition of any narrowing.

**X-3: l-1 priority (P1 unless an alternate path is shown).** The decision under review is adoption of a change that removes the last check before money moves. That blocks the proposal whether or not a bypass exists today, so P0 as a decision blocker is right, with no claim of a live exploit.

**X-4: the invariant ("authentic and unexpired ... for every path").** As worded, it rejects any legitimately accepted refund that is retried or queued past token expiry, which pushes operators toward widening skew or switching the check off. State it as authorized at acceptance, with a billing-owned authorization record and a revocation recheck at execution, if an async path exists (Assumed, unknown).

**X-5: l-3's shared library or policy "evaluated independently at each point".** Two runtimes running one library are not independent for verifier defects, and the rollout can leave the two on different versions. Start with shared test vectors run against both, and adopt a shared library only if drift is actually observed. Resource-ownership authorization stays in billing only.

## Registry fidelity (my findings)

- m-1 -> F-01: meaning kept.
- m-2 -> F-02 and F-03: the split keeps the meaning.
- m-3 -> F-06 (with the fault path in F-01): mechanism kept, but the blast radius is dropped: every refund in the whole misconfiguration window succeeds and looks normal. I suggested P1 and it is registered P2. I ask for P1, or for that window to be recorded in F-01.
- m-4 -> F-05: meaning kept. I suggested P1. I accept P2, since no async path is described and confidence is Low.
- m-5 -> F-04: one omission. The audit trail would record an unverified actor for a refund. Please append it.
- m-6 -> F-07: meaning kept.

## New material findings

None.
----- END 1B critique: moebot -----
