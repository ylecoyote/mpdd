# Moebot 1A (artifact mode, task.md as supplied; text review, nothing executed)

**Advice: not ready to build.** Rules 3 and 4, together with the no-Support-recovery fact, let an outsider keep staff away from the day's bookings. That needs a specification change, not an implementation detail. Verdict support: Requirements-Reviewed.

## Expanded findings

### m1. Anyone who knows staff names can lock accounts, up to all of them
Basis: mechanism Observed (task.md:10, 17, 18, 20, 22, 23); attack occurring Inferred. Confidence High. Priority P0.
- **Anchor:** five wrong passwords lock the account across all sources; only a completed reset unlocks; the sign-in page is public with no other check; addresses are first.last@clinic-domain; Support cannot unlock.
- **Failure:** 5 requests per account. All 2,600 accounts = 13,000 requests; at an assumed 1/s that is 3.6 hours, at 10/s about 22 minutes. Run overnight, staff arrive locked out (yesterday's 10-hour sessions may have expired; this depends on start time). Each must do an email reset before seeing bookings. The attacker can lock again with 5 more requests, including between a completed reset and the next sign-in.
- **Blast radius:** bookings unavailable per person or clinic-wide. Honest typos trigger the same path. No staff-side fallback exists (task.md:17).
- **Unknown:** how widely staff names are known; whether a reset signs the user in directly (if not, the re-lock race applies).
- **Remedy:** replace the hard lock with a temporary, escalating delay that expires on its own, keyed so that one source's failures do not shut out the owner (for example per account plus source, with a separate account-wide slow-down against distributed guessing). Delay values are open decisions. Alert on many accounts failing together. An audited Support unlock is useful backup but is not enough alone: it does not scale to a mass lock and adds a social-engineering target.
- **Principle check:** the requirement is to limit guessing, not to deny the owner. The sign-in authority should own one throttle policy. The lock state, its reset-only exit and its dependency on mail disappear.

### m2. The link cap removes the only way out of a lock
Basis: Observed (task.md:9, 10, 20, 23); sequence Inferred. Confidence High. Priority P0.
- **Failure:** anyone can request a reset for any address. Attacker requests 3 links for a victim (say overnight; all expire after 15 minutes), then sends 5 wrong passwords. The owner requests a reset: same message, nothing sent (task.md:9), no Support path (task.md:23). Locked for up to 24 hours. Repeating as each slot frees keeps it that way indefinitely.
- **Cost:** per account per day 3 + 5 = 8 requests; all 2,600 = 20,800, about 0.24 requests/s averaged over 24 h.
- **Without an attacker:** a slow email (task.md:19) leads a user to press the button again; three impatient tries spend the whole day's allowance. The identical message means they cannot tell, and Support sees the lock but the spec gives it no view of the cap.
- **Remedy:** replace 3-per-24h with a short minimum interval between sends plus a much higher daily abuse ceiling (values open), plus per-source throttling on the reset page. Keep the identical message, but word it to say a link may take some minutes and repeat requests may not send another. Fixing only m1 or only the cap still leaves part of the trap; fix both.

### m3. "Works once" does not say what uses the link up
Basis: text gap Observed (task.md:8, 11); failure Assumed (depends on mail filtering and implementation). Confidence Medium. Priority P1.
- **Failure:** if opening the link consumes it, a mail link scanner or a preview can burn it before the user clicks. If submitting a rejected password consumes it (rule 5: under 12 characters or common), the user needs another link and spends another of the three.
- **Blast radius:** with m1 and m2, a locked user can exhaust all three links without ever resetting.
- **Remedy:** opening shows the form only; the link is consumed atomically by a successful password change; rejected passwords leave it valid until expiry. **Fact needed:** whether clinic mail scans or prefetches links.

## Compact entries
- m4. task.md:10, 17, 19, 23. Recovery from a lock depends wholly on email: a mail outage or an inaccessible mailbox means no way in, with no operator override. Also unknown: whether staff can reach their mailbox without signing in to this system or before their shift. Inferred, High for the dependency. P1 (part of the m1 gate). Remedy: non-expiring lock removed; a defined, audited assisted-recovery path.
- m5. task.md:9, 20. The reset page is public with no per-source limit. A script can trigger 7,800 mails a day (2,600 x 3) to staff through the shared mail service, spamming them and possibly delaying real reset mail or hitting a quota (quota unknown). Inferred, Medium. P1.
- m6. task.md:8, 9. Not stated whether a new link voids earlier ones, or whether a completed reset voids all outstanding ones. Up to three can be live at once. Observed gap, High. P1. Remedy: completion voids all; state whether a new request does (voiding on request lets a stranger void the owner's link, so I would not).
- m7. task.md:9, 10. Both limits are counters; parallel requests can pass them if check and increment are not atomic. "In a row" also needs its reset rule (success clears the count; does time?). Inferred, Medium. P1.
- m8. task.md:8, 12. Link and session security is unstated: unguessable token, stored hashed, link host from configuration rather than the request's Host header, token kept out of logs and referrers. Observed gap; vulnerability Assumed. P1.
- m9. task.md:12, 23. The notice email does not say what an owner who did not reset should do, and no staff role can lock, unlock, end sessions or send a link. A suspected takeover has no stated response. Observed, High for the gap. P1.
- m10. task.md:7, 10. Enumeration: the identical message can be undone by response timing or by a lock message at sign-in that appears only for real accounts. Predictable addresses already limit the secrecy value. Inferred, Low-Medium. P2.
- m11. task.md:5, 21. No cutover plan from the six-year-old flow: outstanding old links, already-locked accounts, existing passwords under 12 characters, old entry points left reachable, rollback. Age alone is not a defect. Unknown, needs the current flow's behaviour. P2 (make it a release gate).
- m12. task.md:11. "Common passwords" list is not named; no maximum length or paste rule; "12 characters" needs a counting rule for non-ASCII input in a three-language product. P2.
- m13. task.md:24. Which language the email and the notice use is not stated, and the identical-message rule must hold in all three. P2.
- m14. task.md:10, 12. No logging or alerting on locks, cap hits or reset spikes is specified, so a mass lockout is discovered by staff phoning in. Observed gap. P1.

## Concession
The 15-minute lifetime is not disproved by the supplied data: the slowest mail took 8 minutes (task.md:19), leaving 7. About 8% (1 in 12) took over 5 minutes, so expect repeat presses (that is the harm, via m2). Last year's maximum is not a bound on next year's. Keeping sessions open through a lock (task.md:22) also limits damage, but not past expiry. Ending sessions on reset (task.md:12) is sound.

## Facts needed
Staff start times and shift spread relative to the 10-hour session; how staff reach work email; mail service quotas and any link scanning; whether reset auto-signs-in; current flow's behaviour; any infrastructure rate limiting (task.md:20 says there is none).

## Coverage
- Inspected: all six rules and all nine supplied facts in task.md.
- Considered: lockout abuse, cap exhaustion, their combination, mail delay versus expiry, link consumption, concurrency, token handling, enumeration, mail flooding, recovery and Support path, cutover, password policy, languages, observability.
- Skipped: code, runtime, infrastructure and mail configuration (none exist or were supplied); regulatory requirements (none supplied); multi-factor authentication (not asked for; no evidence to require it here); team capacity estimate (no effort data; five developers noted, remedies kept small).
