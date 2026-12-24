# Curlytron: Iteration 1B (informed cross-critique)

Evidence is task.md as supplied plus the three 1A contributions. Support stays Requirements-Reviewed. Every change below is Proposed, and no check has been executed.

## 1. Critiques of Moebot

### 1. The one-queue trial and M-2's counterpoint (F-07, F-06)
- **Challenge:** The trial adds "an outbox only if M-2's capacity check passes", so a failed check leaves a queue with no outbox, which is the lost-intent gap in F-07. Closing that gap needs the intent committed with the state change; it does not always need an extra row.
- **Basis and confidence:** Wording Observed; loss Inferred. High.
- **Change:** Make the check gate the trial, not the outbox. If no form of atomic intent passes F-06, run no trial. Test a second form alongside the outbox: a pending marker on a row the request already writes, plus a sweep that re-sends overdue ones. It saves an insert but still needs a completion update and an index. That such a row exists is Assumed.
- **Principle check:** *First Principles:* the invariant is that intent and state commit together. *SRP:* a marker puts delivery state on a business row, so limit it to one effect; use an outbox for several effects or when the message must be a snapshot. *DRY:* a marker avoids a second copy of the payload, while an outbox copies it on purpose.

### 2. "Harden only what the measurements implicate" (F-11, F-05d, F-16)
- **Challenge:** Latency traces show that a call timed out, not whether its effect happened or which of the three effects is missing. A latency-only baseline could clear the path all three of us want to keep while its repeated and half-finished effects stay invisible.
- **Basis and confidence:** Inferred. High on the mechanism; frequency Unknown.
- **Change:** Extend the F-11 check. For each timeout or failed request, compare the outcome with each receiver's record, where the receiver can report it. Count effects that happened without being recorded, and requests with only some effects done.

