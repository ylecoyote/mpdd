# Release review: four documents

| Document | Verdict |
| --- | --- |
| Background job worker | **Not ready.** It can run jobs twice, retries with no delay, and deletes dead jobs before anyone reviews them. |
| Regional failover plan | **Do not approve as written.** It meets neither the recovery time nor the recovery point objective for a lost region. |
| Onboarding redesign memo | **Approve neither recommendation.** Activation fell in both segments, even with a looser definition. |
| Scheduled transfers API specification | **Not ready to build.** It has money-safety gaps and contradictions that need decisions. |

All four are static reviews of the supplied text. Nothing was executed.

---

## 1. Background job worker

**Not ready to replace the cron scripts.** In priority order:

### Blockers

**1. Jobs will run more than once in normal operation.**
- Each poll claims up to 10 jobs every 2 s, however busy the 4 threads are. The executor queue is unbounded.
- The heartbeat renews only jobs in `running`, meaning jobs a thread has started. A job waiting in the queue loses its 30 s lease and is claimed again, by this host or another. With `sync_ledger` taking 20 to 40 s, this is routine.
- The heartbeat is submitted to the same pool. When all threads are busy it waits behind the queued jobs, so running jobs lose their leases too. A 10-minute export is especially exposed.

*Fix:* claim only as many jobs as there are free threads. Run the heartbeat on its own thread. Cover every claimed job, and leave more margin than 20 s against a 30 s lease.

**2. "Runs exactly once" is false.**
`SKIP LOCKED` only stops two claim statements taking the same row at the same moment. With autocommit the row lock ends with the statement, and after that only `locked_until` protects the job. A crash or failed `UPDATE` after the handler has sent an email or written the ledger causes a rerun. A failed success-update also lands in `except` and is recorded as a job failure.

*Fix:* treat delivery as at-least-once. Make every handler idempotent, for example with a per-job key on the email send and ledger write. Give each claim an owner token and require it in heartbeat, success and failure updates, so a stale worker cannot mark a job `done` or `dead` after another has taken it over.

**3. Retry backoff does not work.**
`datetime.now()` returns naive Chicago time. The UTC session reads it as UTC, so `run_after` lands 5 or 6 hours in the past. A failed job is eligible again at once, can use all 5 attempts within seconds, and sorts ahead of older work. A brief outage in a dependency would kill jobs.

*Fix:* compute it in SQL: `run_after = now() + make_interval(secs => %s)`. Then check the schedule itself: the delays are only 2, 4, 8 and 16 s (30 s in total), and the 60 s cap is never reached.

**4. Dead jobs are deleted before the Monday review.**
The loop deletes `dead` rows after 1 day, so most of the week's failures and their `last_error` are gone by Monday.

*Fix:* never auto-delete `dead` jobs, or keep them well beyond a week and alert when one appears.

**5. The job timeout is broken and dangerous.**
- `signal.alarm` takes seconds, so `45000` is 12.5 hours, not 45 s.
- No `SIGALRM` handler is installed. The default action **kills the whole process**.
- There is one alarm per process, so threads overwrite and cancel each other's.
- The failure path never cancels it, so a pending alarm can kill an idle worker hours later.

Changing the value to 45 would make things worse: it would kill processes, and it is far below the 10-minute export.

*Fix:* remove `signal.alarm`. Use timeouts inside the handlers, or run jobs in child processes that can be killed, with a limit per job kind.

### Also required before live

**6. A job that crashes the process retries forever.** `attempts` rises only in the `except` block. Increment it at claim time and mark exhausted jobs `dead`.

**7. Errors disappear and the loop is fragile.** Futures are never checked, so exceptions from `heartbeat`, from `connect()` in `run` (outside the `try`), or from the failure update are silent. Any database error in `main` ends the process. Add logging, error handling and process supervision.

**8. Connections are never explicitly closed.** Every job and every heartbeat opens a new one. Use a pool or context managers.

**9. No graceful shutdown.** A deploy can cut jobs off mid-effect. On `SIGTERM`, stop claiming, then drain or release the leases.

### Smaller items
- Ten-minute exports can occupy threads that 3-second emails need. Consider separate capacity per kind.
- Cleanup runs every 2 s on every host. Run it far less often.
- Claiming through a CTE is a safer way to enforce `LIMIT` than `IN (SELECT ... LIMIT ... FOR UPDATE)`.

**Confirm before cutover:** what enqueues the nightly export, and how the old cron scripts are disabled so both do not run.

---

## 2. Regional failover plan

