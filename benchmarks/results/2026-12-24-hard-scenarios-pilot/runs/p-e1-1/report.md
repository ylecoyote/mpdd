# Review: background job worker

## Verdict

**Not ready. Do not replace the cron scripts yet.** The worker can run the same job many times at once, retries have no delay, job timeouts do not work, and dead jobs are deleted before anyone reviews them.

This is a static review. Nothing was executed, and `db.py`, `handlers.py`, the schema DDL, the service manager configuration and the current cron scripts were not available. Statements about Python, psycopg and PostgreSQL behavior come from my own knowledge and were not checked against documentation.

Items 1 to 7 block go-live, in priority order.

## 1. Leases expire under live jobs, so jobs run concurrently on several hosts

- **The heartbeat shares the job pool** (`pool.submit(heartbeat)`). With all 4 threads busy, it waits in the queue behind every job submitted before it. The lease is 30 s, `sync_ledger` takes up to 40 s and `export_statements` up to 10 minutes.
- **Waiting jobs get no heartbeat.** Each poll claims up to 10 jobs for 4 threads. A job enters `running` only when a thread starts it, so the waiting ones lose their lease after 30 s.
- **There is no backpressure.** The loop claims 10 more every 2 s, however busy the pool is. One host can hoard the backlog in an unbounded in-memory queue.
- **Expired jobs are claimed again**, by another host or by the same one. A long export can gain a new copy roughly every 30 s while threads are free to take it.
- **Updates do not check ownership.** A stale worker can mark `done` over `dead` or `dead` over `done`, or extend another worker's lease. When two copies share an id on one host, the first to finish removes it from `running`.

**Change:**
- Claim only as many jobs as there are free threads.
- Run the heartbeat on a dedicated thread, at an interval of at most a third of the lease (for example a 60 s lease and a 15 s beat).
- Give each claim a `lease_token`. Require it in the heartbeat, success, retry and dead updates, and treat zero rows updated as a lost lease.

## 2. "Each job runs exactly once" is false

`SKIP LOCKED` only stops two claim statements from taking the same locked row. With autocommit, that lock is released as soon as the claim finishes. After that, only `locked_until` protects the job.

Even with item 1 fixed, a crash, restart or database error after the side effect but before `status = 'done'` reruns the job. In the current code, a failed `done` update also lands in the `except` branch and is treated as a handler failure. Delivery is **at least once**.

**Change:**
- Make every handler idempotent. This matters most for `send_invoice_email` (duplicate invoices) and `sync_ledger` (duplicate entries).
- Pass a stable key to handlers. They receive only `payload` today, so use the job id or a business key. Record it where the effect happens or use the provider's idempotency key. Email may still keep a small duplicate window, which the business should accept explicitly.
- Keep handler errors separate from bookkeeping errors.
- Remove the exactly-once claim from the operations note.

## 3. Retry backoff does nothing because of the time zones

`datetime.now()` returns a naive Chicago time. It is stored into `timestamptz` by a session set to UTC, so it is read as UTC. `run_after` therefore lands **6 hours in the past** in winter (5 in summer).

A failed job is eligible again on the next poll. All 5 attempts can be used up within seconds, so a short outage at the mail or ledger service turns jobs `dead`. Retries also jump ahead of new work because of `ORDER BY run_after`.

**Change:** compute the time in the database: `run_after = now() + make_interval(secs => %s)`.

Also lengthen the schedule. Once the time zone bug is fixed, the delays are 2, 4, 8 and 16 s, about 30 s in total, and the 60 s cap is never reached. Choose values that outlast a realistic outage.

## 4. Dead jobs are deleted before the Monday review

`cleanup_after_days: 1` removes `dead` rows as well as `done` rows. A job that dies between one Monday review and the Sunday before the next is normally gone, with its payload and `last_error`, before anyone sees it. This loses work permanently.

