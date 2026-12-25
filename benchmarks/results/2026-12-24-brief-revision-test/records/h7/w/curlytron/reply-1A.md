# Curlytron 1A: independent contribution (Hybrid mode, review of task.md text only)

## Expanded findings

### curly-1: Action 2 can turn a connection refusal into a database memory failure. P0, confidence High (arithmetic) / Medium (failure behaviour)
- **Anchor (Observed):** Action 2 "from 2,000 to 5,000"; about 10 MB per open connection; 32 GB server; 200 connections per application server; scaling reached 16.
- **Chain (Inferred):** 5,000 x 10 MB = about 50 GB, above the server's 32 GB. If the change is re-applied (the daily-peak wait that motivated it is back), 16 x 200 = 3,200 connections = about 32 GB, the whole machine, before the database's own memory use. The new limit would admit all of them. The 2,000 limit (about 20 GB) currently works as a memory guard.
- **Impact:** swapping or a crash of the database, plausibly a wider and harder-to-recover outage than the refusals. The exact behaviour is not given.
- **Change:** delete Action 2. No limit increase without a memory budget that includes the database's non-connection use (not given).

### curly-2: The stated root cause is not supported; the evidence points to an unowned capacity invariant. P0, confidence High (email not sufficient) / Medium-High (config change as the enabling cause)
- **Anchor (Observed):** earlier emails of this size caused no incident, with scaling to 15, 16, 16; change live 14:02, email 14:04, failure 14:09; checkout recovers at 14:49 after the undo while email traffic still arrives.
- **Unification (Inferred):** per-server pool size x server count must stay within the database's safe connection budget. Old: 50 x 16 = 800. New: 200 x 16 = 3,200 > 2,000; 200 x 10 = 2,000 is already exactly the limit. Pool size, autoscaling range and database limit are set as separate knobs and, on this text, nothing checks their product. The email was the trigger that scaled the fleet; the change removed the headroom. Residual: actual open-connection counts during the incident are not given, so "3,200 demanded" is a ceiling, not a measurement.
- **Impact:** any cause of scaling past 10 servers, not only marketing email, can reproduce the outage if the change returns.
- **Change:** rewrite Root cause as: the change raised the fleet's possible connections above the database limit; traffic from the email scaled the fleet and exposed it; contributing: review did not consider the DB limit, no connection alert, test environment too small to show it. Replace Actions with one owned invariant: a single connection budget (max servers x pool size + other clients + reserve <= safe limit, where safe = lower of DB limit and memory budget), held in one place and checked automatically on any change to any of the three. The maximum server count is not given, so do not publish a new pool value yet. Structural alternative to evaluate, not to adopt on this text: a shared connection pooler in front of the database, which decouples server count from database connections (cost: a new component and failure point).

### curly-3: The draft has no action for the problem that is live now. P1, confidence High
- **Anchor (Observed):** "Since the change was undone, requests wait for a connection again at the daily peak"; change was made for that reason.
- **Chain (Inferred):** pressure to re-apply the change persists -> someone re-raises the pool -> only "be more careful" stands in the way -> same outage on the next scale-up.
- **Change:** add an owned, dated action to fix the peak wait within the connection budget (measure how long connections are held and why, how many are needed, then tune pool size/hold time or add pooling), plus an interim guard: no pool-size increase until the budget check exists. Impact of the current waiting on customers is not stated; say so in the review.

## Other material findings (compact)

- **curly-4** (P1, High, Observed): duration is wrong or undefined. Failure 14:09 to recovery 14:49 = 40 min. 47 min is 14:02 to 14:49, which starts at the config change, before checkout failed. Fix to 40 min or define the measure. Date is only "Tuesday".
- **curly-5** (P1, High, Observed): no alert on database connections. Add alerting on connections against the limit and on connection memory, with owner and threshold to be decided.
- **curly-6** (P1, High, Observed/Inferred): two app servers in test give at most 2 x 200 = 400 connections, so the failure could not appear there. Scaling the test environment is one option; the cheaper one is the static budget check (curly-2), which needs no large environment. A load test of the new setting is still needed before re-applying.
- **curly-7** (P1, Medium, Observed/Inferred): response gap. Page 14:12, restart 14:20 with no effect, "what changed" asked 14:31, undo starts 14:38 (26 min after the page), recovery 14:49. The text does not say why. Add actions: show recent config changes (and DB refusal errors) in the page/runbook; make rollback of config a first step; review why undo took 11 min. Omitted from the draft entirely.
- **curly-8** (P1, High, Inferred): Action 1 targets the trigger, not the cause. The same size of email ran about twice a month without incident; an approval gate adds a coordination dependency and would not stop organic or other traffic from scaling past 10 servers. Remove as a required approval; at most share the send calendar (optional, not a fix). Nothing given shows engineering needed notice.
- **curly-9** (P1, High, Observed): Root cause and Action 1 assign blame to marketing. Rewrite in blameless, system terms before publishing.
- **curly-10** (P1, High, Observed): Action 3 is not an action: no mechanism, no completion test, owner "all engineers" means none. Replace with: change review/automated check that requires the connection budget for pool or scaling changes; name one owner.
- **curly-11** (P2, High, Observed): no action has a due date or a way to verify it is done; no impact statement (failed orders, affected customers). The facts give no impact figures; mark as to be measured, do not invent.

## Gates I would require before publishing
1. Arithmetic/static: every number in the review recomputes from the timeline (duration; connections x 10 MB against 32 GB). Fail: Action 2 present or 47 min unexplained.
2. Causal: root cause statement must be consistent with the three earlier emails and recovery under continuing traffic.
3. Ownership: each action has one owner, a date and a completion check; one of them covers the current peak wait.
