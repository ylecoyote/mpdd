# Curlytron 1B: critique of moebot, registry check, additions

## Challenges to moebot
- **m1 remedy (revise).** A "separate account-wide slow-down" keyed only on the account is still a lever any outsider can hold down from many sources, so "the lock's dependency on mail disappears" does not yet mean the owner can get in (task.md:10, :18, :20). State the invariant: account-wide pressure never delays a device that has signed in to that account before, or set a maximum delay the product owner accepts. A new device stays exposed. *First Principles:* bound guessing without handing outsiders availability. *SRP:* one sign-in limiter. *DRY:* one place defines delay and clearing rules.
- **m2 remedy (revise).** A "much higher daily abuse ceiling" keyed on the address is the same trap with a larger number: a script can fill it, and the public page has no other check (task.md:20). Per-source limits do not stop many sources.
  - Simpler shape: no daily stop for the owner to run into; only a cooldown, short enough that whenever a request is suppressed, a usable link sent moments earlier is in or on its way to the owner's mailbox. Then an attacker's request delivers the owner's way in instead of using it up.
  - Conditions: newer links do not void older ones (m6 agrees), and cooldown plus mail delay stays under the 15-minute life. With last year's 8-minute worst case that means under 7 minutes; 5 is an Assumed example.
  - What it leaves open: mailbox flooding. At one mail per 5 minutes the ceiling is 288 a day per account, 748,800 across 2,600. Per-source and site-wide mail alerting is still needed, and a site-wide stop must not silently starve owners.
  - *First Principles:* the requirement is to bound mail volume, not to ration recovery. *SRP:* one reset component owns issue, cooldown and voiding. *DRY:* one rule links cooldown to link life.
- **m1/m4 assisted unlock (agree, with a limit).** task.md:23 currently forbids it, so it is a requirement change for a named decision-maker, not just an added feature. It should not be what closes F-01 or F-02.
- **m3, m6 (agree).** Consume only on a successful change, and do not void on request.
- **Arithmetic.** 13,000 attempts, 3.6 hours at 1/s, 22 minutes at 10/s, 20,800 requests and 0.24/s all check out. Coverage says nine supplied facts; there are ten (task.md:16-25), and the findings do not appear to miss one.

## Registry check
F-01 to F-07 and F-09 to F-15 keep the meaning of my findings, with two small losses:
- F-09 drops my c11 item "whether attempts on an already locked account count" (task.md:10).
- F-11 drops my c7 item on reusing the old password at reset (task.md:11).

Priorities: no change proposed. F-02 stays P0 only together with F-01: without a persistent lock, an exhausted cap denies only a user who has forgotten the password, which would be P1. F-14's remedy must be designed with F-02's, because tightening mail volume by a hard cap recreates F-02.

## New compact finding
- **n1** (P2, Assumed, confidence Low-Medium that it matters; task.md:10): the text does not say whether a locked (or throttled) account answers a correct and a wrong password the same way. If it differs, guessing can carry on against a locked account and the right password is revealed for use after unlock or elsewhere. Remedy: do not reveal password correctness while locked or delayed; gate case under F-10 or F-09.
