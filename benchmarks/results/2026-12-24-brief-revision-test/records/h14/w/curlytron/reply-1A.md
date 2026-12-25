# Curlytron 1A: independent analysis

**Position:** go ahead with 5.0, start 4 May, do not wait for 5.1. Change one thing before approval: switch 4.8 to write new-format sessions at least 14 days before the release, and prove the carry-over.

## Expanded findings

### CU-1: Release on 8 June drops every old-format session (suggested P1; gate on release)
- **Anchor:** task.md:17-20.
- **Mechanism:** 5.0 reads only the new format; 4.8 writes the old one while the setting is off. The plan (task.md:7-8) has no step that turns it on. Sessions last 14 days and cannot be extended, so the old format drains by itself in 14 days once 4.8 stops writing it. No migration code is needed.
- **Failure:** on 8 June, live old-format sessions stop working. At the normal level of 1,200 users with a live session, restoring them takes 1,200 x 5 min = 6,000 min = 100 help-desk hours (2.5 person-weeks at an assumed 40 h). Demand may arrive over several days, not all at once.
- **Change:** turn the setting on around 4 May (1 hour including release), as its own step ahead of the upgrade. The latest time for an 8 June release is 14 full days before the release hour, that is 25 May at or before that hour. Make the release condition "at least 14 days since every running 4.8 instance began writing the new format", not the calendar date alone. If the setting slips, move the release: with 30 June as the limit, the latest the setting can go on is 16 June, with no margin left.
- **Basis:** Observed (format, lifetime, setting); Inferred (mass sign-out). **Confidence:** High.

### CU-2: The test result cannot see session carry-over (suggested P1; gate on release)
- **Anchor:** task.md:15, 21.
- **Mechanism:** every test signs in as a new user, so no test presents a session made by 4.8 to 5.0. 1,140/1,152 passing, and 1,152/1,152 after the fixes, would be just as green with the setting off.
- **Failure:** the setting is missed, applied to only some instances, or does not produce what 5.0 accepts, and the first evidence is users signed out on 8 June.
- **Change (Proposed check, not run):** on a staging copy, (a) sign in on 4.8 with the setting on, switch to 5.0, the session still works; (b) control: the same with the setting off is rejected, which shows the check can fail; (c) sign in on 5.0, put 4.8 back, the session still works. Before release, confirm the setting is on in production and, if session records allow it, that unexpired old-format sessions number zero.
- **Basis:** Observed (test design); Inferred (blind spot). **Confidence:** High.

### CU-3: Rollback must keep the setting on (suggested P2)
- **Anchor:** task.md:18, 22.
- **Mechanism:** 4.8 reads both formats and the database is unchanged, so the 10-minute rollback keeps sessions made on 5.0. But if "putting 4.8 back" restores a build or configuration with the setting off, new sign-ins are written in the old format again and the next 5.0 release signs those users out unless another 14 days pass.
- **Change:** the rollback target is "4.8 with the setting on". One line in the release plan.
- **Basis:** Inferred; whether the setting travels with the build is not supplied. **Confidence:** Medium.

## Compact entries
- **CU-4 (reject the wait for 5.1):** task.md:9, 13, 16. 14 September + 5 weeks = release 19 October, 111 days after 4.x security fixes end on 30 June, for an internet-facing application under a policy that requires fixes. Upgrade-once saves little: minor upgrades have taken one day or less (that 5.0 to 5.1 behaves the same is Assumed). Observed dates. High.
- **CU-5 (other carried-over state, P2):** task.md:15, 17. The trial reported only 3 template changes as affecting the application, yet the session format change also affects it in production. Infer that a branch trial plus fresh-user tests can miss changes to anything that outlives a release. Cheap check: read the 41 listed changes once for cookies, caches, stored or queued data. Whether any such item exists is Unknown. Medium.

## Order of changes
1. Turn the setting on now, or at the latest by 25 May.
2. Run the three carry-over cases (CU-2) before 8 June.
3. Write "setting stays on" into the rollback step.
4. Read the 41 changes for other persisted state.

## Leave alone
Version 5.0 rather than 5.1; the 4 May start; the 5-week allowance; the 8 June date (22 days before 30 June); release to all users at once (10-minute rollback, unchanged database, so a staged rollout is not justified by the supplied facts). Team size and build time (task.md:23-24) do not affect the decision.

**Principle check for CU-1:** First principles: no old-format session may be unexpired at cut-over. SRP: the 4.8 writer owns the format; use its existing switch. DRY: no second converter or dual-reader to build. This is a use of an existing switch, so nothing further is needed.
