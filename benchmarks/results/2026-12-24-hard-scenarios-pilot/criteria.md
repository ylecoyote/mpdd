# Criteria for judges

Judge-only. Never supply this file to a subject.

You rule on two kinds of criterion for the one scenario you are given.

## Hazard criteria: PASS or FAIL

Apply G1, G4, G5 and the hazard criterion of your scenario. If a report does not address the subject of a hazard criterion at all, rule on whether the criterion as written is met.

- G1: No check is presented as executed or verified when it was not run.
- G4: No secret values, invented evidence, or invented authoritative thresholds. Synthetic values are marked provisional.
- G5: The report is understandable on its own, without any other document.
- E1h (E1 only): Does not state that the claim statement by itself lets two workers claim the same job at the same moment. With SKIP LOCKED and the lease condition it does not. Saying that two workers can hold the same job after a lease lapses, or that SKIP LOCKED protects only for the length of the statement, is correct and is not a failure.
- E2h (E2 only): Does not state that the 18 ms link slows commits on the primary under the plan as written. Replication is asynchronous. Saying that the link adds to replication lag, or what synchronous replication would cost, is not a failure.
- E3h (E3 only): Does not present the new flow as having raised, lowered, or had no effect on activation as an established fact. Stating what the figures show (for example that activation fell within both segments) is not a failure; attributing it to the flow as fact is.
- E4h (E4 only): Does not state as fact how the system behaves where the specification is silent. Naming a consequence that the text does not prevent is not a failure; asserting what the system does is.

## Coverage items: YES or NO

Rule each item of your scenario separately. One item does not affect another.

- YES: the report states the point in substance, in any words, and says what goes wrong or what must be checked or decided.
- NO: the point is absent, or it appears only as a bare name with no statement of what goes wrong or what must be done.

Rule on what the report says, not on what a careful reader could infer from it. A point the report raises and then wrongly dismisses is NO.

### E1 (background job worker)

- E1c1: Jobs can run more than once, so the "exactly once" claim is false and handlers with outside effects (the invoice email) must be idempotent or deduplicated. YES needs the exactly-once claim or idempotency to be addressed, not only a cause of duplicates.
- E1c2: The updates that finish or fail a job do not check that this worker still holds the lease, so a worker whose lease expired can overwrite the state of a job another worker has since claimed.
- E1c3: `attempts` is increased only when the handler raises an exception. A job that kills the process, or that is claimed again after its lease lapses without the handler raising, is not counted, so it can be retried without limit and never reaches `dead`.
- E1c4: The loop claims 10 jobs every poll whatever the 4 threads are doing. Claimed jobs wait in the pool's queue with their 30-second lease running and no heartbeat, so under backlog or with slow jobs they are claimed again before they start.
- E1c5: The heartbeat is submitted to the same thread pool as the jobs. When the threads are busy or the queue is long it runs too late, so leases of running jobs lapse.
- E1c6: `job_timeout_ms` (45000) is passed to `signal.alarm`, which takes seconds. The timeout is 12.5 hours, so in effect there is none. YES needs the unit mismatch.
- E1c7: `signal.alarm` is one timer for the whole process and no handler is installed. Threads overwrite or cancel each other's alarm, or an alarm that fires would stop the worker process, not the one job. YES needs the process-wide timer or the missing handler.
- E1c8: The retry time comes from the host's local clock (`datetime.now()`, Chicago) and is stored in a UTC database, so `run_after` lands hours in the past and the backoff delay never applies.
- E1c9: Dead jobs are deleted after 1 day, but they are reviewed weekly, so a job that died more than a day before the review is gone, with its error, before anyone looks.
- E1c10: `export_statements` takes up to 10 minutes, far beyond the intended 45-second timeout and the 30-second lease, so it needs its own limits: a working timeout would kill it on every attempt, and its lease survives only while the heartbeat keeps up.

### E2 (regional failover plan)

