# Review: support access to customer data

## Recommendation

**Do not adopt this draft, and do not start it on Monday.** Build the support page for the five common questions instead, and keep the current engineer process until it is ready.

The problem the manager describes is real: 19 of the median 26 hours are spent waiting for an engineer. The draft fixes that by opening far more data than the work needs. The main cost of my recommendation is that the wait continues for at least the two weeks of the build.

## Why the draft should not be adopted

1. **It appears to conflict with 60 customer contracts.** They limit access to "the supplier's engineering staff". Support agents, employed or contracted, are not described as engineering staff. Have whoever is responsible for contracts read the clause before any support access to these customers' data.
2. **It exposes health information.** Some customers have written about their health in the notes field. Unrestricted read access shows it to all 38 agents, including the 12 at the outside contractor.
3. **"Customers they are helping" is not a control.** The access reaches every customer. The database records each query, but nobody reads the records, so misuse could easily go unnoticed.
4. **Leavers keep access.** At about a third a year, roughly 13 of 38 agents leave annually, about one a month. Their accounts are closed by hand, "usually" within two weeks, so some may stay open longer. A yearly review will not catch this in time.

## The better route

The five common questions are 82% of requests, about 115 of 140 a month. An estimated two weeks of work would let agents answer them without waiting, while showing only the fields needed.

It should also repay the effort. Engineering spends about 45 hours a month on these requests. If the common ones take average time, the page saves about 37 hours a month. If "two weeks" means one engineer for about 80 hours (my assumption), that is repaid in a little over two months, before counting maintenance.

**The page does not solve the contract problem by itself.** It would still show data to support staff. Unless the contract reading says otherwise, it must exclude the 60 business customers and leave their requests with engineering. The database can limit tables and columns, but nothing supplied says it can limit which customers an account sees, so the page would have to do that. Check that the two-week estimate includes it. The savings above will be smaller by whatever share of requests comes from those customers.

Narrowing direct database access to certain columns could keep the notes field hidden, and might be quicker than building the page. I do not recommend it: on the facts given it would still reach every customer, including the 60.

## Policy text I would adopt instead

1. Support agents have no direct access to the customer database.
2. Agents use a support page that shows only the fields needed for order status, last payment, plan history, login history and email delivery. It never shows the notes field.
3. Each agent has a named account. The page records which agent viewed which customer and why (a ticket number). The database's own records may show only the page's account, so do not rely on them for this.
4. A named person checks a sample of those views every month.
5. A leaver's access is removed by their last working day, including contractor staff. The contractor must give notice of departures in time.
6. The support manager reviews the list of accounts every month.
7. Data of the 60 business customers is excluded until the contracts are confirmed to allow support access or are changed.
8. All other questions, about 18% of requests, still go to engineering.

## Before launch

- Read the 60 contracts' clause, and ask whether engineers passing query results to support is already within it.
- Decide whether the 12 contractor agents may use the page at all. The facts do not say what the contractor's agreement permits.
- Count how many of the 140 monthly requests concern the 60 customers.

While the page is being built, a fixed daily time for an engineer to clear support queries could shorten the wait. Whether engineering can staff that is not stated.

## Limits of this review

It uses only the supplied facts and makes no finding on law. The contract point rests on the one phrase quoted, not on the full contracts.