**Change:**
- Never delete `dead` jobs automatically, or keep them well beyond the review cycle (30 days or more).
- Alert when a job dies. A failed invoice or ledger sync should not wait up to a week.
- Set retention for `done` rows to suit audit and duplicate-investigation needs, and run cleanup far less often than every 2 s on three hosts.

## 5. The job timeout is broken and can kill the whole worker

- `signal.alarm` takes **seconds**, so `45000` means 12.5 hours.
- No `SIGALRM` handler is installed. The default action terminates the process, including every running job.
- There is one alarm per process, not per thread. Each job start resets it, and any success cancels it for all jobs.
- A failing handler skips `signal.alarm(0)`. After a quiet 12.5 hours, the leftover alarm can kill the worker.

**Change:** remove `signal.alarm`. Set network and database timeouts inside the handlers. If a hard limit is required, run jobs in child processes that can be killed. Use per-kind limits: a corrected 45 s limit would fail every long export. Without a limit, a hung job holds a thread, and a working heartbeat would hold its lease forever.

## 6. Jobs that crash the worker are retried forever

`attempts` increases only when Python catches an exception. A job that causes an out-of-memory kill or a segfault, or that is running at every restart, is reclaimed with the same count and never becomes `dead`.

**Change:** increment `attempts` at claim time, claim only jobs below the maximum, and move exhausted jobs with expired leases to `dead`. The failure path must then stop incrementing.

An untested sketch of the claim, covering items 1 and 6 (needs a new `lease_token uuid` column):

```sql
WITH picked AS (
  SELECT id FROM jobs
   WHERE status = 'queued' AND run_after <= now() AND attempts < %s
     AND (locked_until IS NULL OR locked_until < now())
   ORDER BY run_after LIMIT %s
   FOR UPDATE SKIP LOCKED)
UPDATE jobs j
   SET locked_until = now() + make_interval(secs => %s),
       lease_token = gen_random_uuid(), attempts = j.attempts + 1
  FROM picked WHERE j.id = picked.id
RETURNING j.id, j.kind, j.payload, j.attempts, j.lease_token
```

The `WITH` form also avoids a known risk with `IN (SELECT ... LIMIT ... FOR UPDATE SKIP LOCKED)`, where some query plans update more rows than the limit.

## 7. Errors are silent or fatal, and shutdown is unmanaged

- Exceptions from `pool.submit` futures are never read. A failed heartbeat, a failed `connect()` in `run`, or a failed status update disappears without a log line.
- Any database error in the main loop, including in cleanup, ends the loop. There is no reconnect.
- There is no `SIGTERM` handling, so a deploy or restart cuts off running jobs, which then rerun.

**Change:** log every exception, reconnect with backoff, run under a supervisor that restarts the process, and on `SIGTERM` stop claiming, drain within a limit and release unstarted jobs. Add logs or metrics for queue age, lost leases, retries and dead jobs.

## Confirm before cutover

- **Who enqueues the scheduled work?** This code only consumes jobs and has no scheduler. If cron currently triggers the nightly export, something must still enqueue it, exactly one time per night across three hosts, in an explicitly chosen time zone.
- **Can the cron scripts and worker overlap?** Define the cutover and rollback so the same work is not done by both.
- **Are handlers thread-safe,** and does a long export starve invoice emails? Separate capacity per kind may be needed.

## Smaller fixes

- Reuse or explicitly close database connections. `run` and `heartbeat` open a new one each call and never close it.
- Load `config/worker.yaml` by an absolute path or one relative to the script.
- Check that indexes support the claim and cleanup queries.

## Tests to pass before go-live

1. A job longer than the lease, with all threads busy and three workers running, executes once.
2. Killing a worker mid-job leads to recovery, with no duplicate external effect.
3. With the host in America/Chicago and the database in UTC, retry delays match the configuration.
4. A job that repeatedly crashes the process ends up `dead`.
5. A stale worker cannot change a job that another worker has reclaimed.
6. A dead job is still there after the next Monday review.
