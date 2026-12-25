# Curlytron 1A (Strategy; requirements only, implementation unverified)

**Lean:** take B, but not as written. Make one component the only way to get a database connection: it picks the database (shared or dedicated), sets the customer, confirms it, clears it on return, and hands out no connection if any step fails. Confidence: Medium (rests on the unknowns below).

## Expanded findings

**CU-1 | P0 (blocks adopting B as written) | basis: facts Observed, leak Inferred | confidence High if the setting survives reuse**
- Anchor: "reuses database connections between requests from different customers"; "If that step fails, the request carries on"; "The trial did not cover that case."
- Chain: request for customer X leaves X set on a connection -> request for Y reuses it -> Y's set step fails -> request carries on -> the row rules correctly return X's rows to Y. The new guard then serves the leak, including for queries that still have a correct-looking path through the app (a query filtering on Y would return nothing; an unfiltered one returns X's data).
- Impact: the same harm B is meant to stop. Whether the setting really persists, and what a connection with no customer set returns (nothing or everything), is not stated: Unknown.
- Mechanism: (1) set failure aborts the request and discards the connection; (2) clear on return to the pool, or bind the setting to one transaction if the database supports it (Unknown); (3) no customer set must yield zero rows; (4) keep the app's filters, so a wrong setting and a right filter yield nothing rather than another customer's rows. That redundancy is intentional, two independent checks. Test: inject set failure on a connection last used by another customer; expect an error and zero rows.
- First Principles/SRP: the invariant is "no query runs without a confirmed customer"; today a request-start step owns it and can be skipped. The connection provider should own it.

**CU-2 | P1 | basis: Observed need, design consequence Inferred | confidence Medium**
- Anchor: "Four nightly jobs read every customer's rows... unless the jobs use an account that is exempt."
- Chain: an exempt account is a standing bypass. If the web application can reach its credentials or shares its connection pool, one configuration slip turns the rules off for requests. Inside the jobs themselves, a missing filter leaks exactly as two months ago.
- Unification: where a job works customer by customer, run it as a loop over 340 customers through the same connection provider, so it needs no exemption. Only jobs that truly aggregate across customers get the exempt account, with a separate pool and credentials unavailable to the web process, read-only if the job allows. What each of the four jobs does is not stated; inspect them.

**CU-3 | P1 (decides against A) | basis: arithmetic on supplied facts; tool limit Observed | confidence High**
- Anchor: 6 min per database, one at a time, weekly; 340 customers; five engineers.
- A: 340 x 6 min = 2,040 min = 34 h per weekly release, longer than a day, with databases on mixed schema versions throughout; grows 6 min per new customer. B with three prospects: 4 x 6 = 24 min.
- Falsifier: the tool can be made to run many databases in parallel (not stated). Even then A needs connection routing for 340 databases, and choosing the wrong one is the same class of mistake moved from the query to the connection; A does not delete it by itself.
- Inverted incentive: the only demand for separate databases is three prospects ($480,000/yr); no current customer asked. Building A for 340 to sell to 3 is the wrong shape. B's per-contract exception captures the revenue, but each such contract adds 6 min per release and another place to run jobs, so price it and set a maximum count.

## Compact findings
- **CU-4 | P0, do now, independent of A/B | Observed:** two more live queries lack the filter. Fix them and check whether they have already exposed data. Neither proposal's timeline should carry this.
- **CU-5 | P1 | Assumed:** rules protect only tables they are turned on for. Weekly schema changes can add an unprotected table, recreating "someone forgot". Add a release check that fails if any customer-data table has no rule.
- **CU-6 | P1 | Unknown:** not stated whether rules also restrict inserts/updates/deletes, or whether the application's own account is subject to them (owner or admin accounts might not be). Verify both, and confirm the trial used the production kind of account.
- **CU-7 | P1 | Observed gap:** no estimate for B, or for the routing, job fan-out and release handling that dedicated databases need, against a four-month signing window. A is one quarter (~3 months), leaving ~1 month slack. Get an estimate before promising dates. Also ask what the prospects' contracts mean by "separate database" (own server, backups?). Routing for a dedicated customer must fail closed, never fall back to shared; keep the same schema and rules there so there is one code path.
- **CU-8 | P2 | Observed:** B leaves single-customer restore at ~5 h, twice last year. It is a recovery matter, not isolation; a scripted per-customer copy is far cheaper than A. A restore that copies rows across with an exempt account should be tested to copy only that customer.
- **CU-9 | P2 | Observed:** +4% on p95 has no stated limit; confirm it is acceptable. The 70%-in-11-customers skew gives no isolation reason to split the large customers out; reject that as a middle option.
