# 1A: larrynator

**Position: not ready to build.** Rules 3 and 4 let an anonymous person keep any staff member, or all of them, out of the system, with no recovery path. Change the lock and recovery design first; then close the token and state-transition gaps.

## Expanded findings

### l1. Anyone can lock any account, or all of them
- **Anchors:** task.md:10, :17, :18, :20, :22, :23.
- **Invariant violated:** an unauthenticated party must not be able to remove a legitimate user's ability to sign in.
- **Failure state:** addresses follow first.last@clinic-domain (:18), the sign-in page is public and unthrottled (:20), and five wrong passwords lock across all networks (:10). 5 x 2,600 = 13,000 requests locks every account. At an assumed 10 requests/s that is 1,300 s, about 22 minutes. Locked staff cannot start a session and have no other way to see the day's bookings (:17, :22). Support can see the lock but cannot act (:23). After a reset, five more requests lock the account again.
- It needs no attacker to occur in small form: mistyping, or (assumed) a device retrying a stale password, also locks.
- **Basis:** Observed (rules), Inferred (abuse; needs only a list of staff names). **Confidence:** High. **Priority:** P0.
- **Remedy:** replace the reset-only lock with a self-expiring delay or throttle, plus per-source limits on the sign-in page. State when the failure counter clears (success, completed reset, expiry). Residual: a distributed source can still slow one targeted account, so set the delay ceiling against the start-of-day need. A Support unlock is a useful backstop but not the fix: it does not stop an immediate re-lock, and it adds a social-engineering surface that needs an identity check and an audit record.

### l2. The three-link cap lets the same person close the only recovery path
- **Anchors:** task.md:8, :9, :10, :20, :23.
- **Invariant violated:** every locked legitimate user must have a reachable way out.
- **Failure state:** the attacker submits the victim's address three times (at night, so the links expire 15 minutes later, unused), then sends five wrong passwords. In the morning the victim is locked, asks for a link, sees the normal message (:9) and receives nothing. Only a reset unlocks (:10) and Support cannot send a link (:23). Assuming a rolling 24-hour window, repeating each request as its slot frees keeps this up indefinitely: 3 + 5 = 8 requests per account per day, 20,800 per day for all accounts, about 0.24/s.
- **Basis:** Observed (rules), Inferred (sequence). **Confidence:** High. Whether the window is rolling is unspecified. **Priority:** P0 (with l1).
- **Remedy:** replace the 24-hour allowance with a short cooldown (for example one per few minutes) and a much higher daily ceiling, add per-source limits on the reset page, and provide an audited Support action that sends a link to the registered address only. Say on the page, to every visitor alike, that requests are limited and whom to contact; this does not reveal whether an account exists. Residual: the attacker can still fill the victim's mailbox up to the ceiling.

### l3. Link lifecycle is underspecified
- **Anchors:** task.md:8, :11, :12.
- **Invariant violated:** after a password change, no earlier credential-changing capability survives; a link is spent only by a successful change.
- **Failure state:** up to three links can be live (:9). The spec does not say that a completed reset, or a newer request, voids the others. :12 ends sessions, not links. Someone who can read an older message can reset again inside its 15 minutes. It also does not say what "works once" counts: if opening the page spends the link, a mail scanner that follows links (assumed possible, not a supplied fact) or a password rejected under rule 5 burns it, and each retry costs one of three slots.
- **Basis:** Observed (omission), Inferred/Assumed (effect). **Confidence:** High for the omission, Medium-Low for the scanner case. **Priority:** P1.
- **Remedy:** consume the link atomically only when a valid new password is submitted; void all other links on completion; state whether 15 minutes is tested at page open or at submit (request time to submit is what :8 reads like).

## Compact entries

- **l4. Password guessing across accounts is unbounded.** :10, :20. The lock is per account. Four guesses on each of 2,600 accounts is 10,400 guesses without a lock; if a successful sign-in resets "in a row", the daily sign-in (:17) renews the allowance. Basis Inferred; confidence Medium (counter reset unspecified); P1. Remedy: per-source and global failure limits with alerting. Same throttle owner as l1.
- **l5. Easily guessed passwords pass rule 5.** :11, :18. "firstname.lastname" or the address itself can exceed 12 characters and need not be on a common list. Inferred; Medium; P2. Remedy: also reject values derived from name, address, clinic or product. Also state a maximum length (generous), how characters are counted, and which list is used, including for the three languages (:24).
- **l6. Existing passwords and cut-over are not addressed.** :5, :11, :21. Unknown: whether existing passwords, live sessions, outstanding old links and locked accounts carry over, and whether the old flow is switched off. Assumed; Low on consequence; P2. Needs: migration facts.
- **l7. Locks and resets leave nobody informed.** :10, :12, :23. No notice on lock, no stated record of lock/request/reset events, no alert on a mass lock, no stated sign-in message telling a locked user to reset. Such a message must not reveal whether an account exists (compare :7). Observed omission; High; P1 for mass-lock alerting, else P2.
- **l8. "Same message" does not guarantee "no disclosure".** :7, :18. Response time can differ if mail is sent inline; the sign-in page's lock behaviour is unspecified and could show which addresses exist. Addresses are guessable anyway (:18), so the value at stake is modest. Assumed; Low; P2. Remedy: send asynchronously and treat unknown and known addresses alike on both pages; check translations (:24) keep the sameness.
- **l9. Token security properties are absent.** :8. Nothing on unguessable random value, stored only as a hash, kept out of logs and referrers, link host taken from configuration and not from the request. Observed omission; High that it is unstated, unknown whether the team would do it anyway; P1 as written requirements.
- **l10. One recovery channel.** :10, :19. If the mail service or the user's mailbox is unavailable, locked users stay locked. Whether mailbox access depends on this system is unknown. Inferred; Medium; P1, resolved by the Support path in l2 only if Support has another verified way to restore access.

## Conceded / not a finding
- The 15-minute limit is compatible with last year's delivery figures (:19): worst case 8 minutes leaves 7. It is one year of history, not a guarantee. The "1 in 12 over 5 minutes" figure does not justify changing it.
- :12 ending sessions and notifying by email is sound. A lock not ending open sessions (:22) limits mid-day harm to at most the remaining session (10 hours or less); it does not help the next start of day.

## Facts needed
Whether the 24-hour window is rolling; counter reset rule; whether newer links void older; any controls outside this spec (WAF, network restrictions); any administrator unlock path; mail-access dependency; existing-account migration; whether accounts are shared between devices; clinic opening pattern.

## Decision gates (adoption; all Proposed, none executed)
- G1 (l1, l2, l10): written abuse walk-through shows no sequence of anonymous requests keeps a legitimate user out past an agreed maximum delay. The product owner must set that number.
- G2 (l3, l9): state table for link issue, open, reject, consume, void and expire, with each rule stated.
- G3 (l4, l7): named limits and alert owner.

**Principle check for the l1/l2 remedy:** the requirement is bounding online guessing without giving outsiders control of availability; one sign-in throttle component should own attempt limits and one reset component should own link issue and voiding. No existing implementation to check for duplication (nothing built). A Support unlock adds an authority and audit duty; justified only as backstop.

## Coverage
- Inspected: all of task.md (rules 1-6, all ten supplied facts).
- Considered: lockout, recovery, request cap, token lifecycle, enumeration, password rule, sessions, mail timing, migration, languages, audit/alerting.
- Skipped: code and runtime checks (nothing built); external standards and browsing (not permitted); legal/clinical obligations; staffing capacity (five developers at :25, no capacity constraint stated).
