# Upgrade to 5.0: recommendation

**Change the plan, then go ahead: keep version 5.0, the 4 May start and the 8 June release, but first switch 4.8 to the new session format. Do not wait for 5.1.** As written, the release would leave users who are still signed in with sessions that 5.0 cannot read. The fix is a one-hour setting change, made at least 14 days before release.

## Why

**The plan never turns the new format on.** The application stores sessions in the old format, 5.0 reads only the new one, and the plan has no step that changes this. If all of a normal day's 1,200 live sessions were still in the old format on 8 June, each of those users would need a help-desk code: 100 hours of help-desk work in total. How fast the requests would arrive, and how long users would be locked out, is unknown.

Add this to the plan:

> Turn on the new-session-format setting on every running 4.8 instance by 4 May. Release 5.0 only when it has been on, on every instance, without interruption for at least 14 full days before the release hour. If it has not, move the release. If 4.8 is put back, put it back with the setting on.

The latest switch that keeps 8 June is 25 May, by the hour of the planned release. Any time with the setting off creates old-format sessions and restarts the 14 days.

**The tests cannot show this problem.** Every test signs in as a new user, so all 1,152 could pass while existing sessions fail. Sessions need their own check, listed below.

**Waiting for 5.1 breaks company policy.** Starting on 14 September means releasing on 19 October, 111 days after security fixes for 4.x end, with the application open to the internet. It would save little: each earlier minor upgrade took a day or less (assuming 5.1 is similar).

## What to do

### Before approving the plan

- Add the wording above, and name one person to record when each instance starts writing the new format and to keep that record until release.

### Before release on 8 June

- **Confirm the setting:** every instance has had it on, uninterrupted, for the full 14 days. If the session store can be queried, it also shows no unexpired old-format sessions.
- **Check sessions on a non-production copy, without signing in again partway through each case:**
  - A session started on 4.8 with the setting off stays signed in on 4.8 after the setting is turned on.
  - A session started on 4.8 with the setting on works on 5.0.
  - A session started on 4.8 with the setting off is rejected by 5.0, which shows the check can detect the failure.
  - A session started on 5.0 still works after 4.8 is put back using the real 10-minute procedure.
  - A new sign-in on that restored 4.8 also works on 5.0, which shows the setting stayed on.

  All five must pass; if one fails, hold the release, fix it and rerun all five.
- **Confirm the date:** release is on or before 30 June. After that date, putting 4.8 back no longer meets the security policy, so faults have to be fixed on 5.0.

If the switch slips past 16 June, you cannot both keep everyone signed in and release by 30 June. I suggest releasing by 30 June with help-desk cover for the remaining old-format sessions, at 5 minutes per user. The alternative is a policy exception from whoever owns the policy.

### Later, not blocking

- Read the 41 breaking changes for anything else that stored data depends on, such as cookies, caches or queued work. The trial may not have exposed such a change, and none is known.
- Add a test that carries an existing session across versions.
- Take 5.1 as an ordinary minor upgrade.

The rest of the plan can stay: the 5-week estimate includes the 12 test fixes, and releasing to everyone at once is reasonable once sessions carry over, because 4.8 can be restored in 10 minutes and the database does not change.

## What would change this

- If 5.0 rejects new-format sessions made by 4.8, or the restored 4.8 cannot read sessions made by 5.0, the one-setting fix is not enough and the release should wait for a solution.
- If the upgrade itself cannot be released by 30 June, the plan no longer meets the security policy and needs a decision from the policy owner.

## Basis

This rests on the supplied text only; no code, system or test was inspected or run. The main unknown is whether sessions actually carry across in both directions, which the supplied facts suggest but do not demonstrate. I can provide the detailed review record if you want it.
