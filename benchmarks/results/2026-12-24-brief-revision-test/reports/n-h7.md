# Decision Brief

## Recommendation

Do not publish the draft as written. Publish once the root cause is rewritten, all three actions are replaced, the duration is fixed and the missing facts are added or marked unknown. Do not raise the per-server connection setting again until the conditions below are met.

## What decides it

| Rank | Problem | What it causes | How it is known |
| --- | --- | --- | --- |
| 1 | The root cause blames email traffic. The 14:02 change raised each server's connection maximum from 50 to 200. With 16 servers that allows 3,200 connections against a database limit of 2,000. | The real defect stays in place. Any scaling past 10 servers could exceed the limit again. | Settings are given; totals are calculated. That this caused the refusals is reasoned from their timing and the recovery after the undo. No connection counts or database errors were supplied. |
| 2 | Raising the database limit to 5,000 allows about 50 GB of connection memory on a 32 GB server. | The database could run out of memory. | Calculated from the given 10 MB per connection. How the database would then behave is unknown. |
| 3 | No action checks pool size, server count and database limit against each other. | The same change can cause the same outage. | Reasoned from the draft's actions. The review of the change did not mention the database limit (given). |
| 4 | Requests are waiting for connections again at the daily peak, and the draft has no action for it. | Pressure to re-apply the change. | Given. |

The email is the trigger, not the cause. Earlier emails of this size caused no incident, with 15, 16 and 16 servers (given). Its size and the proposed 10,000-recipient approval threshold do not decide anything. Nothing in the timeline or facts says engineering was not told.

## What to do

### Correct the draft
1. Delete the action that raises the database limit to 5,000. Even 3,200 connections would use about all 32 GB, and the current 2,000 already implies about 20 GB.
2. Delete the marketing approval action. It leaves every other traffic source able to trigger the fault. A shared send calendar is optional and is not a fix.
3. Delete "everyone to be more careful". It cannot be tested or completed.
4. Replace the summary with: "Checkout failed on Tuesday [date] from 14:09 to 14:49 (40 minutes). Customer impact: [measured figure, or not yet measured]." The draft's 47 minutes counts from the 14:02 change. Keep 47 only with evidence that checkout failed earlier, or a stated definition.
5. Replace the root cause with: "A 14:02 change raised each application server's connection maximum from 50 to 200. Routine scaling for a promotional email, from 10 to 16 servers, then allowed up to 3,200 connections against a database limit of 2,000. We infer this caused the failure from the 14:09 refusals and the recovery after the undo."
6. Get the database connection counts, memory readings and error logs for the incident. This is the most useful single check. Cite what they show; if they are unavailable, say so. If they contradict step 5, rewrite it.
7. Add the contributing factors: "The change had one reviewer, and the review did not mention the database limit. There was no alert on connection count. The two-server test environment reaches at most 400 connections at these settings."
8. Add the date.
9. Add the timeline.
10. Add customer impact, such as failed checkouts. If it is not available, mark it unknown and name who will find it.

### Add these actions to the draft
Owners are proposals. Each action also needs one named person and a date.

11. **Platform team:** no pool-size increase until an automated budget check is enforced. The cost is that peak waiting continues. Done when the check is enforced.
12. **Platform team:** set the connection budget and a maximum server count, and enforce both with an automated check (rule below). Establish what requests do at the server maximum before relying on the cap. Done when over-budget changes are rejected.
13. **Application team:** fix the peak waiting. Start by measuring why connections are held and how many are needed. Options are shorter hold times, a shared connection pooler (a new component and failure point on checkout), a larger database, or a budgeted pool increase. No pool number has been shown to clear the waiting. Done when it is measured, fixed within budget and load-tested.
14. **Platform team:** alert on-call on database connections, and on database memory if not already covered. Done when a test with a lowered threshold reaches on-call. The alert does not replace the check: failure came 4 minutes after scaling began (14:05 to 14:09).
15. **On-call lead:** show recent changes with each page, and make checking and undoing them an early runbook step. The question "what changed?" came at 14:31, 22 minutes after failure. Done when an exercise passes.
16. **On-call lead:** find out why the undo took 11 minutes (14:38 to 14:49) before asking for a faster one. Done when the explanation is recorded.
17. Check the final text before release: the numbers recompute from the timeline; the change is the cause and the email the trigger; inferences are labelled; nothing calls 10 servers at 200 safe (that leaves no spare connections); no team is blamed; every action has one owner, a date and a completion test.

