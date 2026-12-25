# moebot 1B (cross-critique)

## Challenges to larrynator
- **LA-1, "demanded at once" and "users cannot work until served":** 100 help-desk hours is the total recovery work, not a proven instantaneous queue. Users hit it when they next try to use the application, and both the arrival pattern and help-desk staffing are unsupplied, so the outage duration is Unknown. This changes the wording, not P0.
- **LA-1, release condition "at least 14 full days":** concede, but "setting continuously on" must cover every production instance that writes sessions; the number of instances is not supplied, so confirm it at the gate rather than assume one switch covers all.
- **LA-1, staging check:** concede, including the negative control; it lacks the 5.0-session-on-4.8 rollback case, which "should keep sessions" (Inferred, under "leave alone") leaves untested. Include that case in G-2, since the all-at-once release relies on rollback.
- **LA-2, LA-3, LA-4:** concede; the dates check (19 October; 111 days; 16 June; 22 days).

## Registry check
- F-01, F-02, F-04, F-05 keep the meaning of M-1, M-2, M-5, M-4.
- F-03: I registered M-3 at confidence High, the registry shows Medium. I accept Medium: the need to keep the setting on is clear from lines 17-18, but whether rollback restores configuration is Unknown.

## New material findings
None.
