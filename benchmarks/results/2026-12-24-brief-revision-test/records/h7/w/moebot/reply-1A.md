# Moebot, Iteration 1A

Verdict: do not publish as drafted. The root cause points at the wrong thing, action 2 can turn a refused-connection outage into a database memory failure, and no action stops the same arithmetic from recurring.

Basis of all arithmetic: the timeline and "Other facts" in task.md; 1 GB = 1000 MB; "about 10 MB" taken as 10 MB; every server can fill its pool.

## Expanded findings

### moebo-1: Action 2 (limit 2,000 -> 5,000) is unsafe. Remove it. [P0, High confidence; arithmetic Observed, failure mode Inferred]
- [Action 2; "10 MB per open connection", "32 GB"] -> 5,000 connections need about 50 GB, 18 GB more than the whole server has. About 3,200 connections consume all 32 GB with nothing left for the database itself or the OS, so the real ceiling is below 3,200 (exact value unknown).
- -> 16 servers x 200 = 3,200. If the config change were reapplied after the raise, the observed scale-out could exhaust memory. A database that is swapping or killed is worse than one refusing connections: it can affect every database user, not only new connections (Inferred; other users of the database are not stated).
- Require: delete the action. Any future limit change needs a memory budget for the database server with stated headroom. The current 2,000 already implies about 20 GB of connection memory; whether the remaining 12 GB is enough is unverified.

### moebo-2: The root cause is wrong. [P0, High confidence that the draft's statement is unsupported; mechanism Inferred, High]
- [Summary/Root cause vs. facts] -> Email of this size goes out about twice a month without incident, and the last three reached 15, 16, 16 servers. The traffic was within the recent normal range as measured by server count (actual volume on the day is not given).
- [14:02 row] -> The per-server maximum went 50 -> 200. Fleet maximum: before, 10 x 50 = 500 and 16 x 50 = 800; after, 10 x 200 = 2,000 (the whole database limit, zero headroom) and 16 x 200 = 3,200 (160% of it).
- -> Replacement text: a configuration change let the application open more database connections than the database accepts; normal automatic scaling for a routine email crossed that limit. Contributing: the pool setting, server count and database limit were not checked against each other; review did not consider the limit; the test environment (2 x 200 = 400) could not reach it; no alert on connection count.
- -> "Without telling engineering" appears nowhere in the timeline or facts. Remove it unless evidenced. It assigns blame to a team for a routine act. The email is the trigger, not the cause.
- State the residual: no connection-count or database-memory readings are supplied. Refusals at 14:09 and recovery on undo support the chain; the published text should cite the measurement if one exists.

### moebo-3: No action enforces the capacity invariant, so the next pool or scaling change can repeat this. [P0, High confidence; Inferred]
- [14:02, 14:05; "did not mention the database's own limit"] -> maximum servers x per-server pool + other database clients + reserve must not exceed the safe connection budget. No action checks this; the autoscaling maximum is not even stated.
- -> Require one action with a named owner (platform team): state the scaling maximum and the connection budget in one place and fail the config change or deploy automatically when the product exceeds it. A change to any of pool size, scaling maximum or database limit must run the check.
- First principles: this prevents the over-commit instead of asking people to remember it. SRP: whoever owns the database budget owns the rule. DRY: the three values that must agree are currently decided separately (Inferred from the review omission; where they are configured is not stated).
- Acceptance: a change setting 200 per server with a scaling maximum of 16 and limit 2,000 is rejected. Illustration only: at 16 servers the hard arithmetic ceiling is 125 per server (2,000 / 16) with zero reserve, so the chosen value must be lower; 16 is an observed count, not a known maximum.

## Other material findings

| Alias | Finding and required change | Basis | Priority / confidence |
| --- | --- | --- | --- |
| moebo-4 | The underlying need is open: since the undo, requests again wait for a connection at the daily peak. The draft omits this. Add an owned action to fix it within the budget (measure why connections are held; then choose a smaller pool increase under the moebo-3 check, shorter hold times, or a shared connection pooler). Say explicitly that 200 must not simply be reapplied. A pooler adds a component and failure point, so it is an option to evaluate, not a default. | Observed gap; options Proposed | P1 / High |
| moebo-5 | Action 1 (approval for emails over 10,000) does not address the cause: routine emails were harmless, and traffic from any other source can trigger scale-out. It adds a cross-team gate on a roughly twice-monthly task with no approval criterion. Remove it. A shared send calendar is optional awareness, not a remedy. | Observed facts; consequence Inferred | P1 / High |
| moebo-6 | Action 3 ("be more careful", owner all engineers) has no testable outcome and no accountable owner. Replace with concrete controls: the moebo-3 check, and a review prompt for configuration changes asking what downstream limit the change consumes at maximum scale. | Observed | P1 / High |
| moebo-7 | No alert on database connections. Add one with owner, threshold below the limit (value to be decided) and paging route; also cover database memory if not already covered (not stated). Acceptance: it fires in a test before refusals start. An alert alone may give little lead time: failure came 4 minutes after scaling began (14:05 -> 14:09), so it does not replace moebo-3. | Observed gap; lead time Inferred | P1 / High |
| moebo-8 | Test environment runs 2 servers, so at most 400 connections; it could not reveal this. Add either the static check (moebo-3) as the primary control, or a load test that reaches the scaling maximum against a proportionally set limit. Do not assume production-size testing is needed. | Observed; remedy Proposed | P1 / High |
| moebo-9 | Response: the page was at 14:12, the restart at 14:20 did not help, "what changed?" was asked at 14:31 (19 minutes after the page), undo started 14:38 and service returned 14:49 (11 minutes later). The draft has no response action. Add: show recent config/deploy changes with the page, make "check and revert recent changes" an early runbook step, and find out why the undo took 11 minutes (not stated). | Observed times; remedy Proposed | P1 / High times, Medium remedy |
| moebo-10 | "47 minutes" conflicts with the timeline: checkout failed 14:09 and worked 14:49, which is 40 minutes. 47 is the span from the 14:02 change. Correct it, or show evidence that checkout failed before 14:09. | Observed | P1 / High |
| moebo-11 | Draft lacks what a reader needs: date, the timeline itself, and customer impact (failed checkouts or orders), plus detection time (failure to page: 3 minutes). Impact figures are not supplied; mark as to be filled, do not estimate. | Observed absence | P2 / Medium |
| moebo-12 | Actions have no due dates, completion criteria or tracking; "platform team" and "head of marketing" are the only owners with any specificity. Give each retained action one owner, a date and a done test. | Observed | P2 / High |

## Concrete changes required before publishing
1. Rewrite summary (40 minutes) and root cause (moebo-2); drop the marketing blame.
2. Delete actions 1, 2 and 3.
3. Add: enforced connection budget (moebo-3), connection alert (moebo-7), daily-peak wait fix (moebo-4), response/runbook step (moebo-9), each with owner, date and done test.
4. Include the timeline and mark unknown impact and measurements as unknown.

All remediations are Proposed and unverified; nothing was executed.
