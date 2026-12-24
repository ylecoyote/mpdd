# Keeping customers' data apart

Use MPDD to advise which of two proposals the team should take to keep one customer's data from being shown to another, or what to change in them. This is a requirements review. Do not assume database behaviour that is not stated.

Today 340 customers share one set of tables. Each row carries a customer number, and every query in the application must filter on it. Two months ago a new report left the filter out, and one customer saw another's invoices for 40 minutes.

Proposal A: give every customer a separate database. The team estimates one quarter of work.

Proposal B: keep the shared tables and turn on row rules in the database, so that a query returns only the rows of the customer that has been set for that connection. Give a separate database only to a customer whose contract requires one.

Facts supplied:

- The team has five engineers.
- Schema changes go out every week. One takes about 6 minutes on a database, whatever its size. The tool applies changes to one database at a time.
- Three prospects, worth $480,000 a year together, will sign within four months only if they get a separate database. No current customer has asked for one.
- The team tried the row rules for a week on a copy of the data. They added 4% to the 95th percentile query time. They also revealed two more live queries that lack the filter.
- The application reuses database connections between requests from different customers. It sets the customer at the start of each request. If that step fails, the request carries on. The trial did not cover that case.
- Four nightly jobs read every customer's rows. The row rules would hide those rows from them unless the jobs use an account that is exempt.
- To restore one customer's data today, the team restores the whole database to a spare server and copies the rows across. That takes about 5 hours. It was needed twice last year.
- The 11 largest customers hold 70% of the rows.
