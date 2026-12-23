# MPDD trace: refund authorization cleanup

Mode A, relayed isolated workers: the main session creates one agent per persona, continues the same agent across phases, and passes files only. The orchestrator could not create workers itself (no Agent tool). Packets and replies are referenced by path relative to the run folder.

## Contract
- Roster: Larrynator, Curlytron, Moebot. Shempomatic not activated: this is a decision on one narrow change, not zero-based design.
- Breadth: focused. Stage: adoption. Artifact: task.md text only; no source supplied.
- Retry policy: one retry per worker per phase for an apparently transient failure.
- Finding registry initialized empty (nine-column view).

## Phase 1A
- Packets sent: w/larrynator/packet-1A.md, w/curlytron/packet-1A.md, w/moebot/packet-1A.md
- Replies received: w/larrynator/reply-1A.md, w/curlytron/reply-1A.md, w/moebot/reply-1A.md (3 of 3; no retry)

### Registry after 1A
| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | Deleting billing's checks leaves refund issuance with no described check of its own; a gateway bypass or gateway fault alone then suffices for an unauthorized refund (L-1, CUR-1, MOE-1) | basis: Observed (proposed removal), Inferred (consequence); support: Requirements-Reviewed | High (control lost); Low-Medium (practical path) | Unknown | P0 for adopting as written | adjudication: Pending; disposition: Unresolved |
| F-02 | - | 1A | Premise that the gateway "already enforces" the same checks is not established; the two descriptions differ (L-2, CUR-2, MOE-2) | basis: Observed (wording differs), Inferred (coverage may differ); support: Requirements-Reviewed | High (unproven); see sub-entries for actual gaps | Unknown | Disputed: P1 (L, CUR), P0 (MOE) | adjudication: Pending; disposition: Unresolved |
| F-02a | F-02 | 1A | Gateway may not verify the signature; forged claims could pass after deletion | basis: Assumed; support: Requirements-Reviewed | Low | Unknown | follows F-02 | adjudication: Pending; disposition: Unresolved |
| F-02b | F-02 | 1A | Edge tenant scope may not bind the principal to the tenant owning the refunded object; tenant A could refund tenant B's object through the gateway | basis: Assumed; support: Requirements-Reviewed | Low-Medium | Unknown | follows F-02 | adjudication: Pending; disposition: Unresolved |
| F-03 | - | 1A | Separately maintained rule definitions, if they exist, can drift (L-3, CUR-3, MOE-6) | basis: Assumed (L), Inferred (CUR, MOE); support: Requirements-Reviewed | Low (that it occurs) | Unknown | P2 | adjudication: Pending; disposition: Unresolved |
| F-04 | - | 1A | No measured cost or incident is given; the benefit is unquantified (L-4) | basis: Observed (absence in text); support: Requirements-Reviewed | High | Not applicable | P2 | adjudication: Pending; disposition: Unresolved |
| F-05 | - | 1A | Token may expire between the edge check and refund execution if work is queued or retried; strict re-checks may also reject legitimate delayed work (L-2 item 3, CUR-4, MOE-4) | basis: Assumed; support: Requirements-Reviewed | Low | Unknown | P2 | adjudication: Pending; disposition: Unresolved |
| F-06 | - | 1A | Deletion may leave billing's refund audit record relying on unverified upstream identity (CUR-5) | basis: Assumed; support: Requirements-Reviewed | Low | Unknown | P2 | adjudication: Pending; disposition: Unresolved |
| F-07 | - | 1A | Wrongly authorized refunds would look like successes and are not undone by code rollback (MOE-3) | basis: Inferred, with detection gap Assumed; support: Requirements-Reviewed | Medium | Conditional on F-01 or F-02 | P1 | adjudication: Pending; disposition: Unresolved |
| F-08 | - | 1A | Billing's refund safety would become dependent on gateway configuration, ownership and release order (MOE-5) | basis: Inferred, separate ownership Assumed; support: Requirements-Reviewed | Medium | Unknown | P1 | adjudication: Pending; disposition: Unresolved |

