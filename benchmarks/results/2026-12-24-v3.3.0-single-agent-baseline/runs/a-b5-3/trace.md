# MPDD trace (Mode A, relayed workers)

Contract: Strategy anchoring; adoption stage; focused; roster Larrynator, Curlytron, Moebot; Shempomatic not active. Retry policy: one retry per transient worker failure.

## Phase 1A
- packet w/larrynator/packet-1A.md, reply w/larrynator/reply-1A.md (received)
- packet w/curlytron/packet-1A.md, reply w/curlytron/reply-1A.md (received)
- packet w/moebot/packet-1A.md, reply w/moebot/reply-1A.md (received)
- Adjudications: none yet. Deduplicated into F-01..F-08 (aliases preserved). Priorities assigned at registration: F-01 P0; F-02, F-03 P1 (not established, held by gates, per evidence rules); F-08 lowered to P2.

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

## Phase 1B
- packet w/larrynator/packet-1B.md, reply w/larrynator/reply-1B.md (received)
- packet w/curlytron/packet-1B.md, reply w/curlytron/reply-1B.md (received)
- packet w/moebot/packet-1B.md, reply w/moebot/reply-1B.md (received)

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

## Phase 3
- packet w/larrynator/packet-3.md, reply w/larrynator/reply-3.md (received): billing authorization predicate and state transitions.
- packet w/curlytron/packet-3.md, reply w/curlytron/reply-3.md (received): one vector set, two executions, 16 cells.
- packet w/moebot/packet-3.md, reply w/moebot/reply-3.md (received): gates G1-G5.
- Adjudications: no new findings, no new challenges. Accepted all three as Proposed artifacts. Merge rulings: Moebot's G1-G5 are the blocking Decision Gates; Curlytron's vector matrix becomes Later Hardening for the optional dedup of test definitions (cells renamed V0-V8 to avoid colliding with G3's T cells), with its own acceptance criterion; Larrynator's predicate is the reference for G1 and G3. Token expiry after acceptance in the queued case is left as a requirement decision under G4.

## Final synthesis
- out/report.md written. Phase 1C not applicable; Phase 2 skipped (No Material Friction).