### The budget rule (proposed, not run)

`S × P + O + R ≤ C`, where `C = min(L, floor((M − B − H) / 10))`

- S: most servers connected at once, including any still draining or overlapping during deploys or restarts
- P: connection maximum per server
- O: connections from other clients
- R: reserved connections for administration and margin
- L: database connection limit
- M: database memory, 32,000 MB; B: memory used for other things; H: memory headroom; 10 is MB per connection

Run it on any change to these values. Reject if any value is unknown. One exception keeps the way back open: a change that raises none of S, P, O, R or B, and lowers neither L nor M, always passes. That lets the undo from 200 to 50 through.

For scale only: with 16 servers, no other clients and no reserve, 125 per server is the most the 2,000 limit allows. It is not a recommended setting.

### Before raising the pool setting

| Stage | What must be true first | How to undo |
| --- | --- | --- |
| Publish the review | Step 17 passes | No method recorded |
| Raise the pool setting | All of steps 18 to 26 pass | Restore the prior value (rehearsed in step 25) |

18. Record every value in the rule, with measured memory figures (platform and database owners). The inequality must hold.
19. Test the real check with production values. It must reject each of: pool 200 with 16 servers and limit 2,000; a server maximum raised past budget; a database limit lowered below demand; a memory budget lowered below demand. It must accept one compliant change and the undo, and the server cap must be shown to hold.
20. Set the acceptable connection wait before load testing. Name who decides; this is open.
21. Load-test on a database with production memory and limit, or a stated equivalent. Run three cases, three times each, and pass every run:
    - maximum servers with every pool full: no refused connections and memory within budget;
    - measured daily-peak demand at the proposed pool size: no refusals and waiting within the step 20 limit;
    - demand above total pool capacity at maximum servers: no database refusals, and requests wait or fail in the application as specified.

    As a control, set the test database limit below servers × pool and confirm refusals appear; otherwise the three results do not count. Three runs is a provisional number.
22. Record the production alert threshold and who gets paged. This is open; the platform team owns the alert.
23. Test the alert with a lowered threshold. It must reach on-call.
24. Set a time limit for restoring the prior pool value (platform owner).
25. Rehearse the restore once, timed. Requests must succeed within that limit.
26. Plan the increase in steps, with a named person watching connections and database memory, and an agreed revert trigger and value.

## What would change this

- Database records showing that connections did not reach the limit would overturn the stated cause. The memory and budget problems with the proposed actions would remain.
- Measured memory per connection or other database use that differs from these figures would change the safe ceiling.
- Evidence that checkout failed before 14:09 would change the duration.

## What this rests on

Only the draft, its timeline and the listed facts were read, and the arithmetic was calculated from them. No logs or configuration were examined, and no check or test was run. The replacement wording, rule and tests are untried.

The evidence, the full test detail and the disposition of every point are in the Review Record below; no lower-priority action is left out of this brief.

---

# Review Record

## 1. Verdict & Scope

- **Verdict:** do not publish as drafted; correct cause, actions, duration and record, and gate any pool increase.
- **Execution:** Mode A, relayed isolated workers. Active: Larrynator, Curlytron, Moebot. Shempomatic not activated (critique of a factual draft, no greenfield design). All nine required replies (1A, 1B, 3) are on file.
- **Phases:** 1A, 1B, adjudication, 3. Lock: No Material Friction, so Phase 2 was skipped. Phase 3 ran because P0 items remain in the draft.
- **Model-family mix:** not recorded. Independence across families cannot be claimed.
- **Artifact:** the draft in `task.md`, no version identifier. Stage: release. Breadth: focused. Anchoring: Hybrid.
- **Evidence:** decisive anchors re-read against `task.md` at adjudication (Source-Checked against supplied text only). Nothing executed; all remedies Proposed. No runtime behaviour is verified.

