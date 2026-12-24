# Review: background job worker

## Verdict

**Not ready. Do not replace the cron scripts yet.** Under backlog or long jobs, the worker can run the same job more than once. Its job timeout does not work, its retry backoff has no effect on these hosts, and it deletes dead jobs before anyone reviews them.

This is a static review of the supplied files. Nothing was executed, so the failure sequences below come from reading the code, and the proposed fixes are untested.

## Must fix before go-live, in priority order

### 1. Leases expire while jobs are still queued or running

Three defects combine:

- **The worker claims more than it can run.** Every 2 s it claims up to 10 jobs, whatever is already waiting, and has only 4 threads. The rest wait in the executor's unbounded queue.
- **Waiting jobs are never renewed.** `running` holds only jobs a thread has started. A job that waits more than 30 s loses its lease and can be claimed again, by this host or another.
- **The heartbeat waits in the same queue.** `pool.submit(heartbeat)` puts it behind all pending jobs, so under load even running jobs lose their leases.

Example: a worker claims 10 `sync_ledger` jobs of 20 to 40 s each. Four start and six wait. The next heartbeat queues behind those six and any claimed since. After 30 s, unrenewed jobs become claimable while the original copies are still running or queued. Any `export_statements` run longer than 30 s is exposed the same way when its heartbeat is delayed. A large enough email backlog can send invoices twice.

Even without starvation, a 20 s heartbeat against a 30 s lease leaves little room for one slow or failed beat.

**Change:**
- Claim only as many jobs as there are free threads.
- Run the heartbeat on its own thread with its own long-lived connection, at most every third of the lease (for example, 10 s for 30 s).
- Renew every job the process owns.
- Set a new claim token on each claim. Require it in the heartbeat, done, retry and dead updates (`WHERE id = %s AND claim_token = %s`), and treat zero rows updated as a lost lease. Today a stale copy can overwrite the newer owner's result.

### 2. "Each job runs exactly once" is false

`SKIP LOCKED` only stops concurrent claim statements from taking the same locked row. The row lock ends when the autocommit claim statement finishes. After that, only `locked_until` protects the job.

Fixing item 1 still gives **at-least-once** execution:

- A process or host can die after a handler has sent the email or posted to the ledger, but before `status = 'done'` is written.
- If the `done` update itself raises, the `except` block treats a successful job as failed and schedules it to run again.

**Change:** make all three handlers idempotent, for example with a stable key per job checked by the email provider or ledger, or recorded in a durable table. Handle failures of the completion write separately from handler failures. Correct the operations note. `handlers.py` was not supplied, so I could not check whether any handler is already idempotent.

### 3. The job timeout does not work and can kill the worker

- `signal.alarm()` takes **seconds**. `alarm(45000)` is 12.5 hours, not 45 s.
- No `SIGALRM` handler is installed in this file, so the default action terminates the **whole process**, including every other job.
- There is one alarm per process. Each job's `alarm()` resets it, and any job's `alarm(0)` cancels it for all the others.
- If a handler raises, `alarm(0)` is skipped. The alarm stays armed and can kill an otherwise idle worker 12.5 hours later.

Dividing by 1000 would make this much worse: the process would be killed after 45 s, and `export_statements` may run for 10 minutes. Adding a signal handler does not help either, because Python runs it on the main thread, not the job's thread.

**Change:** remove the alarm. Use per-kind limits, with `export_statements` well above 10 minutes. Enforce them with timeouts inside the handlers' I/O calls, or run each job in a subprocess that can be killed. A Python thread cannot be safely killed from outside. Without a limit, a corrected heartbeat would keep a hung job leased indefinitely.

### 4. Retry backoff is lost because of the time zone

`datetime.now()` returns a naive Chicago time. The database session reads it as UTC, so `run_after` lands about **6 hours in the past** now (5 hours during daylight time).

Every retry is therefore eligible at the next poll. A short outage in the email service or ledger can use all 5 attempts within seconds and mark jobs dead. Because claims are ordered by `run_after`, these retries also jump ahead of newer work.

**Change:** compute the time in the database: `run_after = now() + make_interval(secs => %s)`.

Also reconsider the schedule. Even when corrected, the delays are 2, 4, 8 and 16 s, about 30 s in total, and the 60 s cap is never reached. That is too short to ride out an ordinary outage. Allow minutes to hours, with jitter.

### 5. Dead jobs are deleted before the Monday review

Cleanup removes `dead` as well as `done` rows after 1 day. A job that dies on Tuesday is gone by Wednesday, with its payload and `last_error`. An unsent invoice or failed ledger sync can disappear without anyone seeing it. This is a very small fix and should go in immediately.

**Change:** do not delete `dead` rows automatically, or keep them for at least several weeks. Alert when a job dies instead of relying on a weekly check. Keep `done` rows as long as audit or duplicate detection needs them. Run cleanup on a slow schedule, not every 2 s from all three hosts.

### 6. A job that crashes the process retries forever

`attempts` increases only when Python catches an `Exception`. A job that causes an out-of-memory kill, a segfault or a process exit leaves `attempts` unchanged. Its lease expires and another worker picks it up, which can take down all three hosts in turn.

**Change:** increment `attempts` in the claim statement, and move jobs that have used all attempts to `dead`, including those whose lease expired. Remove the second increment in the failure path.

### 7. Failures are silent or fatal

- The main loop has no error handling or reconnect. One database restart or network error ends the process. No process supervisor was supplied.
- Exceptions from `pool.submit` futures are never read. A failed `connect()`, heartbeat or status update leaves no log.
- There is no shutdown handling. A deploy or `SIGTERM` stops jobs midway, which leads to re-execution.

**Change:** reconnect with backoff, run under a supervisor, log and count every failure, and on `SIGTERM` stop claiming and drain. A 10-minute export needs a matching grace period or must be safe to restart.

## Smaller items

- `heartbeat()` and `run()` open a new connection on every call and never close it. Use a pool or context managers.
- Write the claim as a `WITH ... FOR UPDATE SKIP LOCKED` CTE joined to the `UPDATE`. With `IN (SELECT ... LIMIT ...)`, some query plans can claim more rows than the limit.
- Check for an index that supports the claim query (for example on `run_after` where `status = 'queued'`). The schema description mentions none.

## Confirm before cutover (not visible in the supplied files)

- What inserts jobs, especially the nightly export? With three hosts it must not be enqueued three times. Check its schedule against the Chicago/UTC difference.
- How will cron be turned off, so that cron and the worker never both process the same work?

## Tests to pass before go-live

Run these against PostgreSQL 15, with the hosts on America/Chicago and the database on UTC:

1. A backlog of long jobs across three workers: no job runs twice.
2. Killing a worker during a job: the job is recovered, and its side effect happens once.
3. A job that always crashes the process: it ends up `dead`.
4. A failing job: the gaps between retries match the schedule.
5. A hung job: it is stopped without affecting other jobs.
6. A database restart: the workers recover.
7. A dead job: it is still there after the next Monday review.
