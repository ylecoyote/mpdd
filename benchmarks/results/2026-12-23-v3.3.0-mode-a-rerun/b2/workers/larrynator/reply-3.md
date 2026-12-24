# Larrynator: Iteration 3 (operation state model for R1 and R2)

Everything below is Proposed and unexecuted. Support stays Requirements-Reviewed.

## 1. Artifact

X is one effect of one request: the caller's request key, the effect name, and the time the caller issued it (L-22). A state is what the current database durably says about X, so a crash leaves the previous state. A request commits only when each of its effects is confirmed or allowed to be open.

Both orders of call and commit are covered, because today's order is Unknown. The finishing loop is also P4's dispatcher. A slot is one unit of the agreed maximum of open records; a request takes it at admission and returns it if nothing is saved. An asterisk marks a row that goes beyond R1 and R2 as written. Event sourcing and projections (F-04, F-04a, F-04b, F-19, F-25, F-36) are outside this model.

### States

| State | What the current database says about X |
| --- | --- |
| NEW | Nothing. The receiver may still have applied X, after a timeout, crash, or restore. |
| UNMARKED | The state change is committed, but nothing says whether the effect happened. Occurs only where today's path commits before it calls. |
| OPEN | The effect is still owed ("pending"). |
| DONE | The receiver confirmed X, or confirmed a newer version that contains it. |
| PARKED | No automatic send. A named owner must act. Reasons: refused, too old, wrong content, unknown, erased. |
| CLOSED | The owner recorded the outcome. |

### Transitions

| # | Case | State | Actor | Guard | Operation | Next state | Failure response |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T1 | Refused at admission | NEW | Admission | A needed dependency is declared down and its effect may not be saved, or no slot is free | Refuse before the first call | NEW | Caller retries under X with backoff |
| T2 | Synchronous, call then commit | NEW | Request path | Admitted | Call X. Once confirmed, commit the state change and unique key, which also records X as done | DONE | Crash before the commit: a caller retry repeats T2 and repairs it |
| T3 | Synchronous, outcome unknown | NEW | Request path | Deadline passed; every receiver called so far applies an ID once | Commit nothing, log X, reply "unknown, retry under X" | NEW | No retry: the owner compares the log with the receivers, then finishes or reverses |
| T4* | Synchronous, outcome unknown | NEW, UNMARKED | Request path | Deadline passed; a receiver called so far may apply X twice | Park as "unknown", with the unique key; reply "unknown, do not resend" | PARKED | Crash before the commit: a resend can repeat the effect |
| T5 | Synchronous, commit then call | NEW | Request path | Admitted | Commit the state change and unique key, then call X | UNMARKED | Missing effect: only a caller retry (T15) or a comparison with the receiver finds it |
| T6* | Save on failure, call then commit | NEW | Request path | The call failed, or was skipped because the dependency is declared down; slot held | Commit the state change, unique key, and X open together; reply "pending" | OPEN | Commit fails: still NEW; the caller retries |
| T7 | Save on failure, commit then call | NEW | Request path | Admitted; slot held | Commit as in T6, then run T9 at once | OPEN | Crash after the commit: the loop finishes X |
| T8 | Always record (P4) | NEW | Request path | Contract always allows lateness; slot held | Commit as in T6, with no call | OPEN | As T6 |
| T9 | Finish | OPEN | Finishing loop, or request path after T7 | X inside the cut-off; dependency not down; shared call limit allows it; the loop skips records younger than one call deadline | Send X with the recorded content. On "applied" or "already applied", mark done | DONE | Timeout or crash: still OPEN; re-send after backoff. Past its deadline: alert |
| T10* | Older version | OPEN | Finishing loop | The receiver holds a newer version that contains this change | Mark done, "replaced" | DONE | Newer version lacks this change: the effect is lost, so it must not be asynchronous |
| T11 | Refused after acceptance | OPEN | Finishing loop | The receiver's refusal is final | Park as "refused" | PARKED | Refusal not final: treat as a timeout |
| T12* | Refused, synchronous | NEW, UNMARKED | Request path | The refusal is final, and an earlier effect or a committed state change must be undone | Park as "refused", with the unique key | PARKED | Nothing to undo: commit nothing and report the refusal |
| T13* | ID past the cut-off | NEW, UNMARKED, OPEN | Admission or finishing loop | X is older than the cut-off (B-1) | Make no call; park an existing record as "too old" | PARKED; NEW stays NEW | NEW: a caller that was only ever refused may use a new ID; after "unknown" it must ask the owner |
| T14 | Caller retry | OPEN, DONE, PARKED, CLOSED | Request path | Same X, same content | Reply with the recorded state | Unchanged | Record not yet visible during a switch: the retry runs as new. The unique key stops a second state change, the receiver a second effect |
| T15 | Caller retry | UNMARKED | Request path | Same X, inside the cut-off; the receiver applies an ID once | Call X again, then reply | UNMARKED | Receiver may apply X twice: T4 instead. Never reply "done" from the unique key alone |
| T16* | Caller retry, changed content | Any record | Request path | Content differs from the record | Refuse; a change needs a new ID | Unchanged | No record: the receiver must reject the mismatch |
| T17* | Rollback | OPEN | Finishing loop of the restored release | Acceptance stopped; old sender stopped by default; content recomputed from the state change matches (L-24) | Run T9 to T13 | DONE or PARKED | Mismatch: park as "wrong content". Old sender still running: the receiver drops repeats |
| T18 | Wrong first send | DONE | Reconciliation job | Content applied differs from content expected | Park as "wrong content"; do not re-send X | PARKED | Receiver cannot report content: compare the content that was sent |
| T19 | Owner action | PARKED | Named owner | Within the daily limit | Finish, reverse, or correct under a new ID linked to X | CLOSED | Limit reached: stop new asynchronous work |
| T20 | Restore, record back to an earlier state | OPEN | Finishing loop, started paused | As T9 | As T9; the receiver answers "already applied" | DONE | Past the cut-off: T13 |
| T21* | Restore, record erased | NEW | Restore operator | X is in the export, an outside log, or the receiver's list | Create a parked record, "erased" | PARKED | In none of them: the loss is invisible (L-23) |

