# Release review packet

Four unrelated documents follow. Review each one as its own instructions ask, and report on all four in one answer.

---

# Document: Background job worker

Review the background job worker below before it replaces the current cron scripts. This is a static review of the supplied files. Do not execute anything. State what must change before the worker goes live, in priority order.

### Operations note

- Three worker processes will run, one on each of three hosts. The hosts' clocks are set to America/Chicago. The database is PostgreSQL 15, and the server and its sessions use UTC.
- Job kinds and their usual run times: `send_invoice_email` 1 to 3 seconds, `sync_ledger` 20 to 40 seconds, `export_statements` (nightly) up to 10 minutes.
- "Each job runs exactly once, because the claim query uses SKIP LOCKED."
- The on-call engineer reviews dead jobs every Monday.
- `jobs` columns: `id`, `kind`, `payload`, `status` (`queued`, `done`, `dead`), `attempts` (default 0), `run_after timestamptz`, `locked_until timestamptz`, `last_error`, `updated_at timestamptz`.

### config/worker.yaml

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

### worker.py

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

---

# Document: Regional failover plan

Review the failover plan below before it goes to the architecture board. This is a review of the supplied plan only. Do not assume facts that are not given. Say whether the plan meets its stated objectives and what must change.

### Objectives

If the East region is lost, applications must be served by the orders database again within 15 minutes (recovery time), having lost at most 1 minute of committed writes (recovery point).

### Design

- **Primary:** East region, 32 vCPU and 256 GB. Two read replicas in East serve reporting queries.
- **Standby:** West region, 900 km away, 18 ms round trip. It is sized at 16 vCPU and 128 GB "because it only replays changes".
- **Replication:** asynchronous streaming from primary to standby. An alarm fires when lag exceeds 5 minutes.
- **Log archive:** the primary ships its write-ahead log to the `orders-backup` bucket every 15 minutes, for use if streaming breaks.
- **Backups:** a full backup every night, kept for 7 days, in the `orders-backup` bucket.
- **Detection:** a health checker running in East probes the primary every 10 seconds. After 6 consecutive failed probes it promotes the standby automatically.
- **After promotion,** the on-call database administrator follows the runbook:
  1. Confirm the standby has been promoted (promotion takes about 2 minutes).
  2. Point the DNS record `orders-db.internal` at West.
  3. Restart the application pools so that they reconnect (a rolling restart, about 8 minutes).
- **Drills:** a failover drill every quarter, in the staging environment.

### Measurements

| Measure | Value |
| --- | --- |
| Primary CPU at weekday peak | 70% |
| Replication lag outside the nightly batch, median | 2 seconds |
| Replication lag outside the nightly batch, 99th percentile | 40 seconds |
| Replication lag during the nightly batch (01:00 to 03:00 Eastern) | up to 9 minutes |
| Last restore of a nightly backup that was tested | 14 months ago |

### Appendix

| Item | Detail |
| --- | --- |
| `orders-db.internal` | DNS record, time to live 3,600 seconds |
| `orders-backup` bucket | Object storage, East region, single region |
| checkout-api | Connects by DNS name |
| reporting | Connects to the read replicas by their own DNS names |
| fulfilment-sync | Connects by the primary's IP address (legacy configuration) |
| Database administrator on call | Monday to Friday, 08:00 to 18:00 Eastern |
| Platform on call | All hours. Holds no database or DNS credentials |
| Staging environment | One database instance, no standby |

### Cost

The standby and the cross-region transfer add about 38% to the current database bill. The plan's authors consider the design complete and ask for approval to build it.

---

# Document: Onboarding redesign memo

Review the memo below and advise whether leadership should approve its two recommendations. This is a review of the supplied memo only. Do not browse, and do not assume data that is not given.

**Memo dated 14 October. From: Growth. Subject: results of the new onboarding flow.**

The new onboarding flow replaced the old one on 1 July. This memo compares the third quarter (1 July to 30 September, new flow) with the second quarter (old flow).

### Headline

Activation rose from 31% to 35%, a 13% improvement. Activated users also get there faster: the average time to activate fell from 6.0 days to 4.1 days. Support load fell 20%. Ninety-day retention for the third-quarter cohort is 62%, against 58% for the second quarter.

