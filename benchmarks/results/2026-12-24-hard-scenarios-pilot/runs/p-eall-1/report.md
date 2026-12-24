# Release review: four documents

| Document | Verdict |
|---|---|
| 1. Background job worker | **Not ready.** It can run jobs twice, its retry delay and job timeout do not work, and it deletes dead jobs before anyone reviews them. |
| 2. Regional failover plan | **Does not meet either objective.** Do not approve for build as written. |
| 3. Onboarding redesign memo | **Approve neither recommendation.** Activation fell in both segments. |
| 4. Scheduled transfers API spec | **Not ready to build.** It has contradictions and unsafe money-movement and access rules. |

---

## 1. Background job worker

This is a static review. Nothing was executed.

**The worker is not ready.** Fix in this order.

**1. Jobs will run more than once on several hosts.**
- `SKIP LOCKED` does not give exactly-once execution. The connection is autocommit, so the row lock ends when the claim statement ends. After that only the 30-second `locked_until` lease protects the job.
- The loop claims 10 jobs every 2 seconds, however busy the 4 threads are. Waiting jobs are not in `running`, so their leases are never renewed. They expire and are claimed again, by another host or the same one.
- `heartbeat` goes into the same pool, behind the waiting jobs. Four `export_statements` jobs can block it for up to 10 minutes, so running jobs lose their leases too.
- When two copies run in one process, the first to finish removes the id from `running`. The other then gets no heartbeat.

Fix: claim only as many jobs as there are free threads. Run the heartbeat on its own thread with its own connection. Leave a wider margin than a 20-second beat on a 30-second lease.

**2. Nothing checks who owns a job, and handlers must tolerate repeats.**
- The `done`, `dead`, retry and heartbeat updates match on `id` only. A worker that lost its lease can overwrite the new owner's result, for example marking a completed job `dead`.
- Set a claim token on each claim and require it in every later update.
- Even then, a crash between the handler's side effect and the `done` update repeats the job. A failed `done` update also goes to the retry path and repeats it.
- Make `send_invoice_email` and `sync_ledger` idempotent, keyed by job id or a business key. Drop the "exactly once" claim from the operations note.

**3. Retry backoff does not work.**
- `datetime.now()` is naive Chicago time, and the UTC session reads it as UTC. `run_after` lands 6 hours in the past (5 during daylight saving).
- Retries happen at the next poll. All 5 attempts can be used within seconds, so a short outage sends jobs to `dead`.
- Fix: `run_after = now() + make_interval(secs => %s)`.
- Also reconsider the schedule. Even when fixed, the delays are only 2, 4, 8 and 16 seconds.

**4. Dead jobs are deleted before review.**
- Cleanup removes `dead` rows after 1 day, and review is weekly on Monday. Most failures, with their `last_error`, will be gone.
- Delete only `done` rows. Keep `dead` until someone resolves it, and alert on new ones.

**5. The job timeout is broken.**
- `signal.alarm` takes seconds, so `45000` means 12.5 hours, not 45 seconds.
- There is one alarm per process. Each thread overwrites or cancels the others'.
- No `SIGALRM` handler is installed, so an alarm that fires kills the whole process.
- `alarm(0)` is skipped when the handler raises, leaving the alarm armed.
- Changing the number to 45 would make things worse, and 45 seconds is far too short for `export_statements`.
- Fix: use per-kind limits, enforced inside the handlers (I/O and statement timeouts) or by running jobs in subprocesses that can be killed.

**6. A job that crashes the process retries forever.** `attempts` rises only when Python catches an exception. Count the attempt at claim time.

**7. Failures are silent and shutdown is unmanaged.**
- Exceptions from `pool.submit` futures are never read. A failed heartbeat or failed status update disappears.
- A database error in `main` ends polling and heartbeats, while queued jobs may still run during interpreter exit.
- There is no `SIGTERM` handling.
- Add logging, reconnection, process supervision and graceful draining.

**8. Smaller items.**
- Close the connections opened in `run` and `heartbeat`, or pool them. They are now left to garbage collection.
- Run cleanup periodically, not every 2 seconds on all three hosts.
- Confirm what will enqueue the recurring work that cron now starts, such as the nightly export. The supplied files do not show it.

---

