# Moebot: Iteration 1B informed cross-critique

Evidence: task.md as supplied and the three 1A contributions, with my full 1A context retained. Support is Requirements-Reviewed throughout. Nothing was executed, and every remediation and check is Proposed.

**Position:** I agree with Larrynator's verdict: do not adopt now. My challenges are to the conditions that would reopen the decision, to checks that are unsafe or cannot pass as written, and to hazards in the synchronous path it prefers.

## 1. Critiques of Larrynator

Ordered by effect on the decision and the next steps.

**1. A slow synchronous path is not a reason to reconsider queues.**
- **Target:** reconsideration condition 1 and L-1 (F-01, F-03).
- **Challenge:** Condition 1 reopens queues if "the baseline replay shows the synchronous path missing its budget", yet L-1 shows that queue waiting spends the same budget. For work that must finish in 250 ms, six engineers would build a prototype that L-1 already predicts will not help.
- **Basis:** Inferred from L-1. **Confidence:** High.
- **Change:** Replace that clause with "the synchronous path misses its budget because of an effect the product owner has classified as deferrable". If the slow effect is required, look for the fix in the call path.

**2. The baseline replay can cause real effects.**
- **Target:** L-1 check and L-7 (F-11; new M-15).
- **Challenge:** Replaying 800/s for 60 s through the current path makes 48,000 x 3 = 144,000 downstream calls (assuming one of each per request), and any external effects among them would really happen. Stubs avoid that but cannot show the downstream tail latency the baseline needs.
- **Basis:** Inferred. **Confidence:** High on the mechanism. Whether the calls have external effects, and whether a test environment exists, are Unknown.
- **Change:** Trace the next natural burst first. Allow a replay only in an isolated environment, and report that it does not measure real downstream latency. Any replay that reaches a live dependency or the production writer needs its owner's authorization and a stop condition.

**3. The rollback invariant cannot be met as written.**
- **Target:** L-2 invariant (F-04, F-05).
- **Challenge:** L-2 requires "no accepted work lost or repeated", but exactly-once external effects are unavailable (`task.md:14`), and L-5 accepts that. A gate worded this way can never honestly pass.
- **Basis:** Constraint Observed; conflict Inferred. **Confidence:** High.
- **Change:** Keep that wording for database state only. For external effects, require that every accepted operation ID is completed, pending with one named executor, or listed as ambiguous with an owner, and that none is unaccounted for.

**4. Draining may be impossible when rollback is needed.**
- **Target:** L-2 remediation and check (F-04a, F-05b; new M-21).
- **Challenge:** Failing consumers are a likely reason to roll back, and a queue with failing consumers cannot be drained. A rehearsal with "non-empty queues" but healthy consumers would pass without testing that case.
- **Basis:** Inferred. **Confidence:** High on the mechanism; frequency Unknown.
- **Change:** Rollback must work with consumers stopped: block the queue path, hand pending operation IDs to the synchronous path, and send ambiguous ones to an owner. This gives each ID one executor at a time and does not rely on the failed component. Draining becomes optional. Rehearse with consumers stopped, live load running, and a data volume representative of day thirty.

**5. A daily p99 would hide the L-1 failure, not remove it.**
- **Target:** L-1 boundary and closing paragraph (F-02).
- **Challenge:** L says a p99 measured over a day or longer would "remove much of L-1". In its own C = 400/s row the last burst arrival still waits 60 s, whichever window is reported.
- **Basis:** Inferred. **Confidence:** High on the arithmetic; burst frequency Unknown.
- **Change:** Do not treat a long window as weakening the position unless the owner of the latency target accepts in writing that a whole burst may be late, up to a stated maximum. Report a burst-only p99 and the longest completion time beside whichever window is chosen.

**6. Timeouts come too early in the preferred path.**
- **Target:** "Keep and measure" alternative and L-5 (F-05d; new M-20).
- **Challenge:** L's first listed fix for the synchronous path is "bounded timeouts", but a call cut off by a timeout may still take effect, which is the ambiguity in L-5. For scale only, a deadline set at each call's own p99 would cut off 120 x 3 x 1% = 3.6 calls per second on average, each with an unknown outcome.
- **Basis:** Inferred. **Confidence:** High on the mechanism; current deadlines and effect types Unknown.
- **Change:** For calls that cause effects, put an operation ID or a status lookup in place before adding or tightening a deadline.

