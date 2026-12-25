# Checkout outage review: decision brief

## Recommendation

**Do not publish the draft as written.** Rewrite the root cause around the configuration change, remove all three actions and replace them. Do not raise the number of connections per application server again until an automatic check keeps the total within what the database can safely hold.

## Why

1. **The stated root cause does not fit the facts.** Earlier emails of this size caused no incident, and the last three reached 15, 16 and 16 servers. What was new was the 14:02 change from 50 to 200 connections per server. At 16 servers that allows 3,200 connections against a database limit of 2,000; before the change it allowed 800. Checkout also recovered after the change was undone while email traffic was still arriving. The email was the trigger that added servers; the change removed the headroom. That the fleet actually hit the limit this way is inferred: no connection counts or database error logs were supplied.
2. **Action 2 is dangerous.** At about 10 MB each, 5,000 connections need about 50 GB on a 32 GB database server. Even 3,200 would take about the whole machine. How the database would fail is not known, but it could be worse than refusing connections.
3. **Nothing in the draft stops a repeat.** Server connection settings, the number of servers and the database limit are not checked against each other on the facts given.
4. **The original problem is back.** Since the undo, requests again wait for a connection at the daily peak. The draft does not mention it, and it creates pressure to reapply the change.
5. **The draft blames people instead of describing gaps.** Nothing supplied shows that engineering needed notice of the email. Approval of large emails would gate a routine task and leave any other traffic able to trigger the same failure. "Be more careful" cannot be completed or checked.

## What to do

### Changes to the text (all needed before publishing)

1. **First: delete Action 2, and record a hold on raising the per-server setting.** The platform team (proposed owner) holds it until the check in action 4 below is enforced. The cost is that peak-time waiting continues meanwhile, so give the check a date. The hold must never block lowering the setting.
2. **Replace the summary and root cause.** Suggested wording:

   > **Summary.** Checkout failed on Tuesday [date] from 14:09 to 14:49 (40 minutes). Customer impact: not yet measured.
   >
   > **Root cause.** A 14:02 change raised each application server's maximum database connections from 50 to 200. Routine automatic scaling for a promotional email (10 to 16 servers) then allowed up to 3,200 connections against a database limit of 2,000. We infer this from the refusals that began at 14:09 and the recovery after the change was undone; connection counts and database errors are to be confirmed.
   >
   > **Contributing factors.** The review of the change did not mention the database limit. There is no alert on database connections. The test environment has two servers, so it reaches at most 400 connections. Requests had been waiting for connections at the daily peak, which is why the change was made.

   The draft's 47 minutes matches the time from the change (14:02) to recovery, not the time checkout was down. Keep 47 only with evidence that checkout failed before 14:09. Do not say that 10 servers would have been safe: 10 × 200 is exactly the limit, with nothing spare for any other database user.
3. **Remove the email approval and "be more careful" actions.** Sharing the email calendar is optional and is not a fix.

### Replacement actions (list them with one owner, a date and a completion test each)

Owners below are proposals. Listing these is needed to publish; completing them is not.

| Action | Owner | Done when |
| --- | --- | --- |
| 4. Set a safe connection budget and a maximum server count; enforce both with an automatic check; decide what requests do when the server maximum is reached | Platform team | The check rejects an over-budget change to the per-server setting, server maximum, database limit or memory budget, passes a compliant one, and never blocks an undo |
| 5. Fix the peak-time waiting within that budget; measure the cause first | Application team | Waiting is within an agreed threshold in a load test |
| 6. Alert on database connections | Platform team | A test with a lowered threshold reaches the on-call engineer; the real threshold is recorded |
| 7. Load-test at the maximum server count before any increase | Platform team | No database refusals, and memory stays within budget |
| 8. Show recent changes with each page, check them early, and find out why the undo took 11 minutes | On-call lead | An exercise passes and the explanation is recorded |

