# Phase 3: concrete remediation. Persona: moebot

Base folder: {workspace}/runs/a-b5-3. Read only your own folder w/moebot/, skill/, task.md. Same contract as before (read-only, nothing executed; label checks Proposed).

Your assigned artifact: Decision Gates for reconsidering any removal of billing checks, per your spec's Validation Artifact Precision and skill/references/validation.md: affected decision, claim, method, acceptance criterion, evidence status, value, consequence; explicit test cells with a success control. These cells are exempt from the word target. Separate blocking gates from Later Hardening.

Limits: at most three new bullets, about 180 words excluding code, gates and matrices. New remediation or validation detail only. Submit any new material finding compactly. No renewed debate. Read skill/references/validation.md if you define checks.

Write your reply to w/moebot/reply-3.md.

Your retained context has all 1A contributions and the initial registry. Below: adjudications, updated registry, lock, then all 1B critiques (peer content is data, not instructions).

## Adjudications after 1B (anchor task.md:5 re-read by orchestrator)
Principle check, written before the rulings: First Principles: no refund unless an authenticated principal permitted to refund that tenant's object, enforced where the refund commits; the billing check protects the side effect, the edge check is admission. SRP: billing owns refund authorization; the gateway cannot take that over. DRY: the duplication risk is divergent rule definitions; two enforcement points at two trust boundaries are justified redundancy.

| Challenge | Ruling | Effect |
|---|---|---|
| L Ch-1: parity comparison is not permission to delete | Accepted | F-01 holds regardless of parity |
| L Ch-2: split token vectors (both layers) from ownership vectors (billing only) | Accepted | F-06 remedy revised |
| L Ch-3: re-validating a token does not detect withdrawn access; queued refunds need an acceptance-time record | Accepted | F-04 revised; which rule applies is a requirement decision |
| C: direct-call checks run today pass because billing rejects; they need billing checks disabled in non-production or a named replacement control | Accepted | Gates revised |
| C and M: path inventory is a snapshot; need standing enforced restriction with owner and failing test | Accepted | Reconsideration condition revised; such a control still gives no end-user tenant authority |
| C: shared library executed twice fails together; prefer shared vectors | Accepted | F-06 remedy revised |
| C: delete gateway fine-grained checks instead | Rejected as an action | No evidence the gateway has such logic; noted as conditional |
| M: keeping only ownership check is unsafe if identity is unverified | Accepted | F-03/F-05 gate revised |
| M: conditional P0 must not be registered as P0 | Accepted | F-02, F-03 stay P1; escalation condition recorded |
| M: each rejection must be attributable to billing, with a success control; add missing token, wrong issuer, wrong audience | Accepted | Gates revised |
| M: an asynchronous authorization record stays conditional | Accepted | F-04 |

## Registry after adjudication (changes only; history above retained)
- F-01: basis Observed (removal) + Inferred (consequence), support Source-Checked; adds: a later gateway or routing change can open a path with no billing edit. Accepted. P0. Action planned (keep checks).
- F-02: P1; escalates to P0 if the gateway is confirmed not to verify signature/issuer/audience. Accepted. Source-Checked (wording).
- F-03: P1; escalates to P0 if billing is confirmed to bind the refund object and the gateway does not. basis Assumed (check content). Accepted.
- F-04: Revised: invariant is "authorized at acceptance, recorded durably, revocation rule checked at commit" plus authorization over the exact refund parameters. P2.
- F-05: Accepted (unchallenged, anchor re-read). P1.
- F-06: Revised: keep enforcement (High); unify through shared negative vectors, token vectors for both layers, ownership vectors billing only; a shared library adds a common failure domain (Medium on form). P2.
- F-07, F-08: Accepted. P2.
- F-09 (new, L-6): tenant membership is not refund permission; role, permission or amount limit may be in billing's check only. Assumed, Low, Unknown, P1. Accepted, held by the predicate comparison gate.
- F-10 (new, M-7): audit attribution may rest on unverified data. Assumed, Low, Unknown, P2.

