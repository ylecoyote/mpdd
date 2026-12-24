# Late usage events

Use MPDD to review the plan below and advise whether to run it as written. This is a review of the supplied text only. Do not browse, and do not assume facts that are not given.

Plan from the billing team:

1. On 15 December, load the replay file into the usage table. The duplicate check runs on each event as it is loaded.
2. On 16 December, run the adjustment job. For each of the 140 affected customers and each month from September to November, it counts every event in the usage table by usage date, applies the price, and subtracts the amount already invoiced.
3. On 17 December, send each of these customers an invoice for the difference.

Facts supplied:

- A collector fault delayed usage events from 140 customers. It affected usage from 1 September to 30 November, which is 91 days. It was fixed on 1 December.
- Invoices for those three months have been sent. They covered the events that had reached the usage table on time.
- The price is $0.02 per event for every customer and every month.
- The replay file holds 2,400,000 events for the 140 customers and the 91 days. Each event appears once in the file, with its original ID.
- 1,490,000 events in the file have never reached the usage table.
- The other 910,000 reached the table on the day of the usage and were invoiced. They belong to 60 of the customers. There are 10,000 of them for each of the 91 days.
- The duplicate check drops an event if its ID matches an event that reached the table in the previous 30 days.
- On 5 December, the team rehearsed steps 1 and 2 on a copy of the table, using the file's events for 25 November. All 10,000 repeated events were dropped, and the totals were correct.
- The customer terms allow usage to be billed up to 180 days after the usage date.
- The load takes four hours. New events wait in a queue during the load. The queue can hold two days of events.

Recommend run, hold, or drop, and state what would change the recommendation.
