# Adjudication and Materiality Lock (after 1B)
Anchors task.md:7-12 and 16-25 were re-read by the orchestrator. Principle assessment is written before each ruling.

A1. Sign-in control (F-01, F-06). First Principles: the requirement is to bound guessing; the reset-only lock compensates by disabling the account, which gives that power to anyone. SRP: one sign-in limiter owns attempt counting and delay. DRY: nothing built; one definition of delay and clearing rules.
 - Challenge (curlytron, moebot): a delay or limit keyed on the account alone can be held by an outsider. ACCEPTED. An expiring delay is not enough by itself.
 - Challenge (larrynator): "removes the lockout class" is overstated; new and unrecognised devices stay exposed. ACCEPTED.
 - Challenge (larrynator): recognised-device allowance should be conditional, not baseline. Left open for phase 2.
 - Challenge (moebot): a global limit that refuses sign-ins recreates F-01. ACCEPTED.
A2. Send limit (F-02, F-14). First Principles: bound mail volume, not ration recovery. SRP: one reset component owns issue, cooldown, voiding. DRY: one rule ties cooldown to link life.
 - Challenge (moebot, curlytron): any account-wide daily stop, however high, can be filled by an outsider. ACCEPTED: cooldown with no daily stop, at most about 7 minutes (15 - 8 observed). Residual mailbox flooding about 205 mails a day per targeted account at 7 minutes (288 at 5).
A3. Recovery path (F-03). Challenge (larrynator, moebot): "Support sends a link" does not help a mail or mailbox outage, cannot carry 2,600 at once, and changes supplied fact task.md:23. ACCEPTED. Curlytron: not to be what closes F-01/F-02. ACCEPTED.
A4. Link voiding. Do not void older links on a new request; void all on completion. No dissent.

Lock (two issues):
 I1 (F-01, F-06, F-18, F-19): what replaces rule 4 so that an outsider cannot keep the owner out, guessing stays bounded, and a clinic sharing one address is not blocked. Includes: is device recognition needed; what happens to a new or unrecognised device under a distributed attack; what guess bound results.
 I2 (F-02, F-03, F-04, F-14): send cooldown, its mail-volume cost, and the independent recovery path.
