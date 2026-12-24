# Larrynator: Iteration 2 (second-order analysis of the lock)

Evidence is still `task.md` as supplied. Support stays Requirements-Reviewed, I executed no check, and every rule below is Proposed.

Terms: a *row* is a saved intent in the current database. A *sender* is any process that delivers rows, normally the dispatcher. A *claim* is a mark that a sender commits on a row before sending it.

**Bounded or fatal?** Both of Moebot's fears are bounded. The uncertain work left by a rollback is bounded only if senders commit claims (Lock 1). The outage exposure is real, but one outbox removes only one of the three dependencies from intake (Lock 2).

## 1. Lock

- **Lock 1 (F-04c, F-34, F-05b, F-31, F-32): Moebot hands the work to a path that cannot pick it up.**
  - *Challenge:* The synchronous path acts only when a request arrives. A pending row has no caller waiting, so after Moebot's handover it is either stranded or needs a second dispatcher, written during an incident. My 1B rule had the same fault, and I withdraw it. Moebot is right that rollback must work with consumers stopped, but what has failed then is a sender. The record of what is owed is still in the database.
  - *Interactions:* With a healthy dispatcher, a handover gives every row a new executor for no gain, while Curlytron's rule moves none. Curlytron's rule fails elsewhere: if the rows are wrong, or the outbox is what overloads the writer, a healthy dispatcher keeps doing the damage during the rollback.
  - *Bound:* With claims, only claimed rows without a recorded outcome are uncertain. Ten senders claiming ten rows each leave at most 100, plus unresolved timeouts up to a cap the team sets. Without claims, any pending row may have been sent, and a five-minute stoppage at 120/s leaves 36,000 of them. (Sender count, batch size, and stoppage are Assumed.) Rows with wrong content are outside this bound.
  - *Rule I recommend:* Curlytron's ownership rule, with Moebot's stop-first step and a replacement sender for the failed case.
    1. Commit the switch in the current database. New work goes to the synchronous path, and no further intent can commit. If the dependency is down, switching also stops intake, so wait unless that is acceptable.
    2. Pause the sender unless the cause is known to lie elsewhere. It finishes sends in progress and claims nothing new. The effect is deferrable, so a pause costs only lateness, while a wrong send cannot be undone.
    3. Finish every accepted row from the same table, within the effect's deadline and the receiver's memory. If the dispatcher and the rows are sound, the dispatcher resumes at a rate the writer can carry. If the dispatcher is at fault, end its process and its access to the receiver, wait out sends already made, then run a replacement sender (its last good version, or a one-off job). If the rows are wrong, hold them.
    4. A request whose ID has a row gets that row's status and never sends. If order matters, new work for a record with an unfinished row waits behind it or is refused (F-29).
    5. People handle only rows that a lookup cannot settle, rows older than the receiver's memory, and rows with wrong content.
  - *What decides it:*
    - First Principles: the invariant is one executor and one recorded end per accepted ID. A handover adds an executor, so it is justified only when the sender is at fault.
    - SRP: the row owns the obligation, a sender owns attempts, and the synchronous path owns only what it accepts.
    - DRY: every sender shares one call, one ID rule, and one claim rule. Handing rows to the request path would add a second sending loop with its own limits.
  - *Basis and confidence:* Inferred. High on the missing recipient and the bound. Medium that six engineers can keep a replacement sender ready, so rehearse it before any trial.

- **Lock 2 (F-23, F-06, F-07, F-12, F-29): an always-on outbox is not the general answer to an outage.**
  - *Challenge:* Moebot calls an outage the strongest case for a queue and falls back to one always-on outbox. Moving one effect protects intake from one dependency; an outage of either of the other two still blocks it. The gain is at most the outage time that this one dependency causes on its own. The outbox also fits only an effect that may always finish late. An effect that may be late only during an outage would fall back under F-01, needing at least 788.7 completions/s if p99 is judged over the burst.
  - *Curlytron's save-on-failure, under the three tests:*
    - Outage during the burst: each request first waits for its call to fail. With a 250 ms deadline (Assumed), 800 x 0.25 = 200 requests wait at once, so a smaller worker pool blocks intake anyway. It then saves up to 800 intents/s. An always-on outbox carries that insert rate in every burst; here the writer first meets it during the outage.
    - Recovery: live calls and the saved backlog reach the dependency together (L-20), and live calls overtake older saved ones for the same record (F-29). With an always-on outbox, one dispatcher limits the total and can keep order.
    - Rare mode: saving, the "pending" reply, claims, and the drain all run for the first time in an incident. With an always-on outbox, only the deep backlog is rare.
  - *Rule I recommend:* let the callers and the effect's contract (P7) decide, in this order. Until each dependency's outage history is known, do neither.
    1. Callers can keep a refused request and retry it under the same ID: do neither. Fail fast, refuse excess, and require backoff. With P3's IDs and a receiver that deduplicates, that retry is safe and also completes half-finished requests (F-16a).
    2. They cannot, and the effect may always finish late: always record intent (P4).
    3. They cannot, and the effect may be late only during an outage: save on failure, using P4's table, claim rule, and sender. The receiver must deduplicate, because a row saved after a timeout starts with an unknown outcome (L-16). Stop calling a dependency known to be down. Begin only after one drill covers the outage, the 800/s burst, and recovery together. If the team cannot repeat that drill on a schedule, do neither.
    4. The effect must always finish within 250 ms: neither option helps.
  - *What decides it:*
    - First Principles: the need is that a request is not lost while a dependency is down. A caller that keeps it meets that need with no new state here.
    - SRP: the caller owns a request until it is accepted; the row owns it afterwards.
    - DRY: both modes are one table and one sender with a different moment of writing, so one effect never gets both.
  - *Basis and confidence:* Inferred. High that one outbox covers one dependency and that the peak insert rate is the same. Medium on the order of preference, because caller behaviour, outage history, and writer cost are Unknown.

