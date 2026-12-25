# Support access to customer data: review of the draft policy

**Do not adopt the draft, on Monday or later in its current form. On its quoted wording it conflicts with the access limit in 60 customer contracts, and it gives all 38 agents far more data than their questions need.** Replace it with a narrow support page, and keep engineers answering requests until that page is ready.

## Why

**1. The contracts appear to rule it out.** Access to those 60 business customers' data is limited to "the supplier's engineering staff". The draft gives live-database access to 38 support agents, 12 of whom work for an outside contractor, and nothing says they are engineering staff. Limiting tables or building a support page does not cure this, because the limit is on *who* sees the data. The full clauses, and any exceptions, were not supplied. Today's practice of engineers passing query results to support has not been shown to be permitted either.

**2. The access is much wider than the need.** Five kinds of question make up 82% of requests. The draft instead opens the whole live database, including notes in which some customers wrote about their health. "Any customer they are helping" permits lookups but does not restrict them. The database can limit tables and columns, so this breadth is avoidable.

**3. Nothing would catch misuse or reliably remove leavers.** Queries are recorded but nobody reads them. About a third of agents leave each year (about 13 of 38, if the rate applies evenly), and accounts are closed by hand, "usually within two weeks", with no stated maximum. A yearly review by the manager who benefits from the access is not enough.

**4. The delay is real, but the case for direct access is incomplete.** This is the best argument for the draft: 19 of the median 26 hours is waiting for an engineer, and direct access could remove that wait from Monday. But about 45 engineering hours across 140 requests is roughly 19 minutes of work each, so most of the delay is queueing. Nothing shows agents can query the database correctly, and subtracting one median from the other does not give the new closing time.

**Replacement wording (proposed):**

> Support agents have no direct access to the customer database. They see customer data only through the support page: the fields needed for the five approved question types, never the notes field, only for the customer on an open ticket assigned to them, and only for customers positively marked as cleared for support. Each agent signs in individually. Every lookup is recorded, and a named person outside the support team's management reviews the records at a set interval. Access expires unless a named person renews it. The contractor must report departures promptly. Data may be used only to answer the ticket and may not be exported or copied elsewhere. Misuse leads to removal of access and a stated follow-up. All other requests go to engineering.

## What to do

### Before approving a replacement policy

1. **Withdraw the draft's access grant and Monday start.** No new support access takes effect.
2. **Get a written reading of the actual contracts** from whoever owns them. It must say whether each of these is permitted: support employees seeing the data, contractor agents seeing it, the support page showing it, and engineers passing results to support today. If passing results is barred, escalate it; engineering must then answer those customers' tickets itself.
3. **Settle the open terms in the wording:** who reviews the lookup records and how often, how long access lasts before renewal, the contractor's notice duty, and the response to misuse.

### Before the support page goes live

Before committing the two weeks, confirm that customers can be identified, that the ticket system can supply a trustworthy customer link, that agents can sign in individually, and that the estimate covers this work. The estimate is for a page showing only the needed fields.

- **Customer clearance:** one owner reconciles all 60 contracts, including users under them, and keeps new accounts and changes current. Unmarked, unknown or barred customers are refused. If this cannot be done, the page stays closed to support.
- **Data, ticket and record limits:** the controls in the wording above are shown to work, including that agents cannot create or relink tickets to reach any customer they choose without review, that agents cannot alter the records, and that a lookup which cannot be recorded shows nothing.
- **Leavers:** expired and closed accounts are refused, for employees and contractor agents.
- **After changes:** customer refusal is rechecked when a business contract or the page changes.

### Meanwhile and afterwards

- Trial a named daily engineer slot with a backup and saved queries for the five questions. It needs no new access, but how much waiting it removes is unknown. Engineering needs a lasting route anyway for the other 18% of requests (about 25 a month) and for customers support may not see.
- Measure waiting and closing times, and check the effect of page queries on the live database.

## What would change this

- **The contracts clearly permit support and contractor agents.** The contract block would go, but the whole-database grant would still be unjustified.
- **The ticket system cannot tie lookups to tickets.** The page would let agents look up any cleared customer. A named owner would have to accept that explicitly or keep the page closed.
- **The engineer slot cuts the wait enough.** The page would be less urgent and might not be worth building.

## Basis

This rests on reading the draft, the manager's case and the supplied facts; nothing was tested or run, and all proposed controls are unverified. The most important unknown is what the 60 contracts actually permit, and this is not a legal opinion, including on the health information. I can also write up the detailed review record, with the findings and checks behind this advice, if you want it.
