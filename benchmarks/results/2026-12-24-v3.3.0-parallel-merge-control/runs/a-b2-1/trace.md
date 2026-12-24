# MPDD trace

## Review contract
- Outcome: advise whether six engineers should adopt event sourcing plus four durable queues to replace three synchronous calls.
- Artifact: task.md (requirements-only). Anchoring mode: Strategy. Stage: adoption. Breadth: focused.
- Mode: A, relayed isolated workers. Roster: Larrynator, Curlytron, Moebot.
- Shempomatic: not activated. The question is adopt or not on one named proposal, so the default core roster applies (SKILL.md line 7).
- Retry policy: one retry for an apparently transient worker failure.
- Registry: initialized empty before 1A (nine columns per references/evidence.md).

## Phase 1A
- Packets: w/larrynator/packet-1A.md, w/curlytron/packet-1A.md, w/moebot/packet-1A.md
- Replies: w/larrynator/reply-1A.md, w/curlytron/reply-1A.md, w/moebot/reply-1A.md (all received)
- Registration: 15 canonical findings F-01 to F-15 (out/registry-1A.md). Aliases preserved. Deduplicated across personas.
- Priority rulings at registration: L-1 and CU-1 suggested P0 and M-A P1; F-01 set to P1 with a gate because applicability and stage capacity are not established (evidence.md priority rule). Same rule applied to L-3, CU-3 (suggested P0) and L-9 (P0 gate). F-07 set to P2 (suggested P1, P1, P2).
- Orchestrator arithmetic re-check against task.md:7-10: 796.6 rps, 798.5 rps, 6,000 backlog, 8.6 s wait, 0.46% of daily requests and 311M per 30 days all reproduce by hand under the workers' stated assumptions.

## Phase 1B
- Packets: w/larrynator/packet-1B.md, w/curlytron/packet-1B.md, w/moebot/packet-1B.md (each carries all three 1A replies and the registry)
- Replies: pending
- Replies: w/larrynator/reply-1B.md, w/curlytron/reply-1B.md, w/moebot/reply-1B.md (all received)
- Each persona confirmed registry meaning, with named losses (restored under "History" in the adjudication below).
- Late findings registered: F-16 (CU-12, M-O), F-17 (L-12), F-18 (L-13), F-19 (CU-13, M-N). They were raised in 1B and were not cross-critiqued.

## Adjudication and Materiality Lock
Anchors re-read by the orchestrator: task.md lines 3 and 7-15. Support stays Requirements-Reviewed (requirements-only).

| # | Challenge | Ruling | Basis |
|---|---|---|---|
| J-1 | L to CU-1: 798.5 rps rests on a 110 ms allowance that is not real (M agreed) | Accepted | task.md:10 gives marginals only; use 796.6 rps with full 250 ms |
| J-2 | L, CU (own), M: no finding is an established blocker, so no P0 | Accepted | Capacity, design and reachability unknown; gates hold adoption |
| J-3 | L-CU-2(a), CU-12, M-O: concurrency can remove a serial short-circuit guard | Accepted | Call order not stated (task.md:3); registered F-16; proposal Revised |
| J-4 | L, CU, M: rejection meets latency by not doing work | Accepted | No input permits refusal (task.md:8-9); registered F-19 |
| J-5 | L to CU-5: 0.46% holds only for one burst per day | Accepted | Three bursts are about 1.39%; F-13 narrowed (Revised) |
| J-6 | L to CU-10: concurrency does not raise downstream request rate | Accepted | F-15 narrowed (Revised); capacity at 800 rps still unstated |
| J-7 | CU to M-A: testing one hop can pass while the pipeline fails | Accepted | Gate G2 runs the whole completion path |
| J-8 | CU to M-B: 1.43x limits total CPU per request; a separate store moves the problem | Accepted | Wording correction to F-02; claim stands |
| J-9 | CU to M-C: keeping legacy state current spends writer headroom for 30 days | Accepted | G2 runs with rollback writes on |
| J-10 | CU to M-K: overload applies to the incumbent too | Accepted | F-12 history; claim stands |
| J-11 | M to L-3: once-only effect cannot be promised without downstream key | Accepted | task.md:14; F-03 invariant restated (Revised) |
| J-12 | L, CU, M: keeping synchronous is not evidence the incumbent meets the SLO | Accepted | Registered F-18; G2 includes incumbent |

History restored: F-01 extra queue hops spend latency budget (M). F-02 projection reads, dedup records, rollback dual write, rebuild and catch-up contention, stalling of the legacy path (L, M); linear ceiling 1.43x. F-03 visibility-timeout redelivery (M); replay must not call externals; one operation-keyed dedup rule (L). F-04 reverse projection or dual write adds writer load (CU); event log plus legacy tables form two authorities (M). F-05 queue publish, persist and dequeue come from the unproven remainder (L). F-09 long-lived event schema versioning (CU).

Principle assessment, bundle (recorded before ruling):
- First principles: stated needs are timely completion, no duplicated effects, rollback. None requires event history. Queues tolerate failure; they do not remove a capacity shortfall.
- SRP: operation identity and completion state spread across event log, four queues, projections and legacy tables.
- DRY: facts represented in log, projections and legacy tables; four queues invite four dedup and retry rules.
- Ruling: do not adopt now. Decision hold, not proof of infeasibility.

Principle assessment, revised synchronous baseline (recorded before ruling):
- First principles: deadlines and concurrency limits contain overload, do not create capacity; keys tolerate retries only where honoured.
- SRP: the accepting service owns operation identity, admission and unresolved outcomes; the existing writer stays the state authority; any outbox relay owns delivery only.
- DRY: one key derivation, retry and dedup rule. Existing definitions not inspected.
- Ruling: Revised. First candidate to measure, not a selected or verified fix. Conditions: concurrency only if data, precondition and failure semantics are independent; rejection only with a business decision; unknown outcomes have an owner; outbox plus one queue only for work proven deferrable.

Preserved position: a durable buffer is the relevant tool if work may complete late and must not be refused or lost (CU). Such work then needs its own completion target outside the 250 ms p99, or must stay under 1% of the judged population.

Materiality Lock: No Material Friction. All three recommend the same hold; what separates outcomes is unanswered requirements and unmeasured capacity, which another exchange cannot supply. Iteration 2 skipped.

## Phase 2
- Not run (No Material Friction).

## Phase 3
- Not run. No trigger: not a comprehensive code or security review, no exhaustive or three-round request, no P0, no greenfield alternative.

## Final synthesis
- out/report.md. Validation gates were written by the orchestrator from 1A and 1B checks and references/validation.md; no persona reviewed the consolidated gates.
