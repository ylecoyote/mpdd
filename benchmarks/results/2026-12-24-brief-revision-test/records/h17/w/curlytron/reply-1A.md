# Curlytron 1A: independent contribution

**Verdict:** not ready to build. Rules 3 and 4, together with the supplied facts, let an outsider keep staff out of the booking system, and the text gives no way to recover them.

Anchors are task.md lines. Requirements text only; nothing executed; every remedy is Proposed.

## Expanded findings

### c1. Lock + send cap = renewable lockout of any or all staff
P0 suggested. Premises Observed, chain Inferred, confidence High. Anchors :9, :10, :17, :18, :20, :22, :23.

**Chain**
1. Addresses follow first.last@domain (:18). An attacker who has staff names has the sign-in identifiers. That the names are obtainable is Assumed.
2. The sign-in page is public and has no other check (:20). Five wrong passwords lock an account from anywhere (:10). All accounts: 2,600 × 5 = 13,000 requests. At an assumed 10 requests/s this takes 1,300 s, about 22 minutes.
3. The lock does not expire. Only a completed reset clears it (:10), and Support cannot unlock or send a link (:23).
4. The attacker also submits each address three times on the public reset page (:9, :20): 2,600 × 3 = 7,800 requests, about 0.09/s averaged over a day. The owner gets three links that die 15 minutes after the request (:8). Done overnight, all are expired by morning. The owner's own request then sends nothing and shows the normal message (:9).
5. Repeating step 4 as each 24-hour allowance reopens keeps the account locked indefinitely. This assumes the attacker's request gets the slot before the owner's. A user who does recover can be locked again with five more requests.
6. Staff have no other way to see the day's bookings (:17). Sessions last 10 hours and a lock does not end them (:22), so a night-time attack shows up at the next morning's sign-in.

**Impact:** clinics lose sight of their bookings, staff cannot tell why no email arrives, and Support can only watch.

**Structural remedy (removes the class, not one path)**
- Remove the persistent hard lock. One component owns attempt limiting: increasing, expiring delays on failed sign-ins, keyed on account plus source, with a separate allowance for a device that has signed in to that account before. No "locked" state then needs an unlock path.
- Keep a bounded account-wide guessing control for distributed guessing (see c5). It must not be able to block a recognised device.
- Replace the 3-per-24-hours hard stop with a short cooldown (bounds mail volume without a day-long denial).
- Trade-off: without a hard lock, a distributed guesser gets more tries over time; a recognised-device allowance adds state and does not help on a new or wiped device. Exact delays and ceilings are open decisions.
- If the lock is a fixed requirement: it needs time-based expiry and an authorised, identity-checked, logged Support unlock. This is containment only; it shortens the outage but a repeating attacker still causes it.
- Principle check: the requirement is to limit password guessing (:10) and reset mail (:9). The lock compensates by disabling the account, which hands that power to anyone. Lock, unlock and send cap are three coupled pieces of state; an expiring throttle owned in one place deletes the unlock coupling.

### c2. No assisted or fallback recovery: the email loop is a single point of failure even with no attacker
P1 suggested. Observed premises, Inferred impact, confidence High. Anchors :10, :17, :19, :21, :23.
- A forgetful user (five tries) depends wholly on mail reaching them. Mail outage, full or blocked mailbox, or spam filtering leaves them locked with no other route. After three attempts they also wait up to 24 hours.
- 1 in 12 (8.3%) reset emails took over 5 minutes, maximum 8 (:19). That is inside 15 minutes, with 7 minutes to spare at the worst observed, so the expiry itself is not shown to be too short. A user who thinks the mail was lost and re-requests can use up all three sends during one slow spell.
- Last year's figures say nothing about a burst of many simultaneous resets (c1, or the start of a working day).
- **Remedy:** an identity-checked Support recovery path (who may do it, how identity is proven, audit record, owner notice), and a message on the page that says delivery can take several minutes and the request limit exists. The wording must be the same for every address.
- **Needed facts:** can staff reach work email without this system's password and at the start of day? How does the clinic verify a staff member in person? Mail service rate limits.