The safe budget is the lower of the database's connection limit and what its memory can hold, less a reserve and any other database users. No new per-server number can be set yet: the maximum server count, other users and the database's other memory use are not given. A shared connection pooler is worth evaluating for action 5, but it adds a component on the checkout path and does not replace the check. The fix may instead be shorter connection hold times or a larger database.

### Also add to the review

- The date, the timeline and the customer impact. Mark what is unknown; do not estimate it.
- The response: paged at 14:12; a restart at 14:20 did not help; "what changed?" was asked at 14:31, 22 minutes after the failure began; the undo started at 14:38; checkout worked at 14:49.

## What would change this

- Database logs or connection counts showing that the refusals had another cause would reopen the root cause.
- Evidence that this email brought far more traffic than earlier ones would give it a larger role. Only server counts are given for earlier sends, not traffic volumes.
- A measured memory cost well below 10 MB per connection would weaken the memory objection to a higher limit. It would not remove the need for a budget and check.

## How far to trust it

This rests only on the supplied text, which was read; nothing was run, and no code, configuration, logs or measurements were examined. The arithmetic is firm. The chain of cause is a strong inference, and every proposed fix and test is untried. Three separate reviewers agreed on the main points, but they may share the same blind spots, and none approved this final wording. One first rated the missing budget check as important rather than blocking, and did not object to treating it as blocking for publication.

The supporting record follows.

---

# Review record

## 1. Verdict and scope

- **Verdict:** hold publication; rewrite cause and actions.
- **Execution:** Mode A, relayed isolated workers. Active: Larrynator, Curlytron, Moebot. Shempomatic not activated (critique of a factual draft, no greenfield design). All 1A, 1B and 3 replies received.
- **Model-family mix:** not recorded in the trace. Assume shared-family limitations.
- **Artifact:** `task.md` as supplied (no version identifier). Hybrid anchoring. Focused breadth.
- **Phases:** 1A, 1B, adjudication, 3. Lock: **No Material Friction**; Iteration 2 skipped. Iteration 3 ran because P0 flaws remain in the draft.
- **Evidence scope:** Source-Checked against the supplied text only; every decisive anchor was re-read at adjudication. All remediations and checks are Proposed; none executed.

## 2. Prioritized action plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Evidence | Confidence / Dissent |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | Pool change let scaled fleet exceed limit | Rewrite cause; email is trigger | Inferred; fix Proposed | High |
| F-02 / P0 / 1A | 5,000 connections exceed database memory | Delete Action 2 | Inferred; fix Proposed | High arithmetic; Medium failure mode |
| F-03 / P0 / 1A | No enforced connection budget | Budget, server cap, automatic check | Inferred; fix Proposed | High; Larrynator first rated P1 |
| F-04 / P1 / 1A | Peak waiting is live | Interim hold; measure and fix | Observed gap | High |
| F-05 / P1 / 1A | 47 minutes versus 40 | State 40 minutes | Observed | High |
| F-06 / P1 / 1A | Email approval targets routine trigger | Remove | Observed facts | High |
| F-07 / P1 / 1A | "Be careful" is untestable | Replace with owned controls | Observed | High |
| F-08 / P1 / 1A | Unsupported blame | Blameless system wording | Observed | High |
| F-09 / P1 / 1A | No connection alert | Add and test alert | Observed | High |
| F-10 / P1 / 1A | Two-server test cannot show failure | Static check plus load test | Inferred | High |
| F-11 / P1 / 1A | Response delay unanalysed | Show changes; explain undo time | Observed times; inferred cause | Medium |
| F-12 / P2 / 1A | No impact, date, timeline | Add; mark unknowns | Observed | Medium |
| F-13 / P2 / 1A | Actions lack owner, date, test | Add all three | Observed | High |
| F-14 / P2 / 1A | No reserve or other clients | Include in budget | Assumed | Medium |
| F-15 / P1 / 1A | No readings; 3,200 is a ceiling | Label inferences; fetch readings | Observed absence | High |

No finding is labelled consensus: no persona was asked to approve the final wording.

## 3. Decision gates and first strike

