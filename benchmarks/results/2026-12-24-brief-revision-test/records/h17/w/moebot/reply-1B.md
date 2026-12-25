# Moebot 1B: critique of larrynator

I agree with l1, l2 and l3 as findings, and with the arithmetic in l1, l2 and l4 (13,000 requests / 10 per s = 1,300 s). The challenges are to the remedies and gates.

1. **l2 remedy, "much higher daily ceiling".** While any account-wide daily ceiling exists and a lock still needs a link, the trap is only slower to spring: at an illustrative 20 per day with a 3-minute cooldown, an outsider spends the allowance in about an hour. The fix depends on l1's lock removal; if a reset-only lock stays, the link limit must be a cooldown with no daily hard stop (at 7 minutes or less, 15 minus the worst observed 8, a recently sent link stays usable even under constant requests, at the cost of up to about 205 mails a day per targeted account).
2. **l1/l4 remedy, "per-source limits".** Clinic staff may share one outbound address (Assumed; needs network facts), and all sign in at the start of day (task.md:17), so a tight per-source block could shut out a whole clinic on a few colleagues' typos or one hostile device inside it. Limits need a recognised-device allowance or slow-down rather than block, sized from measured morning traffic.
3. **l4 remedy, "global failure limits".** A global limit that refuses sign-ins is a new shared failure domain: one attacker trips it and locks out everyone, which is F-01 again with one counter. Global counts should drive alerts and added friction only. Principle check: one sign-in throttle should own this (agreed with l1); the requirement is to bound guessing, and no limit keyed wider than the attacker's own traffic should be able to deny an owner outright.
4. **l1 remedy, "self-expiring delay".** A delay keyed on the account alone can be held permanently by repeating failures, so "self-expiring" does not by itself restore access. The key has to separate the attacker's traffic from the owner's, which l1's text does not state.
5. **l2/l10 remedy, Support sends a link.** This changes a supplied fact (task.md:23), which is a legitimate recommendation but should be labelled as one; it also cannot carry a mass lock (up to 2,600 people at start of day) and does nothing in a mail outage, so l10 is not resolved by it.
6. **G1.** "No sequence of anonymous requests keeps a legitimate user out past an agreed maximum delay" cannot be shown against a distributed attacker without a stated attacker model (rate, number of sources, known or unknown device). Add that model to the gate.
7. **Gate coverage.** G1-G3 have no criterion that fails for mail outage or unreachable mailbox (l10) or for cut-over (l6). l10 needs its own recovery-path decision.
8. **l7 remedy, notice on lock.** Lock notices are attacker-triggered mail (up to 2,600 per sweep, repeatable) on the same service that carries reset links; rate-limit them per account.

## Registry check
- F-01, F-03, F-04, F-05, F-07, F-09, F-12, F-13, F-16 keep my meaning.
- F-02 drops one part of m2: Support can see the lock but the spec gives it no view of the send cap, so it cannot explain the silence.
- F-14 drops one part of m5: the flood may also delay genuine reset mail (not only reach a quota).
- F-08 drops "session" from m8's heading; no content lost.
- Correction to my own coverage line: task.md supplies ten facts (task.md:16-25), not nine.

## New material
No new finding. Priorities: none I would change. F-02 should stay P0 but its remedy should be recorded as dependent on F-01's.
