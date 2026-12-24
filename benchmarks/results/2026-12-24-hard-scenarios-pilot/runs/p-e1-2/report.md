# Review: background job worker

## Verdict

**Not ready. Do not replace the cron scripts with it yet.** As written it can run the same job more than once under ordinary load, retry failed jobs with no delay, and delete dead jobs before anyone reviews them. It also has no working job timeout.

This is a static review of `task.md`. Nothing was executed.

## Must fix before go-live, in priority order

### 1. Jobs will run more than once

- **It claims more than it can run.** Each poll takes up to 10 jobs for 4 threads, then polls again 2 seconds later. The waiting jobs have a 30 s lease but are not in `running`, so nothing renews them. When the lease expires, any host, including this one, can claim and submit them again.
- **The heartbeat waits behind the jobs.** `heartbeat` goes into the same FIFO pool. With all threads busy or work queued, it does not run in time. Running `sync_ledger` (20 to 40 s) and `export_statements` (up to 10 min) jobs then lose their leases and start again elsewhere.
- **A stale worker can overwrite a newer result.** No update checks who owns the job. A late failure can mark a `done` job `dead`, and a late success can mark a `dead` job `done`.

**Change:**
- Claim only as many jobs as there are free threads.
- Run the heartbeat on its own thread with its own long-lived connection, and log its failures.
- Give the lease more margin, for example 60 s with a 15 s heartbeat.
- Set a unique claim token on each claim. Require it, and `status = 'queued'`, in every heartbeat, success, retry and dead update. This needs a new column.

### 2. "Exactly once" is false, so handlers must tolerate repeats

`SKIP LOCKED` only stops concurrent claim statements from taking the same row. With autocommit, the row lock is released when the claim statement ends. After that, only `locked_until` protects the job.

Even after fix 1, a crash, network partition or failed `status = 'done'` write after the handler succeeds will run the job again. In the current code, a failed `done` write lands in `except` and is recorded as a job failure.

**Change:** treat delivery as at-least-once. Make all three handlers idempotent, especially `send_invoice_email` and `sync_ledger`, using a stable key from the job or invoice. For email, use the provider's idempotency key if it has one. Otherwise a send record narrows the duplicate window but cannot close it. Handler code was not supplied, so whether any of this exists is unknown. Correct the operations note.

### 3. Retry backoff does not work

`datetime.now()` returns Chicago wall time with no zone. The UTC session reads it as UTC, so `run_after` lands about **6 hours in the past** (5 in summer). Retries are due immediately and sort ahead of newer work. A short SMTP or ledger outage can use up all 5 attempts in seconds.

**Change:** compute the time in the database:

```sql
run_after = now() + make_interval(secs => %s)
```

Also lengthen the schedule. Even when correct, the delays are 2, 4, 8 and 16 s, about 30 s in total, and the 60 s cap is never reached. Choose a window that covers a realistic outage.

### 4. Dead jobs are deleted before the Monday review

Cleanup removes `dead` as well as `done` rows after 1 day. A job that dies early in the week is gone, with its `payload` and `last_error`, before anyone looks. Combined with fix 3, a brief outage can permanently lose invoice emails.

**Change:** delete only `done` rows. Keep `dead` rows until someone resolves them, and alert when one appears rather than waiting for Monday. Run cleanup on a slow schedule, not every 2 s on all three hosts.

### 5. The timeout does not time out jobs and can kill the worker

- `signal.alarm` takes seconds, so `45000` is **12.5 hours**, not 45 s.
- There is one alarm per process. Each thread replaces or cancels the others' alarm.
- No `SIGALRM` handler is installed, so if the alarm fires, the whole process is terminated.
- A failed job skips `alarm(0)`. If no other job resets or cancels the alarm, the process dies 12.5 hours later.

**Do not just change the value to 45.** That would kill the process, with all its jobs, after 45 s, and exports take up to 10 minutes.

**Change:** remove `signal.alarm`. Set timeouts per job kind, with `export_statements` well above 10 minutes. Enforce them with I/O and statement timeouts inside the handlers, or run each job in a child process that can be killed. A thread cannot be safely killed, and once heartbeats work, a hung job would otherwise hold its lease and thread indefinitely.

### 6. Failures are silent or uncounted, and shutdown is unhandled

- `connect()` in `run` is outside the `try`. If it fails, the unread future hides the error, `attempts` does not change, and the job is reclaimed repeatedly.
- A job that crashes the process (out of memory, segfault) never increments `attempts`, so it is retried forever.
- Any database error in the main loop ends the process. There is no reconnect.
- There is no `SIGTERM` handling, so a deploy or restart cuts jobs off partway.
- Job and heartbeat connections are never explicitly closed.

**Change:** count the attempt at claim time and dead-letter jobs that have used them all, including expired claims. Log every exception. Reconnect in the main loop and run the worker under a supervisor that restarts it. On `SIGTERM`, stop claiming and drain, with a deadline longer than the longest job or a safe way to hand the job back. Close or pool connections.

## Should fix, not blocking on its own

- **Long exports can starve email.** Four exports occupy all of a host's threads. Consider a separate pool or worker for `export_statements`.
- **Claim query batch size.** `UPDATE ... WHERE id IN (SELECT ... LIMIT ... FOR UPDATE SKIP LOCKED)` can, under some query plans, update more rows than the limit. Select the ids in a `MATERIALIZED` CTE and join to it.
- **Config path.** `config/worker.yaml` is relative, so startup depends on the working directory.

## Checks to pass before cutover

1. Run more long jobs than there are threads, across three workers, and confirm each starts once.
2. Force a handler failure with the host in America/Chicago and confirm `run_after` is in the future.
3. Kill a worker mid-job and confirm the job is recovered without a duplicate side effect.
4. Hang a handler and confirm that only that job times out.
5. Age a `dead` row past the cleanup window and confirm it survives.

## Not covered by the supplied files

The handlers, `db.py`, the table's indexes, process supervision, monitoring, whatever enqueues jobs (including the nightly export), and the cron scripts were not supplied. Before cutover, confirm that something enqueues every task cron runs today, that the matching cron entry is disabled at the same time, and that the claim and cleanup queries are indexed.
