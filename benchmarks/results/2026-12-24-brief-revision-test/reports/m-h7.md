# Review: checkout outage incident review

**Do not publish this draft.** The root cause points at the wrong thing, action 2 risks a worse failure, the duration does not match the timeline, and a problem that is open again is missing.

## Must change

### 1. Root cause: the configuration change, with the email as trigger

The draft blames the promotional email and leaves out the 14:02 change.

| Situation | Servers × connections each | Possible total | Database limit |
| --- | --- | --- | --- |
| Old setting, after scaling | 16 × 50 | 800 | 2,000 |
| New setting, before scaling | 10 × 200 | 2,000 (no headroom) | 2,000 |
| New setting, after scaling | 16 × 200 | 3,200 (1,200 over) | 2,000 |

- Emails of this size go out about twice a month and earlier ones caused no incident. In the last three, scaling reached 15 to 16 servers, as it did this time.
- Checkout recovered after the change was undone, while the email traffic was still arriving.
- With the new setting, any scaling above 10 servers could exceed the limit, whatever caused it.

Suggested text:

> **Root cause.** A configuration change raised each application server's maximum database connections from 50 to 200 without accounting for the database's limit of 2,000. When a routine promotional email raised traffic and the application scaled from 10 to 16 servers, the possible total reached 3,200. The database refused connections and checkout failed.
>
> **Contributing factors.** The review of the change did not mention the database limit. The test environment runs two servers (at most 400 connections at the new setting), so it could not have reached the limit. There was no alert on connection count.

These figures are configured maximums, not measured counts. Confirm with database logs and connection metrics that the limit caused the refusals before stating this as established.

Remove "without telling engineering". Nothing in the supplied facts supports it, and it puts the blame on Marketing.

### 2. Duration: 40 minutes, not 47

Checkout failed at 14:09 and worked again at 14:49. The 47 appears to count from the change at 14:02. Use 40 unless there is evidence of failures before 14:09.

### 3. Action 2 (raise the limit to 5,000): remove it

At about 10 MB per connection, 5,000 connections need about **50 GB on a server with 32 GB**. Even 3,200 would need about 32 GB, all of its memory. The current limit of 2,000 already allows about 20 GB. Raising it this far risks running the database out of memory.

### 4. Action 1 (engineering approval for emails): remove it

The system had handled emails of this size before, and an approval gate would leave the connection problem in place for any other traffic rise. If engineering wants notice of large sends, a shared send calendar is enough, as a convenience and not as the fix.

### 5. Action 3 ("be more careful"): replace it

It cannot be checked or completed, and "all engineers" is not an accountable owner. Use the actions below.

### 6. Add the problem that is open again

Since the change was undone, requests are again waiting for a connection at the daily peak. The draft does not mention this and has no action for it. Record it as an open risk, and say explicitly that 200 per server must not simply be reapplied.

## Replacement actions

Each needs a named person, a due date and a way to confirm it is done. The owners below are suggestions.

| Action | Suggested owner |
| --- | --- |
| Fix the daily-peak waiting safely. Measure peak demand, find the maximum server count and check how long requests hold connections. Then raise the per-server limit moderately or add a shared connection pooler. | Platform team |
| Set a connection budget: maximum servers × connections per server, plus any other database clients, stays safely below the database limit. Cap automatic scaling to match. | Platform team |
| Add an automated check that rejects any connection or scaling setting that breaks the budget. | Platform team |
| Require reviews of such changes to state the worst-case total. | Engineering lead |
| Test the limit, using enough servers to reach it or a test database with a proportionally lower limit. | Platform team |
| Alert on database connection count well before 2,000 (for example, at 70%), and watch database memory. | Platform team |
| Show recent changes, and how to roll them back, in the checkout alert or the first runbook step. | On-call process owner |

On sizing: the autoscaling maximum is not given. As an illustration, 100 per server gives 1,600 at 16 servers but reaches 2,000 at 20. At 16 servers, 125 each is already the whole limit.

## Add to the review

- **Response.** The page came 3 minutes after the failure. A restart at 14:20 did not help. "What changed?" was asked at 14:31, when a second engineer joined, and the undo began at 14:38, 26 minutes after the page. Recovery took a further 11 minutes. Ask why the recent change was not checked sooner and whether rollback can be faster. Treat this as a gap in tooling and process, not as the on-call engineer's fault.
- **Impact.** Say how many checkouts or orders failed, any revenue lost, and whether the outage was total or partial. The draft gives none of this.
- **Date.** Replace "Tuesday" with the full date, and state the time zone.