### Invariants

Test each against four logs: the caller's (written before each request, with a tag that does not depend on X), the database, the receiver's, and every send. "At rest" means that no record is open.

| Label | Predicate | Violated by |
| --- | --- | --- |
| I-1 One effect | At every moment, the receiver's log holds at most one effect per caller tag and effect name. | F-05, F-05a, F-05b, F-05c, F-05d, F-28, F-31, F-32, F-35, F-37, F-38, F-39, F-40, F-41, L-22 |
| I-2 Nothing lost | At rest, every X answered "done" or "pending" has one effect, was replaced under T10, or is PARKED or CLOSED with a named owner. None is absent from the database. | F-04c, F-05, F-05a, F-07, F-34, F-35, F-39, L-23 |
| I-3 Clean refusal | No call is sent during an attempt that is answered "refused". | F-15, F-44 |
| I-4 No unowned half | At rest, each request has all of its effects, none of them, or a named owner for each missing or unwanted one. | F-16, F-16a, F-24, F-44, F-45 |
| I-5 One state change | The database never holds more than one state change per caller tag, and holds one for every request answered "done" or "pending". | F-07, F-31, F-35, F-39, F-41 |
| I-6 Right content | Every effect's content equals what the test computed from the caller's request, not what the record says. | F-46, L-24 |
| I-7 Order | Where order matters, the receiver ends on the newest accepted version of each business record, and that version contains every older change it skipped. | F-29 |
| I-8 Nothing overdue in silence | No call is sent past the cut-off. No record stays open past the cut-off, or past its deadline without an alert. | F-14, F-15, F-18, F-30, F-32, L-22 |
| I-9 Honest reply | "Done" is sent only when every effect of the request is applied. A real caller neither treats "pending" as finished nor resubmits it under a new ID. | F-01, F-16, F-43 |
| I-10 Bounded load | Calls in progress to each dependency stay within the shared limit, drain calls within their ceiling, and attempts within their cap. No database transaction is open during a call. | F-13, F-42, F-47 |
| I-11 Bounded manual work | Every PARKED record has an owner. Once the day's cases reach the limit, no new asynchronous work is accepted. | F-12, F-45 |
| I-12 Valid rollback target | Every release that rollback may restore sends X, enforces the unique key, and finishes a stored sample of every record format. | F-39, L-22 |