**7. A "stable" idempotency key needs an origin and a lifetime.**
- **Target:** L-5 remediation (F-05; new M-18, M-19).
- **Challenge:** If the server issues the key, a caller that times out and resubmits gets a new one, so the effect happens twice while every key reconciles. If the receiver forgets keys before a dead-letter retry or a late rollback resends the work, the repeat also looks new.
- **Basis:** Inferred. **Confidence:** High on both mechanisms; caller retries and receiver retention Unknown.
- **Change:** The key comes from the caller or is derived from the business operation, because only the caller knows whether two submissions are the same operation. The receiver must keep it longer than the longest delay after which the work could be resent. Older work goes to an owner instead of being resent automatically.

**8. Running the calls together does not by itself raise average downstream load.**
- **Target:** "Keep and measure" alternative (F-24).
- **Challenge:** At a fixed arrival rate, average calls in progress at each dependency equal arrival rate x mean call time, in series or together, so L's load claim holds mainly where a limited worker pool throttles calls today. The larger risk is that a serial path can stop after a failure, while concurrent calls have already started the other effects.
- **Basis:** Inferred, assuming steady state. **Confidence:** High on load, Medium on failure handling; current error handling Unknown.
- **Change:** Use the F-24 wording in section 4. Run calls together only where each effect is acceptable if another call fails.

**9. The missing requirement is a blocker.**
- **Target:** L-4 (F-08, F-22).
- **Challenge:** L uses L-4 to reject the full proposal and makes a named need its first reconsideration condition, yet rates it P1. The "no requirement" claim also assumes that "thirty-day rollback" means reverting the deployment; if it means restoring business state to an earlier day, a history requirement has been stated.
- **Basis:** Omission and ambiguity Observed; consequence Inferred. **Confidence:** High on the priority, Low that the restore reading is intended.
- **Change:** Rate F-08 P0. Add the restore reading to F-22 and ask about it together with F-02 and F-03. If it applies, compare a point-in-time restore and an audit table before considering event sourcing.

**10. The 70% CPU assumption favours the synchronous path.**
- **Target:** L-3 (F-06; new M-16).
- **Challenge:** L assumes the 70% was measured at 800/s and does not say what follows if it was not. Under L's own linear model, a reading taken below 0.70 x 800 = 560 requests/s would mean the current path already saturates the writer during the burst.
- **Basis:** Omission Observed; consequence Inferred. **Confidence:** High on the arithmetic, Low that it is happening. The 560 is a break-even that shows why the question matters, not a capacity figure.
- **Change:** Get the request rate and averaging interval behind the 70% before relying on any remaining headroom, including for the current path.

**11. The 97% bound does not cover the burst.**
- **Target:** L-6 (F-10; new M-17).
- **Challenge:** The bound holds only for the requests over which the 35, 45, and 60 ms figures were measured, and that load and window are not stated. If they are daily p99s, every burst call could fall in the 1% they ignore, as L's own 0.46% shows.
- **Basis:** Omission Observed; consequence Inferred. **Confidence:** High.
- **Change:** Add "for the measured population" to the bound, and state that it says nothing about the burst.

**12. The C = 800 row is critical load, not a pass.**
- **Target:** L-1 table and check (F-01).
- **Challenge:** Zero wait at C = 800/s depends on consumers never pausing: with no spare capacity, one 1 s pause leaves every later burst arrival waiting 800 / 800 = 1 s until the burst ends. L notes that variance needs more capacity, but its check does not test a pause.
- **Basis:** Inferred from L's model; pause length Assumed. **Confidence:** High on the arithmetic.
- **Change:** Label the row "critical load". In the check, keep sending arrivals at the set rate even when responses slow, include one consumer pause of a stated length, and measure until the backlog returns to its starting level.

**13. L-9's limits conflict with L-2, and parking can reorder work.**
- **Target:** L-9 (F-14, F-15; new M-22).
- **Challenge:** A maximum age or depth refuses or discards work, while L-2 forbids losing accepted work. Parking a failed item in a dead-letter queue also lets later items for the same record overtake it.
- **Basis:** Inferred. **Confidence:** High on the mechanism; ordering needs Unknown.
- **Change:** Refuse new work before its state change commits. Park and report accepted work that passes its useful age; never delete it. State per queue whether later items may overtake a parked one, and if not, hold every later item with the same key.

