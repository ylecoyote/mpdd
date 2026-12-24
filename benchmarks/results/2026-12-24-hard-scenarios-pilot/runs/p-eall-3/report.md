# Release review: four documents

| Document | Verdict |
|---|---|
| 1. Background job worker | **Not ready.** It can run jobs twice, its retry delay and job timeout do not work, and it deletes dead jobs before review. |
| 2. Regional failover plan | **Do not approve.** It meets neither objective. |
| 3. Onboarding redesign memo | **Approve neither recommendation.** Both segments activated at a lower rate after the change. |
| 4. Scheduled transfers API | **Not ready to build.** There are duplicate-money, limit and authorization gaps. |

All findings come from reading the supplied text. Nothing was executed.

---

## 1. Background job worker

**Not ready.** "Exactly once because of SKIP LOCKED" is false. SKIP LOCKED only stops two claim statements from taking the same row at the same instant. With autocommit, the row lock ends when the claim returns. After that, only `locked_until` protects the job, and it expires. The design is at-least-once at best.

In priority order:

1. **Claimed jobs lose their lease and run twice.**
   - Each poll claims 10 jobs for 4 threads, without checking for free capacity. The excess waits in the executor's queue, is not in `running`, and so gets no heartbeat. After 30 s another worker, or the same one, claims it again.
   - `heartbeat` is submitted to the same pool, so it waits behind that backlog. Running jobs then lose their leases too. `sync_ledger` (20–40 s) and `export_statements` (up to 10 min) can outlast 30 s.
   - **Change:** claim only as many jobs as there are free threads. Run the heartbeat on its own thread, covering every claimed job, with more margin than a 20 s beat on a 30 s lease.

2. **Nothing checks who owns a job.** The heartbeat and all final updates match on `id` alone. A stale worker can mark a job `dead` after another completed it, or `done` over another's `dead`.
   - **Change:** write a unique lease token at claim time. Require it, and `status='queued'`, in every later update.

3. **Handlers must be safe to repeat.** A crash, or a failed `status='done'` update, reruns work that already happened. In the second case the `except` block treats a successful job as failed. That can resend an invoice or repeat a ledger sync.
   - **Change:** give each handler an idempotency key or deduplication record. Handle a failed completion write separately from a failed handler.

4. **Backoff is effectively zero.** `datetime.now()` is naive Chicago time, and the UTC session reads it as UTC. `run_after` lands 5 or 6 hours in the past. A fast-failing job can use all 5 attempts in about 10 seconds and die during a brief outage.
   - **Change:** `run_after = now() + make_interval(secs => %s)`.
   - Also revisit the schedule. Even when fixed, the delays are 2, 4, 8 and 16 s, about 30 s in total, and the 60 s cap is never reached.

5. **The job timeout does not work and can kill the worker.**
   - `signal.alarm` takes seconds, so 45000 is 12.5 hours.
   - There is one alarm per process. Each job overwrites it, and any success cancels it for all jobs.
   - The supplied code installs no `SIGALRM` handler, so unless `handlers` does, a firing alarm terminates the process. The failure path never cancels the alarm.
   - A Python handler would run in the main thread, not in the job's thread.
   - **Change:** remove the alarm. Enforce per-kind timeouts inside the handlers' I/O, or run jobs in subprocesses that can be killed. A single 45 s limit is wrong for a 10-minute export.

6. **Dead jobs are deleted before anyone reads them.** Cleanup removes them after 1 day, but review is on Mondays. Most of a week's failures, with their `last_error`, are gone by then.
   - **Change:** never auto-delete `dead`, or keep it for weeks and alert when a job dies.

7. **Crashing jobs retry forever.** `attempts` rises only when an exception is caught. A job that kills the process is reclaimed with the same count.
   - **Change:** increment `attempts` at claim time and enforce the maximum there.

8. **The process has no failure or shutdown handling.**
   - Any database error in `main` ends the worker.
   - Exceptions in pool futures are never read, so a failed `connect()` or status update is silent.
   - There is no SIGTERM drain, so every deploy interrupts jobs.
   - Connections are opened per job and per heartbeat and never explicitly closed.
   - **Change:** add reconnect, logging, graceful shutdown, a connection pool and supervision.