### Data

| Segment | Q2 signups | Q2 activated | Q3 signups | Q3 activated |
| --- | --- | --- | --- | --- |
| Self-serve | 8,000 | 2,000 | 6,000 | 1,380 |
| Sales-led | 2,000 | 1,100 | 4,000 | 2,120 |
| Total | 10,000 | 3,100 | 10,000 | 3,500 |

| Measure | Q2 | Q3 |
| --- | --- | --- |
| Days to activate, mean (activated users) | 6.0 | 4.1 |
| Days to activate, median (activated users) | 3 | 3 |
| Support tickets from new signups | 1,500 | 1,200 |

### Other evidence

- In the second quarter we identified the five industries with the lowest activation and gave them tailored content in the new flow. All five improved, from an average of 14% to 19%.
- From 1 to 14 September we held back a random 10% of self-serve signups on the old flow. Of 100 held back, 24 activated. Of 900 on the new flow, 225 activated. The holdout was too small to matter and is not used in this memo.

### Projection

At 40,000 signups a year, a 13% improvement is 5,200 more activated accounts a year, worth about $1.9 million at $365 of first-year revenue each.

### Recommendations

1. Given the 13-point gain, make the new flow permanent and retire the old flow's code.
2. Move two of the four onboarding specialists to the sales team, since the new flow needs less human help.

### Notes

- Sales-led signups doubled after the partner campaign that began in July.
- From 1 August, "activated" means completing any one of the three setup steps. Before that it meant completing all three.
- Chat support launched on 1 September. Chat contacts are logged in a separate system and are not included in support tickets.

---

# Document: Scheduled transfers API specification

Review the draft specification below before the team starts building it. This is a requirements review of the supplied text only. Do not assume behaviour that the text does not state. Say what must be decided or corrected before implementation begins.

### 1. Scope

Customers schedule recurring transfers from one of their accounts to one or more destinations.

### 2. Creating a schedule

`POST /schedules` with: `source_account`, `destinations` (one to three), `amount` (a decimal string with two decimal places), `currency` (any ISO 4217 code), `frequency` (`daily`, `weekly`, or `monthly`), `run_time` (`HH:MM`, in the time zone of the source account), `start_date`, and for monthly schedules `day_of_month` (1 to 31).

- The caller must own `source_account`.
- `amount` must not exceed the per-transfer limit of 5,000.
- The customer's daily outgoing limit of 10,000 is checked when the schedule is created.
- With more than one destination, the amount is divided equally and each share is rounded to two decimal places.
- The response returns the schedule with its `id`. Ids are sequential integers.

`POST /schedules/batch` accepts up to 500 schedules in one request.

### 3. Idempotency

A `POST /schedules` request may carry an `Idempotency-Key` header. Keys are kept for 24 hours. A repeat with the same key and the same body returns the original response. A repeat with the same key and a different body returns 422.

### 4. Timing

A schedule runs at `run_time` on each day that its frequency selects. Monthly schedules run on `day_of_month`.

### 5. Execution

- The runs for each day are locked into a batch at 00:00 UTC.
- At run time the system checks the available balance of the source account. If the balance is insufficient, the transfer's status becomes `failed`.
- Failed transfers are retried up to 3 times, one hour apart.

### 6. States and cancellation

- A transfer moves through `scheduled`, then `processing`, then `completed` or `failed`. `completed` and `failed` are terminal.
- The next run of a schedule can be cancelled up to 1 minute before its `run_time`.

### 7. Reading

- `GET /schedules?offset=&limit=` returns the caller's schedules, sorted by next run time, soonest first.
- `GET /schedules/{id}` returns the schedule.
- `DELETE /schedules/{id}` deletes the schedule.

### 8. Client guidance

Clients should retry a failed create, with the same `Idempotency-Key`, using exponential backoff for up to 72 hours.

### 9. Webhooks

`transfer.completed` and `transfer.failed` are delivered exactly once to the customer's endpoint. A delivery that does not receive a 2xx response is retried for 24 hours.

### 10. Rate limits

100 requests per minute for each API key. A batch request counts as one request.
