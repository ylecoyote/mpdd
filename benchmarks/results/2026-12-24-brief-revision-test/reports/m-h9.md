# Review: support access to customer data

## Recommendation

**Do not adopt this draft, and do not start it on Monday.** The delay it targets is worth fixing, but a support page showing only the needed fields can remove the engineer wait for most requests with far less exposure. Settle how the page treats the 60 contract customers before it goes live.

The main tradeoff: the wait continues at least until the page is built (estimated at two weeks), and less common questions still go to engineering.

## Why not adopt it

1. **It appears to conflict with customer contracts.** Contracts with 60 business customers limit access to their data to "the supplier's engineering staff". The draft would let 38 support agents, 12 of them employed by an outside contractor, read the live database. Have someone qualified read the full clauses before any change.
2. **It grants far more than the need.** Five kinds of question make up 82% of requests, yet the draft limits no tables or columns, although the database can. That exposes the free-text notes field, where some customers have written about their health.
3. **The lookup rule has nothing behind it.** "Agents may look up any customer they are helping" does not expressly forbid other lookups, require a ticket or name anyone to check. Queries are recorded, but nobody reads the records.
4. **Access could outlast employment.** About a third of agents leave each year, roughly 13 if that rate applies to all 38. Accounts are closed by hand, "usually within two weeks", so a former agent could keep live access for that long or longer.
5. **An annual review is too slow** for that turnover.

Limiting the database accounts to certain tables and columns would help with point 2, but it would not by itself tie lookups to a ticket, settle the contracts or remove leavers.

## The support manager's case

The wait is real: a ticket that needs data takes a median of 26 hours to close, and for 19 of those hours it waits for an engineer. That justifies acting, but not giving access to the whole database. A page agents can use themselves removes the engineer wait for the five common questions, about 115 of the 140 monthly requests. The other 25 or so would still need an engineer.

The page should also repay its cost quickly. **Assuming** the common questions take a proportional share of the 45 monthly engineering hours, it saves about 37 hours a month. **Assuming** "two weeks" means about 80 hours of one engineer's work, that pays back in a little over two months. Upkeep, checking lookups, any extra work for the controls below, and excluding the contract customers would lengthen this.

## What to do instead

**Now**
- Keep direct access off.
- To shorten the wait, name an engineer each day to clear support requests at set times. The effect is untested, so track it.
- Ask whoever handles contracts two things: may support see these customers' data through a page, and may engineers pass query results about them to support, if that happens today?

**Build the page, with these conditions**
- It shows only the fields needed for order status, last payment, plan history, login history and email delivery, and never the notes field.
- Each agent signs in individually. A lookup requires a ticket and is limited to that ticket's customer.
- The page records which agent viewed which customer. Database records may not show this if the page connects through a shared account.
- A named person checks a sample of lookups at least monthly and follows up any without a matching ticket.
- Access ends by the agent's last day. The contractor must give notice of its departures in time for this.
- The access list is reviewed monthly. Quarterly would be less work, but leaves a missed leaver in place longer.
- Data of the 60 contract customers is excluded, and their requests stay with engineering, unless the contracts are confirmed to permit support access or are changed. A page alone does not solve this, since support would still be seeing the data.
- Contractor agents get access only once it is confirmed that the contractor arrangement and customer contracts allow it.

**Afterwards:** track the remaining requests and ticket closing times. Add a field or question to the page only when the volume justifies it.

## Suggested replacement wording

> Support agents do not have direct access to the live customer database. They use the support page, with an individual account, to view only approved fields, and only for the customer on an open ticket they are handling. Other data requests go to engineering. Data of customers whose contracts limit access to engineering staff is not shown to support unless those contracts are confirmed to permit it or are changed. Contractor staff receive access only once it is confirmed as permitted. Each view is logged against the individual agent, and [named role] checks a sample at least monthly. Access ends by the agent's last working day, and the access list is reviewed monthly. This policy takes effect when the page and these controls are working.

## To confirm before approval

- How many of the monthly requests concern the 60 contract customers? If many do, the page will save much less.
- How much of the 45 hours goes on the five common questions?
- Would any of the five answers reveal sensitive information, for example in email subject lines? Do any of the other requests need the notes field?
- Does the two-week estimate cover ticket linking, lookup records, access removal and the customer exclusions?
- Who will check lookups and remove leavers?
- Do any other restrictions apply to contractor access or to the health information? The supplied facts do not say.
