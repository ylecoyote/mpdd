# Moebot: Iteration 1B (informed cross-critique)

## 1. Challenges to Larrynator

- **F-06 (L-6):** The 0.46% figure supports "a daily p99 could pass" only if off-burst misses stay below about 0.54% of requests and there are at most two such bursts in the day (three give about 1.4%). Burst frequency is not stated, so the masking risk is conditional, not High without that qualifier.
- **F-05 (L-5):** "The old path must continue state created by the new one" is right, but the reverse-conversion burden depends on events or the new store becoming authoritative. If the current store stays authoritative, rollback narrows to switching the call path and dispositioning in-flight work, and the finding should say which case it rates.
- **F-02 (L-2 gate):** "Measure writer CPU and p99" has no pass criterion, so any result can be read as acceptable. It needs p99 ≤ 250 ms including drain and replay, plus an owner-set CPU ceiling fixed before the run.
- **F-02/F-03 (cheapest next step and L-2 gate):** An 800/s test must not fire real external effects, since exactly-once is unavailable. Downstreams need stubs or sandboxes, and a stubbed result does not establish real downstream capacity or latency at 800/s.
- **F-04 (L-4):** "Needed either way" understates the difference. Whether the current path retries is Unknown, and durable redelivery adds automatic, delayed repeats that may arrive after the caller has given up or after a rollback.
- **F-08 (L-8):** P2 is too low for the adoption stage. Dependency order and which results the caller needs decide whether any call is deferrable and whether concurrent calls are a viable alternative, so this is P1.
- **F-12/F-03 (incumbent principle check):** "It meets the completion requirement directly" is not established, and L-3 says so itself. It should read that the incumbent has no unmet requirement shown, not that it meets one.

**Concessions:** L-1's arithmetic checks out (about 796.6/s; 12,000 backlog, 20 s wait and 25 s drain at 600/s). L-3, L-7 and the advice to decide event sourcing and queues separately stand.

## 2. Registry meaning check

- **F-02 (M-3):** Narrowed. I also claimed that writer saturation would hit all writes, **including the legacy rollback path**, because they share a failure domain, and that a separate event store trades that load for a second system and a dual-write consistency problem. Please restore both. I accept "unmeasured" in place of "likely cliff".
- **F-01 (M-1):** Meaning kept. My falsifier is split correctly between F-06 (window) and F-07 (excluded work).
- **F-03, F-04, F-05, F-08, F-09, F-10, F-11, F-12:** Meaning kept.
- **Proposal line:** It omits my "add admission control or capacity where measurement shows a need". C-2 has load rejection but not added capacity.

## 3. New material finding

- **M-10 (P1; Observed phrase, Inferred gap; confidence High):** "Thirty-day rollback required" is undefined. It could mean reverting the architecture at any time within 30 days of cutover, or reversing up to 30 days of data or effects (the latter cannot be done for sent external effects). The decision owner must define it, including the state and in-flight work to be preserved, before F-05 or gate G3 has a testable pass criterion.
