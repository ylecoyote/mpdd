# MPDD trace: refund authorization cleanup

## Review contract
- Outcome: recommend whether to proceed with the proposal in task.md.
- Artifact: task.md as supplied; no source code or runtime evidence. Proposal statement is at task.md:5.
- Breadth: focused. Stage: adoption. Anchoring: Hybrid.
- Mode A, relayed workers. Roster: Larrynator, Curlytron, Moebot. Shempomatic not added (bounded accept/reject decision, no greenfield request).
- Model family: chosen by the relaying main session; not visible to the orchestrator.
- Retry policy: one retry for a transient worker failure.
- Resources confirmed read: SKILL.md, three persona specs, evidence.md, validation.md, reporting.md.

## Finding registry (initialized before 1A, empty)
id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status

## Phase 1A
- larrynator: packet w/larrynator/packet-1A.md, reply w/larrynator/reply-1A.md (received)
- curlytron: packet w/curlytron/packet-1A.md, reply w/curlytron/reply-1A.md (received)
- moebot: packet w/moebot/packet-1A.md, reply w/moebot/reply-1A.md (received)

Adjudication at registration: duplicates merged before canonical IDs were assigned (aliases kept). Priorities assigned by the orchestrator: F-01 set P1 with a gate rather than the suggested P0, because a non-gateway path is assumed, not established. F-06 set P1 because it is the proposal's only stated justification. No concepts (Shempomatic inactive).

## Finding registry after 1A
id | parent_id | originating_round | mechanism | evidence_state (basis; support) | confidence | reachability | priority | status
F-01 | - | 1A | Deleting billing's checks leaves any non-gateway path to the refund operation with no signature, expiry or tenant check (aliases L-1, CU-1, M-1) | removal Observed, existence of a path Assumed, consequence Inferred; Unreviewed | High that the defence is lost | Unknown | P1, gate-held (Larrynator suggested P0) | Pending; Unresolved
F-02 | - | 1A | Billing's "tenant authorization" may include target-resource ownership that the edge "tenant-scope check" does not; deletion then allows cross-tenant refunds through the gateway (L-2 part, CU-2, M-2 part) | wording difference Observed, object-level check Assumed; Unreviewed | Medium | Unknown | P1 (P0 if billing's is the only ownership check) | Pending; Unresolved
F-03 | - | 1A | After deletion billing may take tenant or actor from unverified claims, forwarded headers or body fields; wrong-tenant refunds and wrong audit actor (L-2 part, CU-5, M-2 part) | Inferred; Unreviewed | Medium | Unknown | P1 | Pending; Unresolved
F-04 | - | 1A | A gateway misconfiguration, regression or fail-open (new route without policy, rewrite change, rollback, key or audience handling) has no downstream catch (L-5, M-3) | Inferred (L-5: Assumed); Unreviewed | Medium | Unknown | P1 | Pending; Unresolved
F-05 | - | 1A | If refunds are queued, retried or delayed, expiry or revocation checked only at the edge is stale at execution (L-4, CU-4, M-4) | Assumed; Unreviewed | Low | Unknown | P2 | Pending; Unresolved
F-06 | - | 1A | The DRY rationale is misapplied: one authoritative rule definition does not require one enforcement point; unify the definition (shared library or shared test vectors), keep both checks (L-3, CU-3) | Inferred; Unreviewed | High on the premise error | Not applicable | P1 (Curlytron suggested P2 for the unification) | Pending; Unresolved
F-07 | - | 1A | Deleting the checks may delete denial logs and negative tests, removing bypass detection; rollback needs a redeploy (M-5) | Inferred; Unreviewed | Medium | Unknown | P2 | Pending; Unresolved

## Phase 1B
- larrynator (critiques curlytron): packet w/larrynator/packet-1B.md, reply w/larrynator/reply-1B.md (received)
- curlytron (critiques moebot): packet w/curlytron/packet-1B.md, reply w/curlytron/reply-1B.md (received)
- moebot (critiques larrynator): packet w/moebot/packet-1B.md, reply w/moebot/reply-1B.md (received)

## Adjudication (anchor task.md:5 re-read; it supports what the proposal says, not how any system behaves)

