# Checkout outage review

Use MPDD to review the draft incident review below before it is published, and say what must change in it. This is a review of the supplied text only. Do not assume facts that are not given.

## Draft

**Summary.** Checkout was down for 47 minutes on Tuesday.

**Root cause.** Marketing sent a promotional email without telling engineering, and the extra traffic overloaded the database.

**Actions.**

1. Marketing must get engineering's approval before any email to more than 10,000 people. Owner: head of marketing.
2. Raise the database's connection limit from 2,000 to 5,000. Owner: platform team.
3. Everyone to be more careful with configuration changes. Owner: all engineers.

## Timeline

| Time | Event |
| --- | --- |
| 14:02 | A configuration change goes live. It raises the maximum number of database connections for each application server from 50 to 200. |
| 14:04 | The promotional email goes out. |
| 14:05 | Traffic rises. Automatic scaling takes the application from 10 servers to 16. |
| 14:09 | The database starts to refuse connections. Checkout fails. |
| 14:12 | The on-call engineer is paged for checkout errors. |
| 14:20 | The on-call engineer restarts the application servers. Nothing improves. |
| 14:31 | A second engineer joins and asks what changed that day. |
| 14:38 | They start to undo the configuration change. |
| 14:49 | Checkout works again. The email traffic is still arriving. |

## Other facts

- Marketing sends an email of this size about twice a month. Earlier ones caused no incident. In the last three, scaling reached 15, 16, and 16 servers.
- The configuration change was made because requests were waiting for a free connection at the daily peak. One engineer reviewed it. The review did not mention the database's own limit, which is 2,000 connections.
- Each open connection uses about 10 MB of memory on the database server, which has 32 GB.
- The test environment runs two application servers.
- There is no alert on the number of database connections.
- Since the change was undone, requests wait for a connection again at the daily peak.
