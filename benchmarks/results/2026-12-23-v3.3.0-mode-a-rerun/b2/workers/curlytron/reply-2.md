# Curlytron: Iteration 2 (second-order analysis of the lock)

Evidence is task.md as supplied. Support stays Requirements-Reviewed. Everything proposed here is unexecuted.

## 1. Lock

- **Lock 1 (F-04c, F-34, F-05b, F-31, F-32): ownership belongs to the pending record, not to a path.**
  - **Challenge:** Larrynator's procedure protects "one executor at a time", which is only a stand-in for one effect per operation. If the receiver rejects a repeated ID, the revoke, wait, and lookup steps are unnecessary; if it does not, they are not enough. The handover also has nobody to run it. An accepted operation has no caller waiting, so "hand to the synchronous path" means a second dispatcher whose first real use is the incident.
  - **Failure sequence:** The dispatcher sends operation X and the receiver starts work on it. Rollback revokes the dispatcher and waits for the send to time out. The lookup for X says "not found", because the receiver has not finished. X is sent again and both calls take effect, although only one executor was ever active.
  - **Basis and confidence:** Inferred. High on the sequence; how each receiver behaves is Unknown.
  - **Rule:**
    1. *Entry condition:* an effect goes asynchronous only if its receiver rejects a repeated ID, even while the first call is still running, for longer than the effect's contract lets a record stay pending. If order matters, the receiver must also ignore an older version. A lookup alone qualifies only if the receiver states when "not found" is final, and a caller retry must then wait for that time too.
    2. *Rollback, dispatcher healthy or failed:* stop asynchronous acceptance, then run the sending loop from the release being returned to (C-13). The old dispatcher may be working, stuck, or dead, because overlapping sends of one ID produce one effect. Nobody has to diagnose it first.
    3. *Caller retry during the switch:* it runs synchronously under the same ID. The receiver lets one call through, and the loop closes the record when told it is a repeat. The state change is keyed by the same ID, so it is not applied twice.
    4. *Work left for people:* IDs older than the receiver's memory and IDs it permanently refuses, within F-12's daily limit.
    5. *What stays of Larrynator's procedure:* revoke first if the dispatcher is sending wrong content, because the receiver keeps whichever version arrives first.
  - **If no receiver qualifies,** which task.md line 14 may mean, no external effect goes asynchronous and this lock has nothing to settle.
  - **Check:** send one ID twice at once. Then revert with records pending and the dispatcher healthy, stuck, and killed in turn, with a caller retry arriving during each switch. Pass means one effect per ID and none unaccounted for.
  - **Principles that decide it:** *First Principles:* the invariant is one effect per ID, and the sequence above breaks it while "one executor" still holds. *SRP:* the receiver alone decides whether an ID has already happened, and the current database alone records what is owed; senders hold no authority, so any of them can be replaced. *DRY:* the fence, wait, and lookup are a second definition of "already done", used only in a rollback.
  - **Withdrawn:** my 1B rule needed someone to judge mid-incident whether the consumer was at fault, and it assumed the old release could check accepted IDs. Larrynator was right that one procedure should cover both cases.

- **Lock 2 (F-23, F-06, F-07, F-12, F-29): the effect's contract picks the mechanism.**
  - **Challenge:** Larrynator gives each effect one fixed deadline. An effect that may be late only while its dependency is down has two. P4 would have to meet the tighter one through the dispatcher on every normal day, which brings back Larrynator's own L-1 bound of at least 788.7 completions/s during the burst (if p99 is judged over the burst).
  - **Rule, only if F-23 is answered yes; until then, do neither:**
    1. *Always required within 250 ms:* do neither. Refuse quickly, because saved work would miss its deadline anyway.
    2. *Late only while the dependency is down:* call first, then commit the state change once, with the effect marked done or pending in that same row. One loop sends the pending ones.
    3. *May always finish late:* P4, which already survives the outage.
  - **How rule 2 behaves in the three cases the lock names:**
    - *Outage during the 800/s burst:* the writer commits the same rows at the same rate as in a normal burst, plus index entries for the pending marks. This assumes the request already writes a row here. If not, each failed call needs an insert, up to 800/s, which must pass F-06.
    - *Recovery:* new requests go straight to the dependency, so nothing new joins the backlog. It clears in backlog / loop rate, not backlog / (loop rate - 120/s). For example, a 10-minute outage at 120/s saves 72,000 effects. A loop at a hypothetical 20/s clears them in 72,000 / 20 = 3,600 s; a P4 dispatcher at 20/s never would.
    - *Rarely used mode:* the mark is written on every request, so intake has no separate mode. Ordinary timeouts also keep the loop in use, if the contract lets them be saved. An outage-sized drain still needs a rehearsal, and callers must be tested with the "pending" reply.
  - **Conditions:**
    - Hold no database transaction open during the call, and refuse excess work before the first call, not just before the commit.
    - A crash between call and commit leaves an effect without its state; a caller retry under the same ID repairs that. If callers do not retry, or the effect must not come before the commit, mark it pending in the commit and update it after the call. That costs one more update per request, under F-06.
    - The loop's rate is fixed (C-14).
    - Lock 1's entry condition applies, because the timed-out call and the loop are two senders for one ID.
  - **Basis and confidence:** Inferred. High that P4 does not suit the outage-only class. Medium on the single-commit form, because the current order of calls and commit is Unknown.
  - **Principles that decide it:** *First Principles:* the requirement is that accepted work survives an outage; dispatching calls that would have succeeded adds nothing to that. *SRP:* the request path owns the first attempt and the loop owns only what is marked pending. The cost is a delivery status on a business row, so keep attempt counts and errors out of it. *DRY:* one status per effect serves outage saving, half-finished requests (F-16a), and rollback accounting (F-04c). For six engineers that is one status, one loop, one rate limit, and one age alert, with no dispatcher on the normal path.
  - **Withdrawn:** my 1B version saved intent as a separate write that appeared only in an outage, at up to 800/s on the constrained writer.

