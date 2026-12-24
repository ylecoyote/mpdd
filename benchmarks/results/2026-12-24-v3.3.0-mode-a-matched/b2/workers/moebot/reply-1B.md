# Moebot: Iteration 1B

Requirements-Reviewed. No checks executed. I agree with Larrynator's verdict: reject the bundle now, keep the synchronous calls, and measure. My challenges mostly concern the boundary claims and checks behind it.

## 1. Challenges to Larrynator

| # | Target | Problem | Basis | Change wanted |
| --- | --- | --- | --- | --- |
| B1 | L1 / F-01 | The 4.8 million request (11.1 h) boundary counts only burst arrivals as late. A FIFO backlog also delays requests that arrive after the burst until it drains, so at that boundary there is no allowance left for them. My own M1 daily example has the same omission. | Inferred, High | Call 4.8 million a lower bound on the window, valid only with no other late work. Count post-burst lateness too. |
| B2 | L3 / F-04, F-09 | "Any rollback target must hold every fact accepted since cutover" is presented as an invariant, but L7 says the meaning of rollback is undecided. A restore to an earlier point deliberately lacks later facts and needs a separate reconciliation rule. | Inferred, High | State the invariant as conditional on the "revert without losing accepted work" reading. |
| B3 | Check C2 / F-02 | Neither cell stalls a downstream, yet recommendation 3 lists "bounding timeouts and admission" as candidate fixes. The check cannot show whether they are needed. | Observed in check text | Add stalled-downstream cells at both loads, with a deadline and a post-stall recovery criterion. |
| B4 | Check C2 / F-02, F-05 | No environment or downstream target is given. Ten burst trials offer 480,000 requests, or 1.44 million downstream calls at one of each call per request. Against live endpoints those are real, irreversible effects. | Count Inferred from the plan, High; use of live endpoints Unknown | Require safe substitutes or approved test endpoints, and state that substitutes do not prove real downstream capacity. Start each burst from steady 120/s and observe every request to completion or its deadline. |
| B5 | Check C3 / F-11 | All four cases start with a message already available to the consumer. None crashes between state commit and enqueue, so the check could pass with F-11 present. | Observed in check text | Add that cell. |
| B6 | Check C4 / F-04, F-06 | It has no cells or trial count, and "explained as pending" would pass an effect stranded in a disabled queue. It also has no assertion that the restored path did not repeat an effect. | Observed in check text | Define cells for queued, in-flight and dead-lettered work at rollback. Each registered effect must complete once or be held with a named owner and next action. |
| B7 | Check C1 / F-03 | Its decision table treats surviving a downstream outage as a possible reason for a queue, but the gate never asks that question directly. | Observed in check text | Add required outage behaviour to C1. |

## 2. Concessions

- **L1, L2:** The core arithmetic and the 97% bound are correct and match mine. No challenge beyond B1.
- **L7 / F-09:** Larrynator lists a reading I missed (finish a rollback within 30 days; Curlytron raises a similar one). I accept P0 for adoption, because a hard constraint with undecided meaning cannot be accepted or tested.
- **L check C3:** Its cells for a crash before the effect and a response lost after the effect are missing from my C3. The consolidated test should include both.
- **L check C2:** Ten burst trials are stronger than my three. I have no objection to ten, provided B4 is met. All counts remain provisional.
- **My M1:** The statement that every burst request could be late while a daily p99 passes needs a condition. One percent of 10,368,000 is 103,680, so after 48,000 late burst requests at most 55,680 others may be late, including those delayed by the backlog.

## 3. Registry corrections

**Lost or blurred mechanisms**

1. **Completed external effects cannot be undone by rollback** (M2, L7, C2). F-04 covers state and F-06 covers queued or in-flight work; neither covers this. Register it separately.
2. **Replay repeats effects** (M2, C2 step 2) is merged into F-05 with redelivery. The trigger and fix differ: replay must not invoke effect handlers. Split as a submechanism of F-05. No current check tests it; that is acceptable only while event sourcing stays rejected.
3. **F-03 combines a missing requirement with bundling.** Split them: missing requirement P0, bundling P1. That also explains Larrynator's differing L3 and L5 priorities.
4. **Cross-store consistency if the event log lives elsewhere** (L3) is absent from F-07. F-11 is related but covers only commit and enqueue. Add it as a submechanism.
5. **C8's open-transaction hypothesis** is mapped to F-07 but absent from its wording. Register it separately as Assumed, Low confidence, P2.
6. **F-13** should include M1's point that healthy enqueue latency can hide late completion. No proposed check exercises detection: my C4 only asks for "working" alerts. Add a stopped-consumer case that must raise a completion-age alert within a limit set beforehand.

**Priorities**

Most differences are about scope, not substance. I propose recording two scopes:

| ID | Adopting the proposal | Keeping the current path | Reason |
| --- | --- | --- | --- |
| F-01 | P0 | Not applicable | The completion definition and p99 window must be settled before queues can be justified |
| F-02 | P0 | P1 | A hard budget has no evidence for the new path; the current path needs measurement, but this does not block retaining it |
| F-04, F-06 | P0 | Not applicable | Both arise only from the change |
| F-05 | P0 | P1 | Queues add redelivery; current retry behaviour is unknown |
| F-07 | P1; adoption gate if new writes share the database | P1 for the unknown headroom | Placement is unspecified. The registry omits my condition |
| F-09 | P0 | Not applicable | See concession |
| F-11 | P0 for any queue | Not applicable | Unchanged |

P0 here means the missing evidence or decision blocks adoption. It does not mean the failure is established as reachable.

## 4. Late findings

| Alias | Mechanism | Basis | Confidence | Reachability | Priority |
| --- | --- | --- | --- | --- | --- |
| M10 | **Lateness outlasts the burst.** In the FIFO model, with constant completion rate C between 120/s and 800/s and arrivals returning to 120/s, the backlog at burst end is 48,000 − 60C and takes (48,000 − 60C) / (C − 120) seconds to clear. At C ≤ 120/s it does not clear. Most arrivals during that drain are also late. | Inferred | High in the model | Unknown; C not supplied | P0 for queue adoption; include in the F-01 gate |
| M11 | **Keeping synchronous calls has its own overload risk.** If a downstream stalls and requests wait up to a deadline of D seconds, up to 800 × D requests can be outstanding at burst load. Without a deadline and admission limit, they accumulate for as long as the stall and arrivals last. Caller retries could add more. | Inferred | High on mechanism | Unknown; deadlines, limits and retries not supplied | P1; does not justify the proposed design, but the retain recommendation should not imply the current path is safe |

**Remediation:** For M10, measure completion until the backlog clears, not just for 60 s. For M11, inspect deadlines, concurrency limits and retry policy, then run the stalled-downstream cells in B3.

## 5. Position after critique

My recommendation is unchanged, and I select no new architecture, so no further principle assessment is needed. I would change it for the same evidence listed in my 1A.
