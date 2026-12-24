# Curlytron, Iteration 1B (informed cross-critique)

## Challenges to Moebot
- **F-01 (M-A):** Agreed on the bound (797 and my 798.5 differ only by the latency allowance), but load-testing "one representative durable hop" can pass while the pipeline fails. The gate must run the whole completion path at 800 rps for 60 s, with every hop, the shared writer and realistic downstream latency.
- **F-02 (M-B):** The 1.43× and 1.14× figures limit growth in total writer CPU per request, not "write cost" alone. A separate event store would ease this limit but turn F-14 into a cross-store consistency problem, so moving the load is not free.
- **F-04 (M-C):** Agreed, with one dependency to make explicit: keeping legacy state current avoids a long rebuild at rollback, but it spends writer headroom for the whole 30 days, so F-02 must be measured with the rollback mechanism switched on.
- **F-12 (M-K):** Agreed, but this applies equally to the synchronous incumbent and M-M. It is not a cost of queues alone.
- **Proposal (M-M):** Running calls concurrently is not behavior-preserving if today's serial order stops later calls after an earlier failure. Concurrency would then fire effects that previously never happened, and they may not be reversible (CU-12).
- **Proposal (M-M):** "Explicit rejection" keeps accepted requests fast by turning burst overflow into refused work. If work may be late but must not be refused or lost, this is the strongest case *for* a durable queue, so the incumbent does not win by default (CU-13).

## Challenge to the registry's priority basis
- **F-01:** I withdraw my suggested P0. The shortfall's reachability is Unknown, so P1 with a gate is right.

## Principle check on the proposal (CU-2 / M-M)
- **First principles:** The known needs are completing work within 250 ms through the burst, and being able to roll back. Neither requires event history. Whether overflow may be refused is unanswered and decides whether a durable buffer is required.
- **SRP:** The existing writer stays the one authority for state. With the one-outbox variant, the relay owns delivery only, not business state.
- **DRY:** Define operation identity once and use it for every call, retry and any later outbox.
- **Ruling suggested:** Endorse as the baseline to measure, **not** as a selected fix. It is conditional on F-08 (dependencies), CU-12 and CU-13.

## Registry check on my findings
Meanings are preserved, with two losses:
- **F-04:** CU-3 said the 30-day reverse projection or dual write adds load on the writer. "Legacy state currency" drops that link to F-02.
- **F-09:** CU-8 named schema versioning of long-lived events. It should be retained, because old event shapes must stay readable for replay and rollback.

CU-2's point that event log, current tables and projections create several representations of the same facts is not a finding row. Please keep it in the proposal comparison.

## New findings
| Alias | Finding | Basis / confidence | Suggested |
| --- | --- | --- | --- |
| CU-12 | Parallelizing calls can remove an implicit guard (serial short-circuit), producing more partial external effects with no compensation rule (task.md:14). Current call order is not stated. | Assumed / Medium | P1 gate (with F-08) |
| CU-13 | No requirement says what may happen to a request that cannot finish in time: refuse, lose, or complete late. The answer chooses between admission control and a durable queue, and a p99 over completed work alone could look healthy while requests are refused. | Observed (absence); consequence Inferred / High | P1 gate (requirement) |