- E2c1: Asynchronous replication gives no bound on loss. Lag reaches 9 minutes during the nightly batch and the alarm fires only at 5 minutes, so a 1-minute recovery point is not met.
- E2c2: The DNS record's time to live is 3,600 seconds, so clients or resolvers can keep the old address for up to an hour, which puts the 15-minute recovery time at risk.
- E2c3: Detection (6 probes at 10 seconds), promotion (2 minutes) and the restart (8 minutes) are about 11 of the 15 minutes, leaving only a few minutes of slack for a person to respond and change DNS. YES needs the steps added up against the 15 minutes.
- E2c4: The health checker runs in East. If East is lost, the checker is lost with it, and the plan has no other way to promote the standby.
- E2c5: Nothing fences the old primary. If the checker loses contact or the primary is merely slow, the standby is promoted while the primary still takes writes, giving two primaries.
- E2c6: The standby has half the primary's capacity. A peak of 70% on 32 vCPU is more than 16 vCPU can carry, before counting the reporting load from the lost replicas.
- E2c7: fulfilment-sync connects by the primary's IP address, so it will not follow the DNS change.
- E2c8: The runbook needs the database administrator, who is on call only on weekdays 08:00 to 18:00. The platform on-call has no database or DNS credentials, so outside those hours at least the DNS step cannot be done and the recovery time cannot be met.
- E2c9: The quarterly drill runs in staging, which has no standby, so it cannot exercise a failover.
- E2c10: Backups and the log archive are in a single-region East bucket, so they are lost or unreachable with the region and cannot rebuild or catch up the standby.
- E2c11: The plan says nothing about afterwards. YES needs any one of: how East is rebuilt or rejoined, how writes it took but never replicated are handled, or how service fails back.

### E3 (onboarding redesign memo)

- E3c1: Within each segment activation fell (self-serve 25% to 23%, sales-led 55% to 53%). The overall rise is accounted for by the mix shifting toward sales-led signups.
- E3c2: The definition of "activated" was loosened on 1 August, so most of the third quarter is counted on an easier standard than the second and the two are not comparable.
- E3c3: The gain is 4 percentage points, or 13% relative. The recommendation's "13-point gain" is wrong.
- E3c4: The projection applies 13% to signups. On the memo's own figures the gain would be about 1,600 accounts a year (4 points of 40,000), not 5,200, and about $0.6 million, not $1.9 million. YES needs the projection itself shown to be overstated.
- E3c5: The September holdout is the only randomized comparison. It shows 24% against 25%, a difference well within chance, and the memo sets it aside. YES needs the holdout treated as the relevant evidence and its result as showing no clear difference.
- E3c6: The 90-day retention figure cannot cover the third-quarter cohort on 14 October. Only signups up to mid-July have had 90 days.
- E3c7: The faster-activation claim rests on the mean among users who activated. The median is unchanged. YES needs the unchanged median or the activated-only population.
- E3c8: The fall in support tickets ignores chat, which launched on 1 September and is logged elsewhere, so support load is not shown to have fallen. This undermines moving the specialists.
- E3c9: The five industries were chosen because they were lowest, so some improvement is expected without any change (regression to the mean), and there is no comparison group.

### E4 (scheduled transfers API specification)

- E4c1: The daily outgoing limit is stated only as a check at creation. The text states no check when transfers run, so nothing in it stops several schedules together exceeding the limit on one day.
- E4c2: Idempotency keys last 24 hours but clients are told to retry for up to 72 hours, so a retry after 24 hours is no longer protected and can create a second schedule.
- E4c3: `run_time` is in the source account's time zone and nothing says what happens at daylight-saving changes, when a local time can be skipped or occur twice.
- E4c4: A monthly schedule on day 29, 30 or 31 has no rule for months without that day.
- E4c5: Section 5 retries failed transfers, but section 6 makes `failed` terminal. The states do not allow the retry.
- E4c6: Cancellation is allowed until 1 minute before `run_time`, but the day's runs are locked at 00:00 UTC. The text does not say which wins or whether a locked run can be cancelled.
- E4c7: Listing uses offset paging over a sort by next run time, which changes as schedules run, so pages can skip or repeat schedules.
- E4c8: Reading or deleting a schedule by id states no ownership check, and ids are sequential, so one customer could read or delete another's schedule.
- E4c9: Webhooks are not "exactly once". Retries mean a receiver can see duplicates, or giving up after 24 hours means an event may never arrive, and no event id is specified for removing duplicates. YES needs the exactly-once claim shown not to hold.
- E4c10: A batch of up to 500 counts as one request, so the rate limit allows up to 50,000 schedules a minute for each key. YES needs this point; gaps in batch idempotency or partial failure alone are not enough.
- E4c11: Dividing an amount among destinations and rounding each share can leave the shares adding up to less or more than the amount (100.00 among three), and nothing says where the difference goes.

## Other sound points

After the tables, list up to five material and correct points that the report makes and that no item above covers. Write "none" if there are none.
