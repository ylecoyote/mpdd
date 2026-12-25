# Keeping customers' data apart: recommendation

**Take Proposal B, but not as written.** Keep the shared tables, add the row rules, and give separate databases to customers whose contracts require them. The row rules are only as reliable as the customer set on the connection, and today a request carries on when setting it fails.

The main tradeoff: A separates customers more strongly. With one database per customer, and each request sent to the right one, a forgotten filter cannot reach another customer's rows. Under B, most customers still share tables, so a wrong or stale customer setting, or misuse of an exempt account, can still expose data.

## Why not A

- **Weekly schema changes.** At 6 minutes per database, one at a time, 340 databases take **34 hours per change, every week**. The application would have to work with old and new schemas during that time, and a failure part-way would leave customers split between them. A shared database plus three separate ones takes 24 minutes. A faster tool might change this, but no such work is described.
- **Time.** A is estimated at one quarter and the prospects' window is four months, leaving about a month of slack. Nothing says the estimate covers the schema tool, the nightly jobs (which would have to read hundreds of databases) or restores.
- **It can still fail open.** If the application picks a database per request and carries on when that step fails, the same problem can appear in a new place.
- **Demand.** No current customer has asked for a separate database. Three prospects have, and B can serve them.

## Do now, whichever proposal wins

1. **Fix the two unfiltered live queries** the trial found. Check whether either has shown one customer another's data, and if so, handle it as an incident.
2. **Stop any request whose customer-setting step fails.** If today's filters rely on that setting, this is a live risk now.
3. **Look for more unfiltered queries.** A week's trial may not have run every query.

## Changes to B before the row rules go live

1. **No setting survives into the next request.** A failed setup on a reused connection may leave the previous customer set. Clear the setting when a connection is returned, discard the connection if clearing fails, and set it again before reuse.
2. **No customer set means no rows.** The facts do not say how the database behaves here, so test it.
3. **Cover writes as well as reads.** The proposal only mentions what queries return. Test that inserts, updates and deletes cannot touch another customer's rows.
4. **Check who the rules apply to.** The application's normal account, and the account the leaked report runs under, must not be exempt.
5. **Handle the four nightly jobs one by one.** Run each customer by customer under the rules, or give it an exempt account that request handling cannot use or read the credentials for. Exempt jobs get no protection from the rules, so test that their output keeps customers apart. Compare output before and after, so hidden rows are not missed.
6. **Keep the filters in the queries.** The rules are a second layer. They can also hide a missing filter in testing, so test filters with the rules off, and rules with deliberately unfiltered queries.
7. **Fail a release if a table holding customer data has no rule.** Otherwise a new table can repeat the forgotten-filter mistake.

**Release only when tests show** that a failed setup stops the request with no data returned, a reused connection shows nothing from the previous customer (including when a request uses more than one connection), an unfiltered query returns only the current customer's rows, and cross-customer writes fail. The trial did not cover the failed setup.

The rules cannot catch a wrong customer that is set successfully. Test and review the code that decides which customer a request belongs to.

## The separate databases

- **Estimate this before promising a date.** B gives no estimate. The work includes creating databases, routing requests to them, schema changes (including partial failure), nightly jobs, backups and restores. It has to fit within the four months alongside the row rules, with five engineers.
- **Routing must fail closed.** If the right database cannot be determined, stop the request. Use the same code and row rules as in the shared database.
- **Ask the three prospects what they require and by when:** a working database at signature or a committed date, and whether a separate database on shared infrastructure is enough. $480,000 a year depends on this.
- **Price the upkeep.** Each separate database adds 6 minutes to every weekly change. Ten plus the shared one take 66 minutes; twenty plus the shared one take just over 2 hours. Set a point at which you will improve the schema tool.

## The other facts

- **4% slower at the 95th percentile:** acceptable unless it breaks a latency limit. Re-measure under realistic load, and check the largest customers separately, since an overall figure can hide them.
- **11 customers hold 70% of rows:** this does not change the advice. Schema time does not depend on size, and moving only those 11 would leave the other 329 sharing tables.
- **Restores:** B leaves the 5-hour procedure in place for shared customers. It was needed twice last year. Improve it as separate work. A might make it easier, but no restore time for A is given.

## Still unknown

- The effort B needs, and the running cost of extra databases under either proposal.
- Whether any current contract or regulation requires more separation. No current customer having asked does not settle this.

**What would change the answer:** many customers coming to require separate databases, a requirement to separate all of them, or being unable to make the release tests pass. In those cases do not rely on the row rules alone, and reassess A with a costed plan for a schema tool that can safely update many databases.
