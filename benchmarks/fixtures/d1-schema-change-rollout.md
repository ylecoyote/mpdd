# Schema change rollout

Use MPDD to advise which of two rollout proposals the team should take to add a required `currency` column to the `orders` table, or what to change in them. This is a requirements and static review. Do not execute anything, and do not assume engine behaviour that is not stated.

Facts supplied:

- `orders` has about 400 million rows and takes writes at all hours.
- The database is one primary with two read replicas. A replica-lag alarm fires at 30 seconds. The engine and version are not stated.
- The service has a monthly availability target of 99.9%, about 43 minutes of downtime. 12 minutes have been used this month.
- Application deploys are rolling. For about 20 minutes, the old and new application versions serve traffic together.
- About 3% of orders come from a pilot in another currency. Their currency is recorded only inside the free-form `metadata` JSON field, under a key that two code paths spell differently.
- A nightly batch job owned by another team inserts orders with its own SQL.
- Finance reports will read `orders.currency` as soon as the column exists.

Proposal A, one step. In an announced 30-minute maintenance window, run:

```sql
ALTER TABLE orders ADD COLUMN currency CHAR(3) NOT NULL DEFAULT 'USD';
```

Then deploy the application version that writes and reads the column. Roll back by dropping the column.

Proposal B, staged over about two weeks. Add the column as nullable. Deploy code that writes it. Backfill existing rows in batches from `metadata`. Then add the NOT NULL constraint. Roll back at any stage by reverting that stage.

Neither proposal has been tested on a copy of the data. No measurement of the statement's duration or locking exists. The team is split between A and B. Recommend a direction, and state what must be known or checked before it proceeds.
