# Decision Brief

## Recommendation

Do not publish the draft. Rewrite the root cause and replace all three actions. Keep the per-server connection maximum at 50 until something enforces that the application cannot ask the database for more than it can safely hold.

## What decides it

| Problem in the draft | What it causes | How it is known |
|---|---|---|
| It blames the email. A 14:02 change raised connections per server from 50 to 200. With 16 servers that allows 3,200 against a database limit of 2,000. Before the change it allowed 800. | The real weakness stays. Any growth past 10 servers could cross the limit. | Calculated from the task. That the limit was actually hit is reasoned: no connection counts or database errors are given. |
| Action 2 raises the limit to 5,000. | At about 10 MB per connection that is about 50 GB on a 32 GB server. Even 3,200 connections would take all of it. | Calculated. How the database would fail is unknown. |
| No action stops the same setting from returning, and requests are waiting at the daily peak again. | There is a live reason to raise the setting again. | The waiting is given. The risk is reasoned. |
| Action 1 makes marketing seek approval. Action 3 asks for more care. | Emails of this size go out about twice a month, and earlier ones caused no incident. "Be more careful" cannot be checked. | Given in the task. |
| "47 minutes" | Checkout failed 14:09 and worked 14:49, which is 40 minutes. 47 counts from the 14:02 change. | Calculated. |

## What to do

| Stage | What must be true first | How to undo |
|---|---|---|
| Publish the review | Steps 1 to 11 done | No undo is known; issue a correction |
| Raise the per-server maximum again | Steps 12 to 25 done | Restore the previous value (undoing to 50 restored checkout) |

### Fix the draft

1. Replace the summary with: "Checkout failed on Tuesday [date] from 14:09 to 14:49 (40 minutes). Customer impact: [not yet measured]. Since the change was undone, requests again wait for a database connection at the daily peak."
2. Replace the root cause, including "without telling engineering", with:
   > A configuration change at 14:02 raised each application server's maximum database connections from 50 to 200, because requests were waiting for a connection at the daily peak. The database accepts 2,000. When traffic rose after a routine promotional email, the application scaled from 10 to 16 servers and could open up to 3,200. We infer that this exceeded the limit and caused the refusals from 14:09. Checkout recovered after the change was undone, while email traffic was still arriving.
   >
   > Contributing factors: the review of the change did not mention the database limit; there is no alert on connection numbers; the test environment has two servers, so it reaches at most 400 connections at the new setting.
3. Add the date and the timeline, including page (14:12), restart with no effect (14:20), "what changed?" (14:31), undo started (14:38) and recovery (14:49).
4. Delete action 1 (email approval). Sharing the send calendar is optional and is not a fix.
5. Delete action 2 (limit of 5,000).
6. Delete action 3 ("be more careful").
7. Add these actions:

   | Action | Owner (proposed) | Done when |
   |---|---|---|
   | No increase to the per-server maximum until the check below is enforced | Platform | The check is enforced |
   | Set a server maximum and a connection budget, checked automatically | Platform | Over-budget changes are rejected |
   | Fix the daily-peak waiting | Application team | Cause measured, fix load-tested |
   | Alert on database connections | Platform | Test alert reaches on-call |
   | Make the tests able to catch this | Platform | Budget check and load test pass |
   | Show recent changes with pages, and check them early | On-call lead | An exercise shows it |
   | Explain why the undo took 11 minutes | On-call lead | Explanation recorded |

8. Give each action a named person and a date.
9. Add database error logs and connection counts for the incident, or write "not confirmed" beside the inferred sentence.
10. Add measured customer impact, or name who will measure it.
11. Check the final text: figures match the timeline, inferred points are labelled, nothing says 10 servers at 200 was safe (it left no spare connection), and no team is blamed without evidence.

### Before raising the per-server maximum again

12. Hold the maximum at 50.
13. Measure the database memory used by things other than connections.
14. Set the memory headroom to keep free (database owner decides).
15. Count other database clients and set a reserve for administration and margin.
16. Set and enforce a maximum number of application servers, counting any extra ones running during deploys or restarts.
17. Establish what requests do when that server maximum is reached.
18. Build an automatic check on every change to these values:
    - Demand = maximum servers × maximum per server + other clients' connections + reserve.
    - Safe ceiling = the lower of the database limit and (32,000 MB − other memory use − headroom) ÷ 10 MB.
    - Accept only if every value is known and demand is at or below the ceiling.
    - Always allow an undo: a change that raises no demand value or other memory use, and lowers neither the database limit nor its memory, passes even with values missing.
