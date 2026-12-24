# Larrynator: Iteration 1B (informed cross-critique)

Evidence is still `task.md` as supplied. Support stays Requirements-Reviewed, and I executed no check. Every change below is Proposed. "Step" means a step of Curlytron's C-2 ladder.

**Summary:** I share Curlytron's recommendation: do not adopt now, keep the synchronous path, and measure it. Critiques 1 to 3 correct the reasoning behind it. Critiques 4 to 10 are conditions on the fallback ladder, which carries more hidden state than C-2 says.

## 1. Critiques of Curlytron

**Conceded:** C-1's arithmetic reproduces, and its order of work is better than mine (define completion before benchmarking). C-4 is right to hold its own outbox to the same database gate. C-3 is right that local deduplication cannot close the crash gap between effect and record.

**1. C-2 latency context, C-5 (F-10, F-11): the p99s may not describe the burst.** C-2 calls the baseline "plausible" because at least 97% of requests finish the three calls within 140 ms, but that bound covers only the window and load the p99s were measured on, which are not stated. Over a day, each p99 may ignore 1% x 10,368,000 = 103,680 calls, more than the 48,000 in one burst, so every burst call could be slower than its p99 while all three figures stay true.
- *Basis:* Inferred from Observed inputs; one burst a day and one call per dependency per request are Assumed. *Confidence:* High on the arithmetic; whether it happens is Unknown.
- *Change:* replace "plausible" with "Unknown at burst load", add the condition to F-10, and register L-12. My L-6 and Moebot's M-6 have the same gap.

**2. C-2 "no requirement" (F-08, F-22): line 13 may be one.** C-2 says task.md states no requirement for "rebuilding state", but "Thirty-day rollback required" could mean restoring business state to a point up to thirty days back. That is less likely than reverting the migration, yet it would be the one supplied line that supports event sourcing.
- *Basis:* text Observed, reading Inferred. *Confidence:* High that the text allows it, Low that it is intended.
- *Change:* add this reading to F-22 and make F-08 conditional on it. Even then, database point-in-time recovery or a history table would have to be ruled out first, so the recommendation stands.

**3. C-1 (F-01, F-03): the conclusion goes further than the proof.** The bound shows that queues do not lower the completion rate *required*; it does not show that they cannot raise the rate *achieved*, for example by batching writes, so "without adding useful capacity slack" is too strong. C-1 also says a later effect "can be buffered" but asks for no deadline, and without one "deferrable" cannot be tested or sized.
- *Basis:* Inferred. *Confidence:* High on the logic; any gain from batching is Unknown.
- *Change:* limit the conclusion to the required rate, as F-01 already does. Reword F-03 to require a deadline D for each deferrable effect. Completing all 48,000 burst requests within D seconds of arrival needs at least 48,000 / (60 + D) requests/s, and always more than the 120/s average. That is 796.7 at D = 0.25 s and 400 at D = 60 s; from D = 340 s the average rate becomes the limit. These are necessary minimums, not sizing targets.

**4. C-2 step 1 (F-05d, F-13): deadlines and retries have costs it does not state.** A deadline that fires after a call is sent leaves the effect's outcome unknown, so step 1 creates more of the ambiguity C-3 warns about; set at a call's own p99, it would cut off about 1% of calls, or 480 per dependency in a burst if that p99 held there. "Only within the remaining budget" limits retry time, not retry count: a dependency failing in a hypothetical 5 ms could be tried 50 times in 250 ms.
- *Basis:* Inferred; the deadline setting and 5 ms are Assumed. *Confidence:* High on the mechanism.
- *Change:* before adding or tightening a deadline, define what the request does on expiry: look up status, retry under the same ID, or report an unknown outcome. Cap attempts as well as time. Extend F-13 to the synchronous path.

**5. C-2 step 2 (F-24, F-16): concurrency changes failure behaviour.** "Adds no durable state" is true but incomplete: in series, a failed call can stop the ones after it, while concurrent calls can leave two effects done and one failed.
- *Basis:* Inferred. *Confidence:* High on the mechanism; whether today's code stops on failure is Unknown.
- *Change:* define "independent" as "no call's success decides whether another should run". Reword F-24 as in section 4.

**6. C-2 step 3 against C-3 (F-04a, F-05b): a flag is not a rollback.** "Disable the path by flag" contradicts C-3's handover rule: a flag that stops the dispatcher strands pending rows, and one that stops only new rows lets a retried request run synchronously while its row is still pending. C-3's "drain or fence" is also too loose, because a broken dispatcher is a likely reason to roll back and cannot be relied on to drain.
- *Basis:* Inferred from Curlytron's own text. *Confidence:* High.
- *Change:* use one procedure that works with the dispatcher down. Stop new rows, revoke the dispatcher's right to send, wait for outstanding sends to time out, resolve each pending ID with the receiver, then hand undelivered IDs to the synchronous path unchanged. A flag may start this procedure but does not replace it.