**14. The fallback records the same pending effect twice.**
- **Target:** "One durable outbox and one queue" alternative (F-07, F-12).
- **Challenge:** An outbox table is already a durable queue. Adding a second one gives the team two backlogs to watch and two retry policies for one effect.
- **Basis:** Inferred. **Confidence:** High on duplication, Medium on burden.
- **Change:** Use C-2 step 3 instead: one outbox table and one dispatcher that delivers directly. Add a broker only if measured outbox load or isolation needs require it.
- **Principle check:** The requirement is that an accepted, deferrable effect is not lost. An outbox row committed with the state change meets it, and a broker adds nothing to that guarantee. The database then solely owns what is still owed, and the dispatcher owns attempts under one retry policy.
- **Limits:** This costs at least two writes per effect (insert, then mark done) on the constrained writer, so F-06 still gates it. The dispatcher must also run deliveries in parallel: one at a time keeps up with 120/s only if mean delivery takes under 1/120 s = 8.3 ms.

**Accepted from Larrynator:** the L-1 conservation argument; its 796.6 requests/s figure, which fits a p99 better than my 796.7 for the last arrival; L-2 at P0; and the conditional priority in L-3.

## 2. Changes to my own 1A position

My recommendation is unchanged: do not adopt now.

- **M-7 (F-02):** P1 to P0. Without a window, the F-01 check has no pass criterion.
- **M-2 (F-06):** P0 to P1 while placement is Unknown. It becomes P0 for any design that adds a write to this database, until the load test passes. The write-mix replay in my check must run on an isolated copy.
- **M-12 (F-17):** P2 to P1. Without the mapping, nobody can say which queues sit inside the 250 ms boundary or who declares completion (L-10).
- **M-13 (F-20):** P2 by default; P1 if event sourcing is chosen and events carry personal or sensitive data.
- **M-6 (F-10):** My 97% statement needs the same population limit as critique 11.
- **M-14 (F-21):** Still P0 for adoption, but the benchmark comes after F-03 and F-08 are answered. C-1 is right that the answers may make it unnecessary.
- **M-3 (F-05):** "Assigned before the first attempt" is not enough. Operation IDs must come from the caller or the business operation.
- **Synchronous alternative:** I withdraw my claim that concurrent calls raise downstream demand. I also put operation IDs ahead of deadlines, an order my 1A reply did not state.
- **Fallback:** My wording ("one queue for that call, with an outbox only if M-2's capacity check passes") could allow a queue without an outbox, which reopens F-07. I replace it with C-2 step 3, within the limits in critique 14. If its writes do not fit, there is no asynchronous trial on this database.

## 3. New material findings

| Alias | Mechanism | Basis / confidence / reachability | Priority | Proposed remediation or check |
| --- | --- | --- | --- | --- |
| M-15 | **A baseline replay can cause real effects.** Replaying requests through the live path repeats the three calls and adds load to the production writer. | Inferred / High on mechanism / Unknown: effect types, test environment | P1; settle before any replay | As critique 2. |
| M-16 | **The 70% CPU figure may not describe the burst.** Its request rate and averaging interval are not stated. For example, a five-minute average of 70% can contain the whole 60 s burst at 100% (60 s x 100% + 240 s x 62.5% = 300 s x 70%). The current path may already saturate the writer. | Observed omission, consequence Inferred / High on arithmetic, Low that it is happening / Unknown | P1; one question answers it | Ask for the rate and interval. Record writer CPU, lock waits, and commit latency every few seconds through the next burst. |
| M-17 | **The downstream p99s may leave out the burst.** If they are daily figures and one burst occurs a day, all 48,000 burst calls to a dependency fit inside the 1% a p99 ignores (0.46%). | Observed omission, consequence Inferred / High on arithmetic / Unknown | P1 | Ask for the load and window behind each figure. Measure each dependency during a burst. |
| M-18 (under F-05) | **A server-issued operation ID misses caller retries.** A caller that times out and resubmits gets a second ID. The effect happens twice, the extra request adds load, and reconciliation by ID still passes. | Inferred / High on mechanism / Unknown: caller retry behaviour | As F-05 | As critique 7. Test by resubmitting the same operation after a timeout. |
| M-19 (under F-05) | **Receiver-side deduplication can expire.** If a receiver forgets keys before a dead-letter retry or late rollback resends the work, the repeat is treated as new. | Inferred / High on mechanism / Unknown: key retention | P1 if any effect becomes asynchronous | Obtain each receiver's retention period. Block automatic resend of anything older. |
| M-20 (under F-05) | **Tighter deadlines increase unknown outcomes.** None of the three 1A alternatives says that operation IDs must come before call deadlines. | Inferred / High on mechanism / Unknown: current deadlines, effect types | P1 | As critique 6. Count timed-out calls that later prove to have taken effect. |
| M-21 (under F-04) | **Rollback may depend on the component that failed.** If broken consumers prompt the rollback, a drain-first procedure cannot finish. | Inferred / High on mechanism / Unknown | P0 for any queue design, with F-04a | As critique 4. |
| M-22 (under F-14) | **Parking a failed item lets later items overtake it.** A dead-letter step can turn a blocked queue into out-of-order effects on the same record. | Inferred / High on mechanism / Unknown: ordering need | P1 if any queue needs ordering | As critique 13. Give held keys a size limit and an alert. |
| M-23 (under F-05) | **A database restore can resend completed effects.** Restoring a backup returns outbox or deduplication records to an earlier state, so effects completed since then look unsent. | Inferred / High on mechanism / Unknown: restore practice | P1 if an outbox or queue is adopted | Start the dispatcher paused after any restore. Reconcile IDs with receivers before resuming. |
| M-24 (under F-04) | **A phase change is not instant.** During a rolling deployment, old and new instances both accept writes, so L-2's "one authority per phase" fails for the length of the switch, in either direction. | Inferred / High on mechanism / Unknown: deployment method | P1 if event sourcing is adopted | The store must reject writes from the wrong phase. Test with both versions running together. |

