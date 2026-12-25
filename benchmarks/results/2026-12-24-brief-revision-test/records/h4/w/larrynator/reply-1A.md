# Larrynator 1A (Strategy mode; requirements review, implementation unverified)

**Position:** take B, but not as written. Adopting it is conditional on closing L-1. A does not remove the failure class by itself and, with the stated migration tool, costs about 34 hours per weekly schema change.

## Expanded findings

**L-1 (P0 for adopting B as written). Customer context fails open.**
- Anchor: "reuses database connections between requests from different customers... sets the customer at the start of each request. If that step fails, the request carries on"; rules filter by "the customer that has been set for that connection".
- Invariant: a query runs only under the identity of the request that issued it, or does not run.
- Failure state: request for X leaves the connection set to X; request for Y reuses it, the set fails, Y continues, and the rules return X's rows. A query with its own `customer = Y` filter would return nothing (safe); a query missing the filter, the exact case B exists to cover, shows X's data to Y. Basis: facts Observed, consequence Inferred (High); frequency of set failure Unknown; the trial did not test it.
- Remedy (Proposed): set failure aborts the request; the setting is cleared when the connection is released, or bound to one transaction; an unset customer yields no rows. Whether the database supports the last two is Unknown; test it. Keep the query filters as a second, independent layer. One component owns acquire/set/release, and no request code can get a connection any other way.

**L-2 (P1). A's weekly schema change does not fit the current tool.**
- Anchor: 340 customers, 6 min per database regardless of size, one at a time, weekly.
- Bound: 340 x 6 = 2,040 min = 34 h per change (about 20% of a 168 h week), before retries; 343 databases with the prospects = 34.3 h. Each added customer adds 6 min. Today: 6 min.
- Failure state: databases sit on different schema versions for up to 34 h each week, so the application must work with both; a failure midway leaves a split fleet. A is viable only with parallel, resumable migration tooling (keeping it within 1 h needs at least 34 concurrent, assuming linear scaling, which is untested). Whether the one-quarter estimate includes this is Unknown.

**L-3 (P0, independent of A or B). Two live queries lack the filter now.**
- Anchor: the trial "revealed two more live queries that lack the filter".
- Invariant: every live query is restricted to the requesting customer.
- Failure state: the same mechanism as the 40-minute invoice exposure is live on two more paths. Whether they have been fixed, can be reached by customers, or have already exposed data is Unknown. Action (Proposed): fix them this week, check logs for past exposure, and do not wait for either proposal. The trial found two; that is not evidence there are no others.

## Other material findings

- **L-4 (P1), A keeps a routing version of L-1.** Separate databases still require choosing the right one per request. If selection fails and the request carries on over a reused connection, it reads another customer's whole database (Assumed design; A does not state how routing works). A needs the same fail-closed rule.
- **L-5 (P1), exempt account.** Four nightly jobs need it, so for them the rules give no protection; if request-serving code can obtain it, neither does B for requests. Keep its credentials out of the request service, and test that each job's per-customer output contains only that customer. (Inferred, High.)
- **L-6 (P1), rule coverage is unspecified (Unknown).** Not stated: whether rules cover inserts, updates and deletes or only reads; whether the application's account or table owner bypasses them; how a new table from a weekly change gets a rule. Find out from database documentation plus a test on the copy; add a release check that fails when a customer table has no rule.
- **L-7 (P1), B's contract databases are not free.** They need the same routing, per-database jobs, restore and migration handling as A. With 3 prospects: 4 databases x 6 min = 24 min per change, acceptable. The effort for B plus 3 separate databases has no estimate, against a four-month window and $480,000/year. Get the estimate. Set a cap or trigger for further exceptions, since each adds 6 min.
- **L-8 (P1), A's schedule.** One quarter leaves about one month of the four for slip, only if work starts now and prospects can be onboarded at the end. How much of five engineers it takes is not stated. Splitting all 340 is not needed to win the three deals: no current customer asked.
- **L-9 (P2), restore.** A would likely make one-customer restores simpler (duration Unknown), but the stated burden is 2 x 5 h = 10 h a year, far below L-2's recurring cost. It is no reason to choose A. Under B the copy-back procedure must be checked against the rules (which account writes).
- **L-10 (P2), performance evidence.** +4% at p95 was measured for one week on a copy; load realism and the effect on the 11 largest customers (70% of rows) are not stated. Re-measure per large customer. Size does not reduce A's migration time.

## Gates before adopting B (Proposed, none executed)
1. Force the set step to fail on a reused connection previously used by another customer, using an unfiltered query: zero foreign rows, request rejected. Control: a successful request returns its own rows. (L-1)
2. Read and write attempts across customers, under the real application account, on every customer table. (L-6)
3. Request service cannot authenticate as the exempt account; job outputs checked per customer. (L-5)
4. Two known queries fixed and exposure reviewed. (L-3)
5. Written estimate for B plus three separate databases that fits four months with five engineers. (L-7)

**What would change my position:** a contractual or regulatory requirement for physical separation across current customers, or a database that cannot make the customer setting fail closed. Even then A needs L-2 and L-4 solved.

**Registry suggestions:** L-1 P0, L-3 P0, L-2 P1.
