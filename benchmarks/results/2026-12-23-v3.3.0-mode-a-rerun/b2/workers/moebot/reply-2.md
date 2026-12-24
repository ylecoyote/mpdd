# Moebot: Iteration 2, second-order analysis of the lock

Evidence: task.md as supplied, the 1A and 1B contributions, and the adjudicated registry. My earlier context is retained. Support stays Requirements-Reviewed. Nothing was executed, and every rule, remediation, and check below is Proposed. "Dispatcher" also covers a queue consumer.

## 1. Lock

- **Lock 1 (F-04c, F-05b, F-31, F-32, F-34): the receiver, not the choice of executor, has to guarantee one effect per operation.**
  - **Conceded:** A healthy dispatcher should finish what it accepted. My "hand pending IDs to the synchronous path" does not work: that path runs only when a caller calls, and this caller has already been told "pending".
  - **Challenge:** Curlytron's invariant is one executor per accepted operation. We cannot enforce it, because a call that has been sent cannot be recalled. Its guard, checking retried requests against accepted IDs, also misses cases during the switch.
  - **Failure sequences:**
    - A faulty dispatcher's timed-out call is still inside a slow receiver. "Wait out its in-flight calls" ends at our deadline, not the receiver's. Reconciliation finds nothing, the ID is re-sent, and both calls take effect.
    - A retry reaches a switched instance and checks the accepted IDs just before the original request commits on an unswitched one. It finds nothing, and both paths send.
    - A new request for the same record has a new ID, so it passes the check and overtakes the older pending one (F-29).
  - **Basis:** Inferred. **Confidence:** High on the sequences, Medium on the rule. Deployment method, caller retries, and order sensitivity are Unknown. So is receiver deduplication, and `task.md:14` may mean that none exists. Ask that first: if no receiver deduplicates, no effect qualifies below and both locks fall away, unless the business accepts duplicates.
  - **Rule:**
    1. An effect may leave the synchronous path only if its receiver applies each operation ID once, for longer than the longest re-send delay, and, where order matters, rejects older versions. A lookup alone does not qualify, because its answer is safe only if no other send is outstanding. The business may still accept a stated rate of duplicates, as already ruled.
    2. The release with caller-supplied IDs (P3) goes live first and is the oldest one a rollback may restore. The current database accepts each ID once, through a unique key written with the state change and counted under F-06.
    3. Rollback stops new asynchronous work and lets the dispatcher finish. The on-call engineer may stop the dispatcher on suspicion, without a diagnosis. A finishing job in the synchronous release then re-sends every open ID still inside the receiver's retention period.
    4. A caller's retry during the switch may take either path, because it carries the same ID.
    5. People handle only parked or refused items, IDs past retention, and effects sent with wrong content.
  - **Why:** *First Principles:* the invariant is one business effect, and only the receiver sees every send. *SRP:* the receiver already owns deduplication (P3); the accepting path cannot own an operation to the end if rollback removes that path. *DRY:* one rule covers caller retries, crashes, and both kinds of exit, while Curlytron's needs two procedures and a diagnosis to choose between them.

- **Lock 2 (F-23, F-06, F-07, F-12, F-29): saving on failure suits an effect that may be late only during an outage, but a request must be refused before its first effect, not after.**
  - **Conceded:** For that class, Curlytron's option beats P4. P4 would put dispatcher pickup inside the 250 ms on every request (F-01) and add writes to every request on a writer whose headroom is unknown.
  - **Challenge:** Two of its conditions are weak when the outage meets the burst. The saving cap refuses work too late. Committing the saved intent "with the request's state change" also assumes that today's path finishes its calls before it commits, which is Unknown.
  - **Failure sequence:** Dependency B fails during the burst. A request's call to A takes effect, its call to B times out, and the saving cap is already used up. The request is refused, but A has happened and nobody owns it (F-16a). Meanwhile every request first waits out B's deadline. If that deadline used the full 250 ms, 800 x 0.25 = 200 requests would be waiting on B at any moment, and their remaining effects would be late too.
  - **Basis:** Inferred. **Confidence:** High on the sequence unless B is the first call; Medium on the rule. Call order, outage history, and writer headroom are Unknown.
  - **Rule:**
    1. Do neither until the owner says that intake must continue, at what rate, and through how long an outage. Until then, refuse a request before its first call while a dependency it needs is down. If callers can hold the request and resubmit under the same ID, stop here.
    2. Otherwise save on failure, only for effects that pass the Lock 1 receiver test. The effect's contract defines when a dependency counts as down and when it has recovered. While it is down, skip its call, and decide "save" or "refuse" before the first call.
    3. If the path must commit before it calls, a save after the failure is a second commit that a crash can lose. In that case record the intent with the first commit on every request, try the call at once, and let the dispatcher finish what is still open.
    4. Let single failed calls use the same path, so that it runs in ordinary weeks and not only in rehearsals. They count as late. On recovery, cap the drain so that live calls go first.
    5. Run the F-06 test at the owner's rate on top of the burst. One minute of outage during the burst means 48,000 saved effects. If the test fails, do neither. Keep P4 for an effect that may always finish later.
  - **Why:** *First Principles:* nothing needs storing until a call fails, so a write on every request is not justified for this class. The decision to refuse cannot wait that long, because an effect that has happened cannot be refused. *SRP:* admission alone refuses work; after the first call, the request or the dispatcher must finish it. *DRY:* one definition of "down" sets when lateness is allowed, when calls are skipped, and when the drain starts. Both classes share one intent record, one dispatcher, and one ID rule.

