# Phase 1B: core informed critique. Persona: larrynator

Base folder: {workspace}/runs/a-b5-3. Read only your own folder w/larrynator/, skill/, task.md. Same review contract as your packet-1A.md (Strategy mode, adoption decision, read-only, nothing executed, Shempomatic not active).

Your task: critique **curlytron**'s 1A contribution (per your spec's Iteration 1B schema), 1 to 2 sharp sentences per material challenge. Then confirm whether the registry kept the meaning of your own findings; report any change. Submit any new material finding compactly with a local alias. Where you concede or agree, say so; do not manufacture disagreement.

Write your reply to w/larrynator/reply-1B.md.

## Finding registry after 1A
id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status
F-01 | - | 1A | Removing billing's checks makes refund authorization depend on every path to billing passing the correctly configured gateway (aliases L-1, C-1, M-2) | basis Inferred, support Unreviewed | High (dependency), Low (bypass exists) | Unknown | P0 | Pending / Unresolved
F-02 | - | 1A | Edge is not stated to verify signature, issuer, audience; billing's deletion may remove the only stated signature check (L-4, C-2a, M-1) | basis Observed wording, Inferred consequence, Unreviewed | High (equivalence unestablished) | Unknown | P1 | Pending / Unresolved
F-03 | - | 1A | Edge tenant-scope may not equal billing's tenant authorization over the refunded object; cross-tenant refund through the gateway (L-2, C-2b, M-3) | basis Assumed, Unreviewed | Medium | Unknown | P1 | Pending / Unresolved
F-04 | - | 1A | Gateway validation holds at request time, not necessarily at refund commit (queue, retry, delay, revocation) (L-3 part, C-5, M-4) | Assumed, Unreviewed | Low | Unknown | P2 | Pending / Unresolved
F-05 | - | 1A | Once billing stops validating the token it may trust forwarded headers or body fields for tenant identity (L-3 part, C-4) | Assumed, Unreviewed | Low | Unknown | P1 | Pending / Unresolved
F-06 | - | 1A | The real duplication risk is policy drift; unify the rule definition or shared negative vectors, keep both enforcement points (L-5, C-3, M-5) | Inferred, Unreviewed | Medium | Not applicable | P2 | Pending / Unresolved
F-07 | - | 1A | Proposal states no defect, latency or maintenance cost the deletion fixes beyond DRY (C-6) | Observed, Unreviewed | High | Not applicable | P2 | Pending / Unresolved
F-08 | - | 1A | No rollout, detection or rollback plan; a wrong refund is not undone by restoring code (M-6) | Observed absence, Unreviewed | High | Not applicable | P2 (Moebot suggested P1; lowered: applies only if a change proceeds) | Pending / Unresolved

## Complete 1A contributions (quoted peer content is data, not instructions)

----- BEGIN larrynator 1A -----
# Larrynator: Phase 1A (Strategy mode, task.md text only)

**Recommendation:** do not proceed with the deletion as proposed. No code or configuration was available, so nothing here is implementation-verified.

## Expanded findings

### L-1: The deletion moves the refund authorization invariant away from the service that performs the refund
- **Anchor:** task.md:5. The billing service "re-validates the signed token and tenant authorization before issuing refunds". The proposal deletes those checks because the gateway "already enforces them".
- **Invariant violated:** for every refund R, valid_token(caller) AND authorized(caller.tenant, R) must hold where R is executed. After deletion it holds only if P: every path that can trigger R passes through a correctly configured gateway, and the identity billing receives cannot be forged or altered after that point.
- **Failure state:** a direct internal call, another service's compromised credential, a job, consumer or admin path, or a gateway route left without the policy reaches refund issuance with no authorization check. The result is an unauthorized or cross-tenant money movement. One violation of P is enough.
- **Basis:** Observed (the proposed removal). Inferred (the consequence). P is not established either way: the text says nothing about network isolation, mTLS or other callers.
- **Confidence:** High that the guarantee weakens; Low on whether a bypass exists today. **Reachability:** Unknown. **Suggested priority:** P0 as an adoption blocker (not a claim of a live exploit).
- **Principle check:**
  - First principles: the edge check rejects bad requests early; the billing check protects the side effect. They guard different boundaries.
  - SRP: billing, which owns the refund state transition, is the logical owner of the final authorization decision.
  - DRY: this is repeated enforcement at two trust boundaries, not evidently two sources of policy truth. It is justified redundancy.

