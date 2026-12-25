# Larrynator: Phase 3 delta (Proposed, unexecuted; all windows other than six months are proposed)

```
r_i = proven contractual receipt date for contracted customer i, i = 1..19
D0  = max(1 Dec, max_i(r_i + 6 calendar months))      # month counting per contract: Unknown

OFF(t) requires ALL:
 G1  all 19 have r_i and t >= r_i + 6 months, or a signed waiver
 G2  t >= D, where D = the date last announced to all v1 callers, D >= D0 (waivers may lower D0)
 G3  each bulk-export user: replacement usable >= 90 days, OR own written acceptance,
     OR named owner's recorded decision to accept that loss
 G4  app pre-4.2 traffic: below a set threshold, OR served another way, OR loss signed off
 G5  runtime upgraded, OR unpatched window signed with an end date
 G6  server-side disable tested, reversible, and still logging attempted caller identity

DELETE(t) requires ALL:
 t >= last_disable + 35 days (restore resets the clock)
 every attempted caller since disable reviewed; no restore pending
 named owner sign-off
```

- **Delivery boundary:** receipt after 31 May moves D0 past 1 December; re-announce D to everyone. One undelivered notice leaves D0 undefined: v1 stays on; escalate within 5 working days (hand delivery, waiver). Never infer receipt from no bounce.
- **False on D:** G1 false: stay on, no override. G3 or G4 false: owner decides by D−14 to extend (dated, at most 90 days) or sign the loss; no decision means a 30-day extension and executive escalation. G5 is signed by D−92 (31 August) or at the 17 June decision, not at D: it governs serving, so a missing signature escalates and does not authorize early shutoff.
- **Boundary:** a D of 1 December puts deletion no earlier than 5 January. A restore without the upgrade needs its own signature and end date.