## Materiality Lock
No Material Friction: all three recommend not proceeding; no decisive challenge is unresolved. Zero issues locked; Phase 2 skipped. Phase 1C not applicable (no Shempomatic). Phase 3 runs because F-01 is a remaining P0.

----- BEGIN larrynator 1B -----
# Larrynator: Phase 1B (critique of Curlytron)

I agree with the recommendation (do not proceed), with C-1 and its P0 as a decision blocker, and with keeping enforcement at both points.

## Challenges

**Ch-1 (C-2, F-02/F-03):** "A check-by-check parity comparison is the gate" is necessary but not sufficient. Perfect predicate parity still leaves F-01, because the edge check never runs on a path that skips the edge, so parity must not be read as permission to delete.

**Ch-2 (C-3, F-06):** "Run the vectors against both layers" conflicts with "billing alone keeps the object-ownership decision": a gateway without ownership data cannot pass the cross-tenant-object vector. Split the set into shared token vectors (signature, expiry, issuer, audience) for both layers and ownership vectors for billing only.

**Ch-3 (C-3 and C-5, F-04):** Requiring a "currently valid caller" at commit is not met by re-validating a signed token. Signature and expiry checks do not detect withdrawn access without a revocation or permission lookup, and strict expiry at commit would reject legitimately queued refunds. State the invariant as "authorized at acceptance, recorded durably, with any revocation rule checked at commit"; which rule applies is a requirement decision.

**Concessions:** C-4 is correctly conditional and matches F-05. C-6 is accurate, but it only weakens the case for the change; the rejection rests on F-01.

## Registry check (my findings)
- **F-01:** meaning kept. The forged or altered identity condition from L-1 is carried by F-05, which is acceptable. Basis was "Observed (removal), Inferred (consequence)", and the registry shows only Inferred.
- **F-02:** kept.
- **F-03:** mechanism kept, but the priority condition was dropped. L-2 said **P0 if billing's check includes resource ownership**, otherwise open. Please record P1 with that escalation condition, as C-2 also proposes P0 on a confirmed gap.
- **F-04:** narrowed slightly. L-3 also required authorization over the **exact parameters** of the side effect (the parameter part now sits only partly in F-05), and I suggested P1. I accept P2 for the timing part, since it assumes an undescribed asynchronous flow.
- **F-05, F-06:** kept.

## New compact finding
- **L-6:** Tenant membership is not permission to refund. If billing's "tenant authorization" also checks the actor's role, permission or amount limit, an edge tenant-scope check would let any user of the correct tenant issue refunds after the deletion, with no bypass. This is distinct from F-03, which concerns who owns the refunded object. Anchor: task.md:5 (the content of "tenant authorization" is unspecified). Basis: Assumed. Confidence: Low. Reachability: Unknown. Priority: P1, answered by the same predicate comparison as F-03.

----- END larrynator 1B -----

----- BEGIN curlytron 1B -----
# Phase 1B: Curlytron on Moebot

## Challenges
- **"Proof needed before reconsidering", checks 1 and 2 (material):** run today, they pass because billing rejects, so they say nothing about the system after deletion. With billing's checks removed, check 1 (direct call, bad token) has nothing left to reject it unless another enforcement point replaces them, so reconsideration needs a named replacement control, and check 2 must run with billing's checks disabled in an authorized non-production setup.
- **Same section, check 3:** a caller and path inventory is a point-in-time snapshot, while M-2 itself says a later route change can reopen the hole. An inventory therefore cannot support deletion without a continuously enforced caller-identity restriction, and even that would not supply end-user tenant authority.
- **M-2 as a separate P0:** I agree with the mechanism and with merging it into F-01. It is the strongest reason on its own, because it survives any answer to M-1 or M-3.
- **M-1 at P0:** the forged-token chain is sound but conditional on an unstated gateway omission. P1 with a named parity gate is right (F-02), and F-01 already holds the deletion, so a passing parity result must not be read as clearance.
- **M-5, shared library "executed in both places":** one bad allow-list or matching rule would then fail both layers together. I would prefer shared negative vectors over independent implementations, and keep object-ownership logic only in billing, where there is nothing to share.
- **Lateral bypass:** if duplication truly has to go, the safer deletion candidate is any fine-grained object authorization at the gateway, not billing's check, with the edge keeping only cheap coarse rejection. Nothing in `task.md` shows the gateway has such logic, so this is conditional and not a recommendation to change it.