**7. C-2 step 3 (no row yet): "one dispatcher" hides a choice.** If it sends one item at a time, it keeps up with the 120/s average only if delivery plus bookkeeping averages under 1/120 s = 8.3 ms, which the supplied p99s do not establish. If it sends concurrently, an older effect can land after a newer one, and the operation ID will not reveal it.
- *Basis:* Inferred; one effect per request Assumed. *Confidence:* High on both mechanisms.
- *Change:* step 3 must state the dispatcher's measured sustained rate and whether the effect is order-sensitive. Register L-13 and L-14.

**8. C-2 step 4 (F-06, F-07): a broker does not remove the outbox write.** Step 4 offers a broker when outbox load is too high, but publishing to a broker normally still needs that write to stay atomic with the state change. The broker takes retry and parking bookkeeping off the writer, not the intent record.
- *Basis:* Inferred. *Confidence:* High on the mechanism, Medium that no other atomic method is available.
- *Change:* use step 4 only for isolation or for measured delivery bookkeeping. If the intent write itself fails the F-06 test, the effect stays synchronous.

**9. C-3 remediation (F-05): the operation ID is not stable enough as defined.** An ID assigned "at the original commit" does not survive a caller's retry, which arrives as a new request and gets a new ID. Receiver deduplication also works only while the receiver remembers the ID, and parked or rolled-back work may be sent again days later.
- *Basis:* Inferred. *Confidence:* High on the mechanism; caller retries and receiver retention are Unknown.
- *Change:* derive the ID from a key the caller supplies and repeats, store it before the first attempt, and expire unsent work before the receiver forgets the ID. Register L-15 under F-05.

**10. C-3 fallback (F-05, F-12): "route to an owner" has no volume limit.** If one request in 10,000 ended ambiguous (a hypothetical rate), average load would produce 10,368,000 / 10,000, or about 1,037 cases a day for six engineers.
- *Basis:* volume from Observed inputs, rate Assumed. *Confidence:* High on the arithmetic, Low on the rate.
- *Change:* an effect whose receiver offers neither deduplication nor a status lookup may not move to a queue or outbox, unless the business accepts a stated rate of duplicates or losses. On the current path, allow manual handling only where measured volume fits a stated daily limit. Moebot's M-3 fallback needs the same limit.

My disputes over C-2's priority (F-09), C-7 (F-18), and C-8 (F-19) are in section 4.

**Principle check, revised step 3 only.** This is the one proposal whose consequences I would materially change.
- *First Principles:* it is needed only for a named effect that may finish after 250 ms and must survive a dependency outage. It contains that failure; it does not prevent duplicates or reordering.
- *SRP:* the current database stays the authority for business state. Each operation ID has one executor at a time, and revoking the dispatcher's right to send is what transfers that role.
- *DRY:* retry, expiry, and deduplication rules are defined once and used by both paths.

## 2. Changes to my own 1A position

- **L-4 (F-08): P1 to P0 for adoption.** It is Observed, it decides my own recommendation, and it does not depend on unknown capacity or topology.
- **L-5 (F-05): P1 to P0 for any asynchronous effect; P1 for the current path.** I rated L-2 P0 because a hard constraint had no supporting design. The same is true here.
- **L-1 (F-01): the bound no longer needs FIFO.** If p99 is judged over the burst, at least 47,520 requests must finish within 60.25 s of its start. That needs 47,520 / 60.25 = 788.7 requests/s in any service order; FIFO needs 796.6. Reordering the queue therefore does not rescue the proposal.
- **L-2 (F-04):** replace "drained or fenced" with the procedure in critique 6.
- **L-3 (F-06):** I withdraw the 43% figure as a decision input; C-4 and M-2 derive it too. The 70% reading is not tied to 800/s and CPU may not be the limit, so it cannot set a threshold. Use measured commit latency at 800/s. Priority stays P1.
- **L-6 (F-10):** add the missing window and load condition from critique 1.
- **L-10 (F-17):** the unexplained fourth queue drops to P2. Ordering becomes L-13.
- **L-11 (F-20):** P2 to P1 if events hold personal or sensitive data.
- **Alternatives (F-24):** I withdraw "concurrency also raises simultaneous downstream load" as a general claim.

**Recommendation: unchanged, with the same confidence.** First actions, in order:
1. The sponsor names the requirement and says what "thirty-day rollback" means (F-08, F-22).
2. The SLO owner sets the p99 window, the effects that must finish inside 250 ms, and a deadline for the rest (F-02, F-03).
3. The team measures the current path at 800/s for 60 s (F-11, L-12).

## 3. New material findings