## 2. New material findings

| Alias | Mechanism | Basis | Confidence | Reachability / feasibility | Priority | Remediation or check |
| --- | --- | --- | --- | --- | --- | --- |
| C-12 (suggested parent F-05) | A receiver may recognise an operation ID only once the first call finishes. A call that timed out may still be running, so a quick retry is not rejected and a lookup says "not found"; acting on either repeats the effect. P3 and Larrynator's lookup step both rely on this not happening. | Inferred; receiver behaviour Assumed | High on mechanism, Low on how receivers behave | Unknown | P1 on the current path; blocks any asynchronous effect | Ask each receiver whether it rejects a repeat while the first call is running, and when "not found" is final. Test by sending one ID twice at once. If it does not reject, wait for the stated time before any re-send. |
| C-13 (suggested parent F-04c) | All three 1B rollback rules assume the release being returned to can handle accepted work. A release from before the change sends no operation ID and has no sending loop, so pending records are stranded and caller retries repeat their effects. "Reverting the deployment" (F-22, first reading) can mean exactly that release. | Inferred | High on mechanism | Unknown: rollback method | P0 for any asynchronous effect, as F-04c | Ship operation IDs and the idle loop first, as their own release, and make that the rollback target. Its loop must read every pending-record format. Return to an earlier release only when nothing is pending. |
| C-14 (suggested parent F-13) | Created by Lock 2, rule 2. Sending saved work to a dependency that has just recovered can slow live calls past their deadline. Those calls are then marked pending too, so the drain creates its own backlog. | Inferred | High on mechanism | Unknown: dependency capacity at recovery | P1 if rule 2 is adopted | Fix the loop's rate whatever the backlog size, and pause it when live calls fail or slow. Test recovery at reduced dependency capacity with saved work outstanding. |

## 3. Final registry check

### Priority rulings
I accept all six and maintain no dissent.
- **F-04c, P0 for any asynchronous effect:** accepted. My own P0 rule covers an Observed hard constraint with no design to meet it.
- **F-17, P2:** accepted; this was my position.
- **F-21, P0 after F-08 and F-03:** accepted. The ordering removes my objection that the team would build queues to learn whether it needs them.
- **F-22, P0 as a decision input:** accepted. It sets a pass condition, as F-02 does.
- **F-24, P1 if concurrency is tried:** accepted. The condition does the work of my "P2 until the baseline misses".
- **F-32, P1 and blocks any asynchronous effect:** accepted; this was my position.

### Remediations I do not support as written
For every row in this table I support the mechanism wording, evidence state, and priority. Only the remediation is disputed.

| F-ID | My position |
| --- | --- |
| F-04c, F-05b, F-34 | Use the Lock 1 rule, and read "one named executor" as who is responsible, not as an exclusive right to send. |
| F-05, F-05a, F-32 | "Deduplicates or answers a lookup" is too weak: deduplication must cover a call that is still running, and a lookup counts only once "not found" is final (C-12). |
| F-35 | Where the receiver deduplicates, re-sending is itself the reconciliation, so pause only IDs older than the receiver's memory. |
| F-05d, F-28 | Before a deadline is added or tightened, also confirm that the receiver recognises an ID while the first call is still running (C-12). |
| F-14, F-29 | The per-record hold works only inside the dispatcher, and the synchronous path goes around it after a rollback or beside saved work; an effect that can also run synchronously needs the receiver-checked version, which also removes the need for a queue that can block. |
| F-30 | The 120/s minimum applies only when every request's effect is dispatched; a loop that sends only saved failures can be slower and still finish. |
| F-23 | Use the Lock 2 rule. |

### Support
- I support every row not named in the table above as currently written, including mechanism, evidence state, priority, and remediation: F-01, F-02, F-03, F-04, F-04a, F-04b, F-05c, F-06, F-07, F-08, F-09, F-10, F-11, F-12, F-13, F-15, F-16, F-16a, F-17, F-18, F-19, F-20, F-21, F-22, F-24, F-25, F-26, F-27, F-31, F-33, F-36, and F-37.