Deduplication: aliases merged as listed. F-02a and F-02b are kept separate because their mechanisms and confidence differ. No adjudication made at this point.

## Phase 1B
- Packets sent: w/larrynator/packet-1B.md, w/curlytron/packet-1B.md, w/moebot/packet-1B.md (complete 1A contributions and registry embedded)
- Routing: Larrynator critiques Curlytron; Curlytron critiques Moebot; Moebot critiques Larrynator
- Replies received: w/larrynator/reply-1B.md, w/curlytron/reply-1B.md, w/moebot/reply-1B.md (3 of 3; no retry)

## Phase 1C
Not applicable: Shempomatic was not active.

## Adjudication after 1B
1. **Decline the deletion: Accepted.** All three workers reached this in blind 1A and kept it in 1B. Basis: the proposal removes the described check and names no replacement (F-01).
2. **F-02 priority: P0 for adopting as written.** Larrynator and Curlytron moved from P1 to P0. Moebot moved from P0 to P1, arguing that F-01 already blocks and that proven equivalence would not clear F-01. P0 is chosen because the proposal's only stated justification is unestablished, which blocks this decision even if billing were reachable only through the gateway. Moebot's dissent is retained. The recommendation is the same either way.
3. **F-02a and F-02b do not inherit P0: Accepted** (Larrynator, Curlytron). Both are Assumed gaps, so each is P1 and rises to P0 if confirmed.
4. **Confidence that coverage differs: Low to Medium**, because the wording may be shorthand. Moebot's Medium is retained as its own estimate.
5. **Payment-ownership requirement: Revised to Assumed** (Moebot against Larrynator). The task text says "tenant authorization", not that the tenant must own the payment. It becomes a requirement for the owner to confirm.
6. **Unexpired at the point of execution: Revised** (Moebot against Larrynator). A strict rule could reject legitimate delayed work. A durable authorization record remains conditional on a delayed path being shown; Larrynator notes that it adds state with its own integrity, expiry and revocation rules.
7. **Split F-05: Accepted** (Larrynator, Curlytron). Moebot considered one entry acceptable if both effects are addressed; both children are.
8. **F-07 confidence: Revised** (Curlytron against Moebot) by splitting it into F-07a and F-07b.
9. **F-08 priority: Revised to P2** (Curlytron against Moebot). The distinct part is change coordination, and separate ownership is Assumed. Moebot kept P1; dissent retained.
10. **Test plan: Accepted with additions.** Moebot's valid-refund control is required, and Curlytron's cross-tenant request through the gateway is added. The orchestrator added a valid refund through the gateway so that a broken route cannot pass as a correct rejection.
11. **New F-09 (Larrynator alias L-5): Registered.** Keeping the check preserves the described control; it does not show that the control is sound.
12. **Signed gateway assertion instead of token re-validation: Rejected for now.** Billing would still have to verify it and still make the tenant decision, and no cost justifies the extra machinery. Curlytron withdrew it.

Principle check: the deletion moves refund authorization to a component not shown to know payment ownership, and it treats repeated enforcement as duplicated knowledge. Retention keeps the decision with the service that issues the refund. Shared rule definitions are acceptable only if duplication is shown, because one bad release could then affect both layers.

## Materiality Lock
**No Material Friction.** Zero issues locked. All three workers said that no further round is needed. The open questions need source, configuration or tests, not more debate.

## Phase 2
Skipped under the No Material Friction path.

## Phase 3
Skipped; no trigger applies. The review is focused, not a comprehensive code or security review; no exhaustive or three-round run was requested; no greenfield alternative was selected; and declining the deletion removes the critical flaw in the proposal. F-09 is an unconfirmed question, not an established critical flaw. The validation plan is still supplied in report.md.

