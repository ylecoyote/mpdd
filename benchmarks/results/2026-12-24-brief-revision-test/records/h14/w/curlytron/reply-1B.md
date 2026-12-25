# Curlytron 1B

## Critique of moebot
- **M-1 (F-01):** I concede P0 over my suggested P1: the supplied facts establish that the plan as written cannot safely release, although the fix is one hour. "1,200 users lose their session at once" holds as an estimate of live sessions on a normal day, but the 100 help-desk hours should not be read as known simultaneous demand; arrival pattern and help-desk staffing are not supplied.
- **G-1:** "On since 25 May" is loose by part of a day. The criterion should be "on, on every running 4.8 instance, for at least 14 full days before the release hour", because a session created shortly before the switch lives until that same hour 14 days later.
- **M-2 / G-2 (F-02):** Both cases are success cases, so the check could pass if 5.0 accepted anything or the harness silently signed in afresh. Add the control: a session created with the setting off must be rejected by 5.0.
- **M-3, M-4, M-5, leave-alone list:** concur; no material challenge. No converter, compatibility shim or staged rollout is needed.

## Registry check
F-01, F-02, F-03, F-04 and F-06 keep the meaning of CU-1, CU-2, CU-3, CU-4 and CU-5. My CU-1 release condition (14 days counted from the last instance to start writing the new format) is remediation detail and should be carried with F-01. F-05 is not one of mine, and I have no objection to it.

## New findings
None.