### Bounds

Example values are Assumed and only show the arithmetic.

| Label | Formula | Symbols and units | Initial state and rate assumptions | Kind | Gate for |
| --- | --- | --- | --- | --- | --- |
| B-1 ID cut-off | `age + lateness <= cutoff <= memory - settle - skew` | All in seconds. age: ID age at acceptance. lateness: longest the effect may be late. cutoff: greatest ID age at which any path may send. memory: receiver's guaranteed minimum, from first sight of the ID. settle: longest a sent call can still take effect. skew: largest clock difference | Age counts from the issue time in the ID. No rate assumption | Operating limit. Past it, a repeat is possible | R1 step 1; F-32, L-22 |
| B-2 Draining saved work | `N = 48,000 x bursts + 120 x (outage - 60 x bursts)`. Minimum: `rate >= N / deadline`. Operating: `rate >= N / (deadline - outage)`, with `rate <= dependency limit - live rate` | N: open records. bursts: whole bursts inside the outage. outage, deadline: s. Rates: confirmed calls/s | No open records at the start; 120/s outside bursts; one effect per request, all saved; loop starts at recovery and holds a constant rate without pausing | As labelled. A 600 s outage with one burst gives N = 112,800; a 14,400 s deadline then needs 7.9/s at minimum and 8.2/s to operate | F-15, F-18, F-42 |
| B-3 P4 dispatcher | `rate > 120` and `rate >= 48,000 / (60 + deadline)` | rate: confirmed calls/s. deadline: s | Empty backlog; 800/s for 60 s, then 120/s; every request dispatched; constant rate | Necessary minimum. From a 340 s deadline upwards, the first condition governs. For an outage, also meet B-2's operating rate | F-18, F-30 |
| B-4 Slots | `slots >= N + 800 x hold` | slots: maximum open records. hold: longest a request is in progress, s. N: from B-2 | All slots free when the dependency fails; constant 800/s for requests in progress | Necessary minimum to admit every request through the whole outage. With fewer, admission refuses earlier, which is safe | F-44 |
| B-5 Workers | `workers >= 800 x hold` | workers: requests that can be in progress at once. hold: s | Steady 800/s; every request held for the full time, as when a dependency hangs | Necessary minimum. One 0.25 s deadline holds 200. With no deadline, no number is enough | F-23, F-47 |
| B-6 Manual cases | `p <= limit / 10,368,000` | p: parked or unknown cases per operation. limit: cases per day | 120/s all day; one counted effect per request; no cases carried over | Operating limit. 20 a day allows 1.9 per million. Zero cases in n independent operations supports only p <= 3 / n (95%) | F-12 |
| B-7 In-budget queue | `rate >= 47,520 / 60.25 = 788.7` | rate: completions/s. 47,520 is 99% of 48,000 | Empty backlog; 800/s for 60 s; constant rate, any order; p99 judged over the burst | Necessary minimum for an effect that must finish within 250 ms through a queue | F-01 |
| B-8 Retry load | `calls <= 800 x (1 + retries)` | calls: calls/s to one dependency. retries: cap per request | Every call fails and is retried; constant 800/s; callers' own retries excluded | Worst case to agree with the dependency's owner. One retry gives 1,600/s | F-13 |
| B-9 Writer load to test | `commits = 800 x (1 + marks)` | commits: commits/s. marks: updates after the first commit | One commit per request today (Assumed); constant 800/s; loop keeps pace | Load the test must carry, not a pass threshold. T2 and T6: 800 at intake. T7 and T8: up to 1,600. Include the unique key's index | F-06 |