### 3. Concurrency "raises simultaneous downstream demand" (F-24)
- **Challenge:** While calls succeed, concurrency does not raise the average load on any dependency: calls in flight equal arrival rate times mean call latency (Little's law), in series or in parallel. The real cost is the lost early exit, because one failed call no longer stops the other two.
- **Basis and confidence:** Inferred. High on load, assuming arrival rate and call latencies do not change. Medium on the early exit, which assumes the current path stops at the first failure. If the three calls share a backend, their load bunches more but its average is the same.
- **Benefit, for comparison:** if each call's p99 is unchanged, the same union bound gives at least 97% of requests finishing all three calls within max(35, 45, 60) = 60 ms, instead of 140 ms in series.
- **Change:** Replace the F-24 wording (section 4). Before trying concurrency, test independence, ordering, and partial failure.

### 4. M-3 rollback (F-04, F-04a, F-05b)
- **Challenge:** M-3 merges two rollbacks. Restoring state after events become authoritative is a thirty-day problem that only event sourcing creates; a queue leaves only unfinished messages, and that problem ends when the last accepted one finishes.
- **Basis and confidence:** Inferred. High on the split; Medium on the rule below.
- **Change:** Let rollback change who accepts new work, not who finishes accepted work. The consumer finishes what the queue path accepted. The synchronous path takes new requests, and checks retried ones against accepted IDs first. If the consumer is itself the fault, stop it, wait out its in-flight calls, and reconcile its unfinished IDs before anything re-sends them. Rehearse both cases. Do not count F-04 or F-04a against a queue-only trial that keeps the current store authoritative.
- **Principle check:** *First Principles:* the invariant is one executor per accepted operation. *SRP:* the accepting path owns the operation to the end, so the healthy case has no handover. *DRY:* both paths must share one definition of the effect call and its operation ID.

### 5. "A queue becomes a serious option" for outages (F-23)
- **Challenge:** During an outage, an effect always required within 250 ms is late with or without a queue. If lateness is acceptable only during an outage, keep the synchronous call and save its intent durably only when the call fails, so normal traffic pays no extra hop or write.
- **Basis and confidence:** Inferred. High on the limit; Medium on the bypass. Feasibility Unknown.
- **Change:** Add this option ahead of the one-queue trial, for outage isolation only, with these conditions:
  - Commit the saved intent with the request's state change, and reply "pending" only after that commit.
  - Cap the saving rate at what the F-06 test passes and reject the excess, because a full outage can save at the arrival rate.
  - Look up ambiguous timeouts before re-sending under the same ID.
  - Hold later work for the same entity if order matters.
  - Rehearse the path on a schedule, because normal traffic never exercises it.
- **Principle check:** *First Principles:* accepted intent must survive an outage, so a durable record is needed only once a call fails. *SRP:* the request path owns the operation until the saved intent commits; then one dispatcher does. *DRY:* both use the same call code and ID rule. The cost is a second mode of operation. An always-on queue has one mode but charges every request.

### 6. M-2 as a P0 gate (F-06)
- **Challenge:** M-2 counts the writes that bookkeeping adds but not the work that deferral moves out of the burst, so the net effect on the writer is unknown in sign as well as size. Its check also needs a design's write mix, so it cannot be a first action.
- **Basis and confidence:** Inferred. High that the sign is open; whether any of the three calls uses this database is Unknown.
- **Change:** Lower F-06 to P1 and keep it as a gate that must pass before cutover. Measure net writer load with the deferred work moved out of the burst, and include the drain that follows.

### 7. M-14 as P0 (F-21)
- **Challenge:** M-1 already says to reject queues if nothing is deferrable, in which case M-14's benchmarks are never needed. Ranking them P0, "requiring first action", tells six engineers to build queues to find out whether to build queues.
- **Basis and confidence:** Observed in M-1, M-14, and the P0 definition. High.
- **Change:** Lower F-21 to P1, as a gate that must pass before any queue cutover. It comes after F-08, F-03, and the F-11 baseline.

### 8. M-1, M-9, and M-11 as separate policies, and M-7's burst metric (F-02, F-03, F-13, F-15)
- **Challenge:** A completion class, retry limit, maximum age, and age alert that are set separately can contradict each other; for example, retries can outlive the work's useful life. All four follow from one fact per effect: how late it may finish.
- **Basis and confidence:** Separate policies Observed; contradiction Inferred. Medium.
- **Change:** Make one table, with one row per effect, the only source for these values.
  - *Columns:* normal deadline; deadline while its dependency is down; p99 window; action on expiry; and what the receiver offers against duplicates, including how long it remembers an ID.
  - *Derived from it:* expiry age, last retry, age alert, and admission depth (measured completion rate times time left).
  - *Kept separate:* backoff and the cap on retry traffic, because they protect the dependency.
  - The second column adds a class M-1 lacks: required within 250 ms normally, allowed late only during an outage.
  - Report M-7's burst-only p99 as a diagnostic unless the owner adopts it, because task.md line 9 does not require it.

**Conceded:** M-1's arithmetic matches mine, and an enqueue acknowledgement must not count as completion. I accept M-4 at P0, M-5 at P1, M-6's bound, M-8 as a block on production cutover, M-12 at P2, and M-10's caller-visible status for any asynchronous effect.

## 2. Changes to my 1A position

- **C-1:** Adds the third class from critique 8.
- **C-2, step 2:** Concurrency stays, now with the early-exit cost from critique 3.
- **C-2, step 3:** "One outbox table" becomes "intent committed with the state change", as a marker or an outbox. If outage isolation is the only need, saving intent on failure (critique 5) comes first.
- **C-3:** Rollback no longer hands pending work to the synchronous path. Accepted work finishes where it was accepted, and is reconciled only if the consumer is the fault. Re-sends also get an age limit (C-9).
- **C-4:** The net effect on the writer has unknown sign. I withdraw the 43% figure as a basis for any gate: it is nominal, and the added cost per request is Unknown.
- **C-5:** The baseline also compares outcomes, as in critique 2.
- **Priorities:** F-09 drops from P0 to P1. My P0 against the bundle rests on F-08.
- **Recommendation:** Unchanged. Do not adopt event sourcing plus four queues now.

## 3. New material findings

| Alias | Mechanism | Basis | Confidence | Reachability / feasibility | Priority | Remediation or check |
| --- | --- | --- | --- | --- | --- | --- |
| C-9 (suggested parent F-05) | Receiver-side idempotency, which M-3, L-5, and my C-3 all rely on, lasts only as long as the receiver remembers the ID. A dead-letter re-send, rollback reconciliation, or event replay after that period looks new, so the effect repeats. | Inferred; finite retention Assumed | High on mechanism, Low on actual retention | Unknown: retention not supplied | P1; a gate for any asynchronous effect | Get each receiver's guaranteed retention. Never re-send automatically past it; after that, allow only a status lookup or an owned manual decision. Check by re-sending one ID inside and after the period in a test system. |
| C-10 (suggested parent F-06) | The synchronous design we all prefer may also add writes to the 70% CPU database. An operation ID that must survive a crash has to be saved before the first attempt, unless it can be derived again. No 1A contribution counts that write. | Inferred | Medium | Unknown: whether requests already carry a stable ID | P1 | Derive the ID from an identity that exists before the call (a caller-supplied request ID, or the key of a row already saved) plus the effect name. Save only ambiguous outcomes. If a crash must be covered and callers do not retry with the same ID, a pre-call record is unavoidable and goes through the F-06 test. |
| C-11 (suggested parent F-22) | "Thirty-day rollback" (task.md line 13) could also mean restoring business data to an earlier time. That would be the history requirement F-08 finds missing, and would count for keeping history rather than against event sourcing. | Assumed | Low that this is meant; High that it would change F-08 | Not applicable | P1: a cheap question that could reverse part of the case | Ask with F-22: revert the software change, or restore data to an earlier time? If data, compare database point-in-time recovery and a history table before event sourcing. None of them undoes an external effect. |

## 4. Registry check

**Priority rule I applied:** P0 is for an Observed hard constraint the proposal does not address, or an owner question without which no design can be chosen. A test of a chosen design is P1 and still blocks cutover. By this rule the P0 rows are F-01, F-02, F-03, F-04, F-04a, F-04c (proposed below), F-05 with F-05a to F-05c, and F-08.

### Priority positions

| F-ID | My priority | Reason |
| --- | --- | --- |
| F-02 | P0, with F-03 | The same owner answers both, and F-01 cannot be called a breach until the window is known. |
| F-04, F-04a | P0 against the proposal as written | They do not apply to a queue-only trial that keeps the current store authoritative. |
| F-04b | P1 if event sourcing is adopted | It is a cost of running two rule sets, not of the missing authority. |
| F-05, F-05a, F-05b, F-05c | P0 for any design that makes an external effect asynchronous or replayable | The constraint is Observed and the proposal has no answer to it. F-05c applies only if something can be replayed. |
| F-05d | P1 | It stays live under the recommended design. |
| F-06 | P1, gate before cutover | Critique 6. |
| F-07 | P1, gate on any queue trial | Critique 1. |
| F-08 | P0 | C-11 is the one reading of task.md that could weaken it. |
| F-09 | P1 | Splitting the decision is how F-08 gets tested for each part. |
| F-12 | P1, blocks production cutover of any new asynchronous path | I join Moebot. |
| F-14, F-15, F-25 | P1 only if, respectively, an ordered queue, any durable queue, or projections are adopted | They do not exist under the recommended design. F-18 and F-19 already carry such conditions. |
| F-17 | P2 | F-08's test already drops a queue with no stated requirement. |
| F-20 | P2 now; P1 once a durable event, message, or dead-letter payload would carry such data | Whether such data exists is Unknown. |
| F-21 | P1, gate before any queue cutover | Critique 7. |
| F-22 | P1 | Ask with F-02 and F-03. Use the stricter reading until answered. |
| F-23 | P1 | Ask early: a yes would supply the requirement F-08 finds missing. |
| F-24 | P2 until F-11 shows a missed budget | Only then is concurrency worth its cost. |

### Wording and splits

- **F-03, append:** "An effect may also be required within 250 ms normally but allowed to finish late while its dependency is down."
- **F-04a, split:** keep the ID and original wording, and record that its stale-state half applies only to event sourcing. Add **F-04c** (parent F-04; aliases L-2, M-3): "Work already accepted into a queue or dead-letter store is never executed after the switch back." Inferred; Medium; reachability Unknown. P0 against the proposal as written; P1 cutover gate for a queue-only trial.
- **F-06, replace:** "Event, projection, outbox, deduplication, or rollback-support writes add load if they share the single writer, which already runs at 70% CPU during peak. Deferring work that uses the same database removes load from the burst. The net change is Unknown in size and sign. Saturation stalls every path that shares the writer." Evidence state: 70% Observed; both effects Inferred; placement Assumed.
- **F-07, replace the last sentence:** "Committing the intent with the state change closes the gap. An outbox is one form. Every form adds some write under F-06 and still allows duplicates under F-05."
- **F-13, append:** "This also applies to retries on the current synchronous path." Reachability becomes "Unknown: current retry behaviour and queue design are not supplied". Priority stays P1.
- **F-16, add F-16a** (parent F-16; alias M-10, which raised it although the row omits it): "On the current synchronous path, one call can succeed and another fail, leaving a half-finished request with no stated owner." Inferred; High on mechanism; reachability Unknown (call order and failure handling not supplied); P1. I support F-16 itself at P1.
- **F-22, append:** the third reading in C-11.
- **F-23, replace:** "Keeping the synchronous calls lets an outage of one dependency block intake. A queue removes that only for effects allowed to finish late during the outage. An effect always required within 250 ms misses it under either design."
- **F-24, replace:** "Running the three calls concurrently does not raise the average calls in flight at any dependency while calls succeed and arrival rate and call latency are unchanged. It removes the early exit, so one failed call no longer stops the others and more requests can end half finished. It is invalid if one call needs another's result or order; independence is Unknown." Confidence: High on load, Medium on partial effects. On aliases: my C-2 step 2 said only that independence is Unknown and made no claim about load.

### Support

- I support every row not named in this section's table or list as written, including mechanism, evidence state, priority, and merging: F-01, F-10, F-11, F-18, and F-19.
- For rows named only for priority, I support the mechanism, evidence state, and merging as written.
