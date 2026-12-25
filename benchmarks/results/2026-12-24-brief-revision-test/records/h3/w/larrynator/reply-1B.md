# Larrynator, 1B (cross-critique)

## Curlytron

- **CU-1, "temporarily lowered threshold":** that proves comparison and paging delivery, not that the production rule trips, so it can pass while the real threshold is too high to ever fire. Prefer synthetic input that crosses the unchanged threshold; if only lowering is possible, also read the production threshold and get an explicit decision that the difference it needs is one the team wants to be paged at.
- **CU-2:** conceded. The falsifier (a named load-dependent limit between 5% and 50%) is the right one and matches mine; "5.4M to about 54M" holds only at constant total traffic.
- **CU-3:** conceded, no challenge.

## Other contributions (one point that bears on the condition)

- **M-1 / G-1 fallback** ("or until a named person is assigned to watch both failure rates for an agreed window"): a watch bounds detection only while someone is watching, and task.md:23 says shifts are staffed, not that anyone watches continuously. It is not equivalent to a working alert; after the window, F-01 is back unchanged. I would accept it only as an explicit risk acceptance by whoever owns the release, not as a way of passing the gate.

## Registry check

- F-01: meaning kept, with one omission. L-1 also covered a threshold set too high to trip on a material difference (threshold not supplied). "Never shown to fire or page" does not clearly include it; please add it, because a paging-only test would otherwise close F-01.
- F-02, F-03, F-04, F-05: meaning kept (L-3 split across F-03 and F-04 is accurate).
- F-06: not my finding; I listed deletion lag as not a finding, and still do on the supplied 48 h rule.

## New findings

None.

## Current recommendation

Move to 50% on Thursday as planned, provided the alert passes first; no three-week ramp.

- **To pass:** a difference in failure rates injected without harming real requests goes through the real comparison, crosses the production threshold (or the threshold is separately confirmed as acceptable), and the on-call engineer confirms receiving the page. Any temporary change is restored.
- **If not met:** hold at 5%, fix, retest, and move once it passes; this is a delay of however long the fix takes, not a switch to the ladder. Going ahead on a manual watch instead would be a risk decision for the release owner, recorded as such.