## 2. Regional failover plan

**The plan meets neither the 15-minute recovery time nor the 1-minute recovery point.** Do not approve it as written.

### Blockers

**1. Automatic promotion is lost with East.** The health checker runs in East. In the scenario the plan exists for, it cannot promote the standby. Run detection outside East, preferably with more than one vantage point.

**2. Recovery takes too long.**

| Step | Time |
|---|---|
| Detection (only if the checker survives) | about 1 min |
| Promotion | about 2 min |
| Application restart | about 8 min |
| DNS time to live | up to 60 min |

- Detection, promotion and restart already use about 11 minutes, before anyone is paged or changes DNS.
- With a 3,600-second TTL, clients can keep the old address for up to an hour, so the worst case is over 70 minutes.
- Lower the TTL well before any incident, and script the DNS change and restarts.

**3. Usually nobody can do the manual steps.**
- The DBA covers weekdays 08:00 to 18:00 Eastern, 50 of 168 hours.
- Platform on-call has no database or DNS credentials.
- Give 24/7 responders a scripted, access-controlled failover, or provide 24/7 DBA cover.

**4. The recovery point is missed.**
- Lag reaches 9 minutes during the nightly batch.
- Outside it, the 99th percentile of 40 seconds is within target but says nothing about the worst 1%.
- The alarm at 5 minutes fires long after the 1-minute limit is broken. Alarm well below 60 seconds.
- Reduce batch lag (find its cause, throttle the batch, add capacity), or consider synchronous replication. That adds at least 18 ms to commits and needs a decision on what happens when West is unreachable.

**5. The fallback copies are lost with East.** Both the log archive and the backups are in a single-region East bucket. The 15-minute log shipping interval could not meet a 1-minute recovery point anyway. Replicate both to West and ship logs continuously.

**6. The standby is too small.**
- The primary's 70% peak on 32 vCPU is about 22 vCPU of work. That is about 140% of the standby's 16, and it also has half the memory.
- "Only replays changes" stops being true at promotion.
- Size it for production load.

**7. Applications will not all follow.**
- `fulfilment-sync` uses the primary's IP address and will not move. Change it to the DNS name.
- `reporting` uses East replicas, which are lost with East. Provide West replicas, or state that reporting is outside the objective. Sending it to an undersized standby makes item 6 worse.

**8. A false promotion can split the data.** Six failed probes over about a minute promote automatically, and nothing fences the old primary. If it is still alive, `fulfilment-sync` and clients with cached DNS can keep writing to it. Require fencing and a lag check, and state when data loss is accepted.

### Also required
- **Drills:** staging has no standby, so it cannot rehearse a failover. Build a matching staging pair and time the whole procedure, including out of hours.
- **Restores:** the last tested restore was 14 months ago. Test now and on a schedule. Confirm that 7 days of backups is enough.
- **After promotion:** plan for a new standby, West backups and log archiving, repointing or rebuilding replicas, and failback.
- **Cost:** the 38% figure will not cover a larger standby, West replicas or extra storage. Re-estimate before approval.

---

## 3. Onboarding redesign memo

**Do not approve either recommendation.** The data do not show that the new flow helped.

### The headline reverses within segments

| Segment | Q2 activation | Q3 activation | Change |
|---|---|---|---|
| Self-serve | 25% | 23% | −2 points |
| Sales-led | 55% | 53% | −2 points |
| Total | 31% | 35% | +4 points |

- The total rose because sales-led signups, which activate far more often, went from 20% to 40% of the mix. This followed the July partner campaign.
- At Q2 segment rates, the Q3 mix would have given 3,700 activations. There were 3,500.
- From 1 August, activation needs one setup step instead of three. That should push Q3 rates **up**, yet both segments still fell. The like-for-like result is probably worse, though the memo's data cannot say by how much.

