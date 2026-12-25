# Larrynator 1A (strategy mode; all checks Proposed, nothing executed)

**Advice: change the plan (one added step plus a release condition), then go ahead. Do not wait for 5.1.**

## LA-1: The release as written signs out live users (suggest P0 as written; action is cheap)
- Anchor: task.md:17-20; release date task.md:8; test blind spot task.md:21.
- Invariant violated: at release, every live session must be in a format the new version reads.
- Mechanism: 4.8 currently writes the old format (setting off, task.md:18). 5.0 reads only the new one (task.md:17). The plan has no step that turns the setting on.
- Failure: on 8 June every session created under the old format and still inside its 14 days is unreadable. At the normal-day figure of 1,200 live sessions (task.md:20), 1,200 users x 5 min = 6,000 min = 100 help-desk hours of one-time codes, demanded at once. Users cannot work until served. The 100 h assumes release-day sessions equal a normal day and all need a new code.
- Why the trial did not show it: every test signs in as a new user (task.md:21), so no test carries a pre-existing session across versions. 1,140/1,152 passing, and fixing the 12, says nothing about this (Inferred).
- Basis: Observed facts; consequence Inferred. Confidence High.
- Change: turn the setting on in 4.8 at or before 4 May (1 hour including release, task.md:18). Latest date that keeps 8 June: 25 May (8 June - 14 days), at or before the hour of the planned release. 4 May leaves 21 days of margin (4 May + 14 = 18 May). Make the release condition "setting continuously on for at least 14 full days"; if it is switched off or reverted, the 14 days restart.
- Do not flip it on the release day or rely on 5.0 to convert: sessions cannot be extended and nothing supplied says they are rewritten (task.md:19).
- Checks: after enabling, confirm a new sign-in is written in the new format and an old session still works on 4.8. On staging, take a new-format session created on 4.8 to 5.0 and it stays signed in; control: an old-format one does not. Before release, confirm no old-format live sessions remain, if the store can be queried (unknown).
- Principle note: uses an existing switch; no new state or dependency.

## LA-2: Waiting for 5.1 breaks the security policy and saves almost nothing (suggest P1; reject the proposal)
- Anchor: task.md:9, 13, 16.
- Invariant violated: an internet-facing app must be on a version receiving security fixes.
- Arithmetic: 14 September + 5 weeks = 19 October release. 4.x fixes end 30 June. Unsupported 1 July to 19 October = 111 days (31+31+30+19), assuming no extension. Even a release on 14 September itself would be 76 days late.
- "Upgrade only once" benefit: minor upgrades have taken one day or less each (task.md:16), so 5.0 now then 5.1 later costs about 5 weeks + 1 day or less. Applying past minor history to 5.0->5.1 is Inferred (Medium); the policy breach alone decides it (High).

## What to leave alone
- Start 4 May, release 8 June: 4 May + 35 days = 8 June, leaving 22 days before 30 June.
- Release to all users at once: put-back takes 10 minutes and the database is unchanged (task.md:22), and 4.8 reads both formats (task.md:18), so putting it back should keep sessions made on 5.0 (Inferred). Phasing adds nothing shown here.
- 5-week estimate including the 12 test fixes; team size and build time raise no issue.

## Compact further entries
- LA-3 (P2): put-back is a safe fallback for policy only until 30 June. After that 4.8 is unsupported. If the release slips, the latest date to enable the setting and still release by 30 June is 16 June. Basis: Observed dates, Inferred consequence.
- LA-4 (P2): the put-back should keep the setting on; restoring an old configuration with it off would recreate old-format sessions and restart the 14 days before a re-release. Whether putting 4.8 back restores configuration is unknown.

## Order of changes
1. Turn the setting on (27 April to 4 May), verify.
2. Add the 14-day condition and the old-session staging check to the release gate.
3. Proceed with 4 May / 8 June; decline the wait for 5.1; take 5.1 later as a normal minor upgrade.

Inspected: task.md in full. Skipped: the 5.0 breaking-change list and code (not supplied).
