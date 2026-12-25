# Curlytron Phase 2

All numbers use Assumed parameters. All remedies are Proposed.

## I1: replacing rule 4
- **Deleting the lock also deletes the guess bound, and account+source delays do not restore it** (against larrynator 1B item 2 and l11's preferred key; task.md:10, :20). With a 15-minute delay ceiling, each source still gets about 96 guesses per account per day, so 1,000 sources get about 96,000. You cannot have all three of: a hard per-account guess ceiling against many sources, no outsider-triggered denial, and no extra proof (recognised device or second factor).
  - **Device recognition: conditional, revising my 1A baseline.** It is unnecessary only if the product owner accepts that guessing against one account grows with the number of sources, mitigated by the password rule and alerting. If they require a ceiling, the account-wide budget must apply to unrecognised devices only, so recognition (or a second factor) is then required. That is a gate decision, not an implementation detail.
- **Second-order failure of the delay, and how to fold it in** (task.md:7, :10, :12). If a delayed attempt answers generically (F-19), an owner with the right password thinks it is wrong, resets, and is still delayed unless reset clears it. State that a completed reset clears the account's delays. If recognition is adopted, make completed reset and successful sign-in the only ways to gain it, and password reset revoke all earlier recognitions: no separate enrolment path, one owner. Residual: at cut-over nobody is recognised, shared devices need per-account entries, and a new device under attack still waits.
  - Larrynator 1B item 6: the generic "reset or contact Support" text must not promise help that task.md:23 rules out.

## I2: cooldown, mail cost, recovery
- **The cooldown only works if mail stays fast, and its own volume threatens that** (task.md:8, :9, :19). With a 7-minute cooldown, a suppressed request at time t means a link was sent after t-7: it arrives by t+1 at the 8-minute worst case sent-to-arrival (at latest t+8), and lives past t+8, leaving at least 7 usable minutes after arrival. But a sustained sweep is 2,600 × 205.7 = about 535,000 mails a day (6.2/s), about 69 times today's 7,800 ceiling. If that pushes delay past 15 minutes, every link arrives dead and F-02 returns through the mail queue.
- **Lever nobody has used: link lifetime sets the mail ceiling.** Per-account maximum is about 1440 / (life - worst delay): life 15 gives about 206 a day, 30 gives about 65 (22-minute cooldown), 60 gives about 28 (52-minute). A longer life is a change to rule 2 and leaves a live link exposed longer, limited by single use and voiding on completion. I recommend deciding life and cooldown together, with about 30 minutes as the candidate to test against the mail quota.
  - **F-03 shrinks once the lock is gone:** a mail outage then affects only people who have forgotten their password, not everyone an outsider targets. A small, named, identity-checked manual procedure independent of the mailbox is enough (a change to task.md:23); it need not carry 2,600 people. If the lock stays, this conclusion does not hold.

## New material
No new finding. Two constraints for the record: F-01's remedy must state the accepted guess bound (F-06); F-02/F-14's must tie cooldown to link life and measured mail capacity.
