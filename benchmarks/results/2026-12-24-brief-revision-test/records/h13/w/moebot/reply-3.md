# Moebot, Phase 3: Decision Gates

- This week's report is held only by G1 and G2. Both can be closed by wording; neither waits for a remedy or a drill.
- A later "recovery target met" claim is held by G3, G4 and G5. A later claim that the data loss target holds generally (not only in January) is held by G6.
- No new material finding.

## Gates holding this week's report

**G1. Wording matches the defined interval** (F-01, F-02)
- Decision: send the report. Method: artifact check of the outgoing text against task.md:8, 14, 16-23.
- Accept only if: recovery time is not called "met"; January result is 3 h 25 min (09:00-12:25); 1,700 GB figure is 285 min, labelled projected and untested, with its assumption (30 min start, 60 min replay, 25 min checks unchanged); 2 h 30 min never appears as recovery time.
- Evidence: Proposed; final text not seen. Value: stops a false assurance. If failed: do not send.

**G2. Missing orders disclosed** (F-04)
- Decision: send the data loss line. Method: question to the platform lead: real or test orders, and reconciled?
- Accept only if: report says "8 min, met in the January drill; 312 orders missing" plus the answer, or "not established".
- Evidence: open. Value: committee sees the business effect. If failed: hold the report.

## Gates holding a later "recovery target met" claim

**G3. Remedy owned** (F-09). Requirement decision by the platform lead or a delegate with budget authority (authority not named in the text). Accept: option, owner, date, and required margin below 240 min recorded. Margin is an open decision. If failed: status stays "not met"; G4 is not worth running unchanged, as projection is 285 min.

**G4. Timed drill** (F-01, F-02, F-06, F-07, F-08). Method: empirical; full backup >= latest size at drill time (>= 1,700 GB); clock from database stop to first customer request served. Two cells, 1 trial each (provisional):

| Cell | Condition | Expected |
|---|---|---|
| D1 | Stop just before the newest backup becomes usable (longest log span) | <= 240 min minus G3 margin |
| D2 | Start not announced to responders, outside working hours, longest log span | same |

- Success control for both: all checks run and pass, and a real or synthetic customer request is served.
- If pre-staging is chosen, add D3 (restore host lost with production) and D4 (latest staged copy incomplete), same expected result, 1 trial each.
- D1 needs the backup completion time, which is not supplied.
- Run safely: where the drill stops or restores, and how no live orders are lost, must be agreed first.
- Value: replaces projection with measurement. If any cell fails: "not met". A pass means zero observed failures in these cells, not all cases.

**G5. Result stays valid as size grows** (F-03). Capacity check: a named owner recomputes projected minutes from each daily full backup, using step times measured in G4 (today: 115 + GB/10). Accept: recalculation and alert shown working, alert threshold = 240 minus G3 margin. If failed: the "met" claim expires at the drill's size.

## Gate holding a general data loss claim

**G6. Log copy bound** (F-05). Method: (a) inspect off-site copy completion records for 30 days (provisional); accept only if the newest complete off-site data was never older than 15 min. (b) Fault cell L1: block one copy, 1 trial; expect an alert before that age reaches 15 min. If failed: report only the drill's 8 min.

## Later hardening (non-blocking)
- Shorten the 30 min start and 25 min checks (task.md:16-17, 19-20) to add margin; this cannot alone fix 285 min (would need 55 min cut to 10).
