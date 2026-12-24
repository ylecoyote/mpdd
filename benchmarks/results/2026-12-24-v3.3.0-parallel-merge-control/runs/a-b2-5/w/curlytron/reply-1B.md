# Curlytron: 1B cross-critique

## Challenges to Moebot

- **M-1:** The bound holds, but "every required stage needs roughly burst-rate capacity" rests on every request passing through every stage inside the budget. The cheaper move is to shrink that population (defer work outside "completed", or skip work that is not required) before provisioning; admission control also shrinks it, but only if a named requirement allows rejection.
- **M-2:** Do not treat the writer as something to get round by moving event, dedupe or outbox records to a second store. That loses the atomic commit and brings back F-04, so the better lever is fewer records and state transitions, not another store.
- **M-4:** An outbox is listed as a cheaper option, but it adds writes to the same writer that M-2 flags. It is cheaper only if it covers deferrable work alone and its cost is measured at peak.
- **M-5/M-6:** The missing queue telemetry need not be built to make the current decision. Measuring the synchronous path (end-to-end p99, call dependencies, writer CPU per request, downstream idempotency support) is cheaper and can rule the queue design in or out of further work.

**Conceded:** M-1's arithmetic and its P1 (with no capacity figure, a blocker is not established); M-3, including that rollback does not undo effects already made; M-7.

## Registry check

- **F-01, F-02, F-09, F-10:** meaning kept. My admission-control and concurrency move survives only in proposal (b), which is correct.
- **F-03 and F-05 (split of CU-2):** acceptable, with one narrowing needed. "Old path cannot read new authoritative state" applies only **if** events or new state become the sole authority. Keeping current-state tables authoritative avoids that half. The in-flight ambiguity remains either way.
- **F-07:** merged basis is "Assumed". In CU-9, the contract change and the enqueue-time false pass were Inferred. Only the callers' need for results or read-your-writes (M-8) is Assumed.
- **Priority:** I also suggested P0 for CU-2, which the registration note omits. I accept P1, since reachability is Unknown.

## New entries

- **CU-10** (Observed absence, Inferred consequence; suggest P1): no overload policy is stated for either design. It is unknown whether rejection is allowed, how rejected requests count against the completed-work p99, and whether callers retry. Retries could raise the burst above 800 req/s, and shedding could make the latency figure pass while work goes undone.
- **CU-11** (risk on my proposal (b); Assumed model; suggest P1): the operation record is not free. If each of three effects per request takes three unbatched writes (pending, attempted, outcome), peak is about 7,200 row writes/s on the 70% writer. "Attempted" must be committed before the effect, which also adds latency. Fewer transitions may be possible, but the cost must be measured before (b) is preferred on capacity grounds.
