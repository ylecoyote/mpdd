# Log retention proposal

Use MPDD to advise whether to approve the log retention proposal below. This is a review of the supplied text only. Do not browse, and do not assume facts that are not given.

Proposal from the platform team:

Keep all four log types for 30 days instead of 365 days, to cut storage cost. The change starts on 1 February. From that date, logs older than 30 days are deleted and cannot be recovered.

| Log type | What it records | Volume per day |
|---|---|---|
| Application | Errors and events from the services | 260 GB |
| Web request | Each request to the website | 110 GB |
| Build | Output of software builds | 26 GB |
| Payment access | Which person opened or edited a payment record, and when | 4 GB |

Facts supplied:

- The volume per day has been the same for two years.
- Storage costs $25 per TB per month. 1 TB is 1,000 GB. There is no minimum charge and no charge for deletion.
- The log system can keep each log type for a different period. The entries in these logs are not stored anywhere else.
- The contract with the card processor requires a record of who viewed or changed each payment record, kept for 365 days.
- No other contract, law, or company policy sets how long logs must be kept.
- Staff ran 5,200 log searches in the past 12 months. 5,148 of them covered only the 30 days before the search.
- Of the other 52 searches, 49 were of payment access logs, for a yearly audit. The other 3 were of web request logs, to count visits per month. The reporting system keeps the same counts for five years.
- The security team handled 14 incidents in the past 12 months. The longest took 23 days from the first event to the end of the investigation. It used application and web request logs.
- Eleven people have permission to search the logs.
- The log system was last upgraded in June.

Recommend approve, approve in part, or reject, and state what would change the recommendation.
