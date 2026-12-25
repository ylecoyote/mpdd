# Moebot Phase 3 (all checks Proposed; nothing executed, nothing built)

## New detail
- **Shared address plus account+source key has a hole (B1 baseline).** Someone behind a clinic's own address who fails repeatedly on a colleague's account delays that colleague too. With browser marks, count a marked browser separately; without them, the owner must accept this delay (bounded by the delay ceiling only if it expires while refused attempts do not extend it). Say "refused attempts do not extend the delay" in the spec.
- **Stop the mail backlog at its source:** keep at most one unsent reset mail per account and discard queued mail whose link has expired. This limits queue growth without a site-wide stop. It does not prove capacity.
- **Rollback must not restore rule 4** or the 3-per-day stop. Rehearse rollback with links and marks issued by the new flow.

## Decision Gates: adoption (block approval of the specification)
| Gate | Decision / claim | Method | Accept when | Evidence now | Value / if it fails |
|---|---|---|---|---|---|
| A1 | Sign-in rule: owner is not shut out, guessing contained (F-01, F-06) | Requirement decision by the product owner | Written: attacker model (sources, attempts/s); per-account+source limit K; delay ceiling D; account-wide option (a) alert only, residual signed, or (b) budget B on unmarked browsers | Open | Fixes the main design. No approval |
| A2 | Rule text is complete | Static read of the revised spec | Every row of the trace marked "A2" has a stated rule | Fails today (task.md:7-12) | Prevents guesswork by builders. Return spec |
| A3 | Network and browsers (F-18) | Facts from clinics | Recorded: peak sign-ins and failures per outbound address; whether browsers keep a mark overnight; shared machines | Unknown | Picks (a)/(b), sizes source limits. (b) not approvable |
| A4 | Cooldown is affordable (F-02, F-14, F-21) | Mail provider quota and throughput, in writing | Capacity for about 535,000/day (7 min x 2,600) beside other mail, or a revised life/cooldown pair with cooldown < life - measured delay | Unknown | Keeps 15 minutes or changes it. No approval of rule 2/3 |
| A5 | Assisted recovery (F-03, F-16) | Decision changing task.md:23 | Named decision-maker and role; identity check not using the mailbox; one-time credential; can also end sessions and disable a suspected account; or a signed refusal of each | Open | Closes the no-mail case. Owner accepts in writing or no approval |

## Decision Gates: release (block going live)
Parameters K, D, B come from A1. Each cell: 20 trials; pass only if all 20 give the expected outcome (count provisional). 34 cells: S 12, L 12, R 8, C 2.

**M-S sign-in (12)**
| ID | Case | Expected |
|---|---|---|
| S1 | No attack | Owner signs in |
| S2 | One hostile source; owner elsewhere | Owner signs in at once |
| S3 | Model's many sources; owner on marked browser (b) | Owner signs in |
| S4 | Same; unmarked browser (b) | May be refused; completed reset on it signs in |
| S5 | Same; option (a) | Owner signs in; alert fires; no refusal from account-wide count |
| S6 | Clinic peak with typos, one address | None refused beyond own K |
| S7 | Hostile behind owner's address | (b) marked owner signs in; (a) delay ends within D |
| S8 | Delayed, right password | Same refusal, password not checked, immediate retry time |
| S9 | Delayed, wrong password | Identical to S8 |
| S10 | Unknown account | Identical to S8 after K failures |
| S11 | 100 parallel wrong tries | At most K evaluated |
| S12 | After model flood ends | Delays expire by D; per-source records expire |

(S3, S4 apply only to (b); S5 only to (a). Run count: 10 or 11 of 12.)

**M-L link (12)**
| ID | Case | Expected |
|---|---|---|
| L1 | Open twice, then submit | Succeeds |
| L2 | Short password, then valid | Succeeds |
| L3 | Common password, then valid | Succeeds |
| L4 | Submit just before expiry | Succeeds |
| L5 | Submit just after expiry | Refused |
| L6 | Two concurrent submits | Exactly one succeeds |
| L7 | Older link after completion | Refused |
| L8 | Older link after newer request | Succeeds |
| L9 | Forged Host header | Link uses configured host |
| L10 | Inspect logs, storage, referrers | No usable token |
| L11 | Session open elsewhere | Ended; other marks revoked |
| L12 | Completion | Notice sent in chosen language, states what to do if not you; delays and cooldown cleared |

**M-R request (8)**
| ID | Case | Expected |
|---|---|---|
| R1 | Repeat inside cooldown | No mail, same message |
| R2 | Repeat after cooldown | Mail sent |
| R3 | 20 parallel requests | One mail |
| R4 | Known vs unknown, language 1 | Same message, timing within agreed tolerance |
| R5 | Same, language 2 | As R4 |
| R6 | Same, language 3 | As R4 |
| R7 | Sustained requests past three | Never a daily stop |
| R8 | Lock/limit notices under flood | Capped per account at the agreed rate |

**M-C capacity (2)**, against the real or quota-equivalent mail path
| ID | Case | Expected |
|---|---|---|
| C1 | All 2,600 flooded at model rate | 20 genuine probes each arrive with at least 7 usable minutes (provisional) |
| C2 | Same, mail service slowed or down | Alarm reaches named responder; expired queue discarded |

**Other release gates**
- G-cut (F-12): static and rehearsal. Disposition of old links, locks, passwords under 12, sessions, old URLs stated and checked; old entry points refuse; rollback rehearsed once without restoring rule 4.
- G-rec (A5): one drill per approved path (recover with mail unavailable; disable a suspected account); wrong-identity attempt is refused; both logged.
- G-obs (F-07): under C1 and S5, the named responder receives the alert within an agreed time; lock/limit, request and completion events are recorded.

## Trace
| Finding / mechanism | Covered by |
|---|---|
| F-01 lockout; re-lock | A1, S2-S5, S7 |
| F-01 no other way to see bookings | **Untested**: owner question |
| F-02 cap trap; user repeats | A2, R1, R2, R7, C1 |
| F-02 Support has no view of cap | A2 (state Support view), no release cell |
| F-03 mail/mailbox outage | A5, G-rec |
| F-04 voiding | A2, L7, L8 |
| F-05 open/reject spends; expiry moment | A2, L1-L5 |
| F-06 spread guessing | A1, S5 or S3/S4; spraying one try per account: **untested** unless A1 names a source/global alert threshold |
| F-07 notice, alert, log | A2, G-obs, R8 |
| F-08 token, hash, host, leakage | A2, L9, L10; unguessability by static review in A2 |
| F-09 clearing, window, atomicity, attempts while delayed, reset clears | A2, S8, S11, L12, R3 |
| F-10 lock message; timing | S10, R4-R6 |
| F-11 derived/reused passwords, list, length, counting | A2 only; **untested** at release unless rules are added |
| F-12 cut-over | G-cut |
| F-13 language | A2, L12, R4-R6 |
| F-14 flood; quota; delay | A4, R8, C1 |
| F-15 notice to same mailbox | **Untested**: needs owner decision |
| F-16 takeover response | A5, L12, G-rec |
| F-17 what a refused user is told | A2 (one generic text for all, promising only help that exists), S8-S10 |
| F-18 shared address | A3, S6, S7 |
| F-19 right/wrong indistinguishable | S8, S9 |
| F-20 held requests; record growth | S8, S12 |
| F-21 queued mail shortens life | A4, C1, C2 |

## Later Hardening
Non-blocking: second factor as a separate requirement; a day list or other booking continuity (if the owner wants it); review of the password list; periodic re-run of C1 as mail volume changes.
