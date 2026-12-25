# Moebot 1A (independent). Requirements review only; no implementation validated.

Lean: take B, but not as written. Its set-the-customer step must fail closed before the rules count as protection. Do not take A as the answer to the leak.

## Expanded findings

**M-1 (suggest P0 for adopting B as written). Failed customer setup on a reused connection.**
- Anchor (Observed): "reuses database connections between requests from different customers"; "If that step fails, the request carries on"; "The trial did not cover that case."
- Failure (Inferred; depends on whether the setting survives on the connection, which is Unknown): request for X reuses a connection last set to Y, the set step fails, X's request continues, and the rules faithfully return Y's rows. An unfiltered query then leaks. A query filtered to X returns nothing under the rules, and what writes do is Unknown.
- Blast radius: the same harm as the invoice incident, on any endpoint, with no forgotten filter needed for the wrong context to exist. Confidence High that the path is unhandled; Medium that it leaks.
- Change: abort the request if setup fails; clear the setting when a connection is returned and discard the connection if clearing fails; no customer set must mean zero rows and rejected writes; scope the setting to the transaction if the database supports it (find out). Keep the application filters as a second layer.
- Check: inject set failure, skipped set, and request crash on a connection previously set to another customer; expect zero foreign rows read or written.

**M-2 (suggest P1). The rules protect only what they cover and only accounts they apply to.**
- Anchor (Observed): weekly schema changes; four nightly jobs need "an account that is exempt".
- Failure (Inferred): a weekly change adds a table (or other read path) with no rule, which repeats the forgotten-filter failure one level down. If request-serving code can obtain the exempt account (a report reusing job code or config, 2 AM debugging), isolation is silently off. Whether the current application account is itself exempt from rules is Unknown and must be checked in the database's documentation and on the real account.
- Change: a release check that fails when any customer table lacks a rule; exempt credentials held only by the job runner, never by request processes; app account verified non-exempt at startup. Jobs that read all customers still need their own filtering tests on any per-customer output (whether they produce any is Unknown).

**M-3 (suggest P1). A turns a 6-minute weekly change into about 34 hours.**
- Anchor (Observed): 340 customers x 6 min, one database at a time = 2,040 min = 34 h (more with the three prospects: 34.3 h).
- Failure (Inferred): every weekly release leaves databases on mixed schema versions for over a day; a mid-run failure strands the fleet part-migrated; five engineers carry it. Parallel rollout would need new tooling that neither the facts nor the stated quarter estimate is shown to include.
- Also: the leak risk moves to choosing the right database per request; with reused connections, a failed or wrong selection can still cross customers (Assumed design, Unknown). A therefore does not by itself remove the carry-on-after-failure defect. The four nightly jobs must also fan out over 340 databases.

## Compact findings

- **M-4 (P0, cheap, independent of A/B).** Trial revealed "two more live queries that lack the filter" (Observed). Fix them now and find out whether they exposed data; do not wait for either proposal. Current exposure: Unknown. The trial finding only what it exercised (Inferred) means other such queries may remain.
- **M-5 (P1).** Under A, isolation arrives only after about a quarter of work (estimate, unverified), all-or-nothing for 340 customers unless migrated in stages; the leak class stays open meanwhile.
- **M-6 (P1).** B creates two operating shapes. With three dedicated databases a weekly change is 4 x 6 = 24 min (Inferred), acceptable, but routing, provisioning, restore and job fan-out must handle both, and each further dedicated customer adds 6 min. Set a cap or a trigger for parallel migrations. Wrong routing to or from a dedicated database must fail closed, same as M-1.
- **M-7 (P1, business).** $480,000 a year depends on dedicated databases within four months. B allows it but states no effort, owner or date for provisioning and routing (Unknown). Get an estimate before committing; confirm the three prospects accept shared-everything-else (application, job accounts).
- **M-8 (P2 for the leak outcome).** B leaves restore at about 5 h, twice last year. Whether rules and exemptions behave correctly on the restore/copy path is Unknown; a copy done with an exempt account can write rows to the wrong customer unless filtered. Rehearse once. A's per-database restore time is not stated, so do not count it as a benefit.
- **M-9 (P2).** The +4% p95 came from a week on a copy (Observed). Whether load resembled production, especially the 11 customers holding 70% of rows, is Unknown. Re-measure per large customer against a stated latency limit (none is supplied).
- **M-10 (P2, Unknown).** Neither proposal covers caches, files, exports or search indexes that may hold customer data; none are mentioned. Ask.

## Principle check (B vs A)
The invariant is "a request can read or write only its own customer's data". B with M-1 and M-2 gives it one owner (the database, fed by one connection checkout path) instead of every query. A moves the owner to database selection and multiplies operational state by 340. Retaining query filters is deliberate defence in depth, not harmful duplication.
