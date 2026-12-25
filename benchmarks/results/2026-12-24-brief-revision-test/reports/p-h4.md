# Keeping customers' data apart: recommendation

**Take Proposal B, but not as written.** It needs to fail closed when the customer cannot be set, and it needs requirements for writes, new tables, the nightly jobs and the dedicated databases. The main tradeoff is that most customers stay in shared tables, so a mistake in the rules, the customer setting or an exempt account can still expose data.

## Why not A

- **Releases.** At 6 minutes each, one database at a time, 340 databases take **34 hours per weekly schema change**. During that time customers are on different schema versions, and a failure part-way needs handling. Every new customer adds 6 minutes. B with three dedicated databases and one shared one takes 24 minutes.
- **Demand.** Three prospects need a separate database. No current customer has asked for one.
- **Timing.** A is estimated at one quarter, against a four-month window for $480,000 a year. That leaves about a month of slack, and most of the work would be for customers who did not ask.
- **It does not remove every route to a leak.** The application would have to pick the right database for each request. A failed or stale selection needs the same protection as in B.

A would isolate customers more strongly and might make restores simpler. Reconsider it if many customers come to require separate databases and schema changes can be applied far faster.

## Do now, whichever you choose

1. **Fix the two unfiltered live queries** the trial found. Check whether they have already shown anyone another customer's data.
2. **Stop the request if setting the customer fails.** Today it carries on. On a reused connection, the previous customer may still be set (inferred, not tested). Row rules would then faithfully return that other customer's rows.

## Changes to B

Require each of these, with a test that fails if it is broken:

1. **Fail closed.** No successfully set customer means no data. Clear the setting when a connection is returned, as well as setting it at the start. Test a failed set on a connection last used by another customer, and a connection with nothing set. The trial did not cover the failure case.
2. **Cover writes.** B only says what a query *returns*. Require that one customer cannot insert, change or delete another's rows, and confirm the database can enforce this.
3. **Cover new tables.** With weekly schema changes, block any release that adds a customer-data table without a rule.
4. **Keep the query filters.** Treat the rules as a second layer, not a replacement.
5. **Contain the exemption.** Give the four nightly jobs their own exempt account, unavailable to request handling. Confirm the application's normal account is not exempt. Rules will not protect these jobs, so review and test how each keeps customers apart in its output.
6. **Check what else runs outside the rules**, including reports, support tools and the restore procedure. Find out which path the report in the earlier incident used.
7. **Specify the dedicated databases.** Cover how requests are routed (stopping if unsure), how releases reach every database, and how the nightly jobs include them. This is new work that B's one line does not describe.

## What B does not solve

- **Restores** for shared-table customers still take about 5 hours. Improve this separately if that is too slow; it was needed twice last year. Test that a restore copies only the intended customer's rows.
- **Query time** rises 4% at the 95th percentile. I would accept that unless you have a latency limit it breaks. Check the 11 largest customers separately, since they hold most of the rows.
- **Customer size** alone is no reason for a dedicated database. No stated fact shows the large customers need one.

## Confirm before committing

- **How long does B take?** No estimate is given, including for dedicated databases. Get one before promising the prospects a date. This is the biggest gap in the comparison.
- **What do the prospects mean by "separate database"?** Ask whether a separate database is enough or they also expect a separate server, accounts or backups, and whether it must be running when they sign.
- **What else do contracts require?** Check existing customers' contracts, not only whether anyone has asked.

## Suggested order

1. Fix the two queries and the failed-set behaviour.
2. Estimate the rules and the dedicated-database work together, so the four-month date can be checked.
3. Turn on the rules once the tests above pass.
4. Build the dedicated-database path early enough to meet the prospects' date, in parallel with step 3 if the estimate requires it.
