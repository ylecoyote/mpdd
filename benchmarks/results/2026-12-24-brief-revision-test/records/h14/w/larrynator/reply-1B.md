# Larrynator 1B cross-critique (source-only; nothing executed)

## Challenges to Curlytron
- **CU-1 priority (P1):** I challenge it; keep F-01 at P0. The plan as written has no step that enables the setting, and lines 17-20 make the loss of access at release follow from supplied facts, so this blocks the release as written even though the fix takes one hour.
- **CU-1 change:** concede "14 days since every running 4.8 instance began writing the new format"; it is a tighter start for the clock than "setting turned on". The number of instances is not supplied.
- **CU-1 demand spread:** concede that help-desk demand may arrive over several days; 100 h is the total work (assuming 1,200 old-format sessions at release), not a peak rate.
- **CU-2:** concede, including control (b), which my staging check also needs. Case (c) covers return to 4.8 and belongs in the gate; it is expected from line 18, assuming 5.0 writes the same "new format" 4.8 reads (Inferred).
- **CU-3:** concede; same mechanism as LA-4.
- **CU-5:** hold at P2, Unknown, as a cheap read, not a release gate. The session change being missed by the trial result does not show the trial missed any of the 41 listed changes: the text does not say the session format is one of them, and 3 found affecting changes (line 15) is evidence only as far as the trial looked.

## Registry meaning check
- F-01, F-03, F-04: meaning kept.
- F-02: "or back" widens my wording (I raised 4.8 to 5.0); I accept it.
- F-05: meaning kept, but my LA-3 detail is dropped: the latest date to enable the setting and still release by 30 June is 16 June (30 June - 14 days), with no in-policy margin. CU-1 and M-1 state the same date; please carry it in F-01 or F-05.

## New findings
None.
