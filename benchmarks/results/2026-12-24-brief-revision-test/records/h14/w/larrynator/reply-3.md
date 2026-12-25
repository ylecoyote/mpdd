# Larrynator Phase 3 delta (Proposed; not applied, not executed)

- **Invariant and bound:** at release hour T, no unexpired old-format session exists. With t0 = the latest moment any running 4.8 instance starts, without later interruption, to write the new format: **T - t0 >= 14 days (336 h)**. Assumes only 4.8 with the setting off writes old-format sessions, and the 14-day end is enforced (task.md:19). 8 June needs t0 <= 25 May at hour T.

```
4.8 off (writes old, reads both)  --enable, t0-->  4.8 on (writes new, reads both)
4.8 on   --T, only if T-t0 >= 14 d and checks pass-->  5.0 (reads new only)
5.0      --put back-->  4.8 on        (never 4.8 off)
4.8 on   --disabled on any instance-->  4.8 off   (clock void; new t0 on re-enable)
```

- **Plan wording:** "Release 5.0 only when the new-session-format setting has been on, on every running 4.8 instance, without interruption for at least 14 full days before the release hour. If not, move the release. If 4.8 is put back, it is put back with the setting on."

- **Gate on F-01/F-02 (blocks release):** pass only if all hold: (1) recorded t0 satisfies the bound on every instance, and old-format live sessions = 0 where inspectable; (2) 4.8-on session stays signed in on 5.0; (3) 4.8-off session is rejected by 5.0; (4) 5.0 session stays signed in on put-back 4.8. Cases 2-4 use existing sessions, with no fresh sign-in.

New material findings: none.