19. Test the check. It must reject each of these: 200 per server with 16 servers and a 2,000 limit; a higher server maximum that breaks the budget; a lower database limit below demand; a smaller memory budget below demand; a raise with a value unknown. It must pass a compliant change and the undo.
20. Measure why requests wait for connections.
21. Choose the fix within the budget: a shorter hold time per connection, a modest increase, a connection pooler (a new component that can itself fail), or a larger database. No option is yet shown to be enough.
22. Set the longest acceptable connection wait (application owner) before testing.
23. Load-test the chosen setting on a database with production memory and limit, or a stated equivalent. Run each of three cases three times (the count is provisional), and pass all runs:
    - Every server at maximum with every connection in use: no refusals, memory within budget.
    - Measured daily-peak demand: no refusals, wait within the threshold.
    - Demand above what the servers' connections can serve: no database refusals; requests wait or fail in the application as specified in step 17.

    First run a control with the test database limit set below what the servers can open. It must show refusals, or the test proves nothing.
24. Add the connection alert, with a threshold and paging route set by the platform owner, and test it once with a lowered threshold so it reaches on-call.
25. Rehearse restoring the previous value, confirm requests succeed, and meet a time limit the platform owner sets beforehand.

When you do raise it, go in steps, with a named person watching connections and database memory, and a revert trigger agreed beforehand.

### Can follow later

- Show recent changes with each page and make checking them an early runbook step. In this incident 22 minutes passed from failure to "what changed?".
- Find out what took 11 minutes in the undo before trying to speed it up.

## What would change this

- Database errors or connection counts that do not show the limit being reached would reopen the root cause.
- Evidence that customers were affected from 14:02 would support 47 minutes.
- A measured memory budget could justify a different database limit. It would not justify 5,000 on a 32 GB server at 10 MB per connection.

## What this rests on

Only the supplied text was read, and the arithmetic was done from its figures. No logs, code or systems were examined, and no test or fix here has been run. Owners and new controls are proposals.

The full record holds the evidence, the challenges and how they were settled, and all 15 findings.

---

# Review Record

## 1. Verdict and scope

**Verdict:** not publishable as drafted.

- **Mode:** A, relayed isolated workers. Active: Larrynator, Curlytron, Moebot. Shempomatic not activated (critique of a factual draft).
- **Model-family mix:** not disclosed to the orchestrator. Treat agreement as possibly same-family, not independent corroboration.
- **Artifact:** task.md as supplied (draft, timeline, other facts). Breadth: focused. Anchoring: Hybrid. Stage: release.
- **Phases:** 1A, 1B, adjudication (No Material Friction, Phase 2 skipped), 3. Nine worker turns, no retries.
- **Evidence reached:** Source-Checked against the supplied text. All fixes and checks Proposed; implementation unverified.

## 2. Prioritized action plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
|---|---|---|---|---|
| F-01 / P0 / 1A | Root cause names trigger, misses capacity change | Rewrite (step 2) | Inferred; Source-Checked | High; wording narrowed |
| F-02 / P0 / 1A | 5,000 connections exceed database memory | Delete action 2 | Arithmetic; failure mode inferred | High |
| F-03 / P0 / 1A | Connection budget not enforced | Steps 13-19 | Inferred; fix Proposed | High; Larrynator first rated P1 |
| F-04 / P1 / 1A | Peak waiting live, unowned | Steps 12, 20-22 | Given; options Proposed | High |
| F-05 / P1 / 1A | 47 versus 40 minutes | Step 1 | Calculated | High |
| F-06 / P1 / 1A | Email approval misses cause | Delete action 1 | Given facts | High |
| F-07 / P1 / 1A | "Be careful" not testable | Delete action 3 | Source-Checked | High |
| F-08 / P1 / 1A | Unsupported blame of marketing | Step 2 | Source-Checked | High |
| F-09 / P1 / 1A | No connection alert | Step 24 | Given; Proposed | High |
| F-10 / P1 / 1A | Test environment cannot show failure | Steps 19, 23 | Inferred; Proposed | High |
| F-11 / P1 / 1A | Response delays unexamined | Later list; step 25 | Times given; causes unknown | Medium |
| F-12 / P2 / 1A | Date, timeline, impact missing | Steps 3, 10 | Source-Checked | Medium |
| F-13 / P2 / 1A | Actions lack owner, date, test | Steps 7-8 | Source-Checked | High |
| F-14 / P2 / 1A | Other clients and reserve unknown | Step 15 | Assumed | Medium |
| F-15 / P1 / 1A | No measurements; 3,200 is a ceiling | Steps 9, 11 | Source-Checked | High |

