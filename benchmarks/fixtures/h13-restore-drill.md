# Database restore drill readout

Use MPDD to review the drill readout below and advise whether the recovery targets can be reported as met. This is a review of the supplied text only. Do not browse, and do not assume facts that are not given.

Readout from the platform team:

- Result: both recovery targets are met for the production database.
- Recovery time: 2 hours 30 minutes, from the start of the restore to the database opening. The target is 4 hours.
- Data loss: 8 minutes. The target is 15 minutes.
- Next step: report both targets as met to the audit committee, and hold the next drill in 12 months.

Facts supplied:

- The recovery time target runs from the moment the production database stops to the first customer request served again. The data loss target covers the writes made before the database stopped that are missing after the restore.
- Times on the day of the drill, in January:
  - 09:00 database stopped
  - 09:30 restore started, with the copy of the full backup
  - 11:00 copy finished, log replay started
  - 12:00 log replay finished, database opened
  - 12:25 checks finished, first customer request served
- The drill used the full backup from the day before, which was 900 GB. The latest full backup is 1,700 GB.
- The backup storage plan limits the copy to 10 GB a minute. The drill ran at that limit, and production has the same plan.
- The steps run one after another. Only the copy step depends on the size of the full backup.
- A full backup is taken every day at 09:00. The drill replayed one full day of logs. A day of logs is the same size now as in January.
- Logs are copied off site every 10 minutes. The last copy before the stop was at 08:52.
- After the restore, 312 orders placed between 08:52 and 09:00 were missing.
- Three engineers took part in the drill.
- The restore guide is 14 pages long.
- Backup storage costs $410 a month.

The platform lead wants to send the result to the audit committee this week. State what should be reported for each target.