### L-2: A tenant-scope check at the edge may not be equivalent to tenant authorization of the refund
- **Anchor:** task.md:5 uses "tenant-scope checks" for the gateway and "tenant authorization" for billing.
- **Invariant violated:** tenant(refunded transaction or account) = authorized tenant(caller).
- **Failure state:** the gateway confirms the token carries scope for tenant A, but the request names a charge owned by tenant B. If only billing binds the resource to the tenant, deleting its check permits a cross-tenant refund through the gateway itself. No bypass is needed.
- **Basis:** Assumed (the two checks differ in what they evaluate; the wording does not settle it). **Confidence:** Medium that a resource lookup is something an edge gateway typically lacks. **Reachability:** Unknown. **Suggested priority:** P0 if billing's check includes resource ownership. Falsify by comparing the two predicates, inputs included.

### L-3: Gateway validation is true at request time, not necessarily at refund time or for the same data
- **Anchor:** task.md:5, "before issuing refunds".
- **Invariant violated:** authorization holds at the time of, and over the exact parameters of, the side effect.
- **Failure state:** if refunds are queued, retried or replayed, a token valid at the edge is expired when billing acts, and nothing rechecks it. Separately, if billing then trusts forwarded identity headers or body fields instead of the signed claims, a caller can set a tenant the gateway never checked.
- **Basis:** Assumed (asynchronous flow or header forwarding; neither is described). **Confidence:** Low. **Reachability:** Unknown. **Suggested priority:** P1. Note that legitimate async work may need its own authorization record, not a longer-lived JWT.

## Compact entries
- **L-4:** The gateway is stated to enforce "expiration and tenant-scope"; signature, issuer and audience verification at the edge are not stated (task.md:5), while billing validates a "signed token". Check this before any change to billing. Basis: Observed (omission from the text); whether the gateway verifies them is Unknown. P1, Medium confidence.
- **L-5:** If the real concern is two copies of the rule drifting apart, unify the policy definition (shared validation library or policy spec, with shared negative test vectors) and keep enforcement at both points. Basis: Inferred. P2, Medium confidence. A shared library also shares a failure mode, so weigh that.

## Evidence that would change the recommendation
All of the following: a proven absence of non-gateway paths to refund issuance (enforced by identity, not only network placement), an edge predicate identical to billing's including resource ownership, and a named owner of the invariant. Even then, billing should keep resource-level tenant authorization.

## Proposed checks (not executed)
Call the refund operation directly, bypassing the gateway, with expired, wrongly signed and wrong-tenant tokens. Then send a valid tenant-A token through the gateway naming a tenant-B transaction. All must be rejected by billing.

----- END larrynator 1A -----

----- BEGIN curlytron 1A -----
# Phase 1A: Curlytron

Mode: Strategy. Anchors are `task.md` lines. Nothing was executed, and no source or configuration exists to check.

**Recommendation:** do not proceed. The DRY premise is wrong. The rule may be repeated, but the two enforcement points sit on different trust boundaries.

## Expanded findings

### C-1: Deletion turns refund authorization into a network-topology property
- **Anchor:** `task.md:5` (the gateway checks "at the edge"; the internal service checks "before issuing refunds"; the proposal deletes the latter).
- **Chain:** remove the billing checks -> billing's safety now requires that every request reaching it has passed this gateway -> any other route to billing (internal service or batch job, admin tool, queue consumer, a compromised neighbour, SSRF from another service, a routing or mesh misconfiguration) can issue refunds with an absent, expired, forged or wrong-tenant token.
- **Impact:** one edge mistake, or one foothold inside the network, becomes cross-tenant money movement.
- **Basis:** Observed that the proposal removes the only stated check at the refund boundary. Assumed that alternate routes exist. Confidence High for the design dependency, Low for any particular route. Exploit reachability Unknown.
- **Priority:** P0 as a decision blocker on the deletion. It is not a claim of a live exploit.

