| id | parent | round | mechanism (aliases) | basis / support | conf | reach | prio | adjudication / disposition |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | Root cause blames email traffic; facts point to pool raise 50->200 making worst-case connections exceed DB limit 2,000 once servers scale past 10; email was trigger (larryna-1, curly-2, moebo-2) | Inferred / Unreviewed | High | observed outage | P0 | Pending / Unresolved |
| F-02 | - | 1A | Action 2 (limit 2,000->5,000) permits ~50 GB connection memory on a 32 GB server; 3,200 already ~32 GB (larryna-2, curly-1, moebo-1) | Inferred / Unreviewed | High arithmetic, Medium failure mode | needs connections to rise | P0 | Pending / Unresolved |
| F-03 | - | 1A | No action keeps per-server pool x max servers (+ other clients + reserve) within a safe budget, so the change can recur (larryna-3, curly-2, moebo-3) | Inferred / Unreviewed | High | if pool raised again | P0 | Pending / Unresolved |
| F-04 | - | 1A | Peak-time connection waiting is back since the undo; no action; pressure to re-apply (larryna-3, curly-3, moebo-4) | Observed gap / Unreviewed | High | live now | P1 | Pending / Unresolved |
| F-05 | - | 1A | "47 minutes" vs failure 14:09 to recovery 14:49 = 40; 47 starts at 14:02 change (larryna-4, curly-4, moebo-10) | Observed / Unreviewed | High | n/a | P1 | Pending / Unresolved |
| F-06 | - | 1A | Action 1 (email approval) targets a routine trigger, adds a gate, leaves other traffic able to trigger (larryna-5, curly-8, moebo-5) | Observed facts / Unreviewed | High | n/a | P1 | Pending / Unresolved |
| F-07 | - | 1A | Action 3 "be more careful" has no mechanism, completion test or owner (larryna-6, curly-10, moebo-6) | Observed / Unreviewed | High | n/a | P1 | Pending / Unresolved |
| F-08 | - | 1A | Blame framing ("Marketing ... without telling engineering") unsupported, hides system gaps (larryna-7, curly-9, moebo-2) | Observed text / Unreviewed | High | n/a | P1 | Pending / Unresolved |
| F-09 | - | 1A | No alert on database connections (larryna-8, curly-5, moebo-7) | Observed / Unreviewed | High | n/a | P1 | Pending / Unresolved |
| F-10 | - | 1A | Test environment (2 servers, max 400) cannot show the failure (larryna-9, curly-6, moebo-8) | Inferred / Unreviewed | High | n/a | P1 | Pending / Unresolved |
| F-11 | - | 1A | Response delay (restart, late "what changed", 11-min undo) has no analysis or action (larryna-10, curly-7, moebo-9) | Observed times, Inferred cause / Unreviewed | Medium | n/a | P1 | Pending / Unresolved |
| F-12 | - | 1A | No impact, date or timeline in draft (larryna-4, curly-11, moebo-11) | Observed / Unreviewed | Medium | n/a | P2 | Pending / Unresolved |
| F-13 | - | 1A | Actions lack single owner, due date, done test (larryna-11, curly-11, moebo-12) | Observed / Unreviewed | High | n/a | P2 | Pending / Unresolved |
| F-14 | - | 1A | No reserve for admin or other DB clients; other clients not stated (larryna-12, curly-2) | Assumed / Unreviewed | Medium | unknown | P2 | Pending / Unresolved |
| F-15 | - | 1A | No connection, memory or DB error readings supplied; 3,200 is a ceiling not a measurement; review must say what is inferred (curly-2, moebo-2, larryna) | Observed absence / Unreviewed | High | n/a | P1 | Pending / Unresolved |
