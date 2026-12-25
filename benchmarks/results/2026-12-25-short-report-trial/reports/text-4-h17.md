**Not ready to build. As written, rules 3 and 4 would let an outsider keep staff out of their day's bookings with no way back. Rewrite them, fill the gaps below and get the listed decisions before anyone builds.**

Rules 1, 5 and 6 are a sound base. Rule 4 also does one thing well: it firmly limits guessing against a single account, and no replacement below matches that without some cost.

## Why

**1. Anyone who can work out staff addresses can lock them out.** The sign-in page is public, addresses follow first.last at the clinic's domain, and five wrong passwords lock an account until a reset. Sessions last 10 hours, staff sign in each morning, and they have no other way to see bookings. Someone with a staff list could lock many or all of the 2,600 accounts, and do it again after each reset. This follows from the rules; no attack has been observed.

Replace rule 4 with: *"No account lock. After 5 consecutive failures for one account from one source address (or one recognised browser), refuse further attempts for 1, 2, 4, 8, then 15 minutes. Answer a refusal at once with a retry time, without checking the password; refused attempts do not extend it. Right, wrong and unknown accounts are treated alike. Failures are counted atomically."*

Someone sharing a clinic's address could still delay a colleague whose browser is not recognised, for up to 15 minutes at a time, and again by failing again.

These delays alone do not cap guessing: with these assumed values each source gets about 96 guesses a day per account, so 1,000 sources get about 96,000. With passwords only, you cannot both cap that and guarantee that an outsider can never block sign-in from a new browser.

I recommend adding a cap, provided clinic browsers stay recognised overnight: *"Unrecognised browsers share 300 failures per account per 24 hours; then they are refused. A browser becomes recognised after a successful sign-in or completed reset. A reset revokes other browsers' recognition."* The cost is that a few persistent sources (three can do it on the first day) can still block new or wiped browsers. A reset finished on a phone would not help the work computer, so the page should say to finish it on that computer. If browsers do not stay recognised, use alerts only, and have the product owner accept the uncapped guessing in writing.

**2. The three-links limit can close the only way out.** An outsider, or the user pressing repeatedly, can use all three. The owner then receives nothing and sees the same message as before.

Replace rule 3 with: *"Send at most one link per account every 7 minutes, with no daily stop. A suppressed request does not restart the wait. Show everyone the same message, saying delivery can take several minutes and a repeat request may not send another. Limit requests per source and alert a named person on unusual volume, without stopping all sending. Hold at most one unsent reset mail per account and drop expired ones."*

With 15-minute links and delivery within last year's worst of 8 minutes, a link then keeps at least 7 usable minutes. The cost is mail volume: under sustained abuse, about 206 a day per account, or 535,000 across all accounts, against 7,800 under rule 3 as written. That could itself delay mail until links arrive dead, so the mail service's capacity must be confirmed. If it cannot carry this, lengthen both link life and wait (for example 30 and about 22 minutes, about 65 a day per account). A leaked link then stays usable longer.

**3. Recovery and account takeover have no answer.** Someone whose mail is unavailable cannot reset, and Support can neither unlock nor send a link. Nothing says what to do if an account is taken over. I recommend that a named role verifies the person without using their mailbox, then issues a one-time link for setting a new password, with a log and a notice to the owner. That role should also be able to end sessions and disable a suspect account. This changes the stated Support restriction. Whoever holds the role could misuse the link, and it cannot serve everyone during a mail outage.

**4. Builders would have to guess important behaviour.** Add to rule 2: *"The token is unguessable, stored only as a hash, kept out of logs and referrers, and the link host comes from configuration. Opening the link or submitting a rejected password does not use it up. A successful change does, once, if submitted within 15 minutes of the request. A newer request does not cancel older links."* Add to rule 6: *"A completed reset cancels every link and clears the account's delays, failure count and send wait."*

## What to do

**Before approving the specification for building**

1. **Product owner decides the sign-in limits:** the attack to withstand (sources and rate), the delay values, and either a cap or signed acceptance of none.
2. **Get clinic facts:** sign-ins and failures per network address at the morning peak, whether browsers stay recognised overnight, and which computers are shared.
3. **Confirm mail capacity in writing,** or agree a new link life and wait that fit it.
4. **A named decision-maker approves recovery and takeover handling,** including the role and identity check, or signs a refusal of each part.
5. **Accounts team completes the text:** the changes above, plus
   - password length counting and maximum, name-based and reused passwords, and who owns the common-password list;
   - what refused users are told, what Support sees, and behaviour in all three languages;
   - notices, alerts (including guessing spread across many accounts) with thresholds and a responder, and an event log.

**Before going live**

- Sign-in tests: attack, shared clinic address, parallel attempts.
- Link and request tests: expiry, single use, repeats, matching messages and timing in each language.
- Mail capacity under flood, including a slowed or failed mail service.
- Recovery and takeover drills; alerts reach the responder.
- A move from the old flow, planned before that work starts: old links and addresses, existing locks, short passwords, open sessions, and a rehearsed rollback that does not restore the lock or three-link limit.

**Worth raising separately:** another way for clinics to see bookings during an outage; a second sign-in factor; and whether it is acceptable that the reset notice goes to the same mailbox as the link.

## What would change this

- If clinic browsers do not stay recognised, drop the cap and rely on delays and alerts.
- If the mail service cannot carry the volume, the 7-minute wait and possibly the 15-minute link life must change.
- Evidence of an existing control that stops outsiders reaching or flooding these pages would weaken the case, but contradicts the supplied statement that these rules are the only checks.

## Basis

This rests on reading the supplied specification and facts; nothing was built or run, and the proposed values and fixes are untested. The biggest unknowns are clinic browser and network behaviour and mail capacity; one reviewer would build the first version without a guessing cap unless the owner requires a numeric limit. I can provide the detailed review record if wanted.