## 3. Decision gates and First Strike

**First Strike:** replace the root cause (step 2). It corrects the lesson readers would take from the review. The cheapest check of it is the database error log for 14:09 (step 9).

All gates are Proposed, none executed. They came from Moebot and Larrynator in Phase 3 and had no cross-critique.

| Gate | Decision and claim (findings) | Method and acceptance | Value / if failed |
|---|---|---|---|
| P1 | Publish: figures correct (F-02, F-05) | Recompute; 40 min or defined 47; no 5,000 | Prevents false record / hold |
| P2 | Publish: cause supported (F-01, F-08, F-15) | Claim-by-claim read; inference labelled; no unsupported blame | Correct lesson / hold |
| P3 | Publish: actions cover causes (F-02-04, F-06, F-07, F-09-11, F-13, F-14) | Old actions gone; new ones have owner, date, test | Prevents recurrence / hold |
| P4 | Publish: record complete (F-12, F-15) | Date, timeline, impact; unknowns marked and owned | Auditable / hold |
| R1 | Raise pool: budget holds (F-02, F-03, F-14) | All terms recorded with measured memory; unknown fails | Prevents refusal or memory failure / no raise |
| R2 | Raise pool: enforcement (F-03) | Step 19 cases; server cap shown enforced; step 17 behaviour recorded | No silent recurrence / no raise |
| R3 | Raise pool: behaviour (F-04, F-10) | Matrix below | Shows setting serves peak / no raise |
| R4 | Raise pool: detection (F-09) | Lowered-threshold alert reaches on-call, 1 of 1; real threshold and route recorded | Warning / no raise |
| R5 | Raise pool: revert (F-11) | One timed rehearsal within preset limit, requests succeed | Bounds outage / no raise |

**R3 matrix.** 3 cells x 3 trials = 9 runs; trial count Assumed/Provisional. Database with production memory and limit, or a stated equivalent. All 3 trials of each cell must pass.

| Cell | Workload | Expected |
|---|---|---|
| C1 | Maximum servers, every pool filled | 0 refused connections; memory within budget |
| C2 | Measured daily-peak demand, proposed pool | 0 refusals; wait within preset threshold |
| C3 | Demand above pool capacity at maximum servers | 0 database refusals; application waits or fails as specified |

Control: with the test limit below maximum servers x pool, refusals must appear; otherwise C1-C3 are void. A pass means zero observed failures in these cells only.

**Open decisions:** memory headroom (database owner); wait threshold (application owner); alert threshold, paging route and revert time limit (platform owner); trial count; server maximum.

**Later hardening:** recent changes shown with pages and checked early; explanation of the 11-minute undo.

## 4. Evidence, mechanisms and adjudications

**Arithmetic** (10 MB per connection, pools full, other clients taken as 0):

| State | Servers x pool | Connections | Memory |
|---|---|---|---|
| Before, at 16 | 16 x 50 | 800 | 8 GB |
| Change live, 14:02 | 10 x 200 | 2,000 | 20 GB |
| After scaling | 16 x 200 | 3,200 | 32 GB |
| Action 2 filled | 25 x 200 | 5,000 | 50 GB |

5,000 also leaves servers x pool unbounded: 26 servers at 200 exceed it. The present 2,000 limit acts as a memory guard; whether the remaining 12 GB is enough at 2,000 is unverified.

**Budget rule (F-03), decimal MB:** D = S x P + O + R; C = min(L, floor((32,000 - B - H) / 10)); accept only if all known and D <= C. S is the enforced maximum servers, P pool, O other clients, R reserve, L database limit, B other memory use, H headroom. Illustration with L=2,000, B+H=4,000, O=R=0: S=16, P=125 is the arithmetic ceiling with no margin, not a recommended value; S=16, P=200, L=5,000 gives 3,200 > 2,800 and is rejected.

