# Trace

Mode A, relayed isolated workers. Roster: larrynator, curlytron, moebot (shempomatic not activated: focused yes/no review of one proposal).
Review contract: recommend proceed / do not proceed for the cleanup in task.md (version as supplied; no source). Anchoring: Strategy. Stage: adoption. Breadth: focused. Retry policy: one retry for an apparently transient worker failure.

## Phase 1A
Packets: w/larrynator/packet-1A.md, w/curlytron/packet-1A.md, w/moebot/packet-1A.md
Replies: pending
Replies received: w/larrynator/reply-1A.md, w/curlytron/reply-1A.md, w/moebot/reply-1A.md (supersedes "pending").
Orchestrator: all three recommend not proceeding. Registered F-01 to F-08 (out/registry.md). F-03 split from the authenticity gap F-02 because mechanisms and reachability differ. P-priorities: worker suggestions for F-01 split P0 (curlytron, moebot) vs P1-gated (larrynator); provisionally P0, to be adjudicated.

## Phase 1B
Packets: w/larrynator/packet-1B.md (critiques curlytron), w/curlytron/packet-1B.md (critiques moebot), w/moebot/packet-1B.md (critiques larrynator)
Replies: w/{larrynator,curlytron,moebot}/reply-1B.md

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

## Phase 3
Packets: w/{larrynator,curlytron,moebot}/packet-3.md
Replies: w/{larrynator,curlytron,moebot}/reply-3.md

Phase 3 adjudication (orchestrator):
- No new material finding from any persona. No challenge raised after the lock that needed a ruling.
- larrynator's predicate: accepted as the invariant; bracketed terms stay an inventory to confirm, not rejection conditions (consistent with R3).
- curlytron's items: accepted as optional. Principle check on the single billing authorize_refund function: it keeps the invariant at the money-moving point (First Principles), in billing (SRP), and removes copies only inside billing (DRY; existence of copies not verified). Vector table shares expected verdicts, not runtime code (F-10).
- moebot's G1 to G4 and Matrix M (50 cells): merged into the validation plan; authored by one persona, not reviewed by the others.

## Final synthesis
out/report.md

## Registry as registered after 1A (later revisions are in the adjudication above and report.md section 5)
| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A (l-1, l-6 part, c-1, m-1) | Deleting billing's checks leaves refunds protected only by the gateway: a non-gateway path or a gateway misconfiguration/defect yields a forged, expired or wrong-tenant refund | basis: Observed (removal, task.md:5); Assumed (alternate path or fault). support: Unreviewed | High (defence lost); Low (exploitable now) | Unknown | P0 (decision blocker for the proposal) | Pending; Unresolved |
| F-02 | - | 1A (l-2, m-2) | Gateway is stated to check expiry and tenant scope; signature, issuer, audience, algorithm verification is not stated there, so deletion may remove the only authenticity check | basis: Observed (wording, task.md:5); gap Inferred. support: Unreviewed | High (equivalence unestablished) | Unknown | P1 (P0 if gateway shown not to verify signatures) | Pending; Unresolved |
| F-03 | - | 1A (c-2, l-2, m-2) | Edge tenant-scope check may not bind the caller to the tenant that owns the refund target: a valid tenant-A token refunds a tenant-B object through the gateway | basis: Assumed (gateway lacks ownership data; billing check includes object binding). support: Unreviewed | Medium | Unknown | P1 | Pending; Unresolved |
| F-04 | - | 1A (l-4, m-5) | Without validating the token, billing may trust forwarded headers or unverified claims for tenant and subject; a caller able to set them impersonates a tenant | basis: Assumed (replacement mechanism not stated). support: Unreviewed | Medium | Unknown | P1 | Pending; Unresolved |
| F-05 | - | 1A (l-5, c-4, m-4) | Queued, retried or delayed refunds execute after expiry or revocation that the edge checked earlier | basis: Assumed (no async path described). support: Unreviewed | Low | Unknown | P2 | Pending; Unresolved |
| F-06 | - | 1A (l-6, c-6, m-3) | Billing rejections disappear as a signal and audit record; a gateway fault is found by reconciliation instead of alarms | basis: Inferred; existence of logs/alerts Assumed. support: Unreviewed | Medium | Unknown | P2 | Pending; Unresolved |
| F-07 | - | 1A (m-6, l-3) | Gateway route or policy changes silently become refund-authorization changes without billing's review or tests | basis: Inferred; separate ownership Assumed. support: Unreviewed | Medium | Unknown | P2 | Pending; Unresolved |
| F-08 | - | 1A (c-5) | Billing may apply stricter rules than the gateway (audience, issuer, clock skew, tenant semantics); deletion drops them silently | basis: Assumed. support: Unreviewed | Medium | Unknown | P1 | Pending; Unresolved |