### Remediation Principle Check (written before the rulings it supports)
- Deletion. First Principles: the requirement is no refund without a currently valid principal authorized for that tenant's payment; deletion removes code at the point of effect and eliminates no failure class. SRP: billing owns refunds and so owns refund authorization; deletion moves that to an edge component. DRY: enforcement at two trust boundaries is justified redundancy; no divergent or duplicated rule definition has been shown.
- Optional unification of the rule definition (shared verifier or shared test vectors): addresses logic drift only; billing stays the owner of refund authorization; a shared library adds release coupling and a shared failure domain. Not required for the decision.
- Audience-bound internal credential (Larrynator's condition for changing view): adds an issuer, key rotation, replay handling and a new outage mode. Not part of this proposal; not assessed further or selected.

### Challenges and rulings
| # | By -> target | Challenge | Ruling and basis |
|---|---|---|---|
| A1 | Larrynator -> F-06 | Unification does not remove all drift (keys, audience, versions, route attachment) | Accepted: a shared definition cannot govern deployment state. F-06 narrowed to logic drift |
| A2 | Larrynator -> F-04 gates | No gate fails on a fail-open or unprotected route | Accepted: 1A direct-call and parity gates test present configuration only. Fault gate G3 added |
| A3 | Larrynator, Curlytron -> F-03 gates | No gate sends a tenant or actor that disagrees with the token | Accepted: case N7 added |
| A4 | Larrynator -> F-01 gate | One test position does not show other callers are refused; assert no side effect | Accepted: per-identity paths in G2 |
| A5 | Larrynator -> F-05 gate | "A stated outcome" can be satisfied by "refund anyway" | Accepted: G4 expects refusal unless a named owner decides otherwise |
| A6 | Curlytron -> Moebot gates | Passing gates would change nothing; reject the deletion outright | Accepted: deletion rejected; gates apply to any replacement proposal |
| A7 | Curlytron -> F-04 | Retained check can alert on gateway-admitted, billing-denied requests | Accepted as hardening; blind to faults both layers share |
| A8 | Curlytron -> F-05 | Retention covers expiry only if checked at execution, and not revocation without current state | Accepted: task.md:5 states neither. F-05 revised |
| A9 | Moebot -> F-01 (L-1 invariant) | "Passed the gateway" is too weak a redundancy test | Accepted: reachability proof alone does not clear deletion. Registered F-01 unchanged |
| A10 | Moebot -> F-01 gate | Network policy could pass the test while billing validates nothing | Accepted: record the refusing component; test with the network control absent (G3 X3) |
| A11 | Moebot -> L-1 alternative | Internal credential is not a cheap swap | Accepted: see principle check |
| A12 | Moebot -> L-2 wording | "Must take tenant from unverified input" overstates | Accepted: registry already says "may"; F-03 unchanged |
| A13 | Moebot (fidelity) -> F-04 | Silent failure and ownership shift were dropped | Accepted: restored to F-04 |
| A14 | Larrynator (fidelity) -> F-04 | Billing audience validation is unknown; note was dropped | Accepted: restored to F-04 |

### Priorities
- F-01: all three now P1, gate-held (Larrynator withdrew P0).
- F-06: finding stays P1 (sole stated justification); the unification work is P2. Moebot dissents: the premise error adds no runtime harm beyond F-01 to F-04.

### Registry after adjudication (late findings M-6 -> F-08, CU-6 -> F-09)
id | parent_id | originating_round | mechanism (change) | evidence_state | confidence | reachability | priority | status
F-01 | - | 1A | unchanged | Inferred (path existence Assumed); Requirements-Reviewed | High | Unknown | P1 | Accepted; Action planned
F-02 | - | 1A | unchanged | Assumed; Requirements-Reviewed | Medium | Unknown | P1 | Accepted; Action planned
F-03 | - | 1A | unchanged | Inferred; Requirements-Reviewed | Medium | Unknown | P1 | Accepted; Action planned
F-04 | - | 1A | 1B: adds silent failure, gateway owners owning billing's invariant, billing audience validation unknown | Inferred; Requirements-Reviewed | Medium | Unknown | P1 | Revised; Action planned
F-05 | - | 1A | 1B: retaining the check covers expiry only if validated at execution, revocation only with a current-state lookup | Assumed; Requirements-Reviewed | Low | Unknown | P2 | Revised; Action planned
F-06 | - | 1A | 1B: unification reduces logic drift, not deployment drift | Inferred; Requirements-Reviewed | High | Not applicable | P1 | Revised; Action planned
F-07 | - | 1A | unchanged | Inferred; Requirements-Reviewed | Medium | Unknown | P2 | Accepted; Action planned
F-08 | - | 1B | Negative refund tests can move real money if run against a live processor (M-6) | Inferred; Requirements-Reviewed | High | Unknown | P1 | Accepted; Action planned
F-09 | - | 1B | The existing billing check's adequacy (audience, issuer, ownership, all entry points) is not shown (CU-6) | Assumed; Requirements-Reviewed | Low that a gap exists | Unknown | P2 | Accepted; Action planned

## Materiality Lock
No Material Friction: all three reject the deletion; the only open difference is F-06's priority, which does not change the decision. Nothing locked.

## Phase 1C
Skipped: Shempomatic not active.

## Phase 2
Skipped: early exit (No Material Friction).

## Phase 3
Skipped: no trigger (focused review, no three-round request, no P0 finding, no greenfield alternative).

## Final synthesis
out/report.md. The consolidated gates were written by the orchestrator and had no persona review in their final form.