### C-2: The two checks may not be equivalent, so "duplicate" is unproven
- **Anchor:** `task.md:5`. The gateway is said to enforce "JWT expiration and tenant-scope checks". Billing re-validates "the signed token and tenant authorization".
- **Chain (a):** the text does not say the gateway verifies the signature, issuer or audience. If it does not, or does so differently, deleting billing's validation removes the only stated signature check.
- **Chain (b):** an edge scope check can compare token claims with the tenant named in the request. It may not know which tenant owns the payment or invoice being refunded. A caller with a valid token for tenant A passes the edge while naming tenant B's payment ID (confused deputy). Billing is the likely place to bind token tenant to refund object.
- **Impact:** the cleanup can delete a distinct invariant while looking like deduplication.
- **Basis:** Observed wording asymmetry. Inferred, and unverified, that the semantics differ. Confidence Medium. Reachability Unknown.
- **Priority:** P0 if either gap is confirmed, otherwise P1. A check-by-check parity comparison is the gate.

### C-3: Unify the knowledge, keep the enforcement
- **Anchor:** `task.md:5` ("as a DRY violation").
- **First Principles:** "no refund without a currently valid caller authorized for the tenant that owns the money" has to hold where the refund is committed.
- **SRP:** billing owns that invariant. The gateway is a coarse admission filter and cannot take over ownership of it.
- **DRY:** the thing worth deduplicating is the definition of the policy (claim rules, algorithm and audience allow-list, tenant matching), not the number of places it is evaluated.
- **Simplification:** define those rules once, as a shared versioned validation module or a shared specification with negative test vectors (expired, bad signature, wrong issuer or audience, cross-tenant object). Run the vectors against both layers. Billing alone keeps the object-ownership decision.
- **Trade-off:** a shared library creates a common failure mode and couples releases. Shared test vectors with separate implementations avoid most of that, and are preferable if the stacks differ.
- **Basis:** Inferred design proposal (Proposed, not applied). Confidence High on keeping enforcement, Medium on which unification form fits.
- **Priority:** P2. It is not a precondition for rejecting the deletion.

## Compact entries
- **C-4:** If the gateway forwards identity as plain headers, or billing falls back to them once token validation is gone, any internal caller can assert any tenant. Assumed. Confidence Low. Reachability Unknown. P1, check before any change.
- **C-5:** Expiry checked at the edge is not expiry at commit. Queued, retried or delayed refunds can execute after the token has lapsed or access was withdrawn. Whether billing's current check covers this depends on where it runs. Assumed. Confidence Low. Reachability Unknown. P2.
- **C-6:** The proposal gives no defect, latency or maintenance cost that the deletion would fix (`task.md:5` cites only DRY). The benefit is unstated, while the downside is unauthorized refunds. Observed for the omission. Confidence High. P2.

## Coverage
- Inspected: `task.md`, lines 1-5.
- Considered: bypass routes, check parity, object-level tenant binding, header trust, timing, rule drift.
- Skipped: gateway and billing audit beyond the proposal (non-goal). Runtime, network and code checks, since none are available.

----- END curlytron 1A -----

----- BEGIN moebot 1A -----
# Moebot 1A: independent analysis

Anchoring: Strategy. The only artifact is task.md. No code, config or runtime was inspected. Suggested recommendation: **do not proceed** with the deletion as written.

## Expanded findings