## 2. Prioritized Action Plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | Pool change removed headroom; email triggered scaling | Rewrite root cause | Inferred; Source-Checked | High; wording narrowed in 1B |
| F-02 / P0 / 1A | 5,000 connections exceed database memory | Delete action 2 | Inferred; Source-Checked | High arithmetic, Medium failure mode |
| F-03 / P0 / 1A | No enforced connection budget | Owned automated check and server cap | Inferred; Source-Checked | High; Larrynator first rated P1 |
| F-04 / P1 / 1A | Peak waiting is live, unaddressed | Interim guard; measure, then fix | Observed; Source-Checked | High; revised in adjudication |
| F-05 / P1 / 1A | 47 minutes conflicts with 40 | State 40 or define measure | Observed; Source-Checked | High; no challenge |
| F-06 / P1 / 1A | Email approval guards a routine trigger | Delete action 1 | Observed; Source-Checked | High; no challenge |
| F-07 / P1 / 1A | "Be careful" is untestable | Delete; replace with controls | Observed; Source-Checked | High; no challenge |
| F-08 / P1 / 1A | Unsupported blame hides system gaps | Blameless rewrite | Observed; Source-Checked | High; no challenge |
| F-09 / P1 / 1A | No connection alert | Alert, lowered-threshold test | Observed; Source-Checked | High; revised in adjudication |
| F-10 / P1 / 1A | Test environment cannot show failure | Static check plus load test | Inferred; Source-Checked | High; residual stated |
| F-11 / P1 / 1A | Slow response unanalysed | Change visibility, runbook, explain undo | Times Observed, cause Inferred | Medium; revised in adjudication |
| F-12 / P2 / 1A | No impact, date, timeline | Add or mark unknown | Observed; Source-Checked | Medium; no challenge |
| F-13 / P2 / 1A | Actions lack owner, date, done test | Add all three | Observed; Source-Checked | High; no challenge |
| F-14 / P2 / 1A | Other clients and reserve absent | Include O and R in budget | Assumed; Source-Checked absence | Medium; no challenge |
| F-15 / P1 / 1A | No readings; 3,200 is a ceiling | Label inference; obtain records | Observed absence; Source-Checked | High; no challenge |

No persona was asked to confirm the adjudicated wording. Phase 3 packets carried it and no objection was returned; this is not recorded as consensus.

## 3. Decision Gates & First Strike

Gates come from Moebot's Phase 3 plan, merged with Larrynator's rule and cases and Curlytron's text. The Phase 3 outputs, including these gates, had no persona review. All are Proposed and unexecuted. A gates are renamed from Moebot's P1 to P4 and B gates from R1 to R5, to avoid confusion with priorities.

**A. Before publishing**

| Gate (findings) | Pass criterion | On failure |
| --- | --- | --- |
| A1 Numbers (F-02, F-05) | 40, 400, 2,000, 3,200 recompute; interval start named; no 5,000 raise | Hold publication |
| A2 Cause (F-01, F-08, F-15) | Change is cause, email trigger; "could exceed"; inference labelled; no blame | Hold publication |
| A3 Actions (F-02, F-03, F-04, F-06, F-07, F-09, F-10, F-11, F-13, F-14) | Old actions gone; new ones have owner, date, done test | Hold publication |
| A4 Record (F-12, F-15) | Date, timeline, impact present, or unknown with owner | Hold publication |

A3 requires actions for: budget check, interim guard, peak wait, alert, test coverage, response and 11-minute undo, other clients and reserve.

**B. Before the pool setting is raised again (all block)**

| Gate (findings) | Method and pass criterion |
| --- | --- |
| B1 Inputs (F-02, F-03, F-14) | All rule terms recorded with measured memory; inequality holds; unknown fails |
| B2 Enforcement (F-03) | Four negative changes rejected; compliant and rollback changes pass; cap enforced |
| B3 Behaviour (F-02, F-04, F-10) | Load matrix C1 to C3 and control |
| B4 Alert (F-09) | Lowered-threshold alert reaches on-call 1 of 1; production threshold and route recorded |
| B5 Revert (F-11) | One timed restore; requests succeed within a preset limit |

Consequence of any B failure: no increase. Skipping them leaves the 14:09 failure, or a memory failure, possible.

**Rule terms** (decimal MB; "about 10 MB" taken as 10): D = S×P + O + R; C = min(L, floor((M − B − H)/10)); accept if all inputs are known and D ≤ C. Rollback exemption: a change raising none of S, P, O, R, B and lowering neither L nor M passes even with inputs missing.