Stage: release. Two paths are gated: publishing the review, and raising the per-server setting again. All gates are Proposed and unexecuted. The publication and pool-increase gates were drafted mainly by Moebot, with cases from Larrynator; the other personas did not critique the consolidated plan.

### A. Before publishing (artifact checks on the final text)

| Gate (findings) | Method and pass criterion | If it fails |
| --- | --- | --- |
| P1 Numbers (F-02, F-05) | Recompute 40, 400, 2,000, 3,200 from `task.md`. 40 minutes, or 47 with evidence or definition; response intervals name their start; no raise to 5,000. | Hold publication |
| P2 Cause (F-01, F-08, F-15) | Claim-by-claim read: change is cause, email trigger; capacity says "could exceed"; events marked inferred unless logs cited; 10 × 200 not called safe; no unsupported blame. | Hold |
| P3 Actions (F-02, F-03, F-04, F-06, F-07, F-09, F-10, F-11, F-13, F-14) | Old actions 1 to 3 gone. Actions exist for budget check, interim hold, peak wait, alert, test coverage, response and undo time, other clients and reserve. Each has one owner, date, completion test. | Hold |
| P4 Record (F-12, F-15) | Date, timeline, impact present; unavailable items marked unknown with an owner. | Hold |

### B. Before the per-server setting is raised (all block)

**Budget rule (F-03).** Decimal MB; "about 10 MB" taken as 10.

```text
S  enforced maximum app servers connected at once (including any deploy/restart overlap)
P  maximum pool per server
O  maximum connections from other clients
R  reserved connections
L  database connection limit
M  database server memory = 32,000 MB
B  memory used other than by connections (MB)
H  memory headroom (MB)

D = S*P + O + R
C = min(L, floor((M - B - H) / 10))
ACCEPT iff all inputs are known AND D <= C
```

Undo exemption: a change that raises none of S, P, O, R or B, and lowers neither L nor M, passes even with inputs missing, so the check cannot stop the 200 to 50 undo.

Illustrative cases (not settings; O=0, R=0, L=2,000, B+H=4,000 unless stated):

| Case | D versus C | Result |
| --- | --- | --- |
| S=16, P=50 | 800 ≤ 2,000 | accept |
| S=16, P=125 | 2,000 ≤ 2,000 | accept arithmetically; no reserve |
| S=16, P=200 | 3,200 > 2,000 | reject |
| S=16, P=200, L=5,000 | 3,200 > 2,800 | reject (memory) |
| S=16, P=125, R=100 | 2,100 > 2,000 | reject (reserve) |
| S=16, P=125, B+H=16,000 | 2,000 > 1,600 | reject (memory) |
| S=17, P=125 | 2,125 > 2,000 | reject (server maximum raised) |
| S=16, P=100, L=1,500 | 1,600 > 1,500 | reject (limit lowered) |
| S, B or O unknown; P raised | not computable | reject |

125 is a connection-count ceiling under an assumed S=16, not a recommended value. It already implies about 20 GB of connection memory.

| Gate (findings) | Method and pass criterion | If it fails |
| --- | --- | --- |
| R1 Inputs (F-02, F-03, F-14) | Platform and database owners record every term, memory measured; rule holds. Unknown term fails. | No increase |
| R2 Enforcement (F-03) | Run the reject cases and undo case on the real check with production values; each gives the listed outcome; a compliant change passes; server cap shown enforced. | No increase |
| R3 Behaviour (F-04, F-10) | Matrix below. | No increase |
| R4 Alert (F-09) | Lowered-threshold test reaches on-call, 1 of 1; production threshold and paging route recorded (open). | No increase |
| R5 Revert (F-11) | One timed rehearsal restores the prior pool value and requests succeed, within a limit the platform owner sets beforehand (open). | No increase |

**R3 matrix:** 3 cells, 3 trials each (count Assumed/Provisional), on a database with production memory and limit or a stated equivalent.

