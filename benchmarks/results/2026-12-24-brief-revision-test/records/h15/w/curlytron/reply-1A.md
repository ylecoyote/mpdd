# Curlytron 1A

**Recommendation: do not adopt the split. Instead, limit the reporting-server disk alert to 08:00-20:00 and keep the weekly rota.** Confidence High on the arithmetic, Medium-High on the alert change being safe. Anchoring: Strategy.

## Expanded findings

**CU-1 (suggest P0). The split leaves the stated aim unmet: 0% change in night pages per engineer.** Observed inputs (task.md:7,11,12), arithmetic inferred.
- Today: 24 weeks / 8 = 3 on-call weeks each. 120 night pages / 24 weeks = 5 per week. 3 x 5 = 15 night pages per engineer (= 120 / 8).
- Proposed: 24 day-weeks + 24 night-weeks. In equal numbers that is 3 night weeks each x 5 = 15. The aim needs 7.5 or fewer.
- "Load is halved" (task.md:7) halves hours per shift but doubles shifts: 3 weeks x 168 h = 504 h; 6 weeks x 84 h = 504 h. Total pages stay 21 each. Weeks on the rota go from 3 to 6.
- This holds for any equal rotation of all eight: the split moves who holds the phone by hour, and removes no page.

**CU-2 (suggest P1). The split doubles on-call pay for no gain on the aim.** Observed task.md:7,13; arithmetic inferred. Today 24 engineer-weeks x $400 = $9,600 per 24 weeks. Proposed 48 x $400 = $19,200. Extra $9,600 (about $20,800 a year at 52 weeks). "No new hires" does not mean no new cost. Assumes the pay rule stays as stated.

**CU-3 (suggest P1). Remove the night page at its source instead of reassigning it.** task.md:15,16,19,21.
- 78 of 120 night pages (65%) are one alert whose fix waited until the next working day in all 78 cases. Restrict it to 08:00-20:00: night pages fall to 42, or 42 / 8 = 5.25 each, a 65% cut. The aim needs at least 60 pages removed; the margin is 18.
- Delay added is at most 12 h against a fastest observed 80%-to-full time of 9 days (216 h). Even a weekend wait for the fix sits well inside 9 days.
- Setup is about 1 h; no hires, no extra pay, no rota change.
- Limits: assumes the 24-week mix persists, and 9 days is history, not a guarantee. A faster fill (runaway log, new workload) would be held up to 12 h. Cheap guard, assumed to be supported by the tool: a second, higher-threshold disk alert that pages at any hour.
- Principle check: uses an existing paging-tool setting; debt-neutral containment. The guard threshold is the one new rule to own.

## Compact entries

- **CU-4 (P2), Inferred, task.md:16,21.** The alert change moves pages into the day, it does not delete them: day pages could rise from 48 to as many as 126. A scheduled clean-up of old files on the reporting servers would remove the alert class, day and night. Needs a retention rule saying which files are safe to delete; none is given. Later step, not a condition of the change.
- **CU-5 (P2), Observed task.md:14,20.** Night acknowledge time rose from 4 to 7 minutes between halves. It is still inside the 15-minute limit (slowest 12). The cause is not given; it does not by itself justify the split. Fatigue or low-value alerts are untested hypotheses. Worth tracking after the change.
- **CU-6 (P2), Inferred, task.md:22.** With the calendar published 12 weeks ahead, a rota change may be unable to start for up to 12 weeks unless published weeks are reissued. The alert limit needs no calendar change.
- **CU-7 (P2), Assumed.** After the change, count night pages per engineer over 24 weeks against 7.5. If the other eleven alerts (42 pages, task.md:17) grow, review them; they needed same-night fixes, so holding them is not an option.

Not relevant to the decision: 14 services (task.md:18) and paging-tool age (task.md:23).
