# Review: Checkout outage draft

**Verdict: do not publish yet.** The root cause points at the wrong thing, and action 2 could cause a worse outage.

## Must change

### 1. Remove action 2 (raising the limit to 5,000)
At about 10 MB per connection, 5,000 connections need about 50 GB on a 32 GB server. Even 3,200 (16 servers × 200) needs about 32 GB, which is all of it, with nothing left for the database itself. Instead of refusing connections, the database could run out of memory and fail altogether.

### 2. Rewrite the root cause
The numbers point to the configuration change, with the email as the trigger.

| Application servers | Possible connections at 50 each | At 200 each (database limit 2,000) |
| --- | --- | --- |
| 10 | 500 | 2,000 (already at the limit) |
| 16 | 800 | 3,200 (60% over) |

- Emails of this size go out about twice a month without incident, and the last three scaled to 15–16 servers.
- Checkout recovered after the change was undone, while the email traffic was still arriving.
- Any other traffic rise that added servers and filled their pools could have hit the same limit.

Suggested text:

> **Root cause.** A configuration change raised each application server's maximum database connections from 50 to 200 without accounting for the database's limit of 2,000. At 10 servers the possible total already equalled that limit. When promotional email traffic scaled the application to 16 servers, the possible total reached 3,200, the database refused connections and checkout failed.
>
> **Contributing factors.** The review of the change did not mention the database limit. The test environment runs two servers (at most 400 connections), so it could not have reached the limit. There was no alert on connection count.

The draft does not record actual connection counts. Add them if you have them, to confirm this explanation.

### 3. Remove the blame on marketing, and action 1
Nothing in the supplied facts says whether marketing told engineering. Cut that claim unless you can support it, and even then it is not the root cause. An approval gate on a routine email would leave the connection problem in place. If engineering wants notice of large sends, a shared calendar is enough, as an optional improvement.

### 4. Replace action 3
"Be more careful" cannot be checked, and "all engineers" is not an owner. Replace it with specific safeguards (below).

### 5. Fix or explain the duration
The timeline shows checkout failing at 14:09 and working at 14:49, which is **40 minutes**. 47 minutes is the time from the configuration change (14:02) to recovery. Use 40, or give evidence that checkout was failing before 14:09.

### 6. Say that the original problem is back
Requests are again waiting for connections at the daily peak. The draft has no action for this, so someone may well raise the setting again.

## Should add

**Response.** State these without blaming the responders:
- 14:09–14:12: the on-call engineer was paged 3 minutes after checkout failed.
- 14:20: restarting the application servers did not help.
- 14:31: the question "what changed?" was asked, 19 minutes after the page.
- 14:38–14:49: undoing the change took 11 minutes to restore checkout.

**Impact.** Say what customers experienced and, if known, how many checkouts or orders failed. Give the date, not just "Tuesday".

## Proposed actions

Give each one a named owner and a due date. The owners below are suggestions.

| Action | Suggested owner |
| --- | --- |
| Fix the peak-time waiting within a connection budget: maximum servers × connections per server, plus other database clients, stays below a safe limit with headroom. Check how long requests hold connections, and consider a connection pooler. | Platform team |
| Automatically check that budget whenever pool size, server limits or database limits change, and add it to the review checklist. | Platform team |
| Alert on database connection count before it reaches the limit, and on database memory. | Platform team |
| Load-test connection behaviour at production scale, or at limits scaled to match the two-server test environment. | Platform team |
| Show recent configuration changes to the on-call engineer when paged, add "check recent changes and undo" as an early runbook step, and look at why the undo took 11 minutes to restore service. | On-call / platform lead |

For sizing only: 100 connections per server at 16 servers is 1,600, or about 16 GB. This is not a recommendation to apply as is. The draft does not give the autoscaling maximum, the database's other memory needs, or whether 100 is enough to stop the waiting. It also does not show that 2,000 connections (about 20 GB) is itself safe.
