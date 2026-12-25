**Not ready to build. As written, anyone who can work out staff email addresses could lock staff out of their bookings and then use up the reset links that would let them back in. Replace rules 4 and 3, complete the rest of the text, and get the decisions below before approving it.**

## Why

1. **The lock in rule 4 can be turned against every user.** Five wrong passwords on a public page lock an account until a reset is completed. Addresses follow first name, last name and clinic domain, so they are easy to guess. An outsider could lock one account or all 2,600, and lock them again after each reset. Support cannot help, and staff have no other way to see the day's bookings.
2. **Rule 3 can close the only way out.** Three requests for someone's address, by an outsider or by the worried owner, use up 24 hours of links. The page shows the same message, and Support will see the lock but cannot unlock it or send a link.
3. **Removing the lock does not settle guessing.** With passwords only, you cannot both cap guesses against an account from any number of sources and guarantee that an outsider can never shut out a new or unrecognised browser. With delays per account and source (assumed: at most 15 minutes), each source still gets about 96 guesses per account a day, so 1,000 sources get about 96,000. You have to choose which risk to accept.
4. **The fix for rule 3 has a mail cost.** A 7-minute wait between links, with no daily stop, leaves at least 7 usable minutes after arrival if delivery stays within last year's worst of 8 minutes. But a sustained attack on all accounts could then send about 535,000 mails a day, against 7,800 under the current rule. Each targeted person would get about 206. If that slows delivery past 15 minutes, links arrive already expired.
5. **The text leaves security behaviour to the builders.** It does not say what uses up a link, whether older links die after a reset, how links are protected, when the failure count clears, or who is alerted during an attack.

## What to do

1. **Replace the lock with expiring delays.** Count failures per account and source address. While delayed, refuse at once with a retry time, without checking the password or extending the delay. Answer the same way for right, wrong and unknown accounts. Alert a named person, including on many accounts each getting a few guesses.
2. **Decide whether guesses per account need a hard cap.** I recommend one, applied only to browsers that have not completed a reset or sign-in for that account, **if** clinic browsers keep that mark overnight. The cost: a new or wiped device can be shut out during an attack, and the mark is one more credential to expire and revoke. If browsers do not keep it, use alerts only and have the owner accept the guessing risk in writing. One reviewer would ship the first version without a cap unless the owner requires one.
3. **Replace the three-a-day limit with the 7-minute wait**, after confirming mail capacity. Keep the 15-minute link life unless capacity fails; then lengthen both together, accepting that a leaked link stays usable longer. Add per-source limits and a send-rate alarm, and keep at most one unsent reset mail per account.
4. **Rewrite the remaining rules.**
   - A link is used up only by a successful password change, not by opening it or by a rejected password; expiry is judged when the password is submitted.
   - A newer request leaves older links working; a completed reset cancels all of them, and clears delays and the send wait.
   - Links are unguessable, stored hashed, built from a configured web address and kept out of logs.
   - Say how parallel attempts and requests are counted, what is logged, and what a refused user is told, in all three languages, without promising help that does not exist.
   - Name the common-password list, set a maximum length, and decide on passwords built from the user's name or reused.
5. **Decide on a Support recovery route.** I recommend a small one for individuals who cannot use email: a named role checks identity without the mailbox, issues a one-time credential for setting a new password, and the action is logged and notified. Also decide who can end sessions or disable a suspected account. This changes your stated Support restriction and creates a way in that someone could talk or abuse their way through. It will not cope with a mail outage affecting many people.
6. **Plan the switch from the six-year-old flow**: old links and addresses, existing locks, short passwords, open sessions, and a rollback that does not bring back the lock or the three-a-day limit.

## Do not go ahead until

**Before approving the specification:**
- The product owner has stated the attack to withstand, the delay limits, alert thresholds and the cap choice (actions 1 and 2).
- Clinics have confirmed peak sign-ins per network address, and whether browsers are shared or keep data overnight.
- The mail provider has confirmed capacity in writing, or the wait and link life have changed (action 3).
- A named decision-maker has approved or refused Support recovery and account disabling, accepting the gap if refused (action 5).
- The rules have been rewritten (actions 3 and 4).

**Before going live:**
- Tests show the owner can get in during an attack to the extent chosen, a whole clinic can sign in at peak, and simultaneous attempts cannot slip past limits.
- Tests show links, requests and messages behave as rewritten in all three languages.
- A flood test shows genuine links still arrive with usable time, and the named person receives alerts.
- The switch and rollback have been rehearsed (action 6), and any approved recovery route has been drilled.

## What would change this

- If the system were reachable only from clinic networks, the outsider attacks would shrink sharply, though someone inside could still make them. The specification says the pages are public.
- If clinic browsers do not keep data overnight, the recommended guessing cap should be dropped.
- If the mail service cannot carry the flood volume, the 7-minute wait with a 15-minute link does not hold.

This review read only the specification and its supplied facts; nothing was built, run or tested, and no mail provider or clinic was consulted. Three separate reviewer passes contributed, and their agreement is not proof. The numbers for delays and waits are proposals. Whether clinics need another way to see bookings when sign-in or mail fails, and whether sending the reset notice to the same mailbox as the link is acceptable, remain your questions. I can write up the full review record, which adds all 21 findings (8 of them lower priority), the disagreements and the detailed test cases.