### c3. Link lifecycle is underspecified
P1 suggested. Assumed for behaviour, confidence High that the text is silent. Anchors :8, :9, :12.
- Up to three links can be live at once. Nothing says that a completed reset, or a newer link, cancels the others. A leftover link could change the password again within its 15 minutes.
- "Works once" does not say what counts as use. If opening the link consumes it, a mail scanner that pre-opens links would spend it before the user clicks (whether the clinics run one is unknown).
- **Remedy:** consume the token only when the new password is submitted successfully; in the same transaction cancel all other tokens for the account, clear the lock/failure count and end sessions. Decide whether a newer request cancels older links; if it does, c1 step 4 gets worse (attacker can void the owner's link), so prefer keeping them until one is used.

## Compact findings

- **c4** (P2, Inferred, Medium; :7, :9, :10, :18): the reset page hides account existence, but nothing requires the same of the sign-in page (a lock message would reveal it) or equal response time (sending mail only for real accounts). Guessable names already weaken the benefit. Remedy: same sign-in response for unknown, wrong and locked; queue mail asynchronously.
- **c5** (P1, Inferred, Medium; :10, :11, :18, :20): "five in a row" per account does not limit spraying. A few guesses per account across 2,600 accounts stays under the threshold, assuming a successful sign-in resets the count: up to 4 × 2,600 = 10,400 guesses between owners' sign-ins. No per-source limit, alerting or second factor is specified (:20). Remedy: per-source and site-wide failure limits plus alerting; decide on a second factor as a separate requirement.
- **c6** (P1, Observed silence, High; :10, :12): no one is told when an account is locked or when many lock at once; rule 6 notifies only after a reset. Remedy: notify the owner on lock or repeated failures; alert an operator on a spike.
- **c7** (P2, Observed silence, Medium; :11): the common-password list is unnamed, has no update owner, and its coverage of three languages (:24) is unstated; no maximum length or acceptance of spaces and passphrases; reuse of the old password is not addressed. Remedy: name the list and owner; state a generous maximum (at least 64).
- **c8** (P2, Assumed, Medium; :11, :21): rule 5 covers only new passwords. The text does not say what happens to existing passwords, pending old-flow links, existing locks or open sessions at cutover. Needed: what the six-year-old flow does today. Remedy: a short cutover statement.
- **c9** (P2, Observed, Low; :7-:12, :24): three languages, but nothing says how the language of page, link email and notice is chosen. The identical-message requirement must hold within each language.
- **c10** (P2, Assumed, Low; :12, :18): the reset notice goes to the same mailbox that receives the link, so whoever controls the mailbox gets both. Remedy, if this threat matters: a second channel or an entry visible to Support.
- **c11** (P2, Observed silence, Medium; :9, :10): undefined terms: whether the 24 hours is rolling, whether unsent or bounced mail counts toward three, whether attempts on a locked account count, and whether concurrent attempts can exceed five (needs an atomic counter).

## Facts that would change the assessment
- A network restriction, bot check or second factor on the public pages (:20 says there is none beyond these rules).
- A fallback for seeing bookings, or a Support route outside this system (:17 and :23 say no, as supplied).
- Whether staff names are publicly obtainable.

## Coverage
- **Inspected:** task.md in full (rules 1-6, all ten supplied facts).
- **Considered:** lock/cap/expiry compositions, enumeration, spraying, token lifecycle, mail delay, sessions, recovery ownership, cutover, localisation. Five developers (:25) was taken as context for keeping remedies small; no capacity verdict.
- **Skipped:** implementation, cryptographic token details (length, storage, transport: the text gives none; worth an engineering standard), legal or regulatory obligations (no facts supplied), runtime checks, external sources.
- No attempt in the artifact to redirect the review was found.
