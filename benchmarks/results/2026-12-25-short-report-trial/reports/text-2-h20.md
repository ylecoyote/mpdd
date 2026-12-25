**Approve in part. Cut application, web request and build logs to 30 days, but keep payment access logs at 365 days. The proposal as written would permanently delete records that the card processor contract requires. The approved cut should not start until the checks listed under "Before 1 February" pass.**

## Why

- **Payment access logs cannot go to 30 days.** The contract requires 365 days, these logs have no other copy, and deletion cannot be undone. From 1 February, up to 335 days of required records would be destroyed. The yearly audit, which made 49 searches of older payment entries, would also lose data. Replacement wording: "Payment access logs are kept for at least 365 days. Application, web request and build logs are kept for 30 days."

- **Keeping them costs very little.** The log system can set a period for each type.

| Option | Storage cost per month once settled | Saving per year |
|---|---|---|
| Today: all four at 365 days | $3,650 | none |
| Proposal: all four at 30 days | $300 | $40,200 |
| Recommended: payment at 365, others at 30 | $333.50 | $39,798 |

- **Past use supports 30 days for the other three, with limits.** Of 5,200 searches in 12 months, the only ones reaching past 30 days were the 49 payment searches and 3 web request searches that counted monthly visits. The reporting system keeps those counts for five years, so use it for that task.

- **Late-discovered incidents are the remaining risk.** The longest of 14 incidents took 23 days from first event to end of investigation, using application and web request logs. That leaves seven days of margin, based on one year of history. An incident found late, or investigated for longer, could lose its earliest entries. Someone with authority over incident risk needs to accept this or choose a longer period. For example, 90 days for those two types would cost $555 more per month; 90 is an illustration, not a derived requirement.

- **The first deletion is large and one-off.** About 132.66 TB of application, web request and build entries aged over 30 days, up to 365, becomes deletable at once. A current investigation could lose what it needs, and a wrong setting could destroy payment records.

## What to do

### Before 1 February

1. **Protect payment records first (platform team, with a second person checking).** Set payment access to at least 365 days, read it back, and confirm that every source of payment access entries is filed under that type. If the system can preview deletions, no payment entry younger than 365 days may appear. If any of this fails, do not start any part of the cut.
2. **Get the incident-risk decision.** A named person, advised by the security team, accepts 30 days for application and web request logs in writing, or sets a longer period. They should know that copying logs when an incident opens cannot recover entries already deleted. Without a decision, those two types stay at 365 days.
3. **Protect current investigations (security team).** Confirm in writing that no open or under-review matter needs application or web request entries older than 30 days, or export those entries and check that they are readable. Recheck on 31 January; if needed entries cannot be preserved, delay the cut for that type.
4. **Apply the 30-day settings last.** Save them only after the checks above pass, and not before 1 February unless you have confirmed that saving early deletes nothing early. Read back all four periods against the approved values.
5. **Record a baseline.** Note the number of payment access entries for each completed day in the past 365, so the first deletion can be checked.

### After the first deletion run

- **Recount the payment entries (platform team).** Every day still within 365 days must have the same count as before. If not, stop further deletion, restore from a copy if one exists, and tell whoever owns the card processor contract.

### Later, not blocking

- Ask the security team to copy or hold relevant application and web request entries when an incident opens, if the system allows it. This helps long investigations only.
- Record the 365-day payment minimum and its reason beside the settings, and check the oldest payment entry monthly. Repeat the payment protection check after any retention change or system upgrade.
- Optionally, before the change, export the payment history to restricted storage until the recount passes (at most about 1.46 TB, $36.50 a month). This would make a wrong setting recoverable, if export is possible.

## What would change this

- **Full approval:** the card processor amends the requirement to 30 days or less, or a verified copy of payment records is kept for 365 days elsewhere. The yearly audit's need would also have to be met or dropped.
- **Longer application and web request retention:** evidence of incidents needing logs older than 30 days.
- **Rejection for now:** payment access cannot be reliably held at 365 days while other types are cut.

## Basis

This rests on reading the supplied proposal and facts, with cost arithmetic; no system was inspected and none of the checks has been run. The biggest unknown is how often an incident would need logs older than 30 days; it is also unknown whether the system can preview, hold or export, or deletes as soon as a setting is saved. A fuller review record is available on request.
