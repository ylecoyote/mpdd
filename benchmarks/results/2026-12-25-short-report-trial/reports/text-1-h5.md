# Retiring version 1 of the API: decision

**Do not approve the plan as written, and do not send the 1 June email: a 30 June shutoff breaks the six-month notice promised to 19 customers. Retire version 1 on a later firm date (proposed: 1 December), but only after the conditions below are met.** The new dates and waiting periods below are proposals, not supplied facts.

## Why

1. **The dates break contracts.** 1 June to 30 June is 29 days against six months promised. Valid notice received today would allow about 20 November; received on 1 June, about 1 December. With no per-customer switch, keeping version 1 on for these 19 keeps it on for everyone. Exact dates depend on contract wording not supplied.
2. **Some users cannot move in time, or at all.** 57 of the 212 use bulk export, which version 2 lacks, with no date. The company's own mobile app calls version 1 in releases before 4.2 (about 6% of active users) and cannot force an update. The other 193 customers without the six-month clause would also get only 29 days.
3. **The saving is small beside the revenue exposed.** The 212 bring in about $155,800 a month; removing the servers saves $3,100. Losing about 2% of that revenue would cancel the saving. This is exposure, not a forecast of loss.
4. **Waiting creates a security problem that nobody has assessed.** The version 1 runtime gets no security fixes after 31 August. A 1 December shutoff means 91 days unpatched unless version 1 can be moved to a newer runtime.
5. **The plan has no safety margin.** The last all-customer email bounced for 31 of the 212, and removing servers one day after shutoff leaves no practical way back.

## What to do

1. **Today, have legal read the 19 notice clauses, then send one firm date.** Check the form, recipient, period, and whether changed behaviour or missing bulk export matters. Send the 19 formal notice by the contractual method with proof of receipt, aiming for receipt by 31 May. 1 December holds only if every receipt allows it; otherwise move the date to the latest receipt plus six months (or what the clause requires) and tell everyone again. Avoid "no earlier than" wording unless legal approves it. A date can probably be moved later, but not safely earlier.
2. **Tell each group what applies to it.** All 212 get the same date, the version 2 guide and a named contact. Tell bulk export users plainly that version 2 has no bulk export today and that they will get an answer by 15 June; have account owners call the largest first, since a date without an answer may prompt them to leave. Fix bounced addresses. Send other key holders no shutdown notice unless their terms require it. Prompt app users to update if old releases can show a prompt.
3. **Start a time-boxed runtime study now, due 10 June; unfinished counts as "no".** A "yes" needs the upgrade finished and tested before 31 August. On "no", a named executive decides by 17 June between paid extended support (if it exists) and a signed, dated unpatched period with whatever protections can be shown to work. Do not rely on waivers: one waiver changes nothing while the switch is shared. Consider building a per-customer block only if the upgrade fails or slips, it can identify callers as requests arrive, it can be live before 31 August, and it would shut out a worthwhile number. It would not patch anything.
4. **Settle bulk export by 15 June.** Product names a replacement or alternative, available by 1 September. If it cannot, or misses 1 September, an executive chooses an interim export off the old runtime, a later date for everyone (with more unpatched time) or accepted loss of those customers, and tells them.
5. **Deal with the mobile app by 1 September.** List the version 1 calls old releases make, test what those releases do when calls fail or go unanswered, and for each call either serve it another way or have a named person accept the loss.
6. **Name a retirement owner now and decide go or no-go on 17 November.** Track remaining callers from usage records. If conditions are unmet, an executive shuts off as announced (only where contracts allow) or sends a new date. No silent slip.
7. **Separate switching off from deleting.** At shutoff, disable version 1 and keep the servers restorable; rehearse a restore beforehand. Switched-off servers cannot return the promised error or record who called, so arrange something on a supported runtime to do both. Delete only after at least 35 quiet days (no earlier than 5 January), longer if monthly callers need it, with every attempted call explained. A restore after 31 August brings back the unpatched runtime and needs a named executive's time-limited approval.

Keeping the servers from 1 July to 1 December gives up about $15,500 of savings, before runtime work or later server costs.

## Do not go ahead until

**Send the notice:** the 19 clauses are read and the message meets them (1).

**Rely on the new date:**
- valid proof of receipt or a signed waiver from all 19 (1);
- all 212 confirmed reached or assigned a follow-up owner, by 3 June (2);
- the runtime route and any unpatched period signed off, and the per-customer block decided (3);
- the bulk export answer given (4).

**Shut off:**
- an outcome recorded for every bulk export user (4) and app call (5);
- by 1 November, every version 1 route tested to return the error with a working link and record the caller after the old servers stop, and the version 2 guide followed successfully by someone;
- the go or no-go review passed, with support cover, each remaining caller's outcome and the revenue at risk signed off (6).

**Delete the servers:** the quiet period has passed and every attempted call is explained (7).

## What would change this

- **The contracts:** a different notice form, period or counting rule would move the date. Notice already validly given, or waivers from all 19, could allow an earlier one, though bulk export and the app would still need answers.
- **The runtime study:** a quick upgrade removes most of the pressure from the later date. No upgrade and no extended support makes the unpatched period the central risk, to be accepted or avoided explicitly.

## Basis and limits

This rests on reading the plan and the supplied facts only. No contracts, code, usage data or running system were examined, and nothing was tested. Migration effort, support capacity, likely customer losses and upgrade feasibility are unknown. One reviewer would have allowed bulk export until 1 October, not 1 September, before forcing a decision; that gives more time to build but less for customers to move. The point that switched-off servers cannot answer or record calls was added at the end and was not challenged by the other reviewers. I can provide the full review record, which adds the findings, evidence, test plan and disagreements, including four lower-priority points.
