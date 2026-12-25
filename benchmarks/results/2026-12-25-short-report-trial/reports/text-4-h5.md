**Do not approve the plan as written.** It gives 29 days' notice where 19 customers are promised six months, and it cuts off 57 customers' bulk export with nothing to replace it. Retiring version 1 is still reasonable: approve a revised plan that stops it on 1 December (a proposed date), with the conditions below. Do not wait for approval to start on the contract notices.

## Why

**1. The date breaks contracts.** 1 June to 30 June is 29 days. Valid notice received today, 20 May, would allow a stop about 20 November at the earliest; 1 December leaves a margin for proving delivery. This assumes the clauses run from receipt, which legal must check. Version 1 has no per-customer switch, so as things stand those 19 keep it on for everyone.

Do not send the 30 June email. Send one firm date now:

> "API version 1 will stop on 1 December. [Migration guide, contact.]"

The 19 get it in the form their contracts require. Bulk export users also get: "Version 2 has no bulk export today. We will tell you by 15 June what replaces it; do not assume a replacement until then." Do not write "no earlier than 1 December" unless legal confirms that it counts as notice.

**2. The money argues against haste.** The 212 are 11% of API customers but 38% of revenue: about $155,800 a month, against a $3,100 saving. Losing about 2% of that revenue would cancel the saving, if a departing customer takes all of its revenue with it. Keeping the servers from 1 July to 1 December costs about $15,500, before any runtime work. A year of version 2 being available is not notice.

**3. Some users cannot move yet.** 57 customers use bulk export. App releases before 4.2 (about 6% of active users) call version 1 and cannot be forced to update; what they do when it stops is unknown. Product should commit by 15 June to a replacement available by 1 September. The app team should list the calls old releases make and give each one a plan.

**4. A later date creates a security problem.** This is the strongest point for the original date: stopping on 1 December leaves version 1 without security fixes for about three months, unless it is moved to a newer runtime. Nobody has checked whether it can be. Study that now, with an answer by 10 June; an unfinished answer counts as no. On a no, a named executive decides by 17 June between paid extended support (if any exists) and a signed, time-limited unpatched period with protective measures. It does not mean shutting off on 31 August.

A per-customer gate is worth building only if the upgrade fails or slips, callers can be identified as requests arrive, it can be live before 31 August, and it would shut out enough callers to matter. It would not patch anything.

**5. Removing the servers on 1 July leaves no way back.** One day will not reveal monthly jobs. Turn version 1 off first and delete it later. The error and migration link must also come from something that stays up after the old servers stop, and that records who is still calling. After 31 August, restarting the old servers reopens the unpatched runtime, so only a named person should be able to do it, for a limited time.

## What to do

All dates here are proposed.

**Before approval**
1. Legal has read the 19 clauses (by 22 May) and confirmed that the notice and the 1 December date satisfy them.
2. The plan replaces 30 June with that date and the notices above.
3. It separates turning off from deleting, with the deletion conditions below.
4. It names one retirement owner, a product owner for bulk export, an app owner, and the executive for the runtime decision.
5. It includes the 15 June, 10 June and 17 June decisions, and says that a missed condition leads to an explicit decision: proceed, or announce a new date.

**Before turning version 1 off**
- Notice to all 19 proven six months old, or waived (send so it arrives by 31 May).
- All 212 reached or being followed up (3 June).
- A replacement or recorded decision for each of the 57 (1 September). If no replacement exists then, the executive chooses a temporary export off the old runtime, a later date or accepting the loss, and tells customers.
- Old app releases' calls served or their loss signed off, and their behaviour tested (1 September).
- Runtime upgraded, or the unpatched period signed for (31 August).
- Error response, its new responder and records, and the migration guide tested.
- Go/no-go on remaining callers, revenue at risk and support cover (17 November).

**Before removing the servers**
- At least 35 days since shutoff (not before 5 January), every attempted call explained, owner sign-off.

## What would change this

- **The contracts.** If they demand more than six months, a different form of notice, or treat changed behaviour as withdrawal, the date and options change.
- **The runtime study.** A workable upgrade removes most of the objection to a later date. If it fails and nobody will accept the exposure, seek waivers or another way to serve these customers early.
- **Earlier valid notice, or waivers from all 19.** Either could remove the contract objection, but not the export or app problems.

## Basis

This rests only on the plan and the facts supplied with it; no contracts, code or usage data were examined and nothing was run. The unknowns that matter most are the contract wording and whether version 1 can move to a supported runtime. I can write up the detailed findings, disagreements and test conditions if you want them.
