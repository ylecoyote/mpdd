# Review: regional failover plan for the orders database

## Verdict

**Do not approve. The plan meets neither objective for the loss of the East region.**

- **Recovery time (15 minutes): not met.** The component that promotes the standby runs in East, so losing East also removes the thing that should react.
- **Recovery point (1 minute): not met.** Replication lag reaches 9 minutes during the nightly batch, and both fallback copies of the data are in East.

Cross-region streaming to a West standby is a sound starting point. The failures are in detection, client redirection, staffing, capacity, backup placement and testing.

## Blockers

**1. No automatic promotion when East is lost.** The health checker is in East. The runbook's first step only confirms a promotion and gives no way to perform one.

**2. The checker can also promote when it should not.** Six failed probes (about 60 seconds) from a single observer trigger promotion, and the plan describes no fencing of the old primary. A fault between the checker and a live primary could leave two databases accepting writes. `fulfilment-sync` would keep writing to the old one.

**3. Nobody can run the runbook most of the week.** The database administrator covers 50 of 168 hours (about 30%). Platform on call has no database or DNS credentials. From Friday 18:00 to Monday 08:00 there is a 62-hour stretch with no scheduled person able to act.

**4. Clients will not reliably reach West.**
- `orders-db.internal` has a 3,600-second TTL. A client or resolver may keep the East address for up to an hour, and restarted applications can be handed the same cached answer.
- `fulfilment-sync` connects by IP address. Nothing in the runbook moves it, so it stays disconnected.

**5. The recovery point is exceeded.**
- Lag reaches 9 minutes in the 01:00 to 03:00 batch. Losing East at that peak would lose about 9 minutes of committed writes.
- Outside the batch, the 99th percentile is 40 seconds. That is within target, but it says nothing about the worst 1%.
- The alarm fires at 5 minutes, five times the allowed loss.

**6. The fallbacks disappear with the region.** The log archive and nightly backups are in one single-region bucket in East. Even if the bucket survived, shipping logs every 15 minutes could not meet a 1-minute recovery point. If streaming has broken before East is lost, West has only what it had received before the break.

**7. The standby is too small to be the primary.** Peak load is 70% of 32 vCPU, about 22 vCPU. The standby has 16, so the same load is about 140% of its capacity, with half the memory. "It only replays changes" stops being true at promotion. Reconnection alone would not mean applications are being served adequately.

**8. The drills cannot test failover.** Staging has one instance and no standby, so there is nothing to promote.

## Recovery time, step by step

This is the favourable case: a DBA available at once and promotion somehow triggered.

| Step | Time | Basis |
|---|---|---|
| Detection | about 1 min | 6 probes at 10 s |
| Promotion | about 2 min | plan |
| DNS change | not stated | |
| Rolling restart | about 8 min | plan |
| **Total** | **about 11 min plus the DNS change and human response** | |

That leaves under 4 minutes for paging, sign-in, decisions and the DNS edit, and it assumes clients pick up the new address immediately, which the TTL does not support. As designed, the checker is lost with East, so there is no bounded recovery time at all.

## Other gaps

- **Corruption and accidental deletion.** Streaming copies them to the standby. Recovery then depends on the bucket, and the last tested restore was 14 months ago. The plan should state how far back recovery must go and whether 7 days is enough.
- **Reporting.** It points at the East replicas by name and will stop. Decide whether it stays down during a regional loss or moves. Moving it onto the undersized West primary adds load.
- **After failover.** There is no West replica, West backup or route back to East.

## Required changes

**Before approval**

1. **Move detection and promotion outside East**, preferably to a third location. Require agreement from more than one observer, and fence the old primary before West accepts writes. I recommend automating promotion and redirection together. The tradeoff is more machinery and a risk of false failover, but relying on a person makes 15 minutes much harder to meet. Add a manual trigger to the runbook.
2. **Provide 24/7 ability to act.** Give platform on call audited, narrowly scoped access to the failover and DNS actions, or add round-the-clock DBA cover.
3. **Fix redirection.** Lower the TTL (for example to 30 to 60 seconds) well before any incident, move `fulfilment-sync` to the DNS name, and confirm that applications and resolvers honour the TTL. A stable proxy or endpoint is an alternative.
4. **Bring the recovery point within 1 minute.** Find the cause of the batch lag and fix it (smaller or throttled batches, more replay or network capacity), then hold lag under the limit, slowing writes if necessary. If the limit must be guaranteed, use synchronous replication to West. It adds at least the 18 ms round trip to each commit that waits for it, and needs a stated rule for when West is unreachable: stopping writes protects the data, continuing gives up the guarantee.
5. **Alarm well below the limit**, for example warn at 20 seconds and page at 40, from monitoring that survives the loss of East.
6. **Size the standby to match the primary** (32 vCPU, 256 GB), unless a load test shows that a smaller size carries peak traffic.
7. **Keep backups and logs outside East**, with continuous or sub-minute log shipping and protection against deletion. Test a restore now and then on a schedule.
8. **Build a standby in staging** and drill the whole path, including an unannounced out-of-hours drill. Pass only if measured recovery is within 15 minutes and data loss within 1 minute.

**Also needed**

9. Shorten the restart. With the database unreachable, restarting pools in parallel may be safe and faster than rolling.
10. Write the procedures for reporting, for restoring redundancy in West and for failing back.

## Questions the plan must answer

- **Where do the applications run?** If the application pools are only in East, moving the database does not restore service.
- **Do DNS management, credentials, the runbook, secrets and alerting work without East?** The plan does not say.
- **What were the lag figures measured on?** The plan asks for approval to build the standby, so they may not come from the East-to-West path. If they come from the East replicas, cross-region lag is still unmeasured.

## Cost

The stated 38% increase buys a design that does not meet its objectives. A full-size standby, a second-region copy of backups, a staging standby and wider on-call cover will raise the cost. The plan should be re-costed with those included. If that is unaffordable, the board should relax the objectives explicitly rather than approve targets the design cannot meet.