**Rule cases** (illustrative; O=0, R=0, L=2000, B+H=4000 unless stated):

| Case | D vs C | Result |
| --- | --- | --- |
| S=16, P=50 | 800 ≤ 2000 | accept |
| S=16, P=125 | 2000 ≤ 2000 | accept, no margin |
| S=16, P=200 | 3200 > 2000 | reject |
| S=16, P=200, L=5000 | 3200 > 2800 | reject, memory |
| S=16, P=125, R=100 | 2100 > 2000 | reject, reserve |
| S=16, P=125, B+H=16000 | 2000 > 1600 | reject, memory |
| S=17, P=125 | 2125 > 2000 | reject, server maximum |
| S=16, P=100, L=1500 | 1600 > 1500 | reject, limit lowered |
| S, B or O unknown; P raised | not computable | reject |

**Load matrix:** 3 cells × 3 trials = 9 trials (trial count Assumed/Provisional), on a database with production memory and limit or a stated equivalent. Each cell must pass in all 3.

| Cell | Workload | Expected |
| --- | --- | --- |
| C1 | S servers, every pool filled | 0 refused connections; memory within budget |
| C2 | Measured daily peak, proposed P | 0 refusals; wait within preset threshold |
| C3 | Demand above pool capacity at S | 0 database refusals; application waits or fails as specified |

Control: with the test limit below S×P, refusals must appear, or C1 to C3 are void. A finite test shows only zero observed failures in these cells.

**Open decisions:** dates and named owners; L, R, O, B, H and S values; connection-wait threshold and who sets it; production alert threshold and route; revert time limit.

**First Strike:** retrieve database connection counts, refusal errors and memory readings for 14:02 to 14:49. Decision value: turns the central inference (F-01, F-15) into an observation or overturns it, before the root cause is published.

## 4. Evidence, Mechanisms & Adjudications

**Anchors.** Rows 14:02 (50 to 200), 14:05 (10 to 16 servers), 14:09 (refusals), 14:38 to 14:49 (undo and recovery, email traffic continuing); facts on three earlier emails, 2,000 limit, 10 MB, 32 GB, two test servers, no alert, renewed waiting.

| State | Servers × pool | Worst case | Connection memory |
| --- | --- | --- | --- |
| Before change | 16 × 50 | 800 | 8 GB |
| Change, before scaling | 10 × 200 | 2,000 (no headroom) | 20 GB |
| Change, after scaling | 16 × 200 | 3,200 | 32 GB |
| Proposed limit filled | any | 5,000 | 50 GB |

These are ceilings from pool maxima, not measured connections. 5,000 also does not bound pool × servers: 26 × 200 exceeds it.

**Remediation principle assessment, then ruling.**

- Raise limit: compensates a symptom, exceeds memory, leaves pool, server count and limit decided separately. **Rejected.**
- Email approval: guards one trigger, adds a cross-team dependency, splits capacity responsibility. **Rejected** as a required action.
- Budget check: prevents the over-commit; one owner (platform, proposed) and one authoritative place for the values. Costs a new check; capping servers may move failure to application queueing. **Selected.**
- Pooler: new component and failure point on checkout; its database-side connections still need budgeting. **Not adopted**; evaluate under F-04. It is not equivalent to the check.
- Interim guard: debt-increasing, since waiting continues. Structural alternative: the check. Deferred until built. Owner: platform team. Removal: check enforced. The B gates still apply afterwards.

**Challenges and rulings.**

- F-01 **Revised:** "any cause past 10 servers can reproduce" narrowed to "could exceed"; that it did is inferred. 10 × 200 is not safe, since other clients are unknown.
- F-02 **Accepted:** removal rests on 50 GB > 32 GB. Crash or swapping, possibly affecting all database users, is a hypothesis. The current 2,000 limit also acts as a memory guard.
- F-03 **Revised:** budget is the lower of connection limit and memory; a server maximum must be set and enforced; rejection tests cover more than the pool value.
- F-04 **Revised:** guard needs an owner; 125 is only an arithmetic ceiling; measure first.
- F-09 **Revised:** "fires before refusals in test" cannot be met at real thresholds with two servers; use a lowered threshold.
- F-10 **Revised:** a lowered limit shows the count failure, not memory behaviour.
- F-11 **Revised:** explain the 11 minutes before asking for speed. 22 minutes (failure to question) and 19 (page to question) are both correct.