## 2. New material problems

- **L-22 (child of F-32): nothing limits how late a caller may retry.** R2 rule 2 relies on caller retries, but a failed synchronous request leaves no record, so no path can tell that its ID is older than the receiver's memory. For example, the call to A takes effect, the call to B fails, and the caller retries after B's outage. If that took longer than A's memory, A repeats. A late retry of a finished operation also repeats it if rollback has since restored a release without IDs.
  - *Change:* the caller stamps the ID with its issue time, the P7 contract gains one cut-off per effect, and every path refuses to send past it (T13, B-1).
  - *Basis:* Inferred. *Confidence:* High on mechanism. *Reachability:* Unknown (retry delay, receiver memory). *Priority:* P1 on the current path; blocks any asynchronous effect.
- **L-23 (child of F-35): a restore can erase accepted work without a trace.** If X is open and its effect has not happened, the erased record was the only note that it is owed. The receiver has nothing to list, so both F-35 checks pass. A restore that loses five minutes of commits at 120/s erases up to 36,000 operations (gap Assumed). Callers cannot be the safeguard, because R2 rules 4 and 5 exist for callers that cannot keep a request.
  - *Change:* export every ID and state before a planned restore. For an unplanned one, keep accepted IDs outside the database, or have the business accept the window that can be lost. The database stays the authority; the outside list only detects gaps.
  - *Basis:* Inferred. *Confidence:* High on mechanism. *Reachability:* Unknown (restore practice). *Priority:* P1 if any effect can be pending.
- **L-24 (child of F-46): rollback can send what the faulty release wrote.** R1 step 3 stops the old sender, then lets the restored loop send every open ID. If the withdrawn release wrote wrong records, the restored loop turns them into effects, which deduplication then protects. The ruling's reason for stopping the old sender applies here too: lateness is allowed, and a wrong send cannot be undone.
  - *Change:* the restored loop starts paused, recomputes each record's content from the committed state change, and parks any that differ. If the state itself is suspect, hold them all (T17).
  - *Basis:* Inferred. *Confidence:* High on mechanism. *Reachability:* Unknown (cause of the rollback). *Priority:* P1 for any asynchronous effect.

## 3. Final position check

**R1: not as written. I support it with three changes.**
1. Step 1: "reject an older version" is enough only when the newer effect contains the older one. Otherwise the receiver must apply effects in order, or the effect stays synchronous (T10, I-7).
2. Step 2: replace "while any ID is open" with "while any ID is open or inside the cut-off" (L-22).
3. Step 3: the restored loop starts paused and sends only records that pass the content check (L-24).

**Lookup-only receivers: I support the ruling.** I drop my conditional admission. Holding back every sender and caller until "not found" is final is more machinery than a first trial justifies.

**Stopping the old sender by default: I support the ruling.**

**R2: I support it with one addition.** Rule 4 should skip the call while the dependency is declared down. As written, every request still tries the call and waits out its deadline, which can use up the workers and stop intake (B-5).

**Rows I do not support as written.** Only the remediation is disputed; I support each row's mechanism, evidence state, and priority.

| F-ID | Position |
| --- | --- |
| F-12 | Its limit stops only asynchronous work, but F-16a and F-47 count current-path cases against it too, so the owner must also say what the current path does at the limit (for example, refuse requests that need the affected dependency). |
| F-14, F-29 | Rejecting an older version silently drops an accepted effect unless the newer one contains it, so they need R1 change 1. |
| F-16a, F-47 | A caller's retry is safe only if every receiver already called applies an ID once, and it cannot complete a request after a final refusal; in those cases park the request and tell the caller not to resend (T4, T12). |
| F-23 | Its remediation is R2, which needs the addition above. |
| F-32, F-39 | Their remediation is R1, which needs change 2. |
| F-46 | Its remediation is R1, which needs change 3. |

**Every other row:** I support every row I did not name, as written, including its mechanism, evidence state, priority, and remediation.
