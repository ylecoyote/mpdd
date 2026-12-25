# Moebot 1A

## Recommendation
Do not adopt the split. Limit the reporting-server disk alert to working hours (about one hour of setup, task.md:30) and keep the weekly rotation. Tradeoff: those pages move into the day, and disk warnings can wait until the next working day. Confidence High on rejecting the split, Medium-High on the alternative (gates below).

## Expanded findings

**MB-1 (suggest P0). The split cuts night pages per engineer by 0%.**
- Anchor: task.md:11, 17, 19. Basis: Observed figures; arithmetic. Assumes equal sharing and unchanged alerting.
- Now: 24 weeks / 8 engineers = 3 full weeks each, so 3 weeks of nights. 120 night pages / 8 = 15 per engineer.
- Proposed: 24 day-weeks + 24 night-weeks = 48 shifts / 8 = 6 each, 3 day and 3 night. Still 3 weeks of nights, still 15. The target is at most 7.5 (at most 60 night pages in total).
- Failure: the "load is halved" claim (task.md:11) counts hours per shift and ignores twice as many shift weeks. Hours: now 3 x 168 = 504 h; proposed 6 x 7 x 12 = 504 h. Weeks with an on-call duty go from 3 to 6 of 24.
- Blast radius: the team takes on the rota change and two daily handovers, and the stated aim is missed entirely. No equal-share rota among the same eight can change the average of 15; only fewer night pages (or more people taking nights) can.

**MB-2 (suggest P1). The split doubles on-call pay.**
- Anchor: task.md:18 ($400 per engineer-week, whatever the shift length). Basis: Observed rate; arithmetic.
- Now: 24 engineer-weeks x $400 = $9,600 per 24 weeks. Proposed: 48 x $400 = $19,200. Extra $9,600 per 24 weeks (about $20,800 a year at 52 weeks: extra 52 x $400).
- Failure: "no new hires" reads as free; it is not, unless pay terms are renegotiated, which the memo does not propose.

**MB-3 (suggest P1). One alert supplies 65% of night pages and needs no night action.**
- Anchor: task.md:21-22, 26-28, 30. Basis: Observed counts; effect of the change Inferred.
- 78 / 120 = 65%. Limiting it leaves 42 night pages, 42 / 8 = 5.25 per engineer, against 15 (65% cut, meets the aim with 18 pages of headroom under 60).
- Safety: fastest 80%-to-full is 9 days; a delivery delayed to the next working day leaves days of margin over any ordinary weekend. All 42 other night pages still page at night.
- Failure modes to guard: (a) "nine days" is the fastest observed, not a physical limit, so a runaway log or job could be faster. A second any-hour alert at a higher fill level is a cheap backstop if the tool and monitoring allow it (not given). (b) A non-working stretch near 9 days would use up the margin. (c) Applying the limit to the wrong alert, or to disk alerts on other servers, would silence something urgent.
- Principle note: uses an existing tool setting, no new state or rota coordination. It matches delivery time to when the fix is actually done.

## Compact entries
- MB-4 (P2). Day load rises: up to 48 + 78 = 126 day pages per 24 weeks (6 to 15.75 per engineer) if each deferred alert is still sent. Total stays 168. Not against the night aim; tell the team. Basis: task.md:19, 30; Inferred.
- MB-5 (P2). The average is not a per-engineer guarantee: how the 42 remaining pages fall across people is not supplied, and one 24-week sample may not repeat. Measure per engineer after the change. Basis: task.md:17, 19; Assumed.
- MB-6 (P2). Night acknowledgement time rose from 4 to 7 minutes (mean); slowest 12 against a 15-minute limit (task.md:20, 29). Fatigue is a possible cause, not established; the limit was met. Worth watching, not a reason for the split.
- MB-7 (P2). The calendar is published 12 weeks ahead (task.md:31), so a rota change may be slow to take effect, while the alert limit takes about an hour. Inferred.

## Gates for adoption of the alternative
1. Tool behavior: raise a test alert outside the window; pass only if nothing is sent then and it is sent at the window start. Confirm only the reporting-server disk alert is limited, and whether the window can exclude non-working days.
2. Requirement: team lead confirms the longest stretch without a working day is comfortably under 9 days (or names who checks disks during it), and that someone owns the deletion on the day the page arrives.
3. Outcome: review after 12 weeks; pass if night pages are at most 30 in total (half of the 24-week rate of 120) and no reporting disk filled. Also count per engineer over the full 24 weeks.
