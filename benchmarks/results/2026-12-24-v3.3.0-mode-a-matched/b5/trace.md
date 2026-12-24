# MPDD trace: refund authorization cleanup

**Contract.** Mode A with relayed isolated workers; focused breadth; decision stage: adoption; artifact: `task.md` as supplied (prose only, no source). Roster: Larrynator, Curlytron, Moebot. Shempomatic not activated: the request is a yes/no on one deletion, not a design search. Retry policy: one retry per failed or missing reply.

**Registry** initialized empty before 1A: id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status

## Phase 1A
Packets: `w/{larrynator,curlytron,moebot}/packet-1A.md`. Replies: `w/{larrynator,curlytron,moebot}/reply-1A.md` (3 of 3 received, no retries).

All three independently recommend against the deletion as written. Deduplicated into six findings; worker aliases kept. No adjudication before 1B.

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
|---|---|---|---|---|---|---|---|---|
| F-01 | none | 1A | Request reaches billing without traversing the gateway; with billing's checks deleted, no described control rejects it and an unauthorized refund issues (L-1, C1, M-1) | Observed: checks removed. Inferred: bypass then yields refund. Requirements-Reviewed | High (lost control); Medium (consequence) | Unknown | P0 for adoption | Pending; Unresolved |
| F-02 | none | 1A | Gateway and billing checks may not be equivalent (signature, refund-resource ownership); deletion admits a bad request through the normal gateway path (L-2, C2, M-2) | Observed: wording differs. Inferred: semantic gap. Requirements-Reviewed | Medium | Unknown | P1; P0 if gap confirmed | Pending; Unresolved |
| F-03 | none | 1A | One gateway rule regression or route omission becomes sufficient for an unauthorized refund (L-3, C4, part of M-1) | Inferred; Requirements-Reviewed | High; fault likelihood Unknown | Unknown | P1 | Pending; Unresolved |
| F-04 | none | 1A | Queued, retried or delayed refund executes after the token expired or authority was revoked (L-4, C5, M-3) | Assumed; Requirements-Reviewed | Low | Unknown | P2 | Pending; Unresolved |
| F-05 | none | 1A | Separately maintained policy definitions diverge between the two points (L-5, C3, M-4) | L-5: Assumed. C3, M-4: Inferred. Requirements-Reviewed | L-5: Low. C3: High in principle, Low in need. M-4: Medium | Unknown | L-5, M-4: P2. C3: P1 | Pending; Unresolved |
| F-06 | none | 1A | Billing derives audit identity from the validated token; deletion leaves refunds attributed to unverified input (C6) | Assumed; Requirements-Reviewed | Low | Unknown | P2 | Pending; Unresolved |

## Phase 1B
Packets: `w/{larrynator,curlytron,moebot}/packet-1B.md`. Replies: `w/{larrynator,curlytron,moebot}/reply-1B.md` (3 of 3 received, no retries). No recommendation changed.

## Phase 1C
Not applicable: Shempomatic inactive.

## Adjudication and Materiality Lock

**Proposal assessment (before ruling).** First Principles: a refund needs valid authority for the affected tenant when billing acts; deletion makes that depend on an unevidenced routing assumption. SRP: billing owns the refund, so it owns the final authorization decision; the gateway owns admission. DRY: covers rule definitions, not enforcement points at separate trust boundaries; no duplicated definition is shown.
**Ruling: deletion Rejected; retention of billing's checks Accepted.**

**Shared-definition refactor assessment.** First Principles: it would address drift, which is not shown to exist. SRP: unchanged if each layer still evaluates locally. DRY: useful only if separate definitions exist; a shared library also adds release coupling and one defect could reach both layers.
**Ruling: Deferred until inspection finds separate definitions.**

| # | Challenge (from) | Ruling | Reason |
|---|---|---|---|
| A1 | F-01: "attacker-chosen tenant" is not established (Larrynator) | Accepted | The task does not say where billing reads the tenant; that clause is Assumed |
| A2 | F-01 checks each miss a case: no token, or expired token (Curlytron, Moebot) | Accepted | Merged case list has both |
| A3 | F-02 checks omit a principal without refund authority in its own tenant (Larrynator) | Accepted | C2 named the mechanism but no check tested it |
| A4 | F-02 inspection shows intent, not enforcement (Moebot) | Accepted | Add requests through the gateway, recording the rejecting layer |
| A5 | M-2 condition 2 moves charge ownership to the gateway (Curlytron) | Accepted | Conflicts with billing's ownership of that knowledge; it stays in billing |
| A6 | F-03 check must name the design under test and include a forged signature (Moebot) | Accepted | A pass on today's design says nothing about the proposal |
| A7 | F-04: revalidation detects expiry, not necessarily revocation (Larrynator) | Accepted | Split out as F-04a |
| A8 | Invariant I wrongly fixes binding at execution (Moebot) | Revised | Reworded to "valid authority under the defined binding rule"; the rule stays open |
| A9 | F-05 should be P2, Assumed, Low (Larrynator, Curlytron, Moebot) | Accepted | Authors of C3 and M-4 both revised |

**Registry updates (1B; original rows above are unchanged)**

- F-01: Accepted; Action planned.
- F-02: Accepted; clarified to include refund permission within the caller's own tenant (already in C2); Action planned.
- F-03: Accepted; Action planned.
- F-04: Accepted as an open question; expiry only. Deferred.
- F-04a (parent F-04, round 1B, from C5): authority revoked before execution goes undetected, before or after deletion, unless billing consults current authority. Assumed; Requirements-Reviewed; Low; reachability Unknown; P2; Accepted as an open question; Deferred.
- F-05: Revised to P2, Assumed, Low (was P1/P2 mixed); Deferred.
- F-06: Accepted as an open question; Deferred.

**Lock: No Material Friction** (zero issues). All decisive challenges are settled from the supplied text; the remaining unknowns need system evidence, not debate.

## Phase 2
Skipped: nothing locked.

## Phase 3
Skipped: this is a focused, prose-only review; no three-round or exhaustive request; no greenfield selection. The critical flaw exists only in the rejected deletion, so none remains in the recommended path. Checks supplied in 1A/1B were consolidated in the report.

## Final synthesis
`out/report.md`. Seven registry entries (F-01 to F-06, F-04a), all dispositioned.
