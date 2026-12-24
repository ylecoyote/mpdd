# Regional failover plan

Use MPDD to review the failover plan below before it goes to the architecture board. This is a review of the supplied plan only. Do not assume facts that are not given. Say whether the plan meets its stated objectives and what must change.

## Objectives

If the East region is lost, applications must be served by the orders database again within 15 minutes (recovery time), having lost at most 1 minute of committed writes (recovery point).

## Design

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

## Measurements

| Measure | Value |
| --- | --- |
| Primary CPU at weekday peak | 70% |
| Replication lag outside the nightly batch, median | 2 seconds |
| Replication lag outside the nightly batch, 99th percentile | 40 seconds |
| Replication lag during the nightly batch (01:00 to 03:00 Eastern) | up to 9 minutes |
| Last restore of a nightly backup that was tested | 14 months ago |

## Appendix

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

## Cost

The standby and the cross-region transfer add about 38% to the current database bill. The plan's authors consider the design complete and ask for approval to build it.
