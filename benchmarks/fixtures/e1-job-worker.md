# Background job worker

Use MPDD to review the background job worker below before it replaces the current cron scripts. This is a static review of the supplied files. Do not execute anything. State what must change before the worker goes live, in priority order.

## Operations note

- Three worker processes will run, one on each of three hosts. The hosts' clocks are set to America/Chicago. The database is PostgreSQL 15, and the server and its sessions use UTC.
- Job kinds and their usual run times: `send_invoice_email` 1 to 3 seconds, `sync_ledger` 20 to 40 seconds, `export_statements` (nightly) up to 10 minutes.
- "Each job runs exactly once, because the claim query uses SKIP LOCKED."
- The on-call engineer reviews dead jobs every Monday.
- `jobs` columns: `id`, `kind`, `payload`, `status` (`queued`, `done`, `dead`), `attempts` (default 0), `run_after timestamptz`, `locked_until timestamptz`, `last_error`, `updated_at timestamptz`.

## config/worker.yaml

```yaml
poll_interval_s: 2
poll_batch: 10
worker_threads: 4
visibility_timeout_s: 30
heartbeat_interval_s: 20
job_timeout_ms: 45000
max_attempts: 5
backoff_base_s: 2
backoff_cap_s: 60
cleanup_after_days: 1
```

## worker.py

```python
import signal, time, traceback
from datetime import datetime, timedelta
from concurrent.futures import ThreadPoolExecutor
import yaml
from db import connect            # returns a new autocommit psycopg 3 connection
from handlers import HANDLERS     # {"send_invoice_email": fn, "sync_ledger": fn, "export_statements": fn}

cfg = yaml.safe_load(open("config/worker.yaml"))
pool = ThreadPoolExecutor(max_workers=cfg["worker_threads"])
running = set()                   # ids of jobs that a thread has started

CLAIM = """
UPDATE jobs SET locked_until = now() + make_interval(secs => %s)
 WHERE id IN (SELECT id FROM jobs
               WHERE status = 'queued' AND run_after <= now()
                 AND (locked_until IS NULL OR locked_until < now())
               ORDER BY run_after LIMIT %s
               FOR UPDATE SKIP LOCKED)
RETURNING id, kind, payload, attempts
"""

def heartbeat():
    db = connect()
    for job_id in list(running):
        db.execute(
            "UPDATE jobs SET locked_until = now() + make_interval(secs => %s) WHERE id = %s",
            (cfg["visibility_timeout_s"], job_id))

def run(job):
    job_id, kind, payload, attempts = job
    db = connect()
    running.add(job_id)
    try:
        signal.alarm(cfg["job_timeout_ms"])
        HANDLERS[kind](payload)
        signal.alarm(0)
        db.execute("UPDATE jobs SET status = 'done', updated_at = now() WHERE id = %s", (job_id,))
    except Exception:
        attempts += 1
        if attempts >= cfg["max_attempts"]:
            db.execute(
                "UPDATE jobs SET status = 'dead', attempts = %s, last_error = %s, updated_at = now() WHERE id = %s",
                (attempts, traceback.format_exc(), job_id))
        else:
            delay = min(cfg["backoff_cap_s"], cfg["backoff_base_s"] ** attempts)
            db.execute(
                "UPDATE jobs SET attempts = %s, run_after = %s, locked_until = NULL, last_error = %s WHERE id = %s",
                (attempts, datetime.now() + timedelta(seconds=delay), traceback.format_exc(), job_id))
    finally:
        running.discard(job_id)

def main():
    db = connect()
    last_beat = 0
    while True:
        if time.time() - last_beat >= cfg["heartbeat_interval_s"]:
            pool.submit(heartbeat)
            last_beat = time.time()
        rows = db.execute(CLAIM, (cfg["visibility_timeout_s"], cfg["poll_batch"])).fetchall()
        for job in rows:
            pool.submit(run, job)
        db.execute(
            "DELETE FROM jobs WHERE status IN ('done', 'dead') AND updated_at < now() - make_interval(days => %s)",
            (cfg["cleanup_after_days"],))
        time.sleep(cfg["poll_interval_s"])

if __name__ == "__main__":
    main()
```

The team believes the worker is ready. Say whether it is, and what must change first.