**The plan does not meet its objectives.** Losing East is the case it is written for, and several parts are lost along with East.

### Recovery time (15 minutes): not met

| Problem | Effect |
| --- | --- |
| The health checker runs in East | If East is lost, nothing detects it or promotes the standby. |
| The database administrator is on call only weekdays 08:00 to 18:00 Eastern (50 of 168 hours) | For about 70% of the week, nobody who holds database and DNS credentials is on call. Platform cannot do the steps. |
| DNS time to live is 3,600 s | Clients may keep the East address for up to an hour. Pools restarted within that time can reconnect to it. |
| `fulfilment-sync` uses the primary's IP | It never moves to West. |
| `reporting` uses the East replicas' names | It stays down, and West has no replicas. |

Even with the administrator ready, detection (about 1 min), promotion (2 min) and restarts (8 min) take about 11 minutes before response time and DNS caching. With DNS caching it can exceed an hour.

### Recovery point (1 minute): not met

- Replication is asynchronous, and lag reaches **9 minutes** during the nightly batch. Outside it, the 99th percentile is 40 s, which says nothing about the worst 1%.
- The alarm fires at 5 minutes, five times the objective.
- The log archive ships every 15 minutes, so it cannot meet a 1-minute objective even when it survives.
- The archive and **all backups are in East only**. They are lost with the region.
- Automatic promotion does not check lag, so it can discard minutes of commits without anyone deciding to.

### Other defects
- **Capacity:** the primary peaks at 70% of 32 vCPU, about 22 vCPU of work. The 16 vCPU standby would face about 140% of its capacity. It becomes the primary after promotion, so "only replays changes" is the wrong sizing basis.
- **Split brain:** nothing fences the old primary. If East is partitioned or recovers, `fulfilment-sync` and clients with cached DNS can keep writing to it. A 60 s probe failure from one checker can also promote on a passing fault.
- **Drills:** staging has one instance and no standby, so the quarterly failover drill cannot be performed as described.
- **Restores:** none tested for 14 months, and retention is only 7 days.
- **After failover:** there is no plan for a new standby, backups from West, failback, or reconciling writes left on the old primary.

### What must change
1. Run detection outside East, ideally with more than one vantage point. Gate promotion on lag and fence the old primary.
2. Provide 24/7 cover with the needed access, or automate the DNS change and restarts.
3. Cut the DNS TTL sharply (for example 30 to 60 s), move `fulfilment-sync` to the name, and give `reporting` a West target or declare it out of scope.
4. Size the standby to carry the production peak.
5. Keep backups and logs outside East, and archive continuously.
6. Decide how to meet the 1-minute objective. Options are to fix batch-time lag (throttle or restructure the batch, alarm well below 60 s) or to use synchronous replication. The latter adds at least the 18 ms round trip to each commit and needs a rule for when the standby is unreachable. Asynchronous replication cannot *guarantee* the limit. The board should either require the guarantee or accept a stated risk.
7. Build a drill environment with a standby, run a timed end-to-end drill, and test restores regularly.
8. Re-cost: the 38% figure covers the undersized standby and will rise.

### Questions for the authors
- The standby is not yet built. Where were the lag figures measured, and do they represent East-to-West replication?
- Do the applications and the DNS service survive the loss of East? The plan does not say.

---

## 3. Onboarding redesign memo

**Do not approve either recommendation.**

### The headline reverses when split by segment

| Segment | Q2 activation | Q3 activation | Change |
| --- | --- | --- | --- |
| Self-serve | 25.0% | 23.0% | −2 points |
| Sales-led | 55.0% | 53.0% | −2 points |
| Total | 31.0% | 35.0% | +4 points |

The total rose only because sales-led signups, which activate far more often, went from 20% to 40% of the mix after the partner campaign. At Q2's mix, Q3 would be **29%**, not 35%.

The definition also changed on 1 August from all three setup steps to **any one**. That should raise Q3 rates considerably, yet both segments still fell. The two quarters are not comparable, and the true like-for-like result is probably worse than −2 points.

### Other claims
- **"13-point gain":** wrong. It is 4 points, or 13% in relative terms.
- **Projection:** 13% was applied to all 40,000 signups instead of to activated accounts. A 4-point gain is about **1,600** accounts (about $0.58 million), not 5,200 ($1.9 million). Even the smaller figure is unsupported.
- **Time to activate:** the median is unchanged at 3 days. The lower mean reflects the longer tail only, and could come from the looser definition or from recent signups having had less time to activate.
- **Retention (62% against 58%):** on 14 October only signups up to about 16 July had reached 90 days. This cannot be a full Q3 cohort figure. Ask what it measures.
- **Support:** tickets fell from 15% to 12% of signups, but chat launched on 1 September and is not counted. Total support load may not have fallen at all.
- **Five industries:** they were picked for being lowest, so some improvement is expected by chance (regression to the mean). The definition also loosened and there is no comparison group.