**Principle assessment, then rulings.**
- Raising the limit compensates for a symptom, exceeds memory and leaves pool, server count and limit decided separately. Email approval guards one trigger and splits responsibility for capacity across teams. Both rejected.
- The budget check prevents over-commitment, with one owner (platform, proposed) and one authoritative record. Costs: a new check; a server cap may move failure into application queueing. Selected.
- A pooler adds a component on the checkout path and still needs a budget. Evaluate it under F-04; it does not replace the check.
- The no-increase guard adds debt (waiting continues). Structural alternative: the check. Deferred because it is not built. Owner: platform. Removed when the check is enforced.

| Challenge | Ruling | Effect |
|---|---|---|
| F-01: pool maximum does not prove connections were opened; "any cause reproduces" overstated | Accepted | "Could exceed"; occurrence labelled inferred |
| F-01: 10 servers not shown safe (other clients unknown) | Accepted | No safety claim for 10 servers |
| F-02: crash behaviour is hypothesis | Accepted as to wording | Finding stands on memory arithmetic |
| F-03: server maximum unstated; memory must bound too; pooler not equivalent | Accepted | Cap, memory term, all inputs checked |
| F-04: no pool figure shown to clear the wait | Accepted | Measure first; several options; guard added |
| F-09: alert cannot fire at real threshold in test | Accepted | Lowered-threshold test; 4-minute lead means no substitute for check |
| F-10: scaled limit does not test memory | Accepted | R3 uses production memory or equivalent |
| F-11: cause of 11-minute undo unknown | Accepted | Investigate before speed-up |

Finding adjudication: F-01, F-03, F-04, F-09, F-10, F-11 **Revised**; F-02 and F-05-F-08, F-12-F-15 **Accepted** (F-02's claim unchanged; others unchallenged, anchors re-read).

## 5. Finding dispositions and coverage

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | Root cause omits pool raise; email was trigger | Inferred; Source-Checked | High | Outage observed; path inferred | P0 | Revised; Action planned |
| F-02 | - | 1A | Limit 5,000 implies 50 GB on 32 GB | Inferred; Source-Checked | High arithmetic | If demand rises | P0 | Accepted; Action planned |
| F-03 | - | 1A | Nothing enforces pool x servers within budget | Inferred; Source-Checked | High | If pool raised | P0 | Revised; Action planned |
| F-04 | - | 1A | Peak waiting back, no action | Observed; Source-Checked | High | Live | P1 | Revised; Action planned |
| F-05 | - | 1A | Duration inconsistent | Observed; Source-Checked | High | N/A | P1 | Accepted; Action planned |
| F-06 | - | 1A | Action 1 targets routine trigger | Observed; Source-Checked | High | N/A | P1 | Accepted; Action planned |
| F-07 | - | 1A | Action 3 has no mechanism or owner | Observed; Source-Checked | High | N/A | P1 | Accepted; Action planned |
| F-08 | - | 1A | Blame framing hides system gaps | Observed; Source-Checked | High | N/A | P1 | Accepted; Action planned |
| F-09 | - | 1A | No connection alert | Observed; Source-Checked | High | N/A | P1 | Revised; Action planned |
| F-10 | - | 1A | Two-server test reaches 400 only | Inferred; Source-Checked | High | N/A | P1 | Revised; Action planned |
| F-11 | - | 1A | Response delay without analysis | Observed times, inferred cause; Source-Checked | Medium | Unknown | P1 | Revised; Action planned |
| F-12 | - | 1A | No date, timeline, impact in draft | Observed; Source-Checked | Medium | N/A | P2 | Accepted; Action planned |
| F-13 | - | 1A | Actions lack owner, date, done test | Observed; Source-Checked | High | N/A | P2 | Accepted; Action planned |
| F-14 | - | 1A | No reserve or other-client budget | Assumed; Source-Checked | Medium | Unknown | P2 | Accepted; Action planned |
| F-15 | - | 1A | Conclusions unmeasured | Observed absence; Source-Checked | High | N/A | P1 | Accepted; Action planned |

Worker aliases are listed in out/registry.md.

**Coverage.** Inspected: the whole of task.md. Excluded: logs, code, configuration, live systems, anything outside the text. Executed: hand arithmetic only.

## 6. Unresolved disagreements and blind spots

No open disagreement between workers. Unknown: connections actually open and database errors; the server maximum; other database clients; non-connection memory use; daily-peak demand and its server count; why the restart did not help or the undo took 11 minutes; customer impact; whether engineering knew of the email. The text does not support the draft's statement that they did not, and it does not show they did. Phase 3 material, including the gates and replacement wording, was not cross-critiqued.