## 2. New material findings

Each is created by a proposed fix. Parents are suggestions.

| Alias (parent) | Mechanism | Basis; confidence | Reachability | Priority | Remediation or check (Proposed) |
| --- | --- | --- | --- | --- | --- |
| L-16 (F-05) | A status lookup can answer "not found" while the first send is still waiting inside the receiver. Resending then repeats the effect. The risk is highest just after an outage, when the receiver works through its own backlog. P3 and the F-05 remediation treat a lookup as equal to deduplication, and so did I. | Inferred; High on mechanism | Unknown: what each receiver offers | P1; blocks an asynchronous effect whose receiver offers only a lookup | Resend after "not found" only once the receiver guarantees that the first send can no longer take effect. Without that guarantee, treat the effect as having neither protection. Test with a send held inside the receiver until after the lookup. |
| L-17 (F-04c) | Without a claim committed before each send, nobody can tell an unsent row from a possibly sent one after a sender fails. This is harmless only if the receiver deduplicates, because then every row can be resent. | Inferred; High | Unknown: receiver deduplication | P1 if P4 is tried | Commit claims, in batches if the writer needs it. Stop claiming when unresolved rows reach a set limit. Before batching, P4 then costs three writes per effect, not two; count them under F-06. |
| L-18 (F-04c) | The build that rollback returns to must recognise accepted IDs and send the same operation ID. The pre-trial build does neither, so redeploying it ignores pending rows and repeats retried operations. The check is still needed after the last row finishes, for as long as callers may retry. | Inferred; High | Reachable if rollback means redeploying the pre-trial build | P0 for any asynchronous effect | Put P3 and the accepted-ID check into production first, and name that build as the rollback target. The check reads the primary database on every request, so count it under F-06. |
| L-19 (F-05b) | While instances are switching, one can commit an intent just after another has checked for that ID and made the call. One operation then has two executors. | Inferred; High on mechanism | Unknown: deployment method | P1 if any effect becomes asynchronous | Keep the current mode in the database. Lock and check it in the transaction that commits an intent, and let the synchronous path take over only after the change commits. Test a caller retry sent across the switch. |
| L-20 (F-18) | When a dependency recovers, save-on-failure sends it live calls and the saved backlog together. Nothing limits the sum, so it can fail again and refill the backlog. | Inferred; High on mechanism | Unknown: dependency capacity | P1 if save-on-failure is tried | Set one shared limit on calls in progress. Live calls go first and the drain uses what is left. Test recovery during the 800/s burst. |
| L-21 (F-16) | Callers see a "pending" reply only during an outage, so their handling of it is untested. A caller that reads it as success or failure loses or repeats work. | Inferred; High on mechanism | Unknown: caller behaviour | P1 if save-on-failure is tried | Agree the reply with callers, and include a real caller in each drill. |

## 3. Final registry check

**Priority rulings.** I accept all six and maintain no dissent.
- F-04c, F-17, F-21, F-24: accepted as ruled.
- F-22: accepted at P0. It sets the pass condition for F-04 just as F-02 does for F-01, so my P1 was inconsistent.
- F-32: accepted at P1 with its block. Finite retention is Assumed, so it is not an established blocker.

**Not supported as written.** For these rows I support the mechanism, evidence state, and priority, but not the remediation.

| F-ID | Position |
| --- | --- |
| F-05, F-05a, F-05d, F-28 | The remediation treats a status lookup as equal to deduplication; it needs the condition in L-16. |
| F-16a | The listed actions find half-finished requests but name no one to finish or reverse them; state whether a caller's retry under the same ID does that, and name an owner if it does not. |

**Supported as written, with notes that do not withhold agreement.**
- F-03: deduplication and retention facts should come from each receiver's owner, not the SLO owner.
- F-11: burst frequency is Unknown, so set a date to stop waiting for a natural burst. After it, use the isolated test and ask each dependency's owner for latency under similar load.
- F-12: I read "unbounded" as "no limit is stated", since L-17 gives a way to bound it.
- F-14, F-16, F-18: I read their conditions as covering P4, the only asynchronous candidate left.
- F-23: worth adding "Moving one effect leaves intake blocked by an outage of either of the other two dependencies."
- F-35: a restore also erases operations accepted after the backup while their effects remain, so a later retry looks new.

**All other rows.** I support every row not listed under "Not supported as written", including its mechanism, evidence state, priority, and remediation. For F-04c, F-05b, F-34, and F-23, the remediation I support is the current text completed by the rules in section 1.
