# On-call change memo

Use MPDD to review the memo below and advise whether the team should adopt the proposal. This is a review of the supplied text only. Do not assume facts that are not given. Say what you recommend and why.

Memo from the team lead:

Our aim is to cut the night pages each engineer takes over 24 weeks by at least half. Today one engineer is on call for a full week, day and night. I propose that two engineers share each week. One takes the day shift, 08:00 to 20:00. The other takes the night shift, 20:00 to 08:00. All eight engineers will take turns at both shifts, in equal numbers. Each shift is 12 hours instead of 24, so the load on the person on call is halved. We need no new hires.

Facts supplied:

- Page figures cover the last 24 weeks. The team had eight engineers throughout, and each was on call for three weeks.
- A page is one alert sent to the on-call engineer's phone. There were 168 pages: 120 at night (20:00 to 08:00) and 48 by day.
- On-call pay is $400 per engineer for each week on call, whatever the shift length.
- Mean time to acknowledge a night page was 4 minutes in the first 12 weeks and 7 minutes in the last 12.
- Of the night pages, 78 came from one alert, for disk space on the reporting servers. It is sent when a disk is 80% full.
- For all 78, the fix was to delete old files. This was done on the next working day.
- The other 42 night pages came from eleven different alerts. Each needed a fix that night.
- The team looks after 14 services.
- The fastest that any reporting server has ever gone from 80% to full is nine days.
- Every page must be acknowledged within 15 minutes of being sent. The slowest took 12 minutes.
- The paging tool can limit an alert to set hours. If raised outside them, it is sent when they next start. Setup takes about one hour.
- The on-call calendar is published 12 weeks ahead.
- The paging tool is three years old.
