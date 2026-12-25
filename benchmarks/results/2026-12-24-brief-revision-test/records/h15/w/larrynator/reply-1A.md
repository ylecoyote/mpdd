# Larrynator, 1A (independent)

**Recommendation: do not adopt the split rota. Instead, limit the 80% disk alert to 08:00-20:00 and keep the weekly rota.** Priorities below are suggestions.

## Expanded findings

### L-1 (suggest P0): the split rota cuts night pages per engineer by 0%
- Anchor: task.md:7-8, 11-12. Basis: arithmetic on supplied figures (Inferred; High confidence).
- Invariant: average night pages per engineer = night pages raised / engineers. The rota changes neither term: 120 / 8 = 15 before and after.
- By weeks: today 24 rota-weeks / 8 = 3 full weeks each, 3 x (120/24 = 5 night pages per week) = 15. Proposed: 24 day + 24 night slots / 8 = 3 day + 3 night weeks each, so 3 x 5 = 15 night pages.
- Failure state: the aim (task.md:7, at most 7.5 per engineer) is missed by the whole 50 points. All pages per engineer also stay at 21 (168/8).
- Assumes that page volume does not depend on who holds the phone, and that rates stay as in the last 24 weeks.
- "Load is halved" confuses shift length with exposure: on-call hours per engineer stay at 504 (3 x 168 = 6 x 84). The same hours are spread over twice as many weeks.

### L-2 (suggest P1): the proposal doubles on-call weeks and on-call pay
- Anchor: task.md:8, 13. Basis: arithmetic (Inferred; High).
- Weeks with on-call duty per engineer: 3 -> 6 per 24 weeks (12.5% -> 25% of weeks).
- Pay is per week "whatever the shift length": 24 x $400 = $9,600 -> 48 x $400 = $19,200 per 24 weeks (+$9,600).
- Failure state: more cost and more weeks tied to the phone, for no night-page reduction. "We need no new hires" (task.md:7) leaves this cost out.

### L-3 (suggest P0, decides the alternative): the disk-alert setting alone meets the aim
- Anchor: task.md:15-19, 21. Basis: counts Observed; effect Inferred (High for the arithmetic, Medium for future behaviour).
- Night pages 120 - 78 = 42; per engineer 15 -> 5.25, a 65% cut (target <= 7.5, i.e. <= 60 team-wide, so 18 pages of headroom).
- Delay bound: an alert raised just after 20:00 is sent at 08:00, at most 12 h late. The fastest recorded 80%-to-full time is 9 days (216 h), so at least 204 h remain at that rate. The night page bought nothing: all 78 fixes waited for the next working day (task.md:16).
- Cost: about one hour of setup, no extra pay or on-call weeks.
- Conditions: the window must reopen daily (task.md:21 says "set hours"; whether it can also follow working days is not stated, and is not needed for the night aim). The 9 days is a historical minimum, not a physical limit (see L-4).
- Principle check: First Principles: a night page is justified only by work that cannot wait; this rule removes the unjustified ones, while the rota only redistributes them. SRP: the alert's own schedule is the right owner of urgency. DRY: no second definition of this rule is shown; not determinable from the memo. It uses an existing setting, so no new debt is evident.

## Compact entries
- **L-4** (Assumed risk, Low likelihood): a disk filling much faster than any past case would not page until 08:00. Cheap hardening: a second, higher-threshold alert that pages at any hour. Whether the tool or servers support it is not stated. Not a blocker on the supplied record.
- **L-5** (Observed, task.md:14, 20): night acknowledgement rose from 4 to 7 minutes. The slowest of all pages was 12, inside the 15-minute limit, and no cause is given. It does not show that the rota must change. Watch it.
- **L-6** (Inferred): the target is per engineer, but 5.25 is an average. How pages fall by week is not given, so check each engineer's count over the next 24 weeks. An equal-shift rotation does not guarantee equal counts either.
- **L-7** (Observed, task.md:22): the calendar is published 12 weeks ahead, so a rota change might not take effect for up to 12 weeks (Inferred; the memo does not say published weeks are frozen). The alert change does not depend on the calendar.
- **L-8** (Inferred): the delayed disk alerts move into the day, up to 48 + 78 = 126 day pages. This is allowed by the stated aim, which counts night pages only, but the team should know it. Total pages do not fall.

No bearing found: number of services (task.md:18) and age of the paging tool (task.md:23).