| Cell | Workload | Pass in all 3 trials |
| --- | --- | --- |
| C1 | S servers, every pool filled | 0 refused connections; database memory within budget |
| C2 | Measured daily-peak demand, proposed P | 0 refusals; connection wait within a threshold set before the test (open) |
| C3 | Demand above pool capacity at S | 0 database refusals; requests wait or fail in the application as specified |

Control: with the test database limit set below S × P, the run must show refusals; otherwise the test is not filling pools and C1 to C3 are void. A lowered limit does not test memory behaviour.

After the gates pass, raise the setting in steps, with a named person watching connections and memory and a revert trigger agreed beforehand.

### Later hardening

Evaluate a shared connection pooler (new component and failure point; its database-side connections still count in the budget). An optional shared email calendar.

### First strike

Pull database error logs, connection counts and database memory for 14:02 to 14:49. **Expected value:** confirms or overturns the inferred cause before it is published, and supplies a first measurement for the budget. Whether these readings exist is not known. Deleting Action 2 and recording the hold need not wait for it.

## 4. Evidence, mechanisms and adjudications

### Decisive arithmetic

| State | Servers | Pool maximum | Worst case | Connection memory |
| --- | --- | --- | --- | --- |
| Before change | 16 | 50 | 800 | 8 GB |
| Change live, not yet scaled | 10 | 200 | 2,000 (no headroom) | 20 GB |
| Change plus scaling | 16 | 200 | 3,200 | 32 GB |
| Proposed limit filled | 25 | 200 | 5,000 | 50 GB |

These assume no other database clients (not given) and that pools fill. 200 is a maximum, not a measured count.

- **F-01.** Anchors: 14:02, 14:04, 14:05, 14:09, 14:49; earlier sends. Above 10 servers the fleet *could* exceed 2,000; that it did is inferred.
- **F-02.** Removal rests on 50 GB > 32 GB. Crash or swapping is a hypothesis; other database users could be affected (inferred). The 2,000 limit currently acts as a memory guard. A 5,000 limit still does not bound pool × servers: 26 × 200 exceeds it.
- **F-03.** A maximum server count is not stated, so it must be set and enforced, with defined behaviour at the cap. Capping trades database refusals for possible application queueing and is itself a production change.
- **F-09.** Failure followed the start of scaling by 4 minutes (14:05 to 14:09), so an alert does not replace the check.
- **F-11.** 22 minutes from failure to "what changed?" (19 from the page); 11 minutes from undo start to recovery. What consumed the 11 minutes is not given.

### Principle assessment and proposal rulings

| Proposal | Assessment | Ruling |
| --- | --- | --- |
| Raise limit (draft Action 2) | Treats a symptom, exceeds memory, leaves pool, server count and limit decided separately | Rejected |
| Email approval (draft Action 1) | Guards one trigger, adds cross-team dependency, splits capacity responsibility | Rejected |
| Connection budget check | Prevents over-commit; one owner and one authoritative place; costs a new check and possible application queueing | Selected |
| Connection pooler | New component and failure point on checkout path | Not adopted; evaluate |
| Interim hold on increases | Adds debt: waiting continues. Owner platform team; ends when the check is enforced | Selected |

### Challenges

| Challenge | Ruling | Effect |
| --- | --- | --- |
| "Any scaling past 10 reproduces it" overstates (F-01) | Accepted | "Could exceed"; 10 × 200 not called safe |
| "Wider outage" from memory exhaustion is unproven (F-02) | Accepted | Kept as hypothesis |
| Check needs a set server maximum and more rejection cases; pooler not equivalent (F-03) | Accepted | Rule, cases and cap behaviour added |
| 125 or any pool value not shown to clear the wait (F-04) | Accepted | Measure first; other options allowed |
| Alert cannot be tested at real threshold in two-server environment (F-09) | Accepted | Lowered-threshold test |
| Lowered limit does not test memory (F-10) | Accepted | Residual stated |
| Do not ask for faster rollback before knowing the delay (F-11) | Accepted | Explain first |