| Alias | Mechanism | Basis | Confidence | Reachability / feasibility | Priority | Remediation or check (all Proposed) |
| --- | --- | --- | --- | --- | --- | --- |
| L-12 | The window and load behind the 35, 45, and 60 ms p99s and the 70% CPU reading are not stated. Critique 1 shows the p99 case. For CPU, a five-minute average of 70% also fits 60 s at 100% plus 240 s at 62.5%. The current path could already fail during the burst while every supplied figure stays true. | Observed omission; consequence Inferred; averaging periods Assumed | High on arithmetic | Unknown | P1 | Record the window, sampling interval, and request rate for each figure. Re-measure all four during 60 s at 800/s. |
| L-13 | Retries, concurrent consumers, parked items sent later, or a return to the synchronous path can apply an older effect to a record after a newer one. The two have different operation IDs, so deduplication does not catch it. L-10 named ordering, but no registry row holds it. | Inferred | High on mechanism | Unknown: whether any effect is order-sensitive | P1 if any queue or outbox is adopted | State for each effect whether order matters. If so, send a per-record version that the receiver checks, or allow one delivery in flight per record. Test by delivering two updates in reverse. |
| L-14 | A dispatcher that sends one item at a time and averages 8.3 ms or more per delivery never clears its backlog at 120/s, even with no outage. This applies to step 3 and to my own one-queue alternative. | Inferred; serial sending and one effect per request Assumed | High on the bound | Unknown: mean delivery time not supplied | P1 if the outbox trial goes ahead | Measure sustained dispatcher throughput. Require it to exceed 120/s by enough to clear a burst within the effect's deadline. |
| L-15 | Proposed child of F-05. A repeated effect gets past deduplication because a caller's retry created a new operation ID, or because the receiver has discarded the old one. | Inferred | High on mechanism | Unknown: caller retries, receiver retention | As F-05: P0 for any asynchronous effect, P1 for the current path | Apply critique 9. Test a caller retry after a timeout, and a resend older than the receiver's retention period. |

## 4. Registry check

| F-ID | My position | Replacement or reason |
| --- | --- | --- |
| F-02 | P0, with F-03 | Until both are settled, no test can pass or fail the 250 ms budget. |
| F-03 | Reword; keep P0 | "The task does not say which of the three effects must finish inside 250 ms, or the deadline for any that may finish later. Only an effect with a later deadline can be buffered." |
| F-04a | Keep ID, text, and P0; add a child row | The row joins two triggers. Stale old state needs event sourcing. Stranded work needs only a queue or outbox, so it also affects the one-effect trial that Curlytron and I suggest. Child: "Switching off any queue or outbox strands work that is pending, in flight, or parked." P0 for any asynchronous effect. |
| F-04b | P1 if event sourcing is adopted | Drift is a later correctness risk. The blocker is the missing authority in F-04. |
| F-05, F-05a, F-05b, F-05c | P0 for any asynchronous effect | I drop my P1. F-05c applies only where events are replayed. |
| F-05d | P1 | It must be resolved before new deadlines are added to the current path (critique 4). |
| F-06 | P1; P0 if these writes are confirmed on this writer without a passing load test | Saturation depends on two Unknowns, and F-21 already gates adoption on measurement at P0. Add to the evidence state: "peak means the 800/s burst" is Assumed. |
| F-07 | P1 if a separate store or broker is chosen | Add: "If the event log is itself the commit point and consumers read from it, the gap closes without an outbox." |
| F-08 | P0 | I drop my P1. Evidence state: "Observed omission, unless the third reading in F-22 applies." |
| F-09 | P1, not P0 | Being separable is not a defect that blocks adoption; the missing requirement (F-08) is. Curlytron gave C-2 one P0, and the registry copied it to both halves. Also record that an authoritative event log could replace an outbox, so the two decisions are separable but not unrelated. |
| F-10 | Reword; keep P1 | After "within 140 ms", add: "over the window and load the p99s were measured on. These are not stated, so the bound may say nothing about the burst." |
| F-12 | P1, blocking production cutover | I agree with Moebot. Add manual reconciliation volume (critique 10). |
| F-13 | Reword; keep P1 | "Retries without a count limit add load to a slow or failing dependency, on the synchronous path as well as in consumers." |
| F-16 | Keep P1; add a child row | The row dropped a point from M-10. Child: "The current synchronous path can also stop after one or two of the three effects." P1, reachability Unknown. |
| F-17 | P2 | I agree with Moebot. The F-08 check already makes the sponsor justify each queue. |
| F-18 | P1 if queues are adopted; add the comparison | "The synchronous path would have failed the outage's requests outright. A queue keeps them, but also makes requests that arrive after recovery late." |
| F-19 | Reword; P1 if event sourcing is adopted | "Every event version written in the window must stay readable by the projector that rebuilds the old state, and by any earlier event-sourced release that may be redeployed." The pre-adoption code reads no events, so C-8's "old code" is the wrong reader. |
| F-20 | P1 if events hold such data; otherwise not applicable | I agree with Moebot. My P2 let low confidence lower the priority. |
| F-22 | P1; add a third reading | Add: "or restoring business state to a point up to thirty days back." |
| F-23 | P1 | This is the main limit of the design all three of us recommend, and C-2 steps 1 and 2 do not state it. Check outage history and whether intake must survive an outage. |
| F-24 | Reword; P1 if concurrency is tried | "Running the three calls concurrently assumes that no call's success decides whether another should run, which is Unknown. If the current path stops at the first failure, concurrency removes that protection and leaves more partial results. At a fixed arrival rate and latency, it does not raise the mean number of calls in flight at any dependency (arrival rate x mean latency). It can raise load if the current path is throttled by its own worker limit." C-2 step 2 raised only the independence point, so its alias should cover that clause alone. |

I support every row not named above as written: F-01, F-04, F-11, F-14, F-15, F-21, and F-25.
