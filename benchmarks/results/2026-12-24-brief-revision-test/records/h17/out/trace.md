# Trace (Mode A, relayed isolated workers: larrynator, curlytron, moebot)

## Phase 1A
- packet: w/larrynator/packet-1A.md | reply: w/larrynator/reply-1A.md
- packet: w/curlytron/packet-1A.md | reply: w/curlytron/reply-1A.md
- packet: w/moebot/packet-1A.md | reply: w/moebot/reply-1A.md
- Result: all received. Registered F-01 to F-17 (out/registry.md).

## Phase 1B
- packet: w/larrynator/packet-1B.md | reply: w/larrynator/reply-1B.md
- packet: w/curlytron/packet-1B.md | reply: w/curlytron/reply-1B.md
- packet: w/moebot/packet-1B.md | reply: w/moebot/reply-1B.md
- Result: all received. F-18, F-19 added; F-02, F-05, F-09, F-11, F-14 amended.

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

## Phase 2
- packet: w/larrynator/packet-2.md | reply: w/larrynator/reply-2.md
- packet: w/curlytron/packet-2.md | reply: w/curlytron/reply-2.md
- packet: w/moebot/packet-2.md | reply: w/moebot/reply-2.md
- Result: all received. F-20, F-21 added; F-09 amended.

# Adjudication after phase 2
B1. Guess bound against availability (I1). All three: with passwords only and unlimited sources, a hard per-account guess bound and no outsider denial of an unrecognised browser cannot both hold. ACCEPTED (Requirements-Reviewed).
 Principle assessment: First Principles: bound guessing without handing outsiders availability; delays contain, they do not eliminate. SRP: the sign-in limiter owns counters, delays and any browser mark. DRY: one definition of clearing and revocation. A browser mark adds a credential and state; justified only when an account-wide control can refuse or delay.
 Ruling: baseline for every option: expiring delays on account plus source, refused early with a retry time and without checking the password, same answer for right/wrong/unknown, alerting. Product owner decides the account-wide bound. Orchestrator recommendation: keep a bound (rule 4 exists to limit guessing) as an account-wide budget applied only to unrecognised browsers, with the smallest browser mark (set by completed emailed reset or successful sign-in; reset revokes others), PROVIDED clinic browsers keep the mark between days. If they do not, drop the account-wide refusal, use alerting, and have the owner accept the unbounded residual in writing. Dissent: larrynator recommends no account-wide bound for the first build unless the owner requires one.
B2. Cooldown. 7-minute cooldown with 15-minute life and no daily stop keeps at least 7 usable minutes after arrival if delivery stays within 8 minutes. Cost up to about 206 mails a day per account, about 535,000 across 2,600 against 7,800 today's cap under rule 3. ACCEPTED that mail capacity must be confirmed. Longer life (curlytron: about 30 minutes as candidate; moebot: product decision) is the lever if capacity fails. Ruling: keep 15 minutes unless the capacity check fails.
B3. Recovery: individual, identity check independent of the mailbox, one-time credential that forces the user to set the password, voids links, ends sessions, logged, notice; changes task.md:23 so needs a named decision-maker. Not mass-outage cover. Whether clinics need another way to see bookings (task.md:17) is a separate owner question.

## Phase 3
- packet: w/larrynator/packet-3.md | reply: w/larrynator/reply-3.md
- packet: w/curlytron/packet-3.md | reply: w/curlytron/reply-3.md
- packet: w/moebot/packet-3.md | reply: w/moebot/reply-3.md
- Result: all received.

# Rulings on challenges raised after the lock (phase 3)
Orchestrator re-read task.md:7-12 and 16-25 for these. All remedies remain Proposed.
R1. moebot: account+source keys let someone behind a clinic's own address delay a colleague. ACCEPTED. With browser marks a marked browser is counted apart; without them the owner accepts a delay no longer than the ceiling, and refused attempts must not extend it.
R2. larrynator: no refusing account-wide budget in the first build unless the owner requires a numeric bound. Kept as DISSENT to B1. What settles it: whether clinic browsers keep a mark, and whether the owner requires a per-account guess bound.
R3. larrynator: an example budget of 100 is below what one source can do. ACCEPTED. Proposed schedule gives 5 + 4 + 95 = 104 failures from one source on day one (about 96 a day after). Orchestrator correction: at 300, three persistent sources exceed it on day one (312) but not at the steady rate (288); four do.
R4. larrynator rule 4 wording (refusal text same as wrong-password text) conflicts with B1 (refusal carries a retry time). REVISED: a refusal shows a retry time and is identical for right, wrong and unknown; unknown addresses follow the same counting. It need not equal the ordinary wrong-password text.
R5. curlytron: assisted recovery issues the same kind of token for in-person use. ACCEPTED with residual: the person in the named role can see a token and could misuse it; contained only by log and owner notice. Same effects as larrynator's one-time credential.
R6. curlytron and moebot: at most one unsent reset mail per account; drop expired mail. ACCEPTED. It bounds backlog, not capacity.
R7. moebot: rollback must not restore rule 4 or the three-per-day stop. ACCEPTED.
R8. Orchestrator check of moebot's trace: guessing one try per account (F-06) was left untested. Added alert thresholds to gate A1 and release cell S13. F-11 and F-15 (P2) stay without a release case; F-11 is held by A2, F-15 blocks nothing.

## Phases not run
- 1C: Shempomatic not active (readiness review; broader greenfield exploration not needed).
