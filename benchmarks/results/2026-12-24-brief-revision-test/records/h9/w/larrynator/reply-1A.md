# larrynator, Phase 1A

**Verdict: do not adopt the draft, Monday or later, in its current form.** F1 alone holds adoption until it is answered.

## Expanded findings

**l-1. The contract limit collides with items 1 and 2.** (P0, confidence Medium-High; Observed text, Inferred conflict)
- Anchor: item 1 (all 38 agents, live database), item 2; fact: 60 business customers' contracts limit access to "the supplier's engineering staff".
- Invariant: set of principals who can read those customers' data must be within engineering staff. Item 1 adds 38 support agents, 12 of them an outside contractor's.
- Failure: from the first Monday, standing access exists for non-engineering principals to all 60 customers' data, whether or not anyone runs a query. Table/column limits do not by themselves cure this, since the limit is about who, not which fields. No row-level restriction is stated as available.
- Scope limit: full contract wording, definitions and exceptions are not supplied. Unknown whether passing query results to support today is already within terms.
- **This also binds the support-page alternative.** A page that shows those customers' data to support is not shown to be permitted. Gate: whoever owns the contracts confirms what support may see; until then the page excludes those 60 customers and engineers keep handling them.

**l-2. Access granted far exceeds access needed.** (P0, confidence High; Observed)
- Anchor: item 1; five question kinds = 82% of about 140 requests/month (about 115); database can limit tables and columns; notes field holds health information.
- Invariant: readable set should be the minimum the task needs. Item 1 sets it to the whole live database, including notes, for every agent, standing.
- Failure: any one agent or misused agent account, contractor included, can read every customer's health remarks and history. Item 2 is permissive wording, not a control: it names no prohibition, no ticket link and no enforcement.

**l-3. No control closes the loop on misuse or leavers.** (P1, confidence High on the facts, Medium on exposure)
- Anchor: item 3; "nobody reads" query records; a third leave each year; manual closure "usually within two weeks".
- Bounds: a third of 38 is about 13 departures a year, about one a month (assumes the all-agent rate applies to the current 38). At two weeks each that is about 26 account-weeks a year of live access held by leavers, if "usually" held every time; the tail is unbounded as stated.
- Failure: improper lookups or a leaver's use are recorded but not detected. Annual review allows up to 12 months before a missed account or wrong scope is noticed. This applies today to whatever accounts exist, and item 1 multiplies what each one reaches.

## Compact entries

- **l-4** (P1, High, Observed/Inferred): The case supports removing the 19-hour wait, not direct database access. The wait is queueing; 45 h/month over 140 requests is about 19 minutes of engineering time each. A narrow page removes the wait for the five kinds. The draft compares against no alternative.
- **l-5** (P2, High, Inferred): "That wait is gone" is overstated. Medians of parts do not subtract, so 26 minus 19 does not establish a 7-hour median. It also assumes agents can write correct queries against the live database; agent query skill is not supplied. Time to close after the change is unknown.
- **l-6** (P1, Low-Medium, Assumed): Direct ad hoc queries on the live database may return wrong answers (misread tables) or load production. Read access limits writes, not query cost. No facts either way.
- **l-7** (P1, Medium, Inferred): The page can lose attribution. If it queries through one shared database account, the database record no longer says which agent looked. Requirement: the page records agent, customer, ticket and time, and a named person samples those records on a stated cadence.
- **l-8** (P2, Medium, Observed/Assumed): The page does not cover the other 18% (about 25 requests a month); these stay with engineering. The two-week figure is one engineer's estimate; build hours, upkeep and contractor handling are unknown.
- **l-9** (P1, Medium, Inferred): The notes field must be excluded from any support view. Whether agents already need notes elsewhere, and what duties attach to health remarks, are not supplied; flag for the privacy owner.

## Recommended instead
1. Do not start item 1 on Monday. Keep the engineer-query route meanwhile; if delay hurts now, give it a same-day slot (about 7 requests per working day, assuming 21 days). Effect on the 19 hours is untested.
2. Build the page for the five question kinds: named fields only, no notes, per-agent sign-in and logging (l-7), 60 contract customers excluded until the l-1 gate is answered.
3. Tie account closure to the leaving date with a named owner; review access far more often than yearly and on every departure; assign someone to sample access records.

Payback, illustrative only: if two weeks is about 80 engineer-hours and saved time tracks the 82% share (about 37 h/month), it repays in a little over 2 months. Both premises are assumptions, and excluding the 60 customers lowers the saving by an unknown amount.

Principle check on the page: First principles, it removes broad access instead of monitoring it. SRP, the page owns which fields support sees; the database account permissions should still restrict the page's account (justified second layer). DRY, the allowed-field list should be defined once.

## Coverage
Inspected: all policy items, the manager's case and every supplied fact in task.md. Skipped by constraint: law, contract text beyond the quoted phrase, any system behaviour not stated. Nothing executed or verified.
