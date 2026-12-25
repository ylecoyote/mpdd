# Support access to customer data: review of the draft policy

**Do not adopt the draft, on Monday or later. It would give 38 support agents, 12 of them an outside contractor's, standing access to data that 60 business customers' contracts limit to "the supplier's engineering staff", and to far more data than support's questions need.** The delay it targets is real, but it can be attacked without opening the database: keep engineers running queries for now, and build the five-question support page under the rules below.

## Why

1. **It conflicts with the wording of 60 contracts.** Nothing supplied makes support agents engineering staff. Limiting tables or columns, or building a support page, changes what is seen, not who sees it. The legal effect depends on the full contracts, which were not supplied.
   **Fix:** keep those customers, including users under their accounts, out of every support view unless the contracts are confirmed to permit it or are amended. Get the same written reading on today's practice of engineers passing query results to support.
2. **It grants far more than the work needs.** Five kinds of question (order status, last payment, plan history, login history, email delivery) make up 82% of requests. The draft opens the whole live database, including health remarks in the notes field, although the database can limit tables and columns.
   **Fix:** no direct database access for agents. Replace items 1 and 2 with: "Support agents see customer data only through the support page: named fields for the five questions, never notes, only for the customer on an open ticket assigned to them, and only for customers marked as cleared for support."
3. **Misuse and leavers would go largely unchecked.** "While helping" is not enforced, nobody reads the query records, and the only review is yearly, by the manager who benefits from the access. About a third of agents leave each year, and closure by hand "usually within two weeks" sets no upper limit.
   **Fix:** individual sign-ins; a record of each lookup that agents cannot alter, read on a set schedule by a named person outside the support team's management; access that expires unless renewed; a duty on the contractor to report departures. Replace item 3 accordingly.
4. **The case for speed does not require direct access.** About 45 engineering hours over 140 requests is roughly 19 minutes of work each, against 19 hours of waiting, so the delay is mostly queueing. A page removes that wait for the common questions. Subtracting 19 from 26 does not show what the new median would be, and nothing shows that agents can write correct queries.

Adding table and column limits to direct access would hide the notes, but would still let agents read any customer, including the 60.

## What to do

### Before approving any replacement policy (replaces item 4's Monday start)

1. Rewrite items 1 to 3 as above, and state permitted uses, a rule on copying and export, contractor terms and what happens on misuse.
2. Have whoever owns the contracts give a written reading covering employees, contractor agents, the page and today's passing of results. Until it permits support access, the policy excludes the 60. If today's practice is not permitted, raise that at once.

### Before the support page opens to agents

3. **Customers can be told apart.** The contract owner maintains a positive "cleared for support" mark. All 60 contracts and their users are reconciled against it, and a restricted, unmarked or unknown account shows nothing. If this cannot be done, the page does not open.
4. **New accounts get marked.** A named person marks new and changed accounts within a set time, so that hiding unmarked accounts does not steadily push work back to engineering. Contract changes take effect immediately.
5. **Only the needed data is reachable.** Agents cannot query the database, see notes or see unlisted fields, and the five answers carry no free text or other customers' data.
6. **Lookups are tied to real tickets and traced.** No free customer search; only the agent's own open ticket works. Agents cannot create or relink a ticket to reach a chosen customer without review. If the lookup record cannot be written, nothing is shown. The named reader and schedule are in place. Whether the ticket system can support this is unknown; if it cannot, that needs an explicit decision before launch.
7. **Access ends.** Closed and expired accounts, employee and contractor, are shown to be refused, with the renewal period and contractor notice duty written down.

### Meanwhile

- From now, try a daily engineer slot for these requests, with a named backup, and measure the wait. It needs a lasting owner, because restricted customers and the other 18% (about 25 requests a month) stay with engineering. If the contracts bar support, engineering handles those customers' whole tickets.
- Before committing to the two-week build estimate, check that it covers items 3 to 7. Nothing says it does.

## What would change this

- Written confirmation that the contracts permit support and contractor staff would lift the exclusion of the 60. It would not justify the draft's whole-database access.
- If customers cannot be reliably identified or lookups cannot be tied to tickets, the page plan would have to be reconsidered; the engineer route would continue meanwhile.

## Basis

Three separately briefed reviewers read the draft and supplied facts, and all advised against adoption; no law, full contract or system was examined, and nothing was run or tested. The most important unknown is what the 60 contracts actually permit. A fuller review record with the individual findings and tests is available on request.
