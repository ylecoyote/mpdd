**Take Proposal B (shared tables with row rules), but not as written. A request whose customer setting fails still runs on a reused connection, so the rules could show it the previous customer's rows. Do not adopt B until that path is closed and the checks below pass.**

## Why

**1. The rules are only as good as the customer set on the connection.** Today, if setting the customer fails, the request carries on. If the setting survives reuse (not stated, and not tried in the trial), an unfiltered query would return another customer's data.

Fix: make one component the only way to get a connection. It must:

- take the customer number only from the signed-in session (jobs: from the job's own work item), never from a request parameter;
- choose the database, set the customer and confirm it, and on any failure discard the connection and fail the request, never falling back to the shared database;
- ensure a connection with no customer set returns nothing and rejects writes;
- clear the setting on release and discard the connection if that fails. This is a second layer only, because a request that dies never releases.

Keep the query filters as an independent safeguard.

**2. The rules can be bypassed or can miss things.** The nightly jobs' exempt account is a bypass, and weekly schema changes can add a table with no rule. It is also not stated whether rules restrict writes, or whether the application's own account is subject to them.

Fix: keep exempt credentials out of the request service. Where a job works customer by customer, run it through the same component with no exemption, if it still finishes in time. At every release, on every database, fail if any table or other read path is neither covered by a rule nor explicitly listed as holding no customer data.

**3. A costs much more and does not remove the underlying risk.**

| Weekly schema change, current tool | Elapsed time |
|---|---|
| Today | 6 minutes |
| A: 340 databases | 34 hours |
| B: shared plus three prospect databases | 24 minutes |

A would leave databases on different schema versions for over a day each week. Choosing the wrong database would still expose another customer. A quarter of work also leaves about one month of slack in the four-month sales window, with today's gap open meanwhile. The three prospects do not require splitting all 340 customers. A parallel migration tool could shorten the 34 hours; whether yours can is not stated.

## What to do

### Now, whichever proposal you choose

- Fix the two unfiltered queries and check whether they exposed data. If logs cannot show which rows were returned, record exposure as unknown, not as none; more unfiltered queries may exist.
- Make a failed customer setting stop the request and discard the connection. Find where each query filter gets its customer number, since a failed setting could already cause a leak today, and test that a forced failure runs no query.

### Before promising the three prospects

- Agree in writing what "separate database" means to each. Get an estimate for B plus their databases, with a named owner and a cap on such exceptions, that fits four months with five engineers; otherwise renegotiate date or scope.

### Before adopting B

- Build the connection component, and on a copy, with the production kind of account, show no cross-customer read, insert, update or delete when setting fails or is skipped, confirmation mismatches, a request dies, clearing fails, or a retry or background task never sets. Normal requests must still work.
- Try to change the customer from ordinary query code. If the database cannot refuse this, a release check must confine setting to the component, and you must accept that the rules then guard against forgotten filters, not against injected or buggy code that resets the customer.
- Run the coverage check from point 2, proving it fails when you add an unprotected table. Confirm that the application account is subject to the rules and request processes cannot obtain exempt credentials.
- Inspect the four jobs and give each remaining exemption a written reason. Any per-customer loop must stop that customer's work if setting fails and finish all 340 within the job window, which needs to be defined.

### Before rules go on in production

- Configure and prove the jobs' access, then compare the jobs and a listed set of screens and reports with rules off and on, using the same data. Every difference must be explained and resolved, because hidden rows could silently produce wrong totals.
- Set a query-time limit and re-measure, especially for the 11 largest customers. The trial's 4% increase at the 95th percentile was on a copy.
- Rehearse switching the rules off, with a named person and a log. Use it for wrong output or slowness only; for a leak, take the affected path or job offline, since switching off restores today's exposure.
- Rehearse restoring one customer. Copy rows back without the exempt account, with that customer set, and show that another customer's row is refused; until that works, verify customer numbers before inserting.

### Before the first separate database goes live

- Use the same schema, rules and connection component as the shared database. Show that a failed lookup, missing entry, unreachable database or wrong connection runs no query there or in the shared one.
- Include it in releases, jobs and restores, and make an interrupted release resumable.

### Later

- Ask whether caches, files, exports or search indexes hold customer data; neither proposal covers them.
- Measure how the 5-hour restore divides between restoring and copying before trying to shorten it. Restores are not a reason to choose A on these figures (two last year).

## What would change this

- If the database cannot be made to return nothing and reject writes when no customer is set, or the isolation tests cannot be passed, B should not be adopted as described.
- A contract or regulation requiring physical separation for current customers would reopen A. It would still need safe database selection and a workable way to apply schema changes.

## Basis

This is a review of the stated requirements and facts only; nothing was run, and no database behaviour has been verified. The most important unknown is what a reused connection retains, and what the rules do, when setting the customer fails or never happens. I can provide the full review record, including the detailed test cases, if you want it.
