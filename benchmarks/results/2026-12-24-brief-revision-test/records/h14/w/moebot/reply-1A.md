# moebot 1A (independent)

Recommendation: **go ahead with 5.0 on the current dates, with one required change** (switch the session format on 4.8 first). Do not wait for 5.1.

## Findings

**M-1. The release as written signs everyone out.** Suggested P0 (blocks the 8 June release as planned). Confidence High.
- Anchor: task.md:17-20; plan line 8.
- Basis: Observed: sessions are stored in the old format; 5.0 reads only the new one; the 4.8 setting is off; a session lasts 14 days and cannot be extended. Inferred: every session live at 8 June is unreadable by 5.0.
- Failure: on a normal day about 1,200 users lose their session at once, and each needs a help-desk code. 1,200 x 5 min = 6,000 min = 100 help-desk hours. Help-desk staffing is not supplied, so how long the backlog lasts is unknown. Users queued for codes cannot use the scheduling application. They need not all arrive at once, but no other sign-in route is given.
- Change: turn the setting on in production on 4.8 now, at the latest by **25 May** (25 May + 14 days = 8 June). Doing it by 4 May leaves 35 days before release, 21 more than required. Cost: one hour (line 18). Existing sessions are untouched, and 4.8 reads both formats, so nobody is signed out by the switch.
- Conditions: the setting stays on continuously through release. Any interval with it off creates old-format sessions, and the 14-day clock restarts from when it is turned back on. If the switch slips, the release moves to at least 14 days after it; the last switch date that still allows release by 30 June is 16 June.
- Proposed gate G-1 (before release): production shows the setting on since 25 May or earlier with no interruption, and, if sessions can be inspected, 0 live old-format sessions.

**M-2. The trial's test result cannot see M-1, or session carry-over at all.** Suggested P1. Confidence High.
- Anchor: task.md:16, :21.
- Basis: Observed: every test signs in as a new user. Inferred: no test carries a session made by 4.8 into 5.0 (or back), so 1,140/1,152 and a later 1,152/1,152 are both compatible with a mass sign-out.
- Failure: the team reads an all-green run on 8 June as release readiness.
- Change: add a Proposed manual or automated check G-2 on the upgrade branch with a shared session store: (a) sign in on 4.8 with the setting on, make a request on 5.0: still signed in; (b) sign in on 5.0, switch to 4.8: still signed in (rollback path). Accept only if both pass. (a) and (b) are expected from lines 17-18 but have not been demonstrated. Note that 5.0 writing sessions 4.8 can read is inferred from "4.8 reads both formats".

## Compact further items
- M-3 (P2, High): keep the setting **on** if 4.8 is put back (10 minutes, line 22). If the rollback also restores old configuration, new sessions are written old-format and the next 5.0 attempt signs those users out, unless it waits another 14 days. Put this in the rollback note.
- M-4 (P2, Medium): rollback to 4.8 is only policy-compliant through 30 June (line 13). Release on 8 June leaves 22 days of in-policy fallback. After that, faults must be fixed forward on 5.0. A large slip of the release shrinks this window.
- M-5 (rejecting the 5.1 alternative, High): start 14 September + 5 weeks = release 19 October, 111 days after 4.x fixes end on 30 June, on an internet-facing application, against company policy (lines 9, 13). The saving claimed is one upgrade, but minor upgrades have taken the team one day or less each (line 16). That history predates 5.x, so applying it to 5.0 to 5.1 is Inferred.

## What I would change, in order
1. Turn the new-session-format setting on in 4.8 this week (by 25 May at the latest), and keep it on.
2. Run G-2 during the 5 weeks.
3. Confirm G-1 before releasing on 8 June.
4. Write "leave the setting on" into the rollback steps.

## What I would leave alone
- Version 5.0, start 4 May, release 8 June.
- All-users-at-once release: once sessions carry over, a 10-minute rollback with no database change (line 22) makes it recoverable. Nothing supplied justifies building a staged rollout.
- The 5-week estimate: it includes the 12 failures from 3 template changes (lines 15). Four developers and a 6-minute build do not change the advice.

Principle check: M-1's fix uses an existing 4.8 switch and adds no new state or coordination beyond a date ordering, so a brief applicability note is enough. A custom session converter or a 5.0-side compatibility shim is not warranted.

Checks: all Proposed; nothing executed. Basis is the supplied text only.