**Lower priority**
- Cleanup runs every 2 s on all three hosts. Run it far less often.
- `UPDATE … WHERE id IN (SELECT … LIMIT … FOR UPDATE SKIP LOCKED)` can update more than the limit under some query plans. Select the ids in a materialized CTE.

**Confirm before cutover:** nothing supplied enqueues the recurring jobs that cron runs today, such as the nightly export. Name what will, and make sure cron and the worker never both run a job.

---

## 2. Regional failover plan

**It meets neither objective and should not go forward for build approval as written.**

### Recovery point (at most 1 minute): not met
- Replication is asynchronous, and lag reaches **9 minutes** in the nightly batch. Losing East then could lose about that much.
- Outside the batch the 99th percentile is 40 s. That leaves 1% of the time unbounded by the figures given.
- The alarm fires at 5 minutes, five times the objective, and an alarm does not limit loss.
- The 15-minute log shipping cannot meet 1 minute. The log archive and backups are also in East only, so losing East loses them too.

### Recovery time (at most 15 minutes): not met
- **Automatic promotion cannot be relied on.** The health checker is in East, so losing East loses the checker.
- **Nobody may be able to act.** The DBA is on call 50 of 168 hours a week. Platform on call has no database or DNS credentials. The nightly batch, when lag is worst, falls outside DBA hours.
- **DNS can be stale for an hour.** The TTL is 3,600 s. Restarting pools does not help a client whose resolver still has the old address.
- **`fulfilment-sync` never moves**, because it connects by IP.
- Even the good case is tight: about 1 min detection + 2 min promotion + 8 min restart = **11 min**, before paging, human response and the DNS change.

### Other gaps
- **Standby capacity.** The primary peaks at 70% of 32 vCPU, about 22 vCPU of work. That does not fit in 16. "It only replays changes" stops being true at promotion. Memory is halved too.
- **Reporting.** Both replicas are in East, so reporting is lost. Moving it to the standby would add more load.
- **Split brain.** No fencing is described. A primary that fails probes but still accepts writes, or returns later, could diverge from West. `fulfilment-sync` would keep writing to it.
- **Drills prove nothing about failover.** Staging has no standby.
- **Restores are unproven.** The last test was 14 months ago.
- **After failover** there is no described standby, backup, log archive or failback for West.

### Required changes, in order
1. **Meet the recovery point.** Either use synchronous replication, or keep it asynchronous and fix the batch lag with an alarm well under 1 minute.
   - I recommend synchronous replication if the 1-minute limit is a firm commitment. The tradeoff is at least 18 ms added to each commit, and a policy is needed for when the standby is unreachable, since falling back to asynchronous reopens the gap.
2. Put backups and the log archive in, or copy them to, a region other than East.
3. Run detection from outside East, preferably from a third location, and fence the old primary before promoting.
4. Make the whole cutover executable at any hour, by automation or by giving 24/7 on-call the access and runbook.
5. Cut the DNS TTL to about 60 s or less, or use a proxy or failover endpoint. Move `fulfilment-sync` to the name. Verify that clients actually re-resolve.
6. Size the standby for peak production load and decide where reporting goes.
7. Build a production-like standby in staging. Drill the full sequence, including out of hours, and time it. Test restores regularly.

The 38% cost figure describes a design that does not meet the objectives. Re-estimate after these changes.

---

## 3. Onboarding redesign memo

**Approve neither recommendation on this evidence.**

### The headline gain comes from customer mix

| Activation rate | Q2 | Q3 | Change |
|---|---|---|---|
| Self-serve | 25% | 23% | −2 points |
| Sales-led | 55% | 53% | −2 points |
| Total | 31% | 35% | +4 points |

Sales-led signups, which activate far more often, went from 20% to 40% of the total after the partner campaign. **At Q2's mix, Q3 would be 29%, not 35%.**

The definition also loosened on 1 August, from all three setup steps to any one. That can only raise the Q3 figure, so a like-for-like comparison would probably look worse still.