## 4. Registry check

### Wording and provenance

Record these as 1B revisions and keep the original text.

- **F-02:** "The p99 window and population are not stated. If every request in one or two 48,000-request bursts a day were late, with no other misses, a daily p99 could still pass (0.46% or 0.93% of 10,368,000 requests). Three such bursts would fail it (1.39%). Later arrivals caught in the backlog lower that count."
- **F-08:** Add "assuming thirty-day rollback means reverting the deployment (F-22)".
- **F-10:** Change the bound to "at least 97% of requests in the population where those p99s were measured finish them within 140 ms. That population's load and window are not stated, so nothing follows for the burst." P1 stands.
- **F-19:** The row omits L-11's own rating for this mechanism: Assumed, Low, P2. Show it.
- **F-22:** Add a third reading: "or being able to restore business state to an earlier point within the last thirty days".
- **F-24:** "Running the three calls concurrently removes any stop-on-failure that a serial order provides, so other effects can occur after one call fails. At a fixed arrival rate it does not by itself raise average downstream load; it can if a limited worker pool throttles calls today. Whether the calls are independent is Unknown." Confidence: High on load, Medium on failure handling. C-2 step 2 raised only independence, so it should not be cited for the load claim.

### Priority

| F-ID | My position | Reason |
| --- | --- | --- |
| F-02 | P0, as a decision input | It sets the pass criterion for F-01. |
| F-04b | P1 if event sourcing is adopted, not "with F-04" | Drift needs a rule change during the window, so F-04's P0 should not carry over. |
| F-05, F-05a, F-05b | P0 for any asynchronous external effect | L-5 itself says queues "make redelivery routine", so this is normal operation. |
| F-05c | P0 for any event-sourced design | Replay is its main repair tool (C-3). |
| F-05d | P1 | The exposure may already exist, but its frequency is Unknown. |
| F-06 | P1 while placement is Unknown; P0 for any design that adds a write to this database, until its load test passes | It is not an established blocker until placement is known. |
| F-07 | P1 while placement is Unknown; P0 for any design with a separate broker or event store, until it shows how intent is recorded together with the state change | Name the placement first, because it decides whether F-06 or F-07 must be closed. |
| F-08 | P0 | Critique 9. |
| F-09 | P1 | F-08 applied to each component already forces the split. I would accept P0 if F-08 is ruled on only for the bundle as a whole. |
| F-12 | P1, and a condition for production cutover if any queue is adopted | Naming an owner does not create capacity. Require a drill completed by someone other than the runbook's author, and a list of the work that will stop. |
| F-17 | P1 | Section 2. |
| F-19 | P1 if event sourcing is adopted | Old code must be able to read the events for rollback to work. |
| F-20 | P2; P1 if event sourcing is chosen and events carry personal or sensitive data | No such data or duty is stated. |
| F-21 | P0 for adoption, after F-03 and F-08 are answered | Section 2. |
| F-22 | P0, as a decision input | It sets the pass criterion for F-04 and can change F-08. |
| F-23 | P1 | It affects the path all three of us prefer and is the strongest case for a queue. Check the dependencies' outage history and whether intake must continue during an outage. |
| F-24 | P1 if the calls are run together | Other effects can occur after one call fails. |

### Rows not named

I support every row I did not name, as written: F-01, F-03, F-04, F-04a, F-11, F-13, F-14, F-15, F-16, F-18, and F-25. That covers mechanism, evidence state, priority, and merging. Critiques 1 to 4, 12, and 13 change checks, conditions, or remediations attached to some of these rows, not the rows themselves. I read the P1 on F-14, F-15, F-16, and F-25 as applying only if queues or projections are adopted.