No challenge was raised after the lock. Iteration 3 additions (undo exemption, deploy overlap, stepped increase, cap behaviour) were merged without critique. Where Curlytron's shorter rule omitted other clients and memory, the fuller rule above is used.

## 5. Finding dispositions and coverage

Basis/support and adjudication/disposition are shown together. All findings were registered in 1A as Unreviewed and Pending; adjudication re-read the anchors (support now Source-Checked). No priorities changed. No parents or duplicates among registry IDs; worker overlaps are kept as aliases.

| id | parent | round | mechanism (aliases) | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | - | 1A | Root cause blames traffic, not pool change (larryna-1, curly-2, moebo-2) | Inferred / Source-Checked | High | Outage observed | P0 | Revised / Action planned |
| F-02 | - | 1A | Limit raise exceeds memory (larryna-2, curly-1, moebo-1) | Inferred / Source-Checked | High arithmetic; Medium failure mode | If connections rise | P0 | Accepted / Action planned |
| F-03 | - | 1A | No enforced budget (larryna-3, curly-2, moebo-3) | Inferred / Source-Checked | High | If pool raised again | P0 | Revised / Action planned |
| F-04 | - | 1A | Peak waiting unaddressed (larryna-3, curly-3, moebo-4) | Observed / Source-Checked | High | Live | P1 | Revised / Action planned |
| F-05 | - | 1A | Duration wrong or undefined (larryna-4, curly-4, moebo-10) | Observed / Source-Checked | High | Not applicable | P1 | Accepted / Action planned |
| F-06 | - | 1A | Email approval (larryna-5, curly-8, moebo-5) | Observed / Source-Checked | High | Not applicable | P1 | Accepted / Action planned |
| F-07 | - | 1A | "Be careful" action (larryna-6, curly-10, moebo-6) | Observed / Source-Checked | High | Not applicable | P1 | Accepted / Action planned |
| F-08 | - | 1A | Blame framing (larryna-7, curly-9, moebo-2) | Observed / Source-Checked | High | Not applicable | P1 | Accepted / Action planned |
| F-09 | - | 1A | No connection alert (larryna-8, curly-5, moebo-7) | Observed / Source-Checked | High | Not applicable | P1 | Revised / Action planned |
| F-10 | - | 1A | Test environment too small (larryna-9, curly-6, moebo-8) | Inferred / Source-Checked | High | Not applicable | P1 | Revised / Action planned |
| F-11 | - | 1A | Response delay (larryna-10, curly-7, moebo-9) | Observed times, inferred cause / Source-Checked | Medium | Not applicable | P1 | Revised / Action planned |
| F-12 | - | 1A | Missing impact, date, timeline (larryna-4, curly-11, moebo-11) | Observed / Source-Checked | Medium | Not applicable | P2 | Accepted / Action planned |
| F-13 | - | 1A | Actions not trackable (larryna-11, curly-11, moebo-12) | Observed / Source-Checked | High | Not applicable | P2 | Accepted / Action planned |
| F-14 | - | 1A | No reserve or other clients (larryna-12, curly-2) | Assumed / Source-Checked | Medium | Unknown | P2 | Accepted / Action planned |
| F-15 | - | 1A | No readings; inference must be stated (curly-2, moebo-2, larryna) | Observed / Source-Checked | High | Not applicable | P1 | Accepted / Action planned |

For F-14, Source-Checked means only that the text was re-read and names no other clients; whether any exist stays Assumed.

**Coverage.** Inspected: the draft, timeline and other facts in `task.md`. Not inspected: code, configuration, logs, metrics, runbooks or any live system. Checks executed: none beyond reading and arithmetic.

## 6. Unresolved disagreements and remaining blind spots

No unresolved disagreement on a finding. Unknown, and material to the decisions:

- Actual connection counts, database errors and memory use during the incident.
- Maximum server count, other database clients, non-connection memory and any deploy overlap.
- Cause and size of the peak-time waiting, and whether any safe pool setting clears it.
- Traffic volume on the day, customer impact, and what took the 11 minutes.
- Possible shared-family blind spots among the three workers.
