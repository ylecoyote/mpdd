# Review: retiring version 1 of the API

**Recommendation: do not approve.** Retiring version 1 is reasonable, but a 30 June shutdown breaks a written promise to 19 customers and would cut off customers and app users who may have no working alternative. Send the contract notices now, and approve a revised plan with a later date.

## What blocks approval

1. **Contracts.** 19 customers are promised six months' written notice. Notice given on 1 June allows withdrawal no earlier than about 1 December, and the plan gives them 29 days. Even notice given today only reaches about 20 November.
2. **Bulk export.** 57 of the 212 use it. Version 2 has no bulk export and no date for one. A link to the version 2 guide will not help them.
3. **The company's own mobile app.** About 6% of active users have a release older than 4.2, which calls version 1, and they cannot be made to update. The plan does not mention them.
4. **Reaching people.** The last email to all API customers bounced for 31 of the 212, about 15%. The plan relies on a single email.
5. **No easy way back.** The servers are removed the day after shutdown, so there is little time to learn what broke and switch version 1 back on.

## The business case

"Only 212 of 1,900" counts customers, not money. Those 11% bring in 38% of API revenue, about **$156,000 a month**. Removing the servers saves **$3,100 a month**. Not all of that revenue would be lost, but losing even 2% of it would cancel the saving.

"They have had long enough" does not answer this. Version 2 being available for a year is not notice that version 1 will end, and it does not supply bulk export.

## The problem a later date creates

Version 1's runtime gets no security fixes after **31 August**, but the contracts keep version 1 running until late November at the earliest. Postponing alone would leave it unpatched for about three months. The plan does not mention this, and it is a stronger reason to move quickly than the server saving.

Nobody has checked whether version 1 can move to a newer runtime. **Start that check now**, and decide by 30 June:

- **If it can move,** do so before 31 August.
- **If it cannot,** either have a named person with authority accept the risk in writing, with specific protections in place, or ask the 19 to agree in writing to an earlier date. An earlier date would still need answers for bulk export and app users. Do not assume the end of security fixes overrides the contracts.

## What I would approve instead

**One shutdown date of 30 November for everyone, with the conditions below.** A single date works without a per-customer switch, which version 1 does not have. The tradeoffs: version 1 may run unpatched for three months, and keeping the servers until mid-December gives up about $17,000 in savings, plus the cost of any runtime and migration work.

| When | Action |
|---|---|
| By 27 May | Send written notice to all 212, naming 30 November, by whatever method each contract requires. Tell bulk export users plainly that the replacement is not yet dated. |
| By 30 May | Confirm the notice has reached each of the 19. Fix bounced addresses and use account contacts or another route. If any of the 19 gets it later, move the date so they still have six full months. |
| By mid-June | Engineering reports on the runtime move. |
| By mid-June | Product commits to a bulk export date that leaves time to build and test (I suggest release by 31 August), or offers those 57 another tested route. |
| By mid-June | Find out what old app releases call and what their users would see on failure. Choose: keep those calls working, translate them to version 2 on the server if feasible, or knowingly accept the breakage. Ask users to update through whatever channels exist. |
| June to November | Use the usage records to track who still calls version 1 and contact them directly, more often as the date nears. Consider building a per-customer switch, so that customers not owed six months can be closed separately. |
| 30 November | Turn version 1 off, if the conditions are met. |
| Mid-December | Remove the servers, after at least two weeks in which version 1 can be switched back on. Keep them off or isolated if the runtime is unpatched. |

**Conditions for shutdown:** every contractual notice period has run, bulk export users have a workable route with enough time to use it, and the app decision has been carried out. If bulk export is going to miss this, escalate early: moving the date also extends any unpatched period.

## To confirm

- What do the 19 contracts count as written notice, when does the six months start, and do they impose other duties, such as security support?
- How many of the 19 also use bulk export or are among the bounced addresses?
- How much revenue do the 19 and the 57 each bring in?
- Do the usage records identify traffic from old app releases?
- Have any of the 212 already been told that version 1 would end?

The supplied facts do not answer these.