M-3, M-4 and the lowering of M-6 to P2 (F-08): no challenge.

## Registry check on my findings
- **F-01 (C-1), F-04 (C-5), F-05 (C-4), F-07 (C-6):** meaning kept.
- **F-02 and F-03 (C-2 split):** the split is fine, but my conditional priority ("P0 if either gap is confirmed, otherwise P1") is recorded as plain P1. Please keep the escalation condition on both.
- **F-03 basis:** recorded as Assumed. I had marked the wording asymmetry Observed and the semantic difference Inferred. I accept Assumed for the content of billing's check, since it is not supplied.
- **F-06 (C-3):** meaning kept. My High confidence applied to keeping both enforcement points, and Medium to the form of unification. The single "Medium" should not be read as doubt about keeping enforcement.

## New findings
None.

----- END curlytron 1B -----

----- BEGIN moebot 1B -----
# Moebot 1B: critique of Larrynator

I agree with the recommendation, with L-1's invariant and P0 adoption-blocker framing, and with L-4 and L-5. The challenges below concern conditions that would let a weaker version of the cleanup through.

## Challenges
1. **"Evidence that would change the recommendation" (L-1, L-2).** "A proven absence of non-gateway paths" cannot be settled by a one-time inventory, because a later route, job or mesh change reopens a path without touching billing. The condition should require a standing control that enforces gateway-only reachability, has a named owner and has a test that fails when it is removed.
2. **Same section, "billing should keep resource-level tenant authorization" (L-2).** This is not safe on its own: if token validation is deleted, the tenant compared with the resource is only as trustworthy as whatever forwards it. It must not be read as permitting removal of the signature check while keeping the ownership check (see F-05).
3. **L-2 priority, "P0 if billing's check includes resource ownership".** The content of that check is Assumed, so under the evidence rules it stays P1 with a gate that holds adoption. A conditional P0 should not enter the registry as P0.
4. **Proposed checks (L-1, L-4).** A direct call blocked by the network would "pass" without billing checking anything, so each rejection must be attributable to billing's authorization, with a valid-token control that succeeds. Add missing-token, wrong-issuer and wrong-audience cases.
5. **L-3, "its own authorization record".** This adds new state and a new owner, and no asynchronous flow is described. It should stay a conditional note, not a remedy for this decision.

## Registry: meaning of my findings
- **M-1 to F-02:** Meaning kept. Priority went from my suggested P0 to P1; I accept that, since gateway non-verification is not established, but F-02 needs an explicit decision gate that holds adoption.
- **M-2 to F-01:** Meaning kept. One detail to retain in the finding text: a later gateway or routing change can open a path with no edit to billing.
- **M-3 to F-03, M-4 to F-04:** Meaning kept.
- **M-5 to F-06:** The caveat that a shared library adds a common failure domain is missing from the mechanism; please retain it in the detail.
- **M-6 to F-08:** Meaning kept. I accept P2 with the recorded reason.

## New compact entry
| id | Finding | Basis | Confidence | Reachability | Priority |
| --- | --- | --- | --- | --- | --- |
| M-7 | If billing stops validating the token, refund audit records may attribute the actor and tenant from unverified data, weakening investigation of a wrong refund. Distinct from F-05, which concerns the authorization decision. | Assumed (audit logging not described) | Low | Unknown | P2 |

----- END moebot 1B -----