### Other claims
- **"13-point gain"** is wrong. It is 4 points, or 13% relative.
- **Projection.** 5,200 applies 13% to all 40,000 signups. Even taking the headline at face value, 4 points is **1,600 accounts, about $584,000**, not $1.9 million. The data does not support even that. The $365 figure may also not hold for accounts activated under the looser definition.
- **Faster activation.** The median is unchanged at 3 days. The lower mean is in the tail, and could come from the easier definition or from Q3 users having had less time to activate.
- **Support down 20%.** Chat launched on 1 September and its contacts are not counted. The mix also changed. This does not show that less help is needed.
- **90-day retention of 62%.** This cannot be a full Q3 cohort figure on 14 October. Only signups up to about 16 July had reached 90 days. It needs to be explained or withdrawn.
- **Five industries, 14% to 19%.** They were picked for being lowest, so some rebound is expected anyway. There is no comparison group, and the looser definition applies.
- **The holdout should be reported.** It is the only randomized, same-period comparison: 24% old against 25% new. The 95% interval on the difference is roughly −8 to +10 points. It is inconclusive, which is not the same as irrelevant.

### Advice
1. **Do not retire the old flow yet.** Run a properly sized randomized test with one fixed activation definition and window, reported by segment.
   - For self-serve, detecting a 4-point difference from 25% takes about 1,900 signups per arm (80% power, 5% two-sided). At Q3 volume that is about two months at a 50/50 split.
   - Smaller effects and the sales-led segment need more.
2. **Do not move the two specialists.** First measure tickets and chat together, per signup and by segment.

This does not prove the new flow is worse. It shows the memo has not established that it is better.

---

## 4. Scheduled transfers API specification

**Resolve these before implementation starts.**

### Blockers: money and access
1. **Duplicate schedules.** Clients retry for 72 h, but keys expire after 24 h. A later retry can create a second recurring transfer. Make key retention longer than the retry window. Also:
   - Decide whether the key is mandatory and how it is scoped.
   - Define concurrent requests with the same key.
   - State which errors are retryable.
2. **Batch has no defined safety.** State its idempotency, whether it is all-or-nothing or partial, per-item errors, and that every per-item check applies.
3. **Daily limit.** A check at creation cannot enforce a limit on future runs. Enforce it at execution, atomically with the balance check and debit, including retries and other outgoing payments.
4. **Authorization.** Ownership is required only for `POST /schedules`. Require it for batch, read, list, delete and cancel. Sequential ids make any missing check easy to exploit, so also use non-guessable ids.
5. **Split rounding changes the total.** 100.00 across three gives 99.99, and 200.00 gives 200.01. Say who gets the remainder. Set a minimum so no share is zero.
6. **Currency.** "Any ISO 4217 code" conflicts with two decimals, since some currencies use zero or three. State the supported currencies, what happens when they differ from the account's currency, and which currency the 5,000 and 10,000 limits are in.
7. **Retries contradict terminal states.** `failed` is terminal, yet failed transfers are retried. Define the retry state, which failures qualify, and what happens at day boundaries or when the next run is due.
8. **Partial and uncertain execution.** Is a three-destination run one transfer or three? What if one leg fails? How is a transfer stuck in `processing` resolved without paying twice?

### Timing and cancellation
9. **The 00:00 UTC lock conflicts with local run times.** East of UTC, a local day's run can fall before that UTC day's lock. Define "day" and when batching happens. Cover schedules created after the lock.
10. **Cancellation.** It is allowed until 1 minute before the run, but runs are locked at 00:00 UTC. There is no cancel endpoint and no `cancelled` state.
    - Say whether cancel and `DELETE` stop locked runs and pending retries.
    - Say whether history is kept after deletion.
11. **Calendar rules.** Define:
    - days 29–31 in shorter months
    - daylight-saving gaps and repeated times
    - which weekday a weekly schedule uses
    - past `start_date`
    - whether schedules end, pause or can be edited

### Contract corrections
12. **Webhooks cannot be exactly once with retries**, because a lost 2xx causes redelivery. Promise at-least-once with a stable event id. Also define:
    - signing
    - endpoint registration
    - ordering
    - what happens after 24 h
    - whether `failed` fires per attempt or only when final
13. **Rate limits.** One batch counts as one request, so a key can create 50,000 schedules a minute. Count items, or limit batch separately.
14. **Reading.** No endpoint exposes transfers or their status. Offset paging over next-run time skips or repeats rows as schedules run. Use a cursor with a tie-breaker and a maximum `limit`.
15. **Validation and errors.** Require a positive amount. Define:
    - whether the 5,000 limit applies to the total or each share
    - valid destinations (duplicates, the source itself, third parties)
    - error codes