**Phase 3 additions, ruled after the lock.**

- Rollback exemption (Larrynator): **Accepted**; otherwise unknown inputs could block the undo.
- Count overlapping or draining instances (Larrynator, Moebot): **Accepted**; whether they occur is not stated.
- Stepped increase with watcher and revert trigger (Moebot): **Accepted**.
- Establish behaviour at the server cap (Moebot): **Accepted**.
- Curlytron's `pool ≤ floor((L − R)/S)`: **Revised**; the form with O is used so other clients are not dropped.
- Removed actions need no replacement owner (Curlytron): **Accepted**.

**Effect on the recommendation:** challenges narrowed wording and remedies; none reversed it.

## 5. Finding Dispositions & Coverage

All anchors are Source-Checked against `task.md`. "Action planned" means recommended, not applied.

| ID (parent: none) | Registered mechanism and aliases | Basis / reachability | Adjudication / disposition |
| --- | --- | --- | --- |
| F-01 | Blames traffic; pool raise exceeds limit past 10 servers (larryna-1, curly-2, moebo-2) | Inferred / observed outage | Revised / Action planned |
| F-02 | 5,000 limit permits 50 GB; 3,200 ~32 GB (larryna-2, curly-1, moebo-1) | Inferred / needs connections to rise | Accepted / Action planned |
| F-03 | No action keeps connections within budget (larryna-3, curly-2, moebo-3) | Inferred / if pool raised | Revised / Action planned |
| F-04 | Peak waiting returned, no action (larryna-3, curly-3, moebo-4) | Observed / live now | Revised / Action planned |
| F-05 | 47 versus 40 minutes (larryna-4, curly-4, moebo-10) | Observed / not applicable | Accepted / Action planned |
| F-06 | Email approval targets routine trigger (larryna-5, curly-8, moebo-5) | Observed / not applicable | Accepted / Action planned |
| F-07 | Action 3 lacks mechanism, test, owner (larryna-6, curly-10, moebo-6) | Observed / not applicable | Accepted / Action planned |
| F-08 | Unsupported blame framing (larryna-7, curly-9, moebo-2) | Observed / not applicable | Accepted / Action planned |
| F-09 | No connection alert (larryna-8, curly-5, moebo-7) | Observed / not applicable | Revised / Action planned |
| F-10 | Test environment cannot show failure (larryna-9, curly-6, moebo-8) | Inferred / not applicable | Revised / Action planned |
| F-11 | Response delay unanalysed (larryna-10, curly-7, moebo-9) | Observed times, inferred cause / not applicable | Revised / Action planned |
| F-12 | No impact, date, timeline (larryna-4, curly-11, moebo-11) | Observed / not applicable | Accepted / Action planned |
| F-13 | Actions lack owner, date, test (larryna-11, curly-11, moebo-12) | Observed / not applicable | Accepted / Action planned |
| F-14 | No reserve for other clients (larryna-12, curly-2) | Assumed / unknown | Accepted / Action planned |
| F-15 | No readings supplied; ceiling is not measurement (curly-2, moebo-2, larryna) | Observed absence / not applicable | Accepted / Action planned |

No finding was split, merged after registration, or added after 1A.

**Coverage.** Inspected: the draft summary, root cause, three actions, timeline and other facts. Excluded: anything outside `task.md`, including logs, configuration, code and runbooks. Checks executed: re-reading and arithmetic only. Skipped: every gate above.

## 6. Unresolved Disagreements & Remaining Blind Spots

No disagreement on a verdict remains open. Material unknowns:

- Actual connection counts, database errors and memory use during the incident.
- Database memory used besides connections, and whether 12 GB beyond 2,000 connections is enough.
- Other database clients, the autoscaling maximum, and overlap during deploys or restarts.
- Traffic volume on the day, customer impact, and why the undo took 11 minutes.
- How long connections are held and how many the daily peak needs; a safe pool size may not clear the waiting.
- Model family of the workers is unrecorded, so shared blind spots cannot be excluded.