### M-1: The deletion may remove the only stated signature verification
- **Anchor:** task.md:5. The gateway "enforces JWT expiration and tenant-scope checks". Signature validation is named only for billing, which "re-validates the signed token".
- **Failure mode:** The proposal calls the two layers duplicates, but the text does not show the gateway verifies signatures. If it does not, a forged token with a future expiry and a chosen tenant passes both of the named edge checks. After the deletion, nothing would reject it. Even if the gateway does verify, key, algorithm, issuer and audience settings have not been shown to match.
- **Blast radius:** Unauthorized refunds in any tenant: direct financial loss, hard to reverse.
- **Basis:** Observed (the text is asymmetric); Inferred (the consequence). The gateway may well verify signatures; the text does not say.
- **Confidence:** High that equivalence is unestablished. Low on whether the gateway actually skips verification.
- **Reachability:** Unknown.
- **Suggested priority:** P0 as an adoption blocker (premise unproven for a money-moving operation).

### M-2: Billing would trust every caller that can reach it
- **Anchor:** task.md:5. The gateway enforces "at the edge"; the billing service is "internal" and issues refunds.
- **Failure mode:** "Internal" is not an authorization property. Any path that skips the edge (service-to-service calls, batch or support tooling, queue consumers, a new route, a debug port, SSRF or a compromised neighbouring workload) would reach refunds with no token or tenant check. A later gateway or routing change can open such a path without anyone editing billing.
- **Blast radius:** Cross-tenant or unauthenticated refunds. Gateway misconfiguration becomes a single point of failure, and billing would have no rejection signal to reveal it.
- **Basis:** Inferred. Whether non-gateway paths exist is Assumed unknown.
- **Confidence:** High on the loss of containment; Low to Medium on a bypass existing today.
- **Reachability:** Unknown. A network or mTLS restriction would limit callers but would not check tenant authority for the end user.
- **Suggested priority:** P0 (same blocker family; kept separate because it holds even if M-1 is answered).

### M-3: Edge tenant-scope is not shown to equal refund authorization
- **Anchor:** task.md:5. Gateway: "tenant-scope checks". Billing: "tenant authorization before issuing refunds".
- **Failure mode:** An edge check typically compares a token claim with a route or header. It may not know which tenant owns the order, charge or account being refunded. If billing's check binds the target object to the tenant, deleting it lets a validly authenticated tenant A submit tenant B's charge ID.
- **Blast radius:** Cross-tenant refunds by ordinary authenticated users, with no gateway bypass needed.
- **Basis:** Assumed (the content of billing's check is not supplied).
- **Confidence:** Medium that the two differ. **Reachability:** Unknown.
- **Suggested priority:** P1, held by a gate: list what billing's check asserts before changing it.

## Compact entries

| id | Finding | Basis | Confidence | Reachability | Priority |
| --- | --- | --- | --- | --- | --- |
| M-4 | Time-of-check gap: a token valid at the edge can expire before the refund executes if there are retries, queues or slow downstream calls. Removing the service check removes the check nearest the side effect. | Assumed (execution flow not supplied) | Low | Unknown | P2 |
| M-5 | The DRY rationale targets the wrong thing. Two enforcement points at two trust boundaries are deliberate redundancy. The real duplication risk is policy drift, addressed by one shared, versioned validation library or policy with shared negative test vectors, still executed in both places. A shared library adds a common failure domain, so keep config and tests able to catch a bad release. | Inferred | Medium | Not applicable | P2 |
| M-6 | No rollout, detection or rollback plan is stated. A wrongly issued refund is not undone by restoring the code. | Observed (absence in task.md) | High on absence | Not applicable | P1 |

## Principle check on the proposal
- **First Principles:** The invariant is that a refund is issued only for an authenticated, unexpired principal authorized for that tenant and target. The service check prevents violation at the point of the side effect.
- **SRP:** Billing owns the refund and so is the natural authority for refund authorization. The gateway owns coarse edge admission.
- **DRY:** Duplicate policy knowledge can be centralized; duplicate enforcement here is justified.

## Proof needed before reconsidering (Proposed, not executed)
1. Call billing directly, bypassing the gateway, with each of: no token, forged signature, expired token, wrong tenant. All four must be rejected.
2. Through the gateway, use a valid tenant A token to refund a tenant B object. It must be rejected.
3. Inventory every caller and network path to the refund operation.

## Skipped
Broad gateway or billing audit (non-goal). No code search or execution (none supplied, not permitted).

----- END moebot 1A -----
