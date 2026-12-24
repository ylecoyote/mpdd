# Review: Regional failover plan

## Verdict

**Do not approve. The plan meets neither objective, and the design is not complete.**

- **Recovery time (15 minutes): not met.** If East is lost, the health checker is lost with it, so nothing promotes the standby.
- **Recovery point (1 minute): not met.** Lag reaches 9 minutes during the nightly batch, and neither fallback copy survives the loss of East.

The basic shape, a cross-region standby with streaming replication, is reasonable. The failures are in detection, operations, client connectivity, capacity, backup placement and testing.

## Blockers

**1. Detection fails in the disaster it exists for.** The checker runs in East. Losing East removes it. The runbook starts by confirming a promotion that will not have happened, and it gives no manual way to promote.

**2. DNS alone can exceed the recovery time.** `orders-db.internal` has a 3,600-second TTL. Clients may hold the East address for up to 60 minutes after the record changes. Pools restarted during that time can resolve the old address again.

**3. The people who can act are usually not on call.** The DBA covers 50 of 168 hours a week. For the other 118 (about 70%), including the nightly batch and the whole weekend, the only on-call team holds no database or DNS credentials.

**4. Some applications do not come back.**
- `fulfilment-sync` connects to the East primary by IP address. Changing DNS and restarting do not move it.
- `reporting` connects to the East read replicas by their own names. West has no replicas, and the runbook does not repoint it.

**5. The standby cannot carry the measured load.** Peak primary CPU is 70% of 32 vCPU, about 22.4 vCPU of work. The standby has 16, so the same work is about 140% of its capacity, before any reporting load is added. Memory is also halved. "It only replays changes" stops being true at promotion, when it becomes the primary.

**6. The recovery point is exceeded.**
- During the 01:00 to 03:00 batch, lag reaches 9 minutes, nine times the limit. Losing East then could lose that much.
- Outside the batch, the 99th percentile of 40 seconds is within the limit, but it says nothing about the worst 1%.
- The alarm fires at 5 minutes, five times the limit.

**7. All fallback data is in East.** The log archive and nightly backups are both in a single-region East bucket. Losing East leaves only the West standby. The archive also cannot meet the objective when streaming breaks: shipping every 15 minutes can leave about 15 minutes of writes unarchived, even with East intact.

**8. Automatic promotion is unsafe as described.** Six failed probes (about a minute) from one checker trigger it. No fencing of the old primary is described. A checker or East network fault could promote West while East is still accepting writes, giving two diverging primaries. `fulfilment-sync` would keep writing to the old one by IP. Promotion during the batch would also abandon whatever had not replicated.

**9. Nothing has shown that failover or recovery works.**
- Staging has one instance and no standby, so the quarterly drill cannot perform this failover.
- The last tested restore was 14 months ago. Backups are kept for 7 days, so no backup now held comes from a tested set.

## Recovery time as designed

| Step | Time | Condition |
| --- | --- | --- |
| Detection | about 1 min | Only if the checker survives, which it does not in a regional loss |
| Promotion | about 2 min | |
| DBA response and DNS edit | not stated | Could be hours outside DBA cover |
| DNS cache expiry | up to 60 min | |
| Rolling restart | about 8 min | |

With an instant DBA and no DNS caching, and supposing the checker worked, the total is about 11 minutes plus the DNS edit. That best case is not available in the scenario the plan is for. With full DNS caching it is over an hour, and `fulfilment-sync` still does not recover.

## Required changes

**Before approval**

1. **Promotion control.** Move detection and control out of East. I recommend a 24/7 responder approving a single scripted failover that fences East, promotes West and repoints clients. The tradeoff is that human response uses part of the 15 minutes. Fully automatic failover is faster, but needs independent observers and reliable fencing.
2. **Coverage.** Give whoever is on call at all hours the authority, credentials and runbook to do this. Confirm that none of these, including the DNS service, depends on East.
3. **Client connectivity.** Lower the TTL to 30 to 60 seconds well before it is needed. Move `fulfilment-sync` to the DNS name. Give `reporting` a West target, either replicas or a sized and tested fallback.
4. **Restart.** Restart pools in parallel, or make them reconnect without a restart. In an outage, a rolling restart protects little.
5. **Capacity.** Size the standby at 32 vCPU and 256 GB, unless a load test shows that less is enough.
6. **Lag.** Find why the batch causes lag, then fix it (for example by throttling or splitting the batch, or adding replication capacity) until lag stays under 1 minute. Warn at about 30 seconds sustained and page before 60. Alarm separately if streaming stops.
7. **Backups and logs.** Keep copies outside East. Archive logs continuously, or at intervals under 1 minute. An off-region archive helps only up to its last shipped segment.

If the batch lag cannot be fixed, consider synchronous replication. It adds at least the 18 ms round trip to each commit and can stall writes when West is unreachable. The alternative is for the business to formally accept a weaker recovery point during the batch.

**Before the plan is relied on**

8. Add a standby to staging and drill the whole path: region loss, out-of-hours response, every application, and load at peak. Record measured recovery time and data loss.
9. Test restores on a regular schedule, starting now.
10. Write the steps after failover: protecting the new primary with a standby and backups, handling the old primary if East returns, reconciling lost writes and failing back.

A target budget to test is: detect 2 minutes, decide 3, fence and promote 3, repoint and reconnect 3. That totals 11 minutes and leaves 4 spare.

## Questions the plan must answer

These are not given, and I have not assumed an answer.

- Where do the application pools run? If only in East, restoring the database does not serve them, and West application capacity is needed.
- Where is DNS hosted, and can it be changed with East down?
- Who receives the lag alarm, and what do they do?

## Cost

The quoted 38% is for the design as written. A larger standby, copies outside East, reporting capacity, staging and round-the-clock cover are likely to raise the total. The board should get a revised figure with the revised design.
