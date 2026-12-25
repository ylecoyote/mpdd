**Do not publish this draft. Its root cause blames the wrong thing, its second action could let the database run out of memory, and none of its actions reliably stops the same failure from happening again.**

## Why

**1. The configuration change is the cause; the email was the trigger.** The change allowed 200 connections per server instead of 50. At 10 servers that already equals the database's limit of 2,000. At 16 servers it allows 3,200. Earlier emails of this size scaled to 15 or 16 servers without incident, and checkout recovered after the undo while email traffic was still arriving. Drop "without telling engineering": the timeline and facts do not support it. Replace the root cause with:

> A 14:02 change raised each application server's maximum database connections from 50 to 200. It was not checked against the database's limit of 2,000. Routine automatic scaling for a promotional email took the application from 10 to 16 servers, so it could open up to 3,200 connections. We infer that this caused the refusals from 14:09, because checkout recovered after the change was undone while the email traffic continued. [Connection counts and database errors: to be confirmed.]
>
> Contributing factors: the review of the change did not mention the database limit; there is no alert on database connections; the test environment's two servers can open at most 400.

**2. Delete the increase to 5,000 connections.** At about 10 MB each, 5,000 connections need about 50 GB on a 32 GB server. Even 3,200 would take about all of it. The present limit of 2,000 already implies about 20 GB, and whether the remaining 12 GB is enough is unknown.

**3. Replace the other two actions.** Email approval adds a gate to a routine task and leaves any other traffic able to cause the same scaling. "Be more careful" has no mechanism and no way to tell when it is done. Use this rule, enforced automatically:

> Most servers that can be connected at once × maximum connections per server + other database clients + a reserve must not exceed the safe budget: the lower of the database's connection limit and what its memory can hold.

The maximum server count is not given, so it must be set and enforced first. Do not publish a new per-server number yet.

**4. Correct the duration.** Checkout failed from 14:09 to 14:49, which is 40 minutes. The draft's 47 counts from the configuration change. Use: "Checkout failed on Tuesday [date] from 14:09 to 14:49 (40 minutes). Customer impact: [to be measured]."

**5. Add what is missing.** Requests are again waiting for connections at the daily peak, so there will be pressure to reapply the change. The draft also says nothing about alerting, testing or the response: 22 minutes passed between the failure and someone asking what had changed, and checkout worked 11 minutes after the undo began.

## What to do

### Before publishing

- Make the text changes above, add the date and timeline, and mark unknown impact and measurements as unknown, with someone to find them.
- Remove all three original actions.
- Add the actions below, each with one owner, a date and a completion test. The owners are suggestions.

| Action | Suggested owner | Done when |
|---|---|---|
| Set the server maximum and connection budget, including other clients and reserve; enforce the rule | Platform team | Over-budget changes are rejected |
| No per-server increase until that check is enforced | Platform team | The check is live |
| Fix the peak-time waiting: measure its cause, then consider pool size, shorter connection use, a connection pooler or a larger database | Application team | Waiting meets an agreed target within the budget |
| Alert on database connections | Platform team | A test alert reaches on-call |
| Test connection behaviour at maximum scale | Application team | The load tests below pass |
| Show recent changes with pages, check them early, and find out why recovery took 11 minutes after the undo began | On-call lead | Runbook exercised; explanation recorded |

### Before the per-server setting is raised again

- Record every term of the budget rule, with measured memory use and what happens to requests when servers reach their maximum. Any unknown term blocks the increase.
- Show that the check rejects 200 per server at 16 servers, a higher server maximum, a lower database limit and a smaller memory budget, while passing a compliant change. It must not block undoing an increase. Show that the server maximum is enforced.
- Load-test with production-equivalent database limit and memory: all pools full at maximum servers, measured daily-peak demand, and demand beyond pool capacity. There must be no database refusals, memory must stay within budget, and waiting or failure must match targets set beforehand. Confirm the test can produce refusals when the limit is deliberately set too low.
- Show that a lowered-threshold test alert reaches on-call, and set the production threshold and paging route.
- Rehearse reverting the setting within a time agreed beforehand. Raise it in steps, with someone watching connections and memory and an agreed point at which to revert.

## What would change this

- Database logs or connection counts showing the refusals were not caused by the connection limit would reopen the root cause.
- Evidence that checkout was already failing at 14:02 would make 47 minutes correct.
- Measured memory use far below 10 MB per connection would weaken the case against a higher limit, though not the need for a budget.

## Basis

This review used only the supplied draft, timeline and facts, with arithmetic on them; nothing was tested, and the proposed checks and fixes are untried. The most important unknown is how many connections were actually open during the outage. A fuller review record with the detailed findings is available on request.