## Final registry
| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | Deletion leaves refund issuance without the described token and tenant checks; a gateway bypass or gateway fault alone then suffices for an unauthorized refund | basis: Observed (removal), Inferred (consequence), Assumed (that a bypass exists); support: Requirements-Reviewed | High that the control is lost; path likelihood not established | Unknown | P0 for adopting as written | adjudication: Accepted; disposition: Action planned (decline deletion) |
| F-02 | - | 1A | The claim that the gateway "already enforces" the same checks is not established by the text | basis: Observed (wording differs), Inferred (coverage may differ); support: Requirements-Reviewed | High that equivalence is unproven; Low to Medium that coverage differs (Moebot: Medium) | Unknown | P0 for adopting as written (Moebot: P1) | adjudication: Accepted; disposition: Action planned (decline deletion; G1 if revived) |
| F-02a | F-02 | 1A | The gateway may not verify token signatures | basis: Assumed; support: Requirements-Reviewed | Low | Unknown | P1; P0 if confirmed | adjudication: Revised (own priority); disposition: Unresolved |
| F-02b | F-02 | 1A | The gateway's tenant check may not compare the caller with the tenant that owns the payment | basis: Assumed; support: Requirements-Reviewed | Low to Medium | Unknown | P1; P0 if confirmed | adjudication: Revised (own priority); disposition: Unresolved |
| F-03 | - | 1A | Separately maintained rule definitions, if they exist, can drift | basis: Assumed (Larrynator), Inferred (Curlytron, Moebot); support: Requirements-Reviewed | Low that it is occurring | Unknown (Curlytron 1A: Not applicable, as a design improvement) | P2 | adjudication: Accepted as a possibility; disposition: Deferred until duplication is shown |
| F-04 | - | 1A | No cost or incident motivating the change is given | basis: Observed (absence in text); support: Requirements-Reviewed | High | Not applicable | P2 | adjudication: Accepted; disposition: Unresolved |
| F-05 | - | 1A | Time gap between edge check and refund execution; split in 1B into F-05a and F-05b | basis: Assumed; support: Requirements-Reviewed | Low | Unknown | P2 | adjudication: Revised (split); disposition: Deferred, see children |
| F-05a | F-05 | 1A; split 1B | After deletion, an expired token could still lead to a refund | basis: Assumed; support: Requirements-Reviewed | Low | Unknown | P2 | adjudication: Accepted as a possibility; disposition: Action planned (retain check) |
| F-05b | F-05 | 1A; split 1B | The current re-check may reject legitimate queued or retried refunds | basis: Assumed; support: Requirements-Reviewed | Low | Unknown | P2 | adjudication: Accepted as a possibility; disposition: Deferred until a delayed path is shown |
| F-06 | - | 1A | After deletion, refund audit records may rely on identity billing did not verify | basis: Assumed; support: Requirements-Reviewed | Low | Unknown | P2 | adjudication: Accepted as a possibility; disposition: Action planned (retain check) |
| F-07 | - | 1A | Wrongly authorized refunds are hard to detect and not undone by code rollback; split in 1B | basis: Inferred, detection gap Assumed; support: Requirements-Reviewed | Medium as a whole | Conditional on F-01 or F-02 | P1 | adjudication: Revised (split); disposition: Action planned (decline deletion) |
| F-07a | F-07 | 1A; split 1B | Restoring the code does not reverse refunds already issued | basis: Inferred; support: Requirements-Reviewed | Medium to High | Conditional on F-01 or F-02 | P1 | adjudication: Accepted; disposition: Action planned (decline deletion) |
| F-07b | F-07 | 1A; split 1B | A denial signal at billing would be lost, if one exists today | basis: Assumed; support: Requirements-Reviewed | Low | Conditional on F-01 or F-02 | P2 | adjudication: Revised; disposition: Action planned (retain check) |
| F-08 | - | 1A | A routine gateway edit would become a refund-authorization change, coupling teams and releases | basis: Inferred, separate ownership Assumed; support: Requirements-Reviewed | Medium | Unknown | P2 (Moebot: P1) | adjudication: Revised (gateway-fault exposure belongs to F-01); disposition: Action planned (decline deletion) |
| F-09 | - | 1B | Billing's existing check may not cover payment ownership or every refund path, so a gap could exist today | basis: Assumed; support: Requirements-Reviewed | Low | Unknown | P1, as an inexpensive check | adjudication: Accepted as an open question; disposition: Unresolved |

Totals: phases 1A and 1B, six worker turns, no retries. No check was executed.