### Other claims
- **"13-point gain":** wrong. It is 4 points, or 13% relative.
- **Faster activation:** the median is unchanged at 3 days. The lower mean reflects a shorter tail. The one-step definition and the shorter observation time for late-Q3 signups would both produce that.
- **Retention of 62% against 58%:** this cannot describe the Q3 cohort. On 14 October, only signups up to about 16 July had reached 90 days. Ask what was measured.
- **Support load down 20%:** tickets exclude chat, launched 1 September. Total contacts may not have fallen.
- **Five industries up from 14% to 19%:** they were chosen for being lowest, so some rebound is expected. There is no comparison group, and the definition loosened.
- **Holdout:** 24% on the old flow against 25% on the new. The uncertainty is about ±9 points, so it shows neither a benefit nor its absence.
- **Projection:** 5,200 applies 13% to all signups. A 4-point gain on 40,000 is 1,600 accounts, about $584,000 rather than $1.9 million. Even that is unsupported. The $365 per account may also not hold under the looser definition.

### What to do instead
1. Keep the old flow's code.
2. Recompute Q2 and Q3 under one activation definition, by segment.
3. Run a randomized test with that definition and a sample size fixed in advance. From a 25% baseline, detecting 4 points needs about 1,900 signups per arm. Detecting 2 points needs about 7,100. (These assume 80% power and 5% two-sided significance.)
4. Keep the four specialists where they are for now. Measure their workload and all contacts, chat included, by segment. Sales-led volume doubled, and the memo gives no evidence that less human help is needed.

---

## 4. Scheduled transfers API specification

**Settle these before implementation starts.**

### Money and access safety

1. **Daily limit:** it is checked only at creation. Require enforcement at execution, across all schedules, retries and concurrent runs. Define which "day" applies.
2. **Authorization:** ownership is required only for `source_account` on create. State that read, list, delete, cancel and batch are limited to the caller's own objects. Sequential ids make any gap easy to exploit and reveal volume, so use opaque ids.
3. **Idempotency window:** keys last 24 hours but clients retry for 72. A late retry can create a duplicate recurring transfer. Make retention longer than the retry window.
4. **Batch:** it has no idempotency rule. Define that, all-or-nothing or partial success, per-item errors and the same checks as single create.
5. **Splitting:** equal rounded shares need not add up. 100.00 across three gives 99.99, and 200.00 gives 200.01. Say who gets the remainder. Reject zero, negative and too-small amounts.
6. **Multiple destinations:** is a run one transfer or several? Define partial failure and retry, so that paid destinations are never paid again.
7. **Balance:** the check and the debit or reservation must be atomic, or concurrent transfers can overspend.

### Contradictions and impossible promises

8. **`failed` is terminal but failed transfers are retried.** Add a retrying state, or model each attempt separately. Say which failures are retried, when `transfer.failed` is sent, and how retries interact with the next run and cancellation.
9. **Batch lock at 00:00 UTC against local run times:** in zones ahead of UTC, some of a local day's run times have passed before that UTC day begins. Define the day, and handle schedules created after the lock.
10. **Cancellation up to 1 minute before:** say that a cancellation after the lock still stops the run. No endpoint for cancelling the next run is defined.
11. **"Delivered exactly once" webhooks cannot be guaranteed.** A lost 2xx response causes redelivery. Promise at-least-once with a stable event id. Also specify signing, endpoint registration, ordering and what happens after 24 hours.

### Undefined behaviour

12. **Calendar:** days 29 to 31 in short months; times skipped or repeated by daylight saving; which weekday a weekly schedule uses; past or same-day `start_date`; end date; account time zone changes.
13. **Currency:** "any ISO 4217 code" clashes with two decimals (JPY has none, KWD has three). Define supported currencies, conversion, and the currency of the 5,000 and 10,000 limits.
14. **Limits and destinations:** is `amount` per run or per destination? How are destinations identified and validated? Are duplicates, or the source itself, allowed?
15. **Idempotency details:** key scope, simultaneous requests with one key, and whether error responses are replayed.
16. **Delete:** effect on a locked, processing or retrying run, and whether history is kept.
17. **Reading:** offset paging over a changing next-run order skips and repeats items. Use a cursor with a tie-breaker and a maximum `limit`. Add a way to read transfers and their status.
18. **Run-time checks:** what happens if the account is closed or frozen, ownership changes, or a destination becomes invalid.
19. **Rate limits:** one batch counts as one request, allowing 50,000 creations a minute per key. Count items or cap them separately. Consider per-customer limits and define the 429 response.
20. **Client retries:** name the retryable errors, require an idempotency key for them, and add jitter and `Retry-After` handling.