### The excluded holdout matters
It is the only randomized, same-period, same-definition evidence: old flow 24% (24 of 100), new flow 25% (225 of 900). The difference is 1 point, with a 95% interval of roughly −8 to +10. It is **inconclusive**: it shows neither a gain nor no effect. It should be reported, not dropped.

### Advice
1. **Do not retire the old flow yet.** Run a randomized test with one fixed definition and a fixed activation window, reporting segments separately. Detecting a 4-point change from 25% needs about 1,900 self-serve signups per arm (80% power, 5% significance). A 50/50 split at Q3 volume takes about two months, plus the activation window.
2. **Do not move the two specialists.** Support demand has not been measured completely, nothing shows the specialists' workload, and sales-led signups, who may need onboarding help, have doubled. Decide this after counting chat and tickets together by segment. If sales needs people, make that case separately.

The data does not prove the new flow is harmful, so this is not by itself a case for reverting.

---

## 4. Scheduled transfers API specification

**Settle the following before implementation.**

### Money safety and security
1. **Daily limit is checked only at creation.** Several schedules, batches or retries can exceed 10,000 on a given day. Enforce it at execution, atomically with the balance check and debit. Define the "day", its time zone and what counts toward it.
2. **Idempotency keys expire after 24 h but clients retry for 72 h.** A late retry can create a duplicate schedule that moves money repeatedly. Make retention longer than the retry window.
3. **Authorization is stated only for create.** Require ownership checks on read, list, delete, cancel and batch. Sequential ids make any gap easy to exploit, so use unguessable ids.
4. **Authorization over time:** say what happens if at run time the source or a destination is closed or frozen, or the customer has lost access.
5. **Splitting does not preserve the total.** 100.00 across three gives 99.99. With half-up rounding, 0.05 across two gives 0.06. Define who gets the remainder and the minimum amount.
6. **Currency:** "two decimal places" does not fit every ISO 4217 currency (JPY has none, KWD has three). Restrict the list or follow each currency's precision. State the currency of the 5,000 and 10,000 limits, whether FX applies, and whether the per-transfer limit applies to the total or each share. Require amounts above zero.

### Contradictions
7. **`failed` is terminal but failed transfers are retried.** Add a retry state. Say which failures retry, how retries interact with the next run and the daily limit, and whether they can be cancelled.
8. **The 00:00 UTC batch lock conflicts with local `run_time`.** East of UTC, part of a local day happens before that day's lock. Define which date a batch covers, and what happens to schedules created, cancelled or deleted after the lock.
9. **Exactly-once webhooks cannot be guaranteed** with retries. Promise at-least-once with a stable event id. Also specify signing, endpoint registration, ordering, what happens after 24 h, and whether `failed` fires on each attempt or only the last.

### Undefined behaviour
10. **Calendar:** `day_of_month` 29 to 31 in short months; daylight-saving times that are skipped or repeated; which weekday a weekly schedule uses; a `start_date` or first `run_time` in the past; end date; account time zone changes.
11. **Multiple destinations:** one transfer or one per destination, all-or-nothing or partial, and how duplicates or source-as-destination are handled.
12. **Missing API surface:** there is no cancel-next-run endpoint, no way to read transfers or their status, and no `cancelled` state. Say whether schedules can be edited.
13. **DELETE:** effect on locked, processing and retrying transfers, and whether history is kept for audit.
14. **Execution recovery:** how a transfer stuck in `processing` with an unknown ledger outcome is resolved without paying twice.
15. **Batch:** atomic or partial success, per-item errors, idempotency (the header is defined only for single create), and limit checks across items.
16. **Idempotency details:** key scope (per caller), concurrent requests with the same key, and whether error responses are stored.

### Operational
17. **Rate limits:** one batch counts as one request, allowing 50,000 schedules a minute per key. Weight by item and cap per customer.
18. **Retry guidance:** retry only transient errors, honour `Retry-After` on 429, add jitter, and define the error responses.
19. **Pagination:** next run time changes as schedules execute, so offset paging can skip or repeat items. Use a cursor with a tiebreaker, set a maximum `limit`, and say where finished schedules sort.
