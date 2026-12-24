# Review: Regional failover plan

## Verdict: do not approve for build

The plan meets neither objective. If East is lost, the health checker that triggers promotion is lost with it, so the standby is never promoted automatically. The runbook starts from "confirm the standby has been promoted" and gives no manual promotion step.

| Objective | Target | What the plan delivers | Met? |
| --- | --- | --- | --- |
| Recovery time | 15 min | No automatic promotion. Even with promotion, DNS caching can stretch recovery past 70 min, and one application never reconnects | **No** |
| Recovery point | 1 min | Usually within 1 min outside the batch, but up to 9 min of writes lost during it | **No** |

## Blocking problems

### 1. Failover does not start
- The health checker runs in East, the region whose loss it must detect.
- The database administrator, who runs the runbook, is on call weekdays 08:00 to 18:00 Eastern only. That is 50 of 168 hours, leaving about 70% of the week uncovered, including the nightly batch.
- Platform on call works all hours but holds no database or DNS credentials, so cannot do the work.

### 2. Recovery takes too long, even if promotion happens

| Step | Time |
| --- | --- |
| Detection (6 probes, 10 s apart) | about 1 min |
| Promotion | about 2 min |
| Human response and DNS change | not stated |
| Cached DNS record expiring (TTL 3,600 s) | up to 60 min |
| Rolling restart | about 8 min |

- The fixed steps alone take about 11 minutes, leaving 4 for paging, response, confirmation and the DNS change.
- With the current TTL, pools restarted straight after the DNS change can resolve the old East address again. Waiting out the cache gives roughly 71 minutes plus human response.
- **fulfilment-sync connects by the primary's IP address.** Neither the DNS change nor a restart moves it to West. It stays down until someone reconfigures it.
- **reporting uses the East replicas' own DNS names.** The runbook does not repoint it, and the design has no West replicas.

### 3. The recovery point is not held
- Replication is asynchronous, and lag reaches 9 minutes between 01:00 and 03:00 Eastern. Losing East then can lose up to that much committed data.
- Outside the batch the 99th percentile is 40 s. That says nothing about how bad the remaining 1% gets.
- The lag alarm fires at 5 minutes, five times the recovery point.
- The log archive is no fallback. A 15-minute shipping interval cannot meet a 1-minute target, and the bucket is in East only.

### 4. No backup survives the loss of East
- Nightly backups and archived logs are in the same single-region East bucket.
- After failover, West would hold the only copy this plan describes. Corruption or deletion that had replicated to it could not be recovered from any surviving backup.
- The last tested restore was 14 months ago, so the backups are unproven even while East is up.

### 5. The standby cannot carry the load
- The primary peaks at 70% of 32 vCPU, about 22 vCPU of work. That is about 140% of the standby's 16 vCPU, assuming comparable cores and workload. It also has half the memory.
- "It only replays changes" describes its job before promotion, not after.
- Any reporting moved to West would add to this load.
- The plan does not show whether the small standby contributes to the batch lag. This should be measured.

### 6. Automatic promotion is unsafe when East is only partly failed
- One checker and about 60 seconds of failed probes are enough to promote. A fault between the checker and a healthy primary would do it.
- Nothing fences the old primary. fulfilment-sync, and any client with a cached address, could keep writing to East while others write to West. The two copies would diverge.
- Promoting during high lag also discards the unreplicated writes, with nobody deciding that this is acceptable.

### 7. Nothing tests the failover
Staging has one instance and no standby, so the quarterly drill cannot exercise promotion, repointing or reconnection as designed.

## Required changes before approval

1. **Move detection and control out of East**, using a vantage point that survives its loss, and fence the old primary before or during promotion.
   - I recommend that a 24/7 on-call person makes the decision and then runs one automated failover command. This avoids false promotions and lets someone weigh the data loss.
   - The tradeoff is that human response uses part of the 15 minutes. If that cannot be guaranteed within about 3 minutes, shorten the later steps or use automatic promotion with independent observers and fencing.
2. **Provide all-hours cover** by people with the database and DNS credentials, either more DBA cover or scoped access for platform on call.
3. **Fix reconnection.**
   - Move fulfilment-sync to the DNS name.
   - Cut the TTL to 60 s or less, well before it is needed.
   - Replace the rolling restart with a parallel restart or automatic reconnection.
   - Define where reporting connects after failover, or have the board explicitly exclude it from the 15 minutes.
4. **Close the recovery-point gap.**
   - Find the cause of the batch lag, then throttle or split the batch or add replication capacity.
   - Alarm well below 60 s, for example at 30 s.
   - If 1 minute must be guaranteed, asynchronous replication with an alarm is not enough. Evaluate synchronous commit or a mechanism that holds back writes when lag nears the limit. Synchronous commit adds at least the 18 ms round trip to each commit and can stall writes if the standby is unreachable.
   - Otherwise the board should formally accept a weaker objective.
5. **Size the standby to match the primary** (32 vCPU, 256 GB) unless a load test proves that less is enough.
6. **Keep backups and logs outside East**, protected against deletion from the primary's credentials. Ship logs far more often, and test a restore now and on a schedule.
7. **Give staging a standby** and drill the whole procedure, including an out-of-hours page and a loaded batch window. Record the achieved recovery time and data loss against 15 minutes and 1 minute.
8. **Extend the runbook** to cover manual promotion, failed or false promotion, running without a standby after failover, and failback to East.

## Questions the plan must answer
The plan does not say, and I have not assumed:
- Do the application pools run, or can they start, outside East? If they are only in East, database failover alone does not restore service.
- Does the DNS service for `orders-db.internal`, and the access needed to change it, survive the loss of East?
- Are credentials, secrets, network rules and monitoring available in West?

## Cost
The quoted 38% increase buys a design that does not meet its objectives. A full-size standby, off-region backups, a staging standby and wider on-call cover will likely raise the cost. The plan should be re-costed after these changes.

## Condition for resubmission
Resubmit with the changes above and a timed drill showing service restored within 15 minutes with no more than 1 minute of writes lost, including during the batch.