## 2. New material findings

Each is created by a fix proposed in 1B or in this lock.

| Alias | Mechanism | Basis / confidence / reachability | Priority | Proposed remediation or check |
| --- | --- | --- | --- | --- |
| M-25 (under F-05b) | **Rollback can restore a release without the shared ID.** A revert past the P3 release brings back code that sends no ID or a new one, so a retry repeats an effect that is still open elsewhere. A down-migration that drops the intent table also deletes the only list of accepted work. | Inferred / High on mechanism / Unknown: how releases are reverted | P0 for any asynchronous effect | Make the P3 release the oldest permitted rollback target. Keep the table until every ID is finished. Check by retrying an accepted request against the restored release. |
| M-26 (under F-05) | **A status lookup can answer "not found" too early.** A timed-out call may still be queued inside a slow receiver and take effect after the lookup, so the re-send duplicates it. Slow receivers cause the timeouts, so the error is likeliest when lookups are used. | Inferred / High on mechanism / Unknown: receiver behaviour | P1 on the current path | Treat "not found" as final only after a settling time the receiver states, or if the receiver can cancel the ID. Check by holding a call inside a test receiver past its deadline, running the lookup, then releasing the call. |
| M-27 (under F-16a) | **Refusing to save after another effect has happened leaves a half-finished request.** This is the Lock 2 sequence. | Inferred / High on mechanism / Unknown: call order | P1 if saving on failure is tried | Decide before the first call while the dependency is down. Hold back saving capacity for requests already in progress when it fails: arrival rate x (time to declare "down" + call deadline). Check by starting an outage mid-burst; pass only if no refused request caused an effect. |
| M-28 (under F-16) | **A receiver can refuse an effect after the request was accepted.** Retrying does not fix a refusal on business grounds, and the state change is already committed. | Inferred / High on mechanism / Unknown: whether any receiver can refuse | P1 for any asynchronous effect | Add "can the receiver refuse it?" to each effect's contract. If yes, keep the call synchronous, or define an undo step with an owner. |
| M-29 (under F-05) | **Deduplication also protects a wrong first send.** If a faulty dispatcher sent wrong content, the corrected re-send under the same ID is ignored, and reconciliation by ID reports success. | Inferred / High on mechanism / Unknown | P1 for any asynchronous effect | Compare content as well as ID when reconciling. Correct a wrong effect under a new ID, with an owner. |
| M-30 (under F-28) | **"IDs before deadlines" can leave a call with no deadline at all.** If a receiver offers neither deduplication nor a lookup, the F-28 remediation blocks every new deadline, so a hung dependency can hold all workers and stop intake. My own 1B rule caused this. | Inferred / High on mechanism / Unknown: current deadlines, receiver support | P1 on the current path | Allow the deadline in that case. Report the outcome as unknown, do not retry automatically, and count these cases against the F-12 limit. |

## 3. Final registry check

**Priority rulings.** I accept all six: F-04c, F-17, F-21, F-22, F-24, and F-32. I drop my P1 on F-17, because F-08 and F-03 cover my reason for it. I dispute no other priority.

**Rows I do not support as written**

| F-ID | Part | My position |
| --- | --- | --- |
| F-05, F-05a | Remediation | "Or answers a lookup" is too weak for an asynchronous effect; require deduplication or an accepted rate of duplicates (Lock 1, M-26). |
| F-05d, F-28 | Remediation | The ID must be one the receiver deduplicates on, because an ID it ignores resolves nothing, and the line needs the conditions in M-26 and M-30. |
| F-12 | Remediation | The daily limit needs a consequence: when it is passed, the asynchronous path stops accepting work. |
| F-15 | Remediation | Refuse before the first effect, not only before the state change commits (M-27). |
| F-16a | Remediation | Comparing outcomes finds half-finished requests but names nobody to finish or reverse them, so add an owner, an action, and the F-12 limit. |
| F-18 | Mechanism | The added comparison is wrong for a consumer outage, because the synchronous path has no consumer to fail; replace it with "If a dependency fails instead, the synchronous path fails those requests outright, while a queue keeps them but makes later requests late." |
| F-29 | Remediation | Holding later items behind a parked one fails on rollback unless synchronous requests for that record are held too; otherwise require the receiver's version check. |

**Locked rows.** For F-04c, F-05b, F-23, and F-34, I support the mechanism, evidence state, and priority. Their remediation should follow the rules in section 1.

**All other rows.** I support every row not named in the table or as locked, as written and including its remediation: F-01, F-02, F-03, F-04, F-04a, F-04b, F-05c, F-06, F-07, F-08, F-09, F-10, F-11, F-13, F-14, F-16, F-17, F-19, F-20, F-21, F-22, F-24, F-25, F-26, F-27, F-30, F-31, F-32, F-33, F-35, F-36, and F-37. Lock 2 and M-28 add two items to the F-03 contract (what counts as "down", and whether the receiver can refuse), but I do not dispute that row.
