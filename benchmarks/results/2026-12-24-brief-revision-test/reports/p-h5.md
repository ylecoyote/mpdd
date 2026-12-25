# Review: Retiring version 1 of the API

## Recommendation: do not approve

Retiring version 1 is a reasonable goal, but this plan would break contracts, cut off customers who have nowhere to move, and break some of the company's own app users. It does all that to save $3,100 a month.

## Blocking problems

1. **It breaks the notice promised to 19 customers.** They are owed six months' written notice. The plan gives 29 days. Even notice delivered today, 20 May, would not allow withdrawal before 20 November. Check what each contract counts as "written notice"; email may not qualify.

2. **57 customers cannot fully migrate.** They use bulk export, which version 2 lacks and which has no delivery date. More notice alone will not fix this.

3. **The company's own app would break for some users.** Releases before 4.2 call version 1 (about 6% of active users), and the app cannot make them update. An error linking to the version 2 guide does not help an app user.

4. **The revenue exposure dwarfs the saving.** The 212 customers bring in 38% of API revenue: about $155,800 a month, or $1.87 million a year. The saving is $37,200 a year. Not all of that revenue would necessarily be lost, but losing 2% of it would cancel the saving.

5. **The announcement may not reach people.** The last email bounced for 31 of the 212 (about 15%).

6. **Removal on 1 July leaves no practical way back.** If something important breaks on 30 June, the servers are gone the next day.

## The author's argument

"Only 212 of 1,900" counts customers, not their weight: 11% of customers, 38% of revenue. Version 2 being available for a year is not the same as telling customers version 1 will end, and the facts supplied show no earlier notice. For the 57 bulk export users, version 2 is not yet a full replacement.

## The deadline the plan does not mention

Version 1's runtime gets no security fixes after **31 August**. The earliest contractual retirement is about three months later. This is a real reason to move quickly, and it is not solved by the plan's dates unless the company is willing to break the 19 contracts.

**Start investigating a move to a newer runtime now.** Its feasibility and cost are unknown. If it cannot be done by 31 August, a named owner must decide how to reduce and accept the security risk, or obtain written agreement from the 19 to move earlier.

## What to do instead

Recommended: keep version 1 running, move it to a supported runtime, and retire it no earlier than **30 November**. The main trade-off is that you pay for the servers for about five more months (about $15,500), plus the unknown cost of the runtime move and replacing bulk export.

**Before the end of May**
- Get a product commitment and date for bulk export in version 2, early enough for the 57 to migrate. If product cannot commit, decide how they will keep that function, and do not promise a shutdown they cannot meet.
- Deliver formal written notice to the 19, by 29 May if the date is to be 30 November. Confirm delivery.
- Tell the other version 1 users the date and the bulk export plan.
- Repair bounced contacts, and use account managers or another channel where email fails. Track acknowledgements.

**June to August**
- Complete the runtime investigation and, if feasible, the move.
- Use the usage records to see who is still calling, how often, and whether they are migrating. Contact the largest and the contracted customers directly.
- Decide how to support old app releases: for example, keep the calls they need working through a compatibility layer on a supported runtime. Shipping another app release alone will not move people who do not update.

**Before shutdown**
- Require all of these: notice periods expired, bulk export available with time to migrate, the old app problem resolved, and remaining usage reviewed.
- Do not run test outages during the notice period without checking the contracts. With no per-customer switch, they would hit everyone, including the 19.

**After shutdown**
- Keep the servers restorable for an agreed period (for example, 30 days) before removing them.

30 November is a floor, not a guaranteed date. It should move if bulk export or the app problem is not resolved, unless the company provides another route for those users.

## Questions to answer before resubmitting

- What do the 19 contracts require for notice, and were any of these customers already notified?
- How much do the 19, the 57 and the bounced addresses overlap, and what revenue does each group carry?
- What stops working in old app releases if version 1 is off, and can they display an update message?
- What would a runtime move cost, and how long would it take?
- Would a per-customer switch be worth building, so that migrated customers can be turned off while others stay on?
